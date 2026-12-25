"""Join each segment's narration lines (cue ids "<segment>_<n>") into audio/<segment>.wav with a
short gap after every line, and write timing.json ({segment: {sent_durs, total}}) that the 3D
scenes and the mix are timed against.   python make_timing.py <episode dir> [out dir]"""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf

ep = Path(sys.argv[1]); out = Path(sys.argv[2]) if len(sys.argv) > 2 else ep
GAP = 0.35
cues = json.loads((ep / "script.json").read_text())["timelines"]["main"]
segs = {}
for cid in cues:
    seg = cid.rsplit("_", 1)[0]
    segs.setdefault(seg, []).append(cid)
(out / "audio").mkdir(parents=True, exist_ok=True)
timing = {}
for seg, ids in segs.items():
    parts, durs = [], []
    for cid in ids:
        a, sr = sf.read(ep / "audio" / f"{cid}.wav", dtype="float32")
        g = np.zeros(int(sr * GAP), np.float32)
        parts += [a, g]; durs.append(round((len(a) + len(g)) / sr, 3))
    audio = np.concatenate(parts); sf.write(out / "audio" / f"{seg}.wav", audio, sr)
    timing[seg] = {"sent_durs": durs, "total": round(len(audio) / sr, 3)}
    print(f"{seg:12s} {timing[seg]['total']:6.2f}s")
(out / "timing.json").write_text(json.dumps(timing, indent=1))
print("TOTAL", round(sum(v["total"] for v in timing.values()), 2), "s")
