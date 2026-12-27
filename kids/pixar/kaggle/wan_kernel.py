"""Runs on a free Kaggle GPU (T4). Makes Chombe clips with Wan 2.2 image-to-video.
JOBS is filled in by the GitHub workflow from kids/pixar/kaggle/jobs.json.
mode "a14b": Wan 2.2 14B (the model behind test 1), 4-bit GGUF + 4-step Lightning LoRA.
mode "ti2v5b": Wan 2.2 5B at 720p, plainer but lighter. If a14b fails it falls back to it."""
import json, os, subprocess, sys, time, traceback
JOBS = json.loads(r'''__JOBS__''')
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-U", "diffusers>=0.35", "transformers",
                "accelerate", "peft", "gguf", "ftfy", "sentencepiece", "imageio", "imageio-ffmpeg"], check=True)
import torch
from diffusers import WanImageToVideoPipeline
from diffusers.utils import export_to_video, load_image
os.makedirs("/kaggle/working/out", exist_ok=True)
DT = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
print("gpu", torch.cuda.get_device_name(0), "dtype", DT, flush=True)
NEG = ("blurry, low quality, distorted, deformed, extra limbs, static, frozen, text, watermark, ugly, "
       "jitter, flicker, off-model, extra eyes")

def load_a14b():
    from diffusers import WanTransformer3DModel, GGUFQuantizationConfig
    base = "Wan-AI/Wan2.2-I2V-A14B-Diffusers"
    q = GGUFQuantizationConfig(compute_dtype=DT)
    g = "https://huggingface.co/QuantStack/Wan2.2-I2V-A14B-GGUF/blob/main/"
    t1 = WanTransformer3DModel.from_single_file(g + "HighNoise/Wan2.2-I2V-A14B-HighNoise-Q4_K_M.gguf",
         quantization_config=q, config=base, subfolder="transformer", torch_dtype=DT)
    t2 = WanTransformer3DModel.from_single_file(g + "LowNoise/Wan2.2-I2V-A14B-LowNoise-Q4_K_M.gguf",
         quantization_config=q, config=base, subfolder="transformer_2", torch_dtype=DT)
    p = WanImageToVideoPipeline.from_pretrained(base, transformer=t1, transformer_2=t2, torch_dtype=DT)
    lr = "lightx2v/Wan2.2-Lightning"; sub = "Wan2.2-I2V-A14B-4steps-lora-rank64-Seko-V1"
    p.load_lora_weights(lr, weight_name=f"{sub}/high_noise_model.safetensors", adapter_name="hi")
    p.load_lora_weights(lr, weight_name=f"{sub}/low_noise_model.safetensors", adapter_name="lo",
                        load_into_transformer_2=True)
    p.enable_model_cpu_offload()
    return p, dict(num_inference_steps=4, guidance_scale=1.0, guidance_scale_2=1.0, width=832, height=480,
                   num_frames=81, fps=16)

def load_5b():
    p = WanImageToVideoPipeline.from_pretrained("Wan-AI/Wan2.2-TI2V-5B-Diffusers", torch_dtype=DT)
    p.enable_model_cpu_offload()
    return p, dict(num_inference_steps=30, guidance_scale=5.0, width=1280, height=704, num_frames=97, fps=24)

mode = JOBS.get("mode", "a14b")
try:
    pipe, cfg = load_a14b() if mode == "a14b" else load_5b()
except Exception:
    traceback.print_exc(); print("a14b failed, using ti2v5b", flush=True); mode = "ti2v5b"; pipe, cfg = load_5b()
log = []
for j in JOBS["jobs"]:
    t = time.time()
    try:
        img = load_image(j["image"]).convert("RGB").resize((cfg["width"], cfg["height"]))
        kw = {k: v for k, v in cfg.items() if k != "fps"}
        if "frames" in j: kw["num_frames"] = j["frames"]
        g = torch.Generator("cpu").manual_seed(j.get("seed", 42))
        fr = pipe(image=img, prompt=j["prompt"], negative_prompt=NEG, generator=g, **kw).frames[0]
        export_to_video(fr, f"/kaggle/working/out/{j['name']}.mp4", fps=cfg["fps"])
        log.append({"name": j["name"], "ok": True, "mode": mode, "sec": round(time.time() - t)})
    except Exception as e:
        traceback.print_exc(); log.append({"name": j["name"], "ok": False, "error": str(e)[:300]})
    print(log[-1], flush=True)
    json.dump(log, open("/kaggle/working/out/log.json", "w"), indent=1)
