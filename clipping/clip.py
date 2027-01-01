#!/usr/bin/env python3
"""Clipper: long video in, finished 9:16 Shorts/TikToks out. Runs on GitHub Actions (clipping.yml); Mike never runs it.

What one job does (a job is clipping/jobs/<name>.json, see README.md):
  1. fetch     the source: a direct https link, a Google Drive share link, a YouTube link (yt-dlp),
               "nasa:<search>" (NASA's public-domain library) or "archive:<search>" (Internet Archive)
  2. transcribe with faster-whisper, word by word (cached in out/<job>/transcript.json)
  3. pick      the moments: the job's own "picks" (written by Claude after reading the transcript) or,
               when it has none, an automatic score (hook words, questions, numbers, speech pace, loudness)
  4. render    each moment as 1080x1920: face-tracked crop when the speaker is clear and the source sharp,
               otherwise the whole frame over a blurred fill; word-by-word captions; a hook line on top for
               the first seconds; loudness to -14 LUFS
  5. write     out/<job>/clips.json with a title, description and hashtags for every clip, plus a contact sheet

Nothing here posts anywhere. Posting goes through youtube-hub (YouTube) and the TikTok inbox sender, and only for
clips Mike approved (see README.md).

Usage:  python3 clipping/clip.py run clipping/jobs/<name>.json [--keep-source]
        python3 clipping/clip.py transcript clipping/jobs/<name>.json   (steps 1-2 only, so Claude can pick)
"""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
WORK = Path(os.environ.get("CLIP_WORK", "/tmp/clipwork"))
W, H = 1080, 1920
UA = {"User-Agent": "clipper/1.0"}

STYLES = {
    # caption looks, one per channel so accounts don't look mass-made
    "bold-yellow": {"font": "Inter", "size": 92, "main": "&H00FFFFFF", "hi": "&H0000E5FF", "outline": 7, "y": 1310},
    "clean-white": {"font": "Inter", "size": 84, "main": "&H00FFFFFF", "hi": "&H0066FF66", "outline": 6, "y": 1380},
    "punch-red":   {"font": "Inter", "size": 96, "main": "&H00FFFFFF", "hi": "&H003C3CFF", "outline": 8, "y": 1250},
}
HOOK_WORDS = set("""secret never always nobody everyone why how what truth mistake crazy insane biggest worst best
money million billion dollars free rich poor lost win won fail failed quit fired hate love fear scared dead die
actually honestly literally stop listen imagine problem wrong right first last only real fake""".split())


def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        raise SystemExit(f"Command failed: {' '.join(map(str, cmd[:6]))} ...\n{r.stderr[-1500:]}")
    return r.stdout


def get_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.loads(r.read())


def download(url, dest):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=600) as r, open(dest, "wb") as f:
        shutil.copyfileobj(r, f)
    return dest


