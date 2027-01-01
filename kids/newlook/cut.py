"""Cut a new-look Chombe film (16:9, ~2 min) and its vertical Short (9:16) from Kaggle clips and key frames.
A segment uses its clip when it exists, otherwise its still with a slow camera move, so the same plan
gives an animatic before the clips arrive. Narration: <voice>/NN.wav per segment index if present,
otherwise Amharic captions only. Every stage is timed into <out>.timing.json.
Usage: cut.py <plan.json> <media dir> <voice dir or -> <out_film.mp4> <out_short.mp4>"""
import json, os, subprocess, sys, tempfile, time
FONT = "kids/assets/fonts/NotoSansEthiopic.ttf"; MUSIC = "kids/assets/music/bed.wav"
NEWLOOK = "kids/assets/newlook"; FPS = 24
plan = json.load(open(sys.argv[1])); media, voice, out, short = sys.argv[2:6]
tmp = tempfile.mkdtemp(); T = {}; t0 = time.time()
def run(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                                   "-of", "csv=p=0", p]))
def find_still(n):
    for p in (f"{media}/keys/{n}.png", f"{media}/{n}.png", f"{NEWLOOK}/{n}.jpg"):
        if os.path.exists(p): return p
    return None
CAP = (",drawtext=fontfile={f}:textfile={t}:fontsize=64:fontcolor=white:borderw=6:bordercolor=0x1a1a40:"
       "shadowcolor=0x00000080:shadowx=3:shadowy=4:x=(w-tw)/2:y=h-150:enable='gte(t,0.25)'")
GRADE = ",eq=saturation=1.05:gamma=0.99,unsharp=5:5:0.5,vignette=angle=0.3"
segs, used = [], {"clip": 0, "still": 0, "missing": 0}
def vlen(i):
    p = f"{voice}/{i:02d}.wav" if voice != "-" else ""
    return dur(p) if p and os.path.exists(p) else 0.0
for i, s in enumerate(plan["segments"]):
    # each segment lasts at least its own "dur" (default 5 s) and its narration line plus a breath
    L = max(s.get("dur", plan.get("seg_dur", 5.0)), vlen(i) + 0.8)
    v = f"{tmp}/v{i:02d}.mp4"; txt = f"{tmp}/t{i:02d}.txt"; open(txt, "w").write(s.get("line", ""))
    cap = ""  # captions are added after, see below
    nc = f"{tmp}/n{i:02d}.mp4"; vcap = v; v = nc
    clip = f"{media}/{s['clip']}.mp4" if s.get("clip") else None
    if clip and os.path.exists(clip):
        cd = dur(clip); sp = s.get("speed", max(plan.get("min_speed", 0.7), min(1.0, cd / L)))
        hold = max(0.0, L - cd / sp)   # a short clip is slowed a little, then holds its last frame
        run(["ffmpeg", "-loglevel", "error", "-y", "-i", clip, "-vf",
             f"setpts=PTS/{sp},fps={FPS},tpad=stop_mode=clone:stop_duration={hold:.2f},"
             f"scale=1920:1080:flags=lanczos{GRADE}{cap}", "-an",
             "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", v]); used["clip"] += 1
    else:
        st = find_still(s.get("still", ""))
        if not st: used["missing"] += 1; continue
        d = L; n = int(d * FPS); mv = s.get("move", "in")
        z = {"in": "1+0.10*on/{n}", "out": "1.10-0.10*on/{n}", "up": "1.08", "pan": "1.08"}[mv].format(n=n)
        y = "ih/2-(ih/zoom/2)" if mv != "up" else "(ih-ih/zoom)*(1-on/{n})".format(n=n)
        x = "iw/2-(iw/zoom/2)" if mv != "pan" else "(iw-iw/zoom)*on/{n}".format(n=n)
        run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", st, "-vf",
             f"scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,"
             f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s=1920x1080:fps={FPS}{GRADE}{cap}",
             "-frames:v", str(n), "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", v])
        used["still"] += 1
    if s.get("line"):
        run(["ffmpeg", "-loglevel", "error", "-y", "-i", nc, "-vf", CAP.format(f=FONT, t=txt).lstrip(","),
             "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", vcap])
    else:
        run(["cp", nc, vcap])
    segs.append((i, vcap, dur(vcap)))
