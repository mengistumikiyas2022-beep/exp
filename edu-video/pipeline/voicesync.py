"""Stage 2 — the sync engine: audio-first Manim scenes.

Every narration cue is a context manager:

    with self.cue("vx") as c:                 # starts the cue's WAV *now*
        self.play(Write(eq), run_time=c.t(0.4))   # 40 % of the spoken length
        c.until(c.onset(1))                   # wait until the 2nd spoken phrase
        self.play(Indicate(eq), run_time=c.left(0.5))
    # on exit: waits out whatever audio is left, then a short breath

Guarantees
* picture never runs shorter than the voice (remaining time is waited out)
* if a beat's animations overrun, the overrun is reported so it can be fixed
  (sync drift is printed per cue at the end of the render)
* phrase onsets (`c.onset(k)`) are detected from the real audio's pauses, so
  "A … B … C … D" pops each option exactly when the narrator says it
* burned-in Amharic subtitles + an .srt file come from the same clock
"""
import json, re
from contextlib import contextmanager
from pathlib import Path

import numpy as np
import soundfile as sf
from manim import *  # noqa: F401,F403

# Round stroke joints everywhere: thick black outlines on text (thumbnails, captions) otherwise grow long miter spikes
# at sharp glyph corners ("W", "A", "V"). Applies to every VMobject built after this import.
_vm_init = VMobject.__init__


def _vm_init_round(self, *a, joint_type=None, **kw):
    _vm_init(self, *a, joint_type=LineJointType.ROUND if joint_type is None else joint_type, **kw)


VMobject.__init__ = _vm_init_round

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# ---------- palette (3b1b-style: dark canvas, one colour per physical idea) ----------
BG = "#0E1116"
INK = "#ECEFF4"
DIM = "#7B8494"
C_VEL = "#4ADE80"    # velocity  -> green
C_VX = "#38BDF8"     # vₓ        -> blue
C_VY = "#F87171"     # v_y       -> red
C_ACC = "#FACC15"    # accel / g -> yellow
C_GOOD = "#22C55E"
C_BAD = "#EF4444"
C_ACCENT = "#A78BFA"
AM_FONT = "Noto Sans Ethiopic"

# words coloured inside subtitles, so captions use the same colour code as the picture
SUB_COLOURS = [
    (r"acceleration(-ኑ|-ን)?|\ba = g\b|\bg\b", C_ACC),
    (r"gravity", C_ACC),
    (r"velocity(-ውን)?|v₀", C_VEL),
    (r"vₓ", C_VX),
    (r"v<sub>y</sub>", C_VY),
]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿️]")


def am(text, size=36, color=INK, weight=NORMAL, **kw):
    """Amharic (Ge'ez) text; Latin falls back automatically through Pango."""
    return Text(text, font=AM_FONT, font_size=size, color=color, weight=weight, **kw)


def markup_sub(raw):
    s = EMOJI.sub("", raw).strip()
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = s.replace("v_y", "v<sub>y</sub>")
    for pat, col in SUB_COLOURS:
        s = re.sub(pat, lambda m: f'<span foreground="{col}">{m.group(0)}</span>', s)
    return s


