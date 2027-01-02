"""Runs on a free Kaggle GPU (T4). Makes the new-look Chombe key frames and clips.
JOBS is filled in by the GitHub workflow from kids/pixar/kaggle/jobs.json.

Weights come only from ModelScope, the model makers' own official hub (Wan-AI and Tongyi-MAI),
never from huggingface.co.
  stage 1 "keys":  Z-Image-Turbo (Tongyi-MAI) text-to-image key frames, 8 steps.
  stage 2 "clips": Wan 2.2 TI2V-5B (Wan-AI) image-to-video. A clip's start image is either
                   "key": a key frame from stage 1, or "image": a URL (e.g. raw.githubusercontent).
Every step is timed into out/log.json so the test day has real numbers."""
import json, os, subprocess, sys, time, traceback, gc
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
JOBS = json.loads(r'''__JOBS__''')
T0 = time.time()
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-U", "diffusers>=0.36", "transformers",
                "accelerate", "modelscope", "ftfy", "sentencepiece", "imageio", "imageio-ffmpeg"], check=True)
import torch
from modelscope import snapshot_download
from diffusers.utils import export_to_video, load_image
OUT = "/kaggle/working/out"; os.makedirs(f"{OUT}/keys", exist_ok=True)
CACHE = "/tmp/ms"; os.makedirs(CACHE, exist_ok=True)
DT = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
NGPU = torch.cuda.device_count()
print("gpu", torch.cuda.get_device_name(0), "x", NGPU, "dtype", DT, flush=True)
log = {"setup_sec": round(time.time() - T0), "gpus": NGPU, "dtype": str(DT), "keys": [], "clips": []}
def free():
    gc.collect(); torch.cuda.empty_cache()
def save(): json.dump(log, open(f"{OUT}/log.json", "w"), indent=1)

LOCAL = {"Tongyi-MAI/Z-Image-Turbo": "chombe-zimage", "Wan-AI/Wan2.2-TI2V-5B-Diffusers": "chombe-wan5b"}
def local(repo):
    """Copy a model folder from the private Kaggle dataset (staged by chombe-stage-weights) to local
    disk first. The datasets are gcsfuse mounts: big sequential reads run at 400-700 MB/s, but loading
    straight from them (mmap, random reads) took ~2.8 h per model on Dec 31."""
    import glob, shutil
    from concurrent.futures import ThreadPoolExecutor
    for m in glob.glob("/kaggle/input/**/manifest.json", recursive=True):
        base = os.path.dirname(m)
        if json.load(open(m)).get("repo") == repo:
            dst = f"/tmp/models/{LOCAL[repo]}"
            def cp(item):
                name, rel = item; q = os.path.join(dst, rel); os.makedirs(os.path.dirname(q), exist_ok=True)
                if not os.path.exists(q): shutil.copyfile(os.path.join(base, name), q)
            with ThreadPoolExecutor(8) as ex: list(ex.map(cp, json.load(open(m))["files"].items()))
            return dst
    return None

def fetch(repo):
    t = time.time(); p = local(repo)
    log.setdefault("source", {})[repo] = "kaggle dataset" if p else "modelscope"
    if not p: p = snapshot_download(repo, cache_dir=CACHE)
    log.setdefault("downloads", {})[repo] = round(time.time() - t); save(); return p

STYLE = ("high quality 3D animated children's film still, soft warm lighting, glossy Pixar-like render, "
         "rich colour, shallow depth of field, cute expressive characters")

# stage 1: key frames. Runs in its own Python process: memory that Z-Image leaves on the GPUs
# (it is spread over both T4s) is only certainly released when that process ends, and on Dec 31
# the clips ran out of memory with GPU 0 still full after "del".
KEYS_SRC = r"""
import json, sys, time, traceback, gc, torch
from diffusers import ZImagePipeline
zsrc, cfg = sys.argv[1], json.load(open(sys.argv[2]))
OUT, keys, DT = cfg["out"], cfg["keys"], getattr(torch, cfg["dtype"])
res = {"keys": []}
def save(): json.dump(res, open(OUT + "/keys_log.json", "w"), indent=1)
t = time.time(); zp = None
if torch.cuda.device_count() > 1:
    try: zp = ZImagePipeline.from_pretrained(zsrc, torch_dtype=DT, device_map="balanced"); res["zimage_mode"] = "balanced"
    except Exception as e: traceback.print_exc(); res["zimage_balanced_error"] = str(e)[:300]; gc.collect(); torch.cuda.empty_cache()
if zp is None:
    zp = ZImagePipeline.from_pretrained(zsrc, torch_dtype=DT); zp.enable_model_cpu_offload(); res["zimage_mode"] = "cpu_offload"
res["zimage_load_sec"] = round(time.time() - t); save(); print(res, flush=True)
for k in keys:
    t = time.time()
    try:
        g = torch.Generator("cpu").manual_seed(k.get("seed", 7))
        im = zp(prompt=k["prompt"] + ". " + cfg["style"], width=k.get("w", cfg["w"]), height=k.get("h", cfg["h"]),
                num_inference_steps=9, guidance_scale=0.0, generator=g).images[0]
        im.save(OUT + "/keys/" + k["name"] + ".png")
        res["keys"].append({"name": k["name"], "ok": True, "sec": round(time.time() - t)})
    except Exception as e:
        traceback.print_exc(); res["keys"].append({"name": k["name"], "ok": False, "error": str(e)[:300]})
        gc.collect(); torch.cuda.empty_cache()
    print(res["keys"][-1], flush=True); save()
"""
keys = JOBS.get("keys", [])[:JOBS.get("test_keys", 999)]
if keys:
    zsrc = fetch("Tongyi-MAI/Z-Image-Turbo")
    open("/tmp/keys_stage.py", "w").write(KEYS_SRC)
    json.dump({"out": OUT, "keys": keys, "dtype": str(DT).split(".")[-1], "style": STYLE,
               "w": JOBS.get("key_w", 1024), "h": JOBS.get("key_h", 576)}, open("/tmp/keys_cfg.json", "w"))
    r = subprocess.run([sys.executable, "/tmp/keys_stage.py", zsrc, "/tmp/keys_cfg.json"])
    try: log.update(json.load(open(f"{OUT}/keys_log.json")))
    except Exception as e: log["keys_stage_error"] = f"exit {r.returncode}: {e}"
    log["keys_stage_exit"] = r.returncode; save()
