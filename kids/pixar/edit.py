"""Cut Pixar-level Chombe test shots into one clip: 16->24 fps motion interpolation,
1080p upscale, a light camera/lens pass (the lesson from the "Still Water" demo),
Amharic captions, the chosen voice, music bed and effects.
Usage: edit.py <shots.json> <out.mp4>"""
import json, subprocess, sys, os, tempfile
FONT = "kids/assets/fonts/NotoSansEthiopic.ttf"
VOICE = "kids/samples/voices/edge_mekdes_child/audio"
LINES = json.load(open("kids/samples/lines.json"))
def run(c): subprocess.run(c, check=True)
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; tmp = tempfile.mkdtemp()
parts = []
for i, s in enumerate(spec["shots"]):
    sp = s.get("speed", 1.0)
    sub = " ".join(LINES[k]["sub"] for k in s.get("lines", []))
    vf = (f"setpts=PTS/{sp},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
          "scale=1920:1080:flags=lanczos,unsharp=5:5:0.6,"
          "split[a][b];[b]gblur=sigma=28[g];[a][g]blend=all_mode=screen:all_opacity=0.10,"
          "eq=saturation=1.06:gamma=0.98,vignette=angle=0.35,noise=alls=2:allf=t")
    if sub:
        txt = os.path.join(tmp, f"s{i}.txt"); open(txt, "w").write(sub)
        vf += (f",drawtext=fontfile={FONT}:textfile={txt}:fontsize=78:fontcolor=white:borderw=6:shadowcolor=0x00000080:shadowx=3:shadowy=4:"
               f"bordercolor=0x1a1a40:x=(w-tw)/2:y=h-170:enable='gte(t,{s.get('sub_at',0.3)})'")
    v = os.path.join(tmp, f"v{i}.mp4")
    run(["ffmpeg", "-loglevel", "error", "-y", "-i", s["clip"], "-vf", vf, "-an", "-c:v", "libx264",
         "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", v])
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", v]))
    # audio for this shot: voice lines and effects at their offsets over silence
    ins, flt, k = [], [], 0
    for name, at in s.get("audio", []):
        path = f"{VOICE}/{name}.wav" if name in LINES else f"kids/assets/sfx/{name}.wav"
        ins += ["-i", path]; ms = int(at * 1000)
        vol = 1.0 if name in LINES else 0.35
        flt.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},adelay={ms}|{ms}[x{k}]"); k += 1
    a = os.path.join(tmp, f"a{i}.wav")
    if k:
        mix = "".join(f"[x{j}]" for j in range(k))
        run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex",
             ";".join(flt) + f";{mix}amix=inputs={k}:normalize=0,apad,atrim=0:{dur}[o]", "-map", "[o]", a])
    else:
        run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo",
             "-t", str(dur), a])
    parts.append((v, a, dur))
# join shots with short crossfades, then lay the music bed under everything
xf = 1 / 24  # a hard cut, as in film
ins = sum((["-i", v] for v, _, _ in parts), []) + sum((["-i", a] for _, a, _ in parts), [])
n = len(parts); vchain, achain, off = "[0:v]", "[%d:a]" % n, 0.0
fl = []
for j in range(1, n):
    off += parts[j - 1][2] - xf
    fl.append(f"{vchain}[{j}:v]xfade=transition=fade:duration={xf}:offset={off:.3f}[v{j}]"); vchain = f"[v{j}]"
    fl.append(f"{achain}[{n+j}:a]acrossfade=d={xf}[a{j}]"); achain = f"[a{j}]"
total = sum(p[2] for p in parts) - xf * (n - 1)
ins += ["-stream_loop", "-1", "-i", "kids/assets/music/bed.wav"]
fl.append(f"[{2*n}:a]aresample=48000,volume=0.12,atrim=0:{total},afade=t=out:st={total-1}:d=1[m]")
fl.append(f"{achain}[m]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5[ao]")
run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", vchain,
     "-map", "[ao]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
print("wrote", out, round(total, 2), "s")
