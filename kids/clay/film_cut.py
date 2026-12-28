"""Final cut of a clay film: lens-passed frames + the synthesized soundtrack, a short fade in,
the closing proverb as an Amharic caption, and a fade out.

  python film_cut.py <film.json> <frames_dir> <audio.wav> <out.mp4>
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(os.path.dirname(HERE), 'assets', 'fonts', 'NotoSansEthiopic.ttf')


def main():
    film = json.load(open(sys.argv[1]))
    frames, audio, out = sys.argv[2], sys.argv[3], sys.argv[4]
    fps = film.get('fps', 24)
    start, vf = 0, []
    for s in film['shots']:
        if s.get('caption'):
            a, b, text = s['caption']
            txt = os.path.abspath(os.path.join(os.path.dirname(out) or '.', f".cap_{s['name']}.txt"))
            open(txt, 'w').write(text)
            t0, t1 = (start + a) / fps, (start + b) / fps
            alpha = f"if(lt(t,{t0 + 0.5:.3f}),(t-{t0:.3f})/0.5,1)"
            vf.append(f"drawtext=fontfile={FONT}:textfile={txt}:fontsize=h*0.066:fontcolor=white:borderw=6:bordercolor=0x2a1a10:"
                      f"shadowcolor=0x00000080:shadowx=3:shadowy=4:x=(w-text_w)/2:y=h-h*0.17:alpha='{alpha}':"
                      f"enable='between(t,{t0:.3f},{t1:.3f})'")
        start += s['frames']
    dur = start / fps
    vf = ['fade=t=in:st=0:d=0.5'] + vf + [f'fade=t=out:st={dur - 1.0:.3f}:d=1.0', 'format=yuv420p']
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', os.path.join(frames, 'f%05d.png'),
           '-i', audio, '-filter_complex', f"[0:v]{','.join(vf)}[vo];[1:a]aresample=48000,loudnorm=I=-16:TP=-1.5[ao]",
           '-map', '[vo]', '-map', '[ao]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-maxrate', '8M', '-bufsize', '16M', '-tune', 'film',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{dur:.3f}', out]
    subprocess.run(cmd, check=True)
    print('wrote', out)


if __name__ == '__main__':
    main()
