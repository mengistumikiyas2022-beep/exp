"""Mux lens-passed frames with the voice, sound effects, music bed and an Amharic caption.

  python kids/pixar3d/cut.py <shot.json> <frames_dir> <out.mp4>
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIDS = os.path.dirname(HERE)
FONT = os.path.join(KIDS, 'assets', 'fonts', 'NotoSansEthiopic.ttf')


def main():
    shot = json.load(open(sys.argv[1]))
    frames, out = sys.argv[2], sys.argv[3]
    lines = json.load(open(os.path.join(KIDS, 'samples', 'lines.json')))
    voice_dir = os.path.join(KIDS, 'samples', 'voices', shot.get('voice', 'edge_mekdes_child'), 'audio')
    dur = shot['frames'] / 24
    inputs, filt, labels = [], [], []
    k = 0
    for ln in shot.get('lines', []):
        inputs += ['-i', os.path.join(voice_dir, ln['line'] + '.wav')]
        filt.append(f"[{k + 1}:a]aresample=48000,adelay={int(ln['at'] * 1000)}|{int(ln['at'] * 1000)},apad[a{k}]")
        labels.append(f'[a{k}]'); k += 1
    for sfx in shot.get('sfx', []):
        inputs += ['-i', os.path.join(KIDS, 'assets', 'sfx', sfx['name'] + '.wav')]
        filt.append(f"[{k + 1}:a]aresample=48000,volume={sfx.get('vol', 0.35)},adelay={int(sfx['at'] * 1000)}|{int(sfx['at'] * 1000)},apad[a{k}]")
        labels.append(f'[a{k}]'); k += 1
    inputs += ['-i', os.path.join(KIDS, 'assets', 'music', 'bed.wav')]
    filt.append(f"[{k + 1}:a]aresample=48000,volume=0.12,afade=t=out:st={dur - 1:.2f}:d=1,apad[a{k}]")
    labels.append(f'[a{k}]'); k += 1
    filt.append(f"{''.join(labels)}amix=inputs={k}:normalize=0,atrim=0:{dur:.3f},loudnorm=I=-16:TP=-1.5[ao]")
    vf = 'format=yuv420p'
    caps = []
    for ln in shot.get('lines', []):
        txt = os.path.abspath(os.path.join(os.path.dirname(out) or '.', f".cap_{ln['line']}.txt"))
        open(txt, 'w').write(lines[ln['line']]['sub'])
        end = ln['at'] + ln.get('dur', 2.8) + 0.4
        caps.append(f"drawtext=fontfile={FONT}:textfile={txt}:fontsize=h*0.072:fontcolor=white:borderw=6:bordercolor=0x1a1a40:"
                    f"shadowcolor=0x00000080:shadowx=3:shadowy=4:x=(w-text_w)/2:y=h-h*0.16:enable='between(t,{ln['at']:.2f},{end:.2f})'")
    if caps and shot.get('captions', True):
        vf = ','.join(caps) + ',' + vf
    filt.append(f"[0:v]{vf}[vo]")
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', os.path.join(frames, 'f%05d.png')] + inputs + [
        '-filter_complex', ';'.join(filt), '-map', '[vo]', '-map', '[ao]',
        '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-tune', 'film', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out]
    subprocess.run(cmd, check=True)
    print('wrote', out)


if __name__ == '__main__':
    main()
