"""Stage 3 — final mix & master (ffmpeg only, free).

Takes the Manim render (narration + SFX already sample-accurately placed by the
sync engine), adds the Tizita music bed *ducked* under the voice with a
sidechain compressor, then two-pass EBU R128 loudnorm to -14 LUFS / -1 dBTP
(YouTube + TikTok target) and exports a platform-ready H.264/AAC MP4.

    python pipeline/mix.py <manim.mp4> <out.mp4> [--music assets/music/bed_tizita.wav] [--music-db -20]
"""
import argparse, json, os, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def graph(music_db, length):
    fade_st = max(0, length - 2.5)
    return (f"[1:a]aloop=loop=-1:size=2e9,atrim=0:{length:.3f},volume={music_db}dB,"
            f"afade=t=in:d=1.5,afade=t=out:st={fade_st:.2f}:d=2.5[m];"
            "[0:a]asplit=2[v][key];"
            "[m][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[duck];"
            "[v][duck]amix=inputs=2:duration=first:normalize=0[mix]")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("out")
    ap.add_argument("--music", default=str(ROOT / "assets/music/bed_tizita.wav"))
    ap.add_argument("--music-db", type=float, default=-19)
    a = ap.parse_args()
    L = dur(a.video)
    g = graph(a.music_db, L)

    # pass 1: measure
    p1 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.video, "-i", a.music, "-filter_complex",
                         g + ";[mix]loudnorm=I=-14:TP=-1:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"],
                        capture_output=True, text=True)
    m = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr)[-1])
    ln = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    # pass 2: apply + encode
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", a.video, "-i", a.music,
                    "-filter_complex", g + f";[mix]{ln},aresample=192000,alimiter=limit=0.7:level=false:attack=1:release=60,aresample=48000[o]",
                    "-map", "0:v", "-map", "[o]", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart",
                    "-c:a", "aac", "-b:a", "192k", a.out], check=True)
    # verify
    v = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.out, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", v)[-1]
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", v)[-1]
    if float(tp) > -1.5:   # (margin: re-measurement can differ by ~0.1-0.3 dB; SAT Q5 shipped at -1.2) AAC encoding can overshoot the limiter: trim the audio only (video stream copied)
        trim = float(tp) + 1.5
        tmp = a.out + ".peakfix.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.out, "-map", "0:v", "-map", "0:a", "-c:v", "copy",
                        "-af", f"volume=-{trim:.2f}dB", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp],
                       check=True)
        os.replace(tmp, a.out)
        v = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.out, "-af", "ebur128=peak=true", "-f", "null",
                            "-"], capture_output=True, text=True).stderr
        I = re.findall(r"I:\s+(-?[\d.]+) LUFS", v)[-1]
        tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", v)[-1]
        print(f"[mix] true peak over -1 dBFS after encoding: audio trimmed by {trim:.2f} dB")
    print(f"[mix] {a.out}: {L:.1f}s, integrated {I} LUFS, true peak {tp} dBFS (input was {m['input_i']} LUFS)")


if __name__ == "__main__":
    main()
