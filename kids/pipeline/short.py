"""Cut a tall (1080x1920) YouTube Short from a rendered Chombe Kids episode.

The Short is the letter run: from the first "row" beat through the first chant,
so it stands alone as "learn the 7 sounds of <letter>". The 16:9 episode sits in
the middle over a soft, blurred copy of itself, with a title band on top and the
channel name below.

usage: python kids/pipeline/short.py kids/episodes/<id> [--video path] [--out dir]
"""
import argparse, json, os, subprocess, sys, tempfile
import cairo

sys.path.insert(0, os.path.dirname(__file__))
import art

W, H = 1080, 1920


def pick_range(beats):
    start = next(b["t0"] for b in beats if b["scene"] == "row")
    end_beat = next(b for b in beats if b["scene"] == "chant")
    return max(0.0, start - 0.2), end_beat["t0"] + end_beat["dur"] + 0.6


def overlay(path, script):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cr = cairo.Context(surf)
    letters = script.get("letters", [])
    title_am = script.get("short_title_am") or " ".join(letters)
    title_en = script.get("short_title_en") or "Learn the sounds of %s with Chombe!" % (letters[0] if letters else "")
    # top band
    cr.set_source_rgba(0.06, 0.10, 0.22, 0.78); art.rrect(cr, 50, 150, W - 100, 330, 48); cr.fill()
    size = 104 if len(title_am) <= 16 else 84
    art.text(cr, title_am, W / 2, 290, size, color=(1.0, 0.86, 0.25))
    art.text(cr, title_en, W / 2, 410, 50, font=art.EN_FONT)
    # bottom band
    cr.set_source_rgba(0.06, 0.10, 0.22, 0.78); art.rrect(cr, 150, 1450, W - 300, 150, 48); cr.fill()
    art.text(cr, "Chombe Kids  •  ቾምቤ", W / 2, 1530, 60, font=art.EN_FONT)
    surf.write_to_png(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--video", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    ep = a.episode.rstrip("/")
    eid = os.path.basename(ep)
    out = a.out or os.path.join(os.path.dirname(__file__), "..", "out", eid)
    script = json.load(open(os.path.join(ep, "script.json")))
    video = a.video or next(os.path.join(out, f) for f in (eid + ".mp4", eid + "_draft.mp4")
                            if os.path.exists(os.path.join(out, f)))
    beats = json.load(open(os.path.join(out, eid + "_timeline.json")))
    t0, t1 = pick_range(beats)
    dur = t1 - t0
    with tempfile.TemporaryDirectory() as td:
        ov = os.path.join(td, "ov.png")
        overlay(ov, script)
        dst = os.path.join(out, eid + "_short.mp4")
        fc = ("[0:v]split[a][b];"
              "[a]scale=-2:1920,crop=1080:1920,boxblur=30:2,eq=brightness=-0.08[bg];"
              "[b]scale=1080:-2[fg];"
              "[bg][fg]overlay=0:(H-h)/2+40[v1];"
              "[v1][1:v]overlay=0:0,format=yuv420p,"
              f"fade=t=in:st=0:d=0.3,fade=t=out:st={dur - 0.5:.2f}:d=0.5[v];"
              f"[0:a]afade=t=in:st=0:d=0.2,afade=t=out:st={dur - 0.6:.2f}:d=0.6[aud]")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t0:.2f}", "-t", f"{dur:.2f}", "-i", video,
               "-loop", "1", "-t", f"{dur:.2f}", "-i", ov, "-filter_complex", fc, "-map", "[v]", "-map", "[aud]",
               "-t", f"{dur:.2f}", "-r", "25", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
               "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", dst]
        subprocess.run(cmd, check=True)
    print(f"short: {dst} ({dur:.1f}s)")


if __name__ == "__main__":
    main()
