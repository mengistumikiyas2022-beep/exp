"""Chombe Kids narration with OmniVoice-Amharic (Apache-2.0, free, runs on CPU on GitHub's machines).

Every cue in script.json becomes its own WAV; durations.json is what the animation is timed to.
Each character's voice is designed once (from the "voices" instruct in script.json) and saved to
kids/assets/voice/<name>.wav, then cloned for every line in every episode, so Chombe always
sounds like Chombe.

    python kids/pipeline/tts.py kids/episodes/fidel_le [--only a,b] [--force] [--retry-flagged]
"""
import argparse, hashlib, json, os, sys, time
from pathlib import Path

import numpy as np
import soundfile as sf
import torch

MODEL_ID = "african-low-resource/omnivoice-amharic"
SR = 24000
SEED = 7
ROOT = Path(__file__).resolve().parent.parent
REF_TEXT = {"chombe": "ሰላም ልጆች! እኔ ቾምቤ ነኝ። ዛሬ አብረን እንጫወታለን፣ እንማራለንም።"}


def trim_silence(wav, sr, thresh_db=-42, pad=0.06):
    frame = int(0.01 * sr)
    n = len(wav) // frame
    if n == 0:
        return wav
    rms = np.sqrt(np.mean(wav[: n * frame].reshape(n, frame) ** 2, axis=1) + 1e-12)
    voiced = np.where(20 * np.log10(rms) > thresh_db)[0]
    if len(voiced) == 0:
        return wav
    s = max(0, voiced[0] * frame - int(pad * sr))
    e = min(len(wav), (voiced[-1] + 1) * frame + int(pad * sr))
    out = wav[s:e].copy()
    f = int(0.015 * sr)
    out[:f] *= np.linspace(0, 1, f)
    out[-f:] *= np.linspace(1, 0, f)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--only", default="")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--retry-flagged", action="store_true", help="re-make cues qa_asr.py flagged, with a new seed")
    ap.add_argument("--steps", type=int, default=32)
    a = ap.parse_args()

    ep = Path(a.episode)
    spath = ep / "script.json"
    script = json.loads(spath.read_text())
    cues = script["cues"]
    voices = script.get("voices", {"chombe": "female, child, high pitch"})
    out = ep / "audio"
    out.mkdir(exist_ok=True)
    dur_path = ep / "durations.json"
    durations = json.loads(dur_path.read_text()) if dur_path.exists() else {}

    only = set(filter(None, a.only.split(",")))
    if a.retry_flagged:
        qa = json.loads((ep / "qa_asr.json").read_text()) if (ep / "qa_asr.json").exists() else []
        flagged = [r["cue"] for r in qa if r["cer"] > 0.35]
        if not flagged:
            print("nothing flagged")
            return 0
        for cid in flagged:
            cues[cid]["seed"] = int(cues[cid].get("seed", SEED)) + 1
        spath.write_text(json.dumps(script, ensure_ascii=False, indent=2) + "\n")
        only = set(flagged)
        print("re-making:", ", ".join(flagged))

    torch.set_num_threads(os.cpu_count() or 4)
    from omnivoice import OmniVoice, OmniVoiceGenerationConfig
    t0 = time.time()
    model = OmniVoice.from_pretrained(MODEL_ID, device_map="cpu", dtype=torch.float32)
    print(f"model loaded in {time.time()-t0:.1f}s", flush=True)
    cfg = OmniVoiceGenerationConfig(num_step=a.steps, guidance_scale=2.0)

    prompts = {}
    vdir = ROOT / "assets" / "voice"
    vdir.mkdir(parents=True, exist_ok=True)
    for name, instruct in voices.items():
        ref = vdir / f"{name}.wav"
        txt = vdir / f"{name}.txt"
        if not ref.exists():
            torch.manual_seed(SEED)
            text = REF_TEXT.get(name, next(iter(cues.values()))["tts"])
            wav = model.generate(text=text, language="Amharic", instruct=instruct, generation_config=cfg)[0]
            sf.write(ref, trim_silence(np.asarray(wav, dtype=np.float32), SR), SR)
            txt.write_text(text + "\n")
            print(f"designed the {name} voice ({instruct}) -> {ref}", flush=True)
        prompts[name] = model.create_voice_clone_prompt(ref_audio=str(ref), ref_text=txt.read_text().strip())

    for cid, cue in cues.items():
        if only and cid not in only:
            continue
        who = cue.get("voice", "chombe")
        seed = int(cue.get("seed", SEED))
        h = hashlib.sha1((cue["tts"] + who + voices.get(who, "") + str(seed) + str(a.steps)).encode()).hexdigest()[:10]
        path = out / f"{cid}.wav"
        if path.exists() and durations.get(cid, {}).get("hash") == h and not a.force:
            continue
        t = time.time()
        torch.manual_seed(seed)
        kw = {}
        if cue.get("speed"):
            kw["speed"] = float(cue["speed"])
        try:
            wav = model.generate(text=cue["tts"], language="Amharic", voice_clone_prompt=prompts[who],
                                 generation_config=cfg, **kw)[0]
        except TypeError:
            wav = model.generate(text=cue["tts"], language="Amharic", voice_clone_prompt=prompts[who],
                                 generation_config=cfg)[0]
        wav = trim_silence(np.asarray(wav, dtype=np.float32), SR)
        wav = wav / (np.max(np.abs(wav)) or 1.0) * 0.89
        sf.write(path, wav, SR)
        durations[cid] = {"file": path.name, "dur": round(len(wav) / SR, 3), "hash": h}
        dur_path.write_text(json.dumps(durations, indent=1, ensure_ascii=False))
        print(f"{cid:10s} {durations[cid]['dur']:6.2f}s  (made in {time.time()-t:.1f}s)", flush=True)
    print(f"narration: {sum(d['dur'] for d in durations.values()):.1f}s over {len(durations)} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