T["segments_sec"] = round(time.time() - t0); T["used"] = used
# picture: hard cuts, like the reference
lst = f"{tmp}/list.txt"; open(lst, "w").write("".join(f"file '{v}'\n" for _, v, _ in segs))
pic = f"{tmp}/pic.mp4"; run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", pic])
total = sum(d for _, _, d in segs); starts, acc = {}, 0.0
for i, _, d in segs: starts[i] = acc; acc += d
# sound: music bed under everything, narration at each segment start, music lowered under the voice
ins, flt, k = ["-stream_loop", "-1", "-i", MUSIC], [], 1
vo = []
if voice != "-":
    for i in starts:
        p = f"{voice}/{i:02d}.wav"
        if os.path.exists(p): vo.append((p, starts[i] + 0.3))
for p, at in vo:
    ins += ["-i", p]; ms = int(at * 1000)
    flt.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.6,adelay={ms}|{ms}[v{k}]"); k += 1
music = f"[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{total},volume={0.35 if vo else 0.6},afade=t=out:st={total-2}:d=2[m]"
if vo:
    mix = "".join(f"[v{j}]" for j in range(1, k))
    fc = ";".join([music] + flt) + f";{mix}amix=inputs={k-1}:normalize=0,apad,atrim=0:{total}[vo];[vo]asplit[vo1][vo2];" \
         f"[m][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];[md][vo2]amix=inputs=2:normalize=0[o]"
else:
    fc = music.replace("[m]", "[o]")
aud = f"{tmp}/a.wav"; run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", fc, "-map", "[o]", "-t", str(total), aud])
run(["ffmpeg", "-loglevel", "error", "-y", "-i", pic, "-i", aud, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
     "-af", "loudnorm=I=-16:TP=-1.5", "-shortest", out])
T["film_sec"] = round(time.time() - t0); T["film_len"] = round(total, 1); T["voice_lines"] = len(vo)
# Short: chosen segments, centre crop to 9:16, title on top, same audio slice per segment
parts = []
for i in plan.get("short", []):
    if i not in starts: continue
    d = next(dd for ii, _, dd in segs if ii == i); p = f"{tmp}/s{i:02d}.mp4"
    tt = f"{tmp}/title.txt"; open(tt, "w").write(plan.get("title_am", ""))
    words = plan["segments"][i].get("line", "").split(); half = (len(words) + 1) // 2
    st = f"{tmp}/st{i:02d}.txt"; open(st, "w").write(" ".join(words[:half]) + "\n" + " ".join(words[half:]))
    scap = (f",drawtext=fontfile={FONT}:textfile={st}:fontsize=70:line_spacing=18:fontcolor=white:borderw=7:"
            f"bordercolor=0x1a1a40:x=(w-tw)/2:y=h-520" if words else "")
    run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{tmp}/n{i:02d}.mp4", "-ss", str(starts[i]), "-t", str(d), "-i", out,
         "-map", "0:v", "-map", "1:a", "-vf",
         "crop=608:1080,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7,"
         f"drawtext=fontfile={FONT}:textfile={tt}:fontsize=84:fontcolor=white:borderw=7:bordercolor=0x1a1a40:x=(w-tw)/2:y=170{scap}",
         "-t", str(d), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
         "-ar", "48000", "-ac", "2", p]); parts.append(p)
if parts:
    sl = f"{tmp}/slist.txt"; open(sl, "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", sl, "-c", "copy", short])
T["total_sec"] = round(time.time() - t0)
json.dump(T, open(out + ".timing.json", "w"), indent=1); print(json.dumps(T))