# ------------------------------------------------------------------ 1. fetch
def resolve_source(src, job_dir):
    """Returns (local file, provenance dict)."""
    dest = job_dir / "source.mp4"
    if src.startswith("nasa:"):
        q = urllib.parse.quote(src[5:].strip())
        items = get_json(f"https://images-api.nasa.gov/search?q={q}&media_type=video")["collection"]["items"]
        for it in items:
            nasa_id = it["data"][0]["nasa_id"]
            files = get_json(it["href"])
            mp4s = [f for f in files if f.endswith(".mp4")]
            pick = next((f for f in mp4s if "~orig" in f), None) or next((f for f in mp4s if "~large" in f), None)
            if pick:
                download(pick.replace("http://", "https://"), dest)
                return dest, {"kind": "nasa", "id": nasa_id, "title": it["data"][0].get("title"),
                              "url": pick, "licence": "NASA media, public domain (US government work)"}
        raise SystemExit(f"No NASA video found for {src}")
    if src.startswith("archive:"):
        q = urllib.parse.quote(src[8:].strip())
        docs = get_json(f"https://archive.org/advancedsearch.php?q={q}+AND+mediatype%3Amovies"
                        f"&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=licenseurl&rows=10&output=json")["response"]["docs"]
        for d in docs:
            meta = get_json(f"https://archive.org/metadata/{d['identifier']}")
            mp4s = sorted((f for f in meta.get("files", []) if f["name"].lower().endswith(".mp4")),
                          key=lambda f: -int(f.get("size", 0) or 0))
            if mp4s:
                url = f"https://archive.org/download/{d['identifier']}/{urllib.parse.quote(mp4s[0]['name'])}"
                download(url, dest)
                return dest, {"kind": "archive", "id": d["identifier"], "title": d.get("title"), "url": url,
                              "licence": d.get("licenseurl") or "see item page"}
        raise SystemExit(f"No Internet Archive video found for {src}")
    m = re.search(r"drive\.google\.com/(?:file/d/|open\?id=|uc\?id=)([\w-]+)", src)
    if m:
        url = f"https://drive.usercontent.google.com/download?id={m.group(1)}&export=download&confirm=t"
        download(url, dest)
        return dest, {"kind": "drive", "url": src}
    if re.search(r"(youtube\.com|youtu\.be|tiktok\.com|twitch\.tv|kick\.com)", src):
        sh([sys.executable, "-m", "yt_dlp", "-f", "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]",
            "--merge-output-format", "mp4", "-o", str(dest), src])
        return dest, {"kind": "link", "url": src}
    if src.startswith("https://"):
        download(src, dest)
        return dest, {"kind": "url", "url": src}
    p = (HERE.parent / src).resolve()
    if not p.exists():
        raise SystemExit(f"Source not found: {src}")
    return p, {"kind": "file", "path": src}


def probe(path):
    d = json.loads(sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(path)]))
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    num, den = (v.get("avg_frame_rate") or "30/1").split("/")
    fps = float(num) / float(den or 1) if float(den or 1) else 30.0
    return {"w": int(v["width"]), "h": int(v["height"]), "dur": float(d["format"]["duration"]), "fps": fps or 30.0}


# ------------------------------------------------------------------ 2. transcribe
def transcribe(src, job_dir, job):
    cache = job_dir / "transcript.json"
    if cache.exists():
        return json.loads(cache.read_text())
    wav = WORK / f"{job_dir.name}.wav"
    limit = ["-t", str(job["max_source_minutes"] * 60)] if job.get("max_source_minutes") else []
    sh(["ffmpeg", "-y", "-v", "error", "-i", str(src), *limit, "-ac", "1", "-ar", "16000", str(wav)])
    from faster_whisper import WhisperModel
    model = WhisperModel(job.get("whisper_model", "small"), device="cpu", compute_type="int8")
    segs, info = model.transcribe(str(wav), language=job.get("language"), word_timestamps=True,
                                  vad_filter=True, beam_size=5)
    out = {"language": info.language, "segments": []}
    for s in segs:
        out["segments"].append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
                                "words": [{"w": x.word.strip(), "s": round(x.start, 2), "e": round(x.end, 2)}
                                          for x in (s.words or []) if x.word.strip()]})
    cache.write_text(json.dumps(out, ensure_ascii=False, indent=1))
    (job_dir / "transcript.txt").write_text("\n".join(f"[{s['start']:7.1f}-{s['end']:7.1f}] {s['text']}"
                                                       for s in out["segments"]), encoding="utf-8")
    return out