log["gpu_free_gib_before_clips"] = [round(torch.cuda.mem_get_info(i)[0] / 2**30, 2) for i in range(NGPU)]; save()

# stage 2: clips
NEG = ("blurry, low quality, distorted, deformed, extra limbs, static, frozen, text, watermark, ugly, "
       "jitter, flicker, off-model, extra eyes, morphing faces, melting, character runs into the camera, "
       "face fills the frame, character leaves the frame, sudden zoom")
# Added to every clip prompt: the first test (Jan 1) had Bubu run into the lens and melt by the last second.
MOTION = ("smooth gentle motion, the character stays fully in frame at the same distance from the camera, "
          "keeps the same face, body and colours throughout, steady camera, Pixar-quality animation")
clips = JOBS.get("clips", JOBS.get("jobs", []))[:JOBS.get("test_clips", 999)]
if clips:
    from diffusers import WanImageToVideoPipeline
    wsrc = fetch("Wan-AI/Wan2.2-TI2V-5B-Diffusers"); t = time.time()
    # T4 (compute 7.5) has no memory-efficient attention for bfloat16, so attention falls back to the
    # full matrix and runs out of memory at any clip size; float16 keeps the efficient kernel.
    WDT = torch.float16 if torch.cuda.get_device_capability(0)[0] < 8 else DT
    log["wan_dtype"] = str(WDT)
    wp = WanImageToVideoPipeline.from_pretrained(wsrc, torch_dtype=WDT)
    wp.vae.to(torch.float32)
    try: wp.vae.enable_tiling()
    except Exception: pass
    PE = {}
    if NGPU > 1:
        # Two T4s: the text encoder (umt5-xxl, ~11 GB) and the video transformer (~10 GB) can't share
        # one 15 GB card, and model offload still ran out of memory. So encode every prompt once on
        # GPU 1, drop the encoder, and keep the transformer and VAE resident on GPU 0.
        wp.text_encoder.to("cuda:1")
        with torch.no_grad():
            for j in clips:
                pe, npe = wp.encode_prompt(prompt=f"{j['prompt']}, {MOTION}", negative_prompt=NEG, do_classifier_free_guidance=True,
                                           num_videos_per_prompt=1, device=torch.device("cuda:1"))
                PE[j["name"]] = (pe.to("cpu"), npe.to("cpu"))
        wp.text_encoder = None; free()
        wp.transformer.to("cuda:0"); wp.vae.to("cuda:0"); log["wan_mode"] = "split_2gpu"
    else:
        wp.enable_model_cpu_offload(); log["wan_mode"] = "cpu_offload"
    log["wan_load_sec"] = round(time.time() - t); save()
    # Sizes to try, biggest first; on a T4 the first may run out of memory, then the next is used and
    # remembered for the rest of the run. Each entry: width, height, frames (24 fps).
    LADDER = [tuple(x) for x in JOBS.get("ladder", [[832, 480, 81], [704, 400, 81]])]
    for j in clips:
        if time.time() - T0 > JOBS.get("budget_sec", 4.5 * 3600):
            log["clips"].append({"name": j["name"], "ok": False, "error": "skipped: time budget"}); save(); continue
        t = time.time(); errs = []
        src = f"{OUT}/keys/{j['key']}.png" if "key" in j else j["image"]
        while LADDER:
            W, H, F = LADDER[0]
            try:
                img = load_image(src).convert("RGB").resize((W, H))
                g = torch.Generator("cpu").manual_seed(j.get("seed", 42))
                tx = ({"prompt_embeds": PE[j["name"]][0].to("cuda:0"), "negative_prompt_embeds": PE[j["name"]][1].to("cuda:0")}
                      if j["name"] in PE else {"prompt": f"{j['prompt']}, {MOTION}", "negative_prompt": NEG})
                fr = wp(image=img, **tx, generator=g, width=W, height=H,
                        num_frames=j.get("frames", F), num_inference_steps=j.get("steps", JOBS.get("steps", 30)),
                        guidance_scale=5.0).frames[0]
                export_to_video(fr, f"{OUT}/{j['name']}.mp4", fps=24)
                log["clips"].append({"name": j["name"], "ok": True, "sec": round(time.time() - t), "size": [W, H, F], "tried": errs})
                break
            except torch.OutOfMemoryError as e:
                traceback.print_exc(); errs.append([W, H, F, str(e)[:160]]); LADDER.pop(0)
            except Exception as e:
                traceback.print_exc(); log["clips"].append({"name": j["name"], "ok": False, "error": str(e)[:300], "tried": errs}); free(); break
            free()  # outside the except block, so the failed step's tensors can really be released
        else:
            log["clips"].append({"name": j["name"], "ok": False, "error": "out of memory at every size", "tried": errs})
        print(log["clips"][-1], flush=True); save()
log["total_sec"] = round(time.time() - T0); save()
