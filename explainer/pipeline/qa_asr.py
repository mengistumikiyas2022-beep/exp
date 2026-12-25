"""QA gate — an automatic listener. Transcribes every narration cue with an Amharic
Whisper fine-tune and scores Character Error Rate against the text the voice
was asked to say. High CER = mumbled / skipped / hallucinated words → regenerate
that cue (tts_amharic.py --only <id> with another NARRATOR_SEED).

    python pipeline/qa_asr.py episodes/ep01_projectile_top [--max-cer 0.35]
"""
import argparse, json, re, sys
from pathlib import Path

import numpy as np
import soundfile as sf
import torch

ASR = "chappM/whisper-amharic-small-v2"   # whisper-small fine-tuned on Common Voice 17 Amharic
PUNCT = re.compile(r"[\s፣።፤፥፦፧፨!?.,:;\"'“”‘’()\-–—…]+")


def norm(s):
    return PUNCT.sub("", s)


def cer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    d = np.arange(len(h) + 1)
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)] / max(1, len(r))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("--max-cer", type=float, default=0.35)
    ap.add_argument("--all", action="store_true", help="re-check every cue, not only changed ones")
    a = ap.parse_args()
    ep = Path(a.episode)
    cues = json.loads((ep / "script.json").read_text())["cues"]
    durs = json.loads((ep / "durations.json").read_text())
    from transformers import pipeline
    asr = pipeline("automatic-speech-recognition", model=ASR, device="cpu", torch_dtype=torch.float32)
    old = {}
    if (ep / "qa_asr.json").exists():  # cues whose audio is unchanged since the last check keep their result
        old = {r["cue"]: r for r in json.loads((ep / "qa_asr.json").read_text()) if r.get("hash")}
    rows, bad = [], []
    for cid, info in durs.items():
        prev = old.get(cid)
        if prev and prev["hash"] == info.get("hash") and not a.all:
            rows.append(prev)
            if prev["cer"] > a.max_cer:
                bad.append(cid)
            continue
        y, sr = sf.read(ep / "audio" / info["file"])
        if sr != 16000:
            import librosa
            y = librosa.resample(y.astype(np.float32), orig_sr=sr, target_sr=16000)
        def hear(seg):
            return asr({"raw": seg.astype(np.float32), "sampling_rate": 16000},
                       generate_kwargs={"language": "amharic", "task": "transcribe"})["text"]
        hyp = hear(y)
        c = cer(cues[cid]["tts"], hyp)
        if c > a.max_cer:  # Whisper sometimes stops early on one long utterance: re-hear in overlapping halves
            n = len(y)
            hyp2 = hear(y[: int(n * 0.55)]) + " " + hear(y[int(n * 0.45):])
            c2 = cer(cues[cid]["tts"], hyp2)
            if c2 < c:
                hyp, c = hyp2, c2
        rows.append({"cue": cid, "cer": round(c, 3), "heard": hyp.strip(), "hash": info.get("hash")})
        flag = "  <-- REGENERATE" if c > a.max_cer else ""
        if flag:
            bad.append(cid)
        print(f"{cid:10s} CER {c:5.2f}  heard: {hyp.strip()[:70]}{flag}", flush=True)
    (ep / "qa_asr.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    print(f"\nmean CER {np.mean([r['cer'] for r in rows]):.3f}; flagged: {bad or 'none'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
