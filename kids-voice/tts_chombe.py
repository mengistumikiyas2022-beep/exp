"""Chombe Kids narration with the same free Amharic voice model the Matric lessons use.
Two designed voices (made once, then cloned for every line so they stay the same):
  storyteller: warm narrator for all three films
  grandma:     Grandma Ayat's own lines in film_c (The Lion and the Mouse)
Each clip is trimmed and, if longer than its slot (max_len_s), gently sped up (at most 1.25x).
Run again to continue; finished clips are skipped.
Writes kids-voice/out/<film>/NN.wav and kids-voice/out/report.json.
"""
import json, os, sys, time
from pathlib import Path
import numpy as np, soundfile as sf, torch, librosa

MODEL_ID = os.environ.get("MODEL_ID", "african-low-resource/omnivoice-amharic")
SR = 24000
HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
VOICES = {
    "storyteller": ("female, middle-aged, moderate pitch", 11,
                    "ጮምቤና ቡቡ የቅርብ ጓደኛሞች ናቸው። ዛሬ አዲስ ጀብዱ ይጠብቃቸዋል።"),
    "grandma": ("female, elderly, low pitch", 23,
                "እሺ ልጆቼ። ተረት ልንገራችሁ፤ በደንብ አዳምጡ።"),
}
GRANDMA = {("film_c", 2), ("film_c", 28)}


def trim(wav, thresh_db=-42, pad=0.06):
    frame = int(0.01 * SR); n = len(wav) // frame
    if n == 0: return wav
    rms = np.sqrt(np.mean(wav[: n * frame].reshape(n, frame) ** 2, axis=1) + 1e-12)
    v = np.where(20 * np.log10(rms) > thresh_db)[0]
    if len(v) == 0: return wav
    out = wav[max(0, v[0] * frame - int(pad * SR)): min(len(wav), (v[-1] + 1) * frame + int(pad * SR))].copy()
    f = int(0.015 * SR); out[:f] *= np.linspace(0, 1, f); out[-f:] *= np.linspace(1, 0, f)
    return out


def main():
    torch.set_num_threads(os.cpu_count() or 4)
    from omnivoice import OmniVoice, OmniVoiceGenerationConfig
    t0 = time.time()
    model = OmniVoice.from_pretrained(MODEL_ID, device_map="cpu", dtype=torch.float32)
    print(f"model loaded in {time.time()-t0:.1f}s", flush=True)
    cfg = OmniVoiceGenerationConfig(num_step=32, guidance_scale=2.0)
    OUT.mkdir(exist_ok=True)
    prompts = {}
    for name, (instruct, seed, text) in VOICES.items():
        ref = OUT / f"_{name}_ref.wav"
        if not ref.exists():
            torch.manual_seed(seed)
            wav = model.generate(text=text, language="Amharic", instruct=instruct, generation_config=cfg)[0]
            sf.write(ref, trim(np.asarray(wav, dtype=np.float32)), SR)
        prompts[name] = model.create_voice_clone_prompt(ref_audio=str(ref), ref_text=text)
        print("voice ready:", name, flush=True)
    rp = OUT / "report.json"
    report = json.loads(rp.read_text()) if rp.exists() else {}
    for film in ("film_a", "film_b", "film_c", "kite"):
        data = json.loads((HERE / f"{film}_lines.json").read_text())
        (OUT / film).mkdir(exist_ok=True)
        for ln in data["lines"]:
            path = OUT / film / ln["file"]
            key = f"{film}/{ln['file']}"
            if path.exists() and key in report: continue
            text = ln["text"].replace('"', "").strip()
            voice = "grandma" if (film, ln["n"]) in GRANDMA else "storyteller"
            torch.manual_seed(int(os.environ.get("SEED", "7")) + ln["n"])
            wav = model.generate(text=text, language="Amharic", voice_clone_prompt=prompts[voice],
                                 generation_config=cfg)[0]
            wav = trim(np.asarray(wav, dtype=np.float32))
            raw = len(wav) / SR; limit = ln["max_len_s"]; rate = 1.0
            if raw > limit:
                rate = min(1.25, raw / limit)
                wav = librosa.effects.time_stretch(wav, rate=rate)
            wav = wav / (np.max(np.abs(wav)) or 1.0) * 0.89
            sf.write(path, wav, SR)
            dur = round(len(wav) / SR, 2)
            report[key] = {"voice": voice, "raw_s": round(raw, 2), "dur_s": dur, "max_len_s": limit,
                           "sped_up": round(rate, 2), "fits": dur <= limit + 0.05}
            rp.write_text(json.dumps(report, indent=1, ensure_ascii=False))
            print(f"{key} {voice:11s} {dur:5.2f}s / {limit:5.2f}s x{rate:.2f}", flush=True)
    bad = [k for k, v in report.items() if not v["fits"]]
    print(f"{len(report)} clips, {len(bad)} still long: {bad}")


if __name__ == "__main__":
    sys.exit(main())