# ------------------------------------------------------------------ 3. pick
def loudness_track(src, dur):
    """Mean volume per second (dB), for scoring energy."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    import numpy as np
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    secs = int(len(a) / 8000)
    if secs == 0:
        return [0.0]
    a = a[: secs * 8000].reshape(secs, 8000)
    rms = np.sqrt((a ** 2).mean(axis=1)) + 1e-6
    return list(20 * np.log10(rms / 32768))


def auto_picks(tr, src, job):
    segs = [s for s in tr["segments"] if s["words"]]
    lo, hi, n = job.get("min_len", 20), job.get("max_len", 55), job.get("max_clips", 3)
    loud = loudness_track(src, 0)
    med = sorted(loud)[len(loud) // 2]
    cands = []
    for i, first in enumerate(segs):
        if i and not re.search(r"[.!?]$", segs[i - 1]["text"]):
            continue                                         # only start where a sentence starts
        words = []
        for j in range(i, len(segs)):
            words += segs[j]["words"]
            length = segs[j]["end"] - first["start"]
            if length > hi:
                break
            if length < lo or not re.search(r"[.!?]$", segs[j]["text"]):
                continue
            text = " ".join(s["text"] for s in segs[i:j + 1])
            opener = first["text"].lower()
            toks = re.findall(r"[a-z']+", text.lower())
            score = 0.0
            score += 2.5 * ("?" in first["text"])
            score += 1.5 * sum(t in HOOK_WORDS for t in re.findall(r"[a-z']+", opener))
            score += 0.4 * sum(t in HOOK_WORDS for t in toks) / max(1, len(toks) / 40)
            score += 1.0 * bool(re.search(r"\d", text))
            score += 0.8 * min(3.0, len(words) / length)          # words per second: pace
            sec = loud[int(first["start"]):int(segs[j]["end"]) + 1] or [med]
            score += 0.15 * (sum(sec) / len(sec) - med)          # louder than the speaker's usual
            score -= 2.0 * bool(re.match(r"(and|but|so|because|which|that)\b", opener))  # starts mid-thought
            score -= 0.03 * abs(length - 35)
            cands.append((score, first["start"], segs[j]["end"], first["text"]))
    cands.sort(reverse=True)
    picks = []
    for sc, a, b, opener in cands:
        if all(b <= p["start"] - 2 or a >= p["end"] + 2 for p in picks):
            picks.append({"start": a, "end": b, "hook": hook_from(opener), "score": round(sc, 2)})
        if len(picks) >= n:
            break
    return sorted(picks, key=lambda p: p["start"])


def hook_from(text, max_words=7):
    words = re.sub(r"\s+", " ", text).strip().split(" ")
    h = " ".join(words[:max_words]).rstrip(",;:")
    return h + ("..." if len(words) > max_words else "")


# ------------------------------------------------------------------ 4. render
def active_area(src, start, dur, info):
    """Crops black bars (old 4:3 films inside a 16:9 frame). Returns (w, h, x, y)."""
    r = subprocess.run(["ffmpeg", "-v", "info", "-ss", f"{start:.2f}", "-t", f"{min(dur, 12):.2f}", "-i", str(src),
                        "-vf", "fps=2,cropdetect=limit=24:round=2:reset=0", "-f", "null", "-"],
                       capture_output=True, text=True)
    found = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", r.stderr)
    if not found:
        return info["w"], info["h"], 0, 0
    w, h, x, y = map(int, found[-1])
    if w < info["w"] * 0.5 or h < info["h"] * 0.5:   # a dark scene, not bars
        return info["w"], info["h"], 0, 0
    return w, h, x, y


def face_track(src, start, end, info):
    """x centre of the main face every 0.5 s, or None when no face is steady enough to crop on."""
    import cv2
    cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    cap = cv2.VideoCapture(str(src))
    xs, hits, t = [], 0, start
    while t < end:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, frame = cap.read()
        if not ok:
            xs.append(None)
            t += 0.5
            continue
        small = cv2.resize(frame, (640, int(640 * frame.shape[0] / frame.shape[1])))
        faces = cascade.detectMultiScale(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY), 1.15, 6, minSize=(40, 40))
        big = [f for f in faces if f[3] >= 0.16 * small.shape[0]]
        if big:
            x, y, w, h = max(big, key=lambda f: f[2] * f[3])
            xs.append((x + w / 2) * frame.shape[1] / 640)
            hits += 1
        else:
            xs.append(None)
        t += 0.5
    cap.release()
    if not xs or hits / len(xs) < 0.6:
        return None
    last = next(x for x in xs if x is not None)
    filled = []
    for x in xs:
        last = x if x is not None else last
        filled.append(last)
    k = 3  # median over 3.5 s kills jitter; the crop then glides between these points
    return [sorted(filled[max(0, i - k):i + k + 1])[len(filled[max(0, i - k):i + k + 1]) // 2]
            for i in range(len(filled))]


def crop_expr(xs, cw, src_w):
    pts = [min(max(x - cw / 2, 0), src_w - cw) for x in xs]
    expr = f"{pts[-1]:.0f}"
    for i in range(len(pts) - 2, -1, -1):
        a, b, t0 = pts[i], pts[i + 1], i * 0.5
        expr = f"if(lt(t,{t0 + 0.5:.2f}),{a:.0f}+({b - a:.0f})*(t-{t0:.2f})/0.5,{expr})"
    return expr


def ass_time(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def esc(s):
    return s.replace("\\", "").replace("{", "(").replace("}", ")")


def captions(words, start, end, style, hook, path):
    st = STYLES[style]
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{st['font']},{st['size']},{st['main']},{st['main']},&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,{st['outline']},3,8,60,60,{st['y']},1
Style: Hook,{st['font']},64,&H00111111,&H00111111,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,0,0,3,18,0,8,90,90,230,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ws = [w for w in words if w["e"] > start and w["s"] < end]
    lines = []
    if hook:
        lines.append(f"Dialogue: 1,{ass_time(0)},{ass_time(3.2)},Hook,,0,0,0,,{{\\fad(150,250)}}{esc(hook.upper())}")
    # chunks of up to 3 words, broken at pauses and punctuation
    max_chars = int((W - 120) / (0.68 * st["size"]))      # what fits on one line at this size
    chunks, cur = [], []
    for w in ws:
        longer = len(" ".join(x["w"] for x in cur + [w])) > max_chars
        if cur and (len(cur) == 3 or longer or w["s"] - cur[-1]["e"] > 0.45 or re.search(r"[.!?,]$", cur[-1]["w"])):
            chunks.append(cur)
            cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)
    for ci, ch in enumerate(chunks):
        c_end = chunks[ci + 1][0]["s"] if ci + 1 < len(chunks) else ch[-1]["e"] + 0.3
        c_end = min(c_end, ch[-1]["e"] + 0.6)
        for wi, w in enumerate(ch):
            a = w["s"] - start
            b = (ch[wi + 1]["s"] if wi + 1 < len(ch) else c_end) - start
            n = len(" ".join(x["w"] for x in ch))
            sc = min(100, int(100 * max_chars / n))          # shrink a long word so it stays inside the frame
            parts = []
            for k, x in enumerate(ch):
                word = esc(re.sub(r"[.,!?;:]+$", "", x["w"]).upper())
                if k == wi:
                    pop = int(sc * 1.12)
                    parts.append(f"{{\\c{st['hi']}&\\fscx{pop}\\fscy{pop}\\t(0,90,\\fscx{sc}\\fscy{sc})}}{word}"
                                 f"{{\\c{st['main']}&\\fscx{sc}\\fscy{sc}}}")
                else:
                    parts.append(word)
            lines.append(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},Cap,,0,0,0,,{{\\fscx{sc}\\fscy{sc}}}{' '.join(parts)}")
    path.write_text(head + "\n".join(lines) + "\n", encoding="utf-8")


def render(src, info, pick, words, style, out_path, job):
    a, b = max(0, pick["start"] - 0.15), pick["end"] + 0.35
    dur = b - a
    ass = WORK / (out_path.stem + ".ass")
    captions(words, a, b, style, pick.get("hook") if job.get("hook_text", True) else None, ass)
    aw, ah, ax, ay = active_area(src, a, dur, info)
    bars = f"crop={aw}:{ah}:{ax}:{ay}," if (aw, ah) != (info["w"], info["h"]) else ""
    cw = int(ah * 9 / 16) // 2 * 2
    layout = job.get("layout", "auto")
    xs = None
    if layout != "fit" and cw < aw and cw >= 520:
        xs = face_track(src, a, b, info)
        if xs:
            xs = [min(max(x - ax, 0), aw) for x in xs]
    if xs and layout in ("auto", "crop"):
        mode = "crop"
        vf = (f"{bars}crop={cw}:{ah}:'{crop_expr(xs, cw, aw)}':0,scale={W}:{H}:flags=lanczos,setsar=1,"
              f"ass={ass}")
    else:
        mode = "fit"
        ratio = float(job.get("fit_aspect", 1.5))          # show at most 3:2 of the picture, so it fills more
        fw = min(aw, int(ah * ratio) // 2 * 2)
        vf = (f"{bars}crop={fw}:{ah},split[bg][fg];[bg]scale={W}:{H}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H},boxblur=28:2,eq=brightness=-0.12[bgb];[fg]scale={W}:-2:flags=lanczos[fgs];"
              f"[bgb][fgs]overlay=0:(H-h)/2-160,setsar=1,ass={ass}")
    sh(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.2f}", "-t", f"{dur:.2f}", "-i", str(src),
        "-filter_complex" if mode == "fit" else "-vf", vf,
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:d=0.08", "-r", "30",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out_path)])
    return mode


def contact_sheet(clips, path):
    inputs, parts = [], []
    for i, c in enumerate(clips):
        inputs += ["-ss", "4", "-i", str(c)]
        parts.append(f"[{i}:v]scale=360:640,setsar=1[v{i}]")
    if not clips:
        return
    stack = "".join(f"[v{i}]" for i in range(len(clips)))
    flt = ";".join(parts) + (f";{stack}hstack=inputs={len(clips)}[o]" if len(clips) > 1 else ";[v0]null[o]")
    sh(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", flt, "-map", "[o]", "-frames:v", "1", str(path)])


# ------------------------------------------------------------------ 5. metadata
def metadata(pick, job, idx):
    hook = pick.get("title") or pick.get("hook") or f"Clip {idx}"
    tags = job.get("hashtags", [])
    line = " ".join("#" + t.lstrip("#") for t in tags)
    desc = "\n".join(x for x in [pick.get("description", ""), job.get("required_text", ""), job.get("credit", ""),
                                 line] if x)
    return {"title": hook.rstrip(".")[:95], "description": desc.strip(),
            "tags": [t.lstrip("#") for t in tags], "tiktok_caption": f"{hook} {line} {job.get('required_text', '')}".strip()}


def run(job_path, transcript_only=False, keep_source=False):
    job = json.loads(Path(job_path).read_text())
    name = job.get("id") or Path(job_path).stem
    job_dir = OUT / name
    job_dir.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    src, prov = resolve_source(job["source"], WORK)
    info = probe(src)
    print(f"Source: {prov.get('title') or prov.get('url') or src} · {info['w']}x{info['h']} · {info['dur'] / 60:.1f} min")
    tr = transcribe(src, job_dir, job)
    if transcript_only:
        print(f"Transcript saved: {job_dir / 'transcript.txt'}")
        return
    picks = job.get("picks") or auto_picks(tr, src, job)
    words = [w for s in tr["segments"] for w in s["words"]]
    styles = job.get("styles") or [job.get("style", "bold-yellow")]
    results = []
    for i, p in enumerate(picks, 1):
        style = styles[(i - 1) % len(styles)]
        out = job_dir / f"clip{i:02d}.mp4"
        mode = render(src, info, p, words, style, out, job)
        spoken = " ".join(w["w"] for w in words if p["start"] <= w["s"] < p["end"])
        results.append({"file": str(out.relative_to(HERE.parent)), "start": p["start"], "end": p["end"],
                        "seconds": round(p["end"] - p["start"], 1), "layout": mode, "style": style,
                        "channel": p.get("channel") or job.get("channel"), "score": p.get("score"),
                        "spoken": spoken, **metadata(p, job, i)})
        print(f"clip{i:02d}: {p['start']:.1f}-{p['end']:.1f}s {mode} {style} · {results[-1]['title']}")
    contact_sheet([HERE.parent / r["file"] for r in results], job_dir / "contact_sheet.jpg")
    (job_dir / "clips.json").write_text(json.dumps({"job": name, "source": prov, "source_info": info,
                                                     "clips": results}, ensure_ascii=False, indent=1))
    if not keep_source and prov["kind"] != "file":
        src.unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "transcript"])
    ap.add_argument("job")
    ap.add_argument("--keep-source", action="store_true")
    a = ap.parse_args()
    run(a.job, transcript_only=a.cmd == "transcript", keep_source=a.keep_source)


if __name__ == "__main__":
    main()