def speech_onsets(wav_path, min_gap=0.14, thresh_db=-38):
    """Start times (s) of each spoken phrase, split at pauses ≥ min_gap."""
    y, sr = sf.read(wav_path)
    if y.ndim > 1:
        y = y.mean(axis=1)
    hop = int(0.01 * sr)
    n = len(y) // hop
    rms = np.sqrt(np.mean(y[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    voiced = 20 * np.log10(rms) > thresh_db
    onsets, silent_run, prev = [], 0, False
    for i, v in enumerate(voiced):
        if v and not prev and (not onsets or silent_run * 0.01 >= min_gap):
            onsets.append(i * 0.01)
        silent_run = 0 if v else silent_run + 1
        prev = v
    return onsets or [0.0]


class Cue:
    def __init__(self, scene, cid, dur, onsets):
        self.scene, self.id, self.dur, self.onsets = scene, cid, dur, onsets
        self.t0 = scene.renderer.time

    @property
    def elapsed(self):
        return self.scene.renderer.time - self.t0

    def t(self, frac):
        """run_time equal to a fraction of the whole cue."""
        return max(1 / 30, frac * self.dur)

    def left(self, frac=1.0):
        """run_time equal to a fraction of the time still left in the cue."""
        return max(1 / 30, frac * (self.dur - self.elapsed))

    def onset(self, k, fallback_frac=None):
        if k < len(self.onsets):
            return self.onsets[k]
        return (fallback_frac if fallback_frac is not None else k / (k + 1)) * self.dur

    def until(self, t):
        """wait until `t` seconds into this cue (no-op if already past)."""
        gap = t - self.elapsed
        if gap > 1 / 30:
            self.scene.wait(gap)

    def run_until(self, t):
        """run_time that ends exactly at `t` seconds into the cue."""
        return max(1 / 30, t - self.elapsed)


class VoiceScene(Scene):
    EPISODE = None        # Path to episode dir
    TIMELINE = "youtube"
    PORTRAIT = False
    GAP = 0.28            # breath between cues
    SUB_SIZE = 30

    def setup(self):
        self.camera.background_color = BG
        self.script = json.loads((self.EPISODE / "script.json").read_text())
        dp = self.EPISODE / "durations.json"
        self.durs = json.loads(dp.read_text()) if dp.exists() else {}
        self.cue_log, self.drift = [], []
        self._sub = None

    # ------------------------------------------------------------- audio
    def sfx(self, name, gain=-10, offset=0.0):
        p = ASSETS / "sfx" / f"{name}.wav"
        if p.exists():
            self.add_sound(str(p), time_offset=offset, gain=gain)

    @contextmanager
    def cue(self, cid, subtitle=True):
        info = self.durs.get(cid)
        if info:
            wav = self.EPISODE / "audio" / info["file"]
            dur = info["dur"]
            c = Cue(self, cid, dur, speech_onsets(wav))
            self.add_sound(str(wav))
        else:  # draft mode before TTS exists: estimate from text length, silent
            dur = 0.155 * len(self.script["cues"][cid]["tts"]) + 0.4  # measured median over 244 OmniVoice cues
            c = Cue(self, cid, dur, [])
            print(f"[voicesync] {cid}: no audio yet, using estimated {dur:.1f}s")
        if subtitle:
            self._show_sub(self.script["cues"][cid]["sub"])
        yield c
        over = c.elapsed - dur
        if over < 0:
            self.wait(-over)
        elif over > 0.05:
            self.drift.append((cid, round(over, 2)))
        self.cue_log.append((cid, c.t0, c.t0 + dur, self.script["cues"][cid]["sub"]))
        self._hide_sub()
        self.wait(self.GAP)

    # ------------------------------------------------------------- subtitles
    def sub_anchor(self):
        if self.PORTRAIT:
            return DOWN * 3.15
        return DOWN * (config.frame_height / 2 - 0.55)

    def _show_sub(self, raw):
        width = config.frame_width * (0.80 if self.PORTRAIT else 0.86)
        txt = MarkupText(markup_sub(raw), font=AM_FONT, font_size=self.SUB_SIZE, color=INK,
                         weight=BOLD if self.PORTRAIT else NORMAL)
        if txt.width > width:
            # two lines: break at the space nearest the middle
            words = EMOJI.sub("", raw).split(" ")
            best = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
            txt = VGroup(*[MarkupText(markup_sub(" ".join(part)), font=AM_FONT, font_size=self.SUB_SIZE,
                                      color=INK, weight=BOLD if self.PORTRAIT else NORMAL)
                           for part in (words[:best], words[best:])]).arrange(DOWN, buff=0.14)
            if txt.width > width:
                txt.scale_to_fit_width(width)
        box = BackgroundRectangle(txt, color="#000000", fill_opacity=0.55, buff=0.16, corner_radius=0.12)
        self._sub = VGroup(box, txt).move_to(self.sub_anchor())
        self._sub.set_z_index(100)
        self.add(self._sub)

    def _hide_sub(self):
        if self._sub is not None:
            self.remove(self._sub)
            self._sub = None

    # ------------------------------------------------------------- report
    def tear_down(self):
        out = Path(config.media_dir) / f"{type(self).__name__}.srt"

        def ts(x):
            h, r = divmod(x, 3600); m, s = divmod(r, 60)
            return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"

        lines = []
        for i, (cid, a, b, sub) in enumerate(self.cue_log, 1):
            lines += [str(i), f"{ts(a)} --> {ts(b)}", EMOJI.sub("", sub).strip(), ""]
        out.write_text("\n".join(lines), encoding="utf-8")
        chap = self.script.get("chapters", {})
        if chap and not self.PORTRAIT:
            rows = [f"{int(a // 60)}:{int(a % 60):02d} {chap[cid]}" for cid, a, _, _ in self.cue_log if cid in chap]
            if rows:
                rows[0] = "0:00" + rows[0][rows[0].index(" "):]
            (Path(config.media_dir) / "chapters.txt").write_text("\n".join(rows), encoding="utf-8")
        print(f"[voicesync] {len(self.cue_log)} cues, total {self.renderer.time:.1f}s, srt -> {out}")
        print("[voicesync] sync drift (animation longer than voice):", self.drift or "none")
