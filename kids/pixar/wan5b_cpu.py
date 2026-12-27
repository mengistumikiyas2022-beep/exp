"""Benchmark: can a free GitHub CPU runner make a Wan 2.2 5B image-to-video clip?
Usage: wan5b_cpu.py <image_url> <out.mp4> <steps> <frames> "<prompt>"
Prints the time per step so the cost is known before anything is scaled up."""
import sys, time, gc, torch
from diffusers import WanImageToVideoPipeline
from diffusers.utils import export_to_video, load_image
url, out, steps, frames, prompt = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
torch.set_num_threads(4)
t0 = time.time()
pipe = WanImageToVideoPipeline.from_pretrained("Wan-AI/Wan2.2-TI2V-5B-Diffusers", torch_dtype=torch.bfloat16)
print("loaded", round(time.time() - t0), "s", flush=True)
neg = "blurry, low quality, distorted, deformed, extra limbs, static, text, watermark, ugly"
img = load_image(url).convert("RGB").resize((832, 480))
t1 = time.time()
pe, ne = pipe.encode_prompt(prompt=prompt, negative_prompt=neg, do_classifier_free_guidance=True,
                            num_videos_per_prompt=1, max_sequence_length=256, device="cpu")
pipe.text_encoder = None; gc.collect()
print("text encoded", round(time.time() - t1), "s", flush=True)
last = [time.time()]
def cb(p, i, t, kw):
    now = time.time(); print(f"step {i+1}/{steps} {now-last[0]:.0f}s", flush=True); last[0] = now; return kw
frames_out = pipe(image=img, prompt_embeds=pe, negative_prompt_embeds=ne, height=480, width=832,
                  num_frames=frames, num_inference_steps=steps, guidance_scale=5.0,
                  callback_on_step_end=cb).frames[0]
t2 = time.time(); export_to_video(frames_out, out, fps=24)
print("decoded+saved", round(time.time() - t2), "s; total", round(time.time() - t0), "s", flush=True)
