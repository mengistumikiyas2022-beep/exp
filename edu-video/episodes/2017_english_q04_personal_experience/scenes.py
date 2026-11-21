"""2017 E.C. English · Question 4 — the purpose of the writer's personal experience in ¶3: answer B
("It clarified the actual cause of homelessness").

What the animation shows (an ARGUMENT BUILDER):
    * the CLAIM card (violet, ¶2: "the group most responsible … is the homeless themselves") floats on top and
      wobbles — nothing holds it up yet.
    * ¶3 opens with "How can I say this?" (yellow): the writer asks himself for proof.
    * the personal-experience sentences of ¶3 fly out of the text and slot in as sky-blue EVIDENCE bricks under the
      claim ("two years · the Salvation Army · a soup kitchen", "led chapel · served food · listened · counseled",
      "I have seen their response to troubles"); a teal CREDIBILITY meter (live readout) rises with each one.
    * the violet cap brick ("many of them seem to have chosen the life styles they lead") reaches the claim: the
      claim stops wobbling and locks (thud).
    * the empty name plate on the pillar's plinth ("purpose = ?") is tested with each option as a label:
        A political involvement (orange): a scanner sweeps the ¶3 bricks for politics → 0 hits → bounces off.
        C social disintegration (pink): = ¶2's "the breakdown of society", one of the OTHER people's scapegoats the
          writer rejects → bounces off.
        D ugly lifestyle (slate): the tempting one (¶3 is critical) — but "describe" (camera) ≠ "prove" (pillar);
          it half-fits, tilts and falls.
        B the actual cause (green): snaps in, the claim lights up.
Colours: claim violet · evidence sky · credibility teal · "How can I say this?" yellow · A orange · C pink · D slate ·
B / the cause green.
On-screen passage text = verbatim ¶2/¶3 (full passage: passage.txt).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_CLAIM = "#A78BFA"   # the writer's claim (¶2)                  -> violet
C_EVI = "#38BDF8"     # personal experience = evidence            -> sky blue
C_CRED = "#2DD4BF"    # credibility meter                         -> teal
C_ASK = C_ACC         # "How can I say this?"                     -> yellow
C_POL = "#FB923C"     # A politics                                -> orange
C_SOC = "#F472B6"     # C social disintegration / society         -> pink
C_UGLY = "#94A3B8"    # D ugly lifestyle (describe)               -> slate
C_CAUSE = C_GOOD      # B the actual cause                        -> green
C_PAPER = "#161B26"

_vs.SUB_COLOURS += [(r"CLAIM|That group is the homeless themselves\.?|many of them seem to have chosen the life styles they lead\.?", C_CLAIM),
                    (r"personal experience|EVIDENCE|evidence|two years|the Salvation Army|a soup kitchen|served food, listened, counseled|I have seen their response…?", C_EVI),
                    (r"credibility", C_CRED), (r"How can I say this\?", C_ASK),
                    (r"political involvement|politics", C_POL), (r"social disintegration|the breakdown of society", C_SOC),
                    (r"ugly lifestyle|describe", C_UGLY), (r"the actual cause( of homelessness)?|actual cause|prove", C_CAUSE)]

P3 = ("How can I say this? For the past two years I have worked with the homeless, volunteering at the Salvation "
      "Army and at a soup kitchen in Austin, Texas. I have led a weekly chapel service, served food, listened, "
      "counseled, given time and money, and shared their struggles. I have seen their response to troubles, and "
      "though I would rather report otherwise, many of them seem to have chosen the life styles they lead. They are "
      "unwilling to do the things necessary to overcome …")
K_ASK = "How can I say this?"
K_YRS = "the past two years"
K_SA = "the Salvation Army"
K_SK = "a soup kitchen"
K_DID = "served food, listened, counseled,"
K_SEEN = "I have seen their response to troubles,"
K_CHOSE = "many of them seem to have chosen the life styles they lead."
KEEP3 = (K_ASK, K_YRS, K_SA, K_SK, K_DID, K_SEEN, K_CHOSE)

BRICKS = [("two years · the Salvation Army · a soup kitchen", "2 years"),
          ("led chapel · served food · listened · counseled", "counseled"),
          ("“I have seen their response to troubles”", "eyewitness")]
CAP = "→ “many of them seem to have chosen the life styles they lead.”"

if PORTRAIT:
    G = dict(px=-0.9, pw=3.75, base=-2.05, plinth=0.62, bh=1.0, caph=1.0, claim_w=6.2, claim_size=24,
             mx=2.3, mh=3.4, my=0.35, bsize=19, capsize=18, hook_claim_y=3.4)
else:
    G = dict(px=0.7, pw=4.7, base=-2.45, plinth=0.6, bh=0.84, caph=0.82, claim_w=6.2, claim_size=24,
             mx=5.75, mh=3.5, my=-0.05, bsize=21, capsize=19, hook_claim_y=1.9)


# ------------------------------------------------------------------ text helpers
def pwrap(text, width, size, keep=KEEP3, color=INK, line_buff=0.14, weight=NORMAL):
    """word wrap that never breaks inside the phrases in `keep` (so each can be highlighted as one piece)."""
    s = text
    for i, p in enumerate(keep):
        s = s.replace(p, f"\x01{i}\x02")
    toks = s.split()

    def restore(t):
        for i, p in enumerate(keep):
            t = t.replace(f"\x01{i}\x02", p)
        return t
    toks = [restore(t) for t in toks]
    lines, cur = [], ""
    for t in toks:
        trial = (cur + " " + t).strip()
        if cur and lat(trial, size, weight=weight).width > width:
            lines.append(cur)
            cur = t
        else:
            cur = trial
    lines.append(cur)
    out = VGroup()
    for ln in lines:
        m = lat(ln, size, color=color, weight=weight)
        m.src = ln
        out.add(m)
    return out.arrange(DOWN, aligned_edge=LEFT, buff=line_buff)


def seek(lines, phrase):
    for ln in lines:
        g = find_word(ln, phrase)
        if g is not None:
            return g
    return None


def marker(glyphs, color, opacity=0.36):
    r = Rectangle(width=glyphs.width + 0.12, height=max(glyphs.height, 0.2) + 0.12, stroke_width=0,
                  fill_color=color, fill_opacity=opacity).move_to(glyphs)
    return r.set_z_index(-1)


def pill(text, color, size=22, maker=lat, fill=BG):
    t = maker(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.24, stroke_color=color,
                           stroke_width=2.5, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def quote_chip(tag, text, color, width, size, hl=None, hl_color=None):
    """a verbatim quote on a paper card with its paragraph tag; `hl` phrase coloured."""
    tg = pill(tag, C_EVI, size - 4)
    body = pwrap(text, width - tg.width - 0.7, size, keep=(hl,) if hl else (), weight=BOLD)
    if hl:
        g = seek(body, hl)
        if g is not None:
            g.set_color(hl_color or color)
    row = VGroup(tg, body).arrange(RIGHT, buff=0.25, aligned_edge=UP)
    box = RoundedRectangle(corner_radius=0.16, width=row.width + 0.45, height=row.height + 0.38, stroke_color=color,
                           stroke_width=3.5, fill_color=C_PAPER, fill_opacity=1)
    g = VGroup(box, row.move_to(box))
    g.body = body
    return g


# ------------------------------------------------------------------ icons
def camera(s=1.0, color=C_UGLY):
    body = RoundedRectangle(corner_radius=0.12, width=1.2, height=0.8, stroke_color=color, stroke_width=4,
                            fill_color=C_PAPER, fill_opacity=1)
    bump = RoundedRectangle(corner_radius=0.06, width=0.4, height=0.2, stroke_color=color, stroke_width=4,
                            fill_color=C_PAPER, fill_opacity=1).next_to(body, UP, buff=-0.02).shift(LEFT * 0.25)
    lens = Circle(radius=0.24, stroke_color=color, stroke_width=4).move_to(body)
    dot = Dot(radius=0.07, color=color).move_to(body.get_corner(UR) + DL * 0.17)
    return VGroup(bump, body, lens, dot).scale(s)


def column_icon(s=1.0, color=C_EVI):
    cap = Rectangle(width=1.1, height=0.18, stroke_width=0, fill_color=color, fill_opacity=1)
    shaft = Rectangle(width=0.7, height=1.1, stroke_color=color, stroke_width=4, fill_color=C_PAPER, fill_opacity=1)
    flutes = VGroup(*[Line(UP * 0.5, DOWN * 0.5, color=color, stroke_width=2.5).shift(RIGHT * x) for x in (-0.18, 0, 0.18)])
    foot = Rectangle(width=1.1, height=0.18, stroke_width=0, fill_color=color, fill_opacity=1)
    g = VGroup(cap, VGroup(shaft, flutes), foot).arrange(DOWN, buff=0)
    flutes.move_to(shaft)
    return g.scale(s)


def brick(text, w, h, size, color=C_EVI, fill="#0E2233"):
    box = RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=color, stroke_width=3,
                           fill_color=fill, fill_opacity=1)
    t = pwrap(text, w - 0.35, size, keep=(), weight=BOLD, color=INK, line_buff=0.08)
    if t.height > h - 0.16:
        t.scale_to_fit_height(h - 0.16)
    g = VGroup(box, t.move_to(box))
    g.box, g.txt = box, t
    return g


class Builder:
    """the argument builder: claim card on top, evidence bricks, plinth with the name plate, credibility meter."""

    def __init__(self, scene):
        self.s = scene
        px, pw = G["px"], G["pw"]
        y = G["base"]
        self.ground = Line([px - pw / 2 - 0.5, y, 0], [px + pw / 2 + 0.5, y, 0], color="#475569", stroke_width=5)
        pl = RoundedRectangle(corner_radius=0.06, width=pw + 0.35, height=G["plinth"], stroke_color="#64748B",
                              stroke_width=3, fill_color="#1E293B", fill_opacity=1)
        pl.move_to([px, y + G["plinth"] / 2, 0])
        slot = RoundedRectangle(corner_radius=0.08, width=pw - 0.3, height=G["plinth"] - 0.16, stroke_color=DIM,
                                stroke_width=2.5, fill_color=BG, fill_opacity=1).move_to(pl)
        slot_t = VGroup(lat("purpose =", 20, color=DIM, weight=BOLD), lat("?", 28, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.15).move_to(slot)
        self.plinth, self.slot, self.slot_t = pl, slot, slot_t
        y0 = y + G["plinth"]
        self.bricks = VGroup()
        for i, (t, _) in enumerate(BRICKS):
            b = brick(t, pw, G["bh"] - 0.04, G["bsize"])
            b.move_to([px, y0 + G["bh"] * (i + 0.5), 0])
            self.bricks.add(b)
        ytop = y0 + 3 * G["bh"]
        self.cap = brick(CAP, pw + 0.25, G["caph"] - 0.04, G["capsize"], color=C_CLAIM, fill="#1E1638")
        self.cap.move_to([px, ytop + G["caph"] / 2, 0])
        self.top_y = ytop + G["caph"]
        self.claim = claim_card(G["claim_w"], G["claim_size"])
        self.claim.move_to([L["cx"] if PORTRAIT else px, self.top_y + 0.06 + self.claim.height / 2, 0])
        # credibility meter
        mx, mh, my = G["mx"], G["mh"], G["my"]
        self.cred = ValueTracker(0.0)
        bg = RoundedRectangle(corner_radius=0.1, width=0.55, height=mh, stroke_color=DIM, stroke_width=2.5,
                              fill_color=C_PAPER, fill_opacity=1).move_to([mx, my, 0])
        fill = always_redraw(lambda: Rectangle(width=0.47, height=max(0.01, (mh - 0.08) * self.cred.get_value() / 100),
                                               stroke_width=0, fill_color=C_CRED, fill_opacity=0.9)
                             .align_to(bg, DOWN).shift(UP * 0.04).set_x(mx))
        lab = lat("credibility", 19 if PORTRAIT else 22, color=C_CRED, weight=BOLD).next_to(bg, UP, buff=0.18)
        num = scene.readout("", self.cred, "%", decimals=0, color=C_CRED, size=32).next_to(bg, DOWN, buff=0.16)
        self.meter = VGroup(bg, fill, lab, num)
        self.meter_bg = bg
        self.wob_amp = ValueTracker(0.0)

    def base(self):
        return VGroup(self.ground, self.plinth, self.slot, self.slot_t)

    def wobble(self, amp=5 * DEGREES, freq=0.9):
        """the claim card rocks about its bottom centre while nothing holds it up."""
        s = self.s
        clock = ValueTracker(0.0)
        clock.add_updater(lambda m, dt: m.increment_value(dt))
        self.wob_amp.set_value(amp)
        cl = self.claim
        cl.ang = 0.0
        piv = cl.get_bottom().copy()

        def upd(m):
            a = self.wob_amp.get_value() * np.sin(TAU * freq * clock.get_value())
            m.rotate(a - m.ang, about_point=piv)
            m.ang = a
        cl.add_updater(upd)
        s.add(clock)
        self.clock = clock

    def settle(self, rt=0.5):
        """stop the wobble (amplitude → 0), then drop the updater."""
        self.s.play(self.wob_amp.animate.set_value(0.0), run_time=rt)
        cl = self.claim
        cl.clear_updaters()
        cl.rotate(-cl.ang, about_point=cl.get_bottom())
        cl.ang = 0.0

    def meter_note(self, text, val):
        """a small note beside the meter at the level `val` reaches."""
        bg = self.meter_bg
        y = bg.get_bottom()[1] + 0.04 + (G["mh"] - 0.08) * val / 100
        t = lat(text, 18 if PORTRAIT else 20, color=C_CRED, weight=BOLD)
        if PORTRAIT:
            t.next_to(bg, LEFT, buff=0.12).set_y(y)
        else:
            t.next_to(bg, LEFT, buff=0.25).set_y(y)
        tick = Line(bg.get_left() + LEFT * 0.1, bg.get_left(), color=C_CRED, stroke_width=3).set_y(y)
        return VGroup(t, tick)


def claim_card(w, size):
    head = VGroup(lat("CLAIM", size - 4, color=BG, weight=BOLD))
    tag = RoundedRectangle(corner_radius=0.1, width=head.width + 0.3, height=head.height + 0.18, stroke_width=0,
                           fill_color=C_CLAIM, fill_opacity=1)
    head = VGroup(tag, head.move_to(tag))
    src = lat("¶2", size - 6, color=DIM, weight=BOLD)
    side = VGroup(head, src).arrange(DOWN, buff=0.12)
    tw = w - side.width - 0.75
    body = pwrap("The homeless themselves are most responsible.", tw, size, keep=(), weight=BOLD, line_buff=0.08)
    amh = am("ዋናው ምክንያት፦ የራሳቸው ምርጫ", size - 4, color=C_CLAIM, weight=BOLD)
    text = VGroup(body, amh).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    if text.width > tw:
        text.scale_to_fit_width(tw)
    inner = VGroup(side, text).arrange(RIGHT, buff=0.3)
    box = RoundedRectangle(corner_radius=0.16, width=w, height=inner.height + 0.32, stroke_color=C_CLAIM,
                           stroke_width=4, fill_color="#1E1638", fill_opacity=1)
    g = VGroup(box, inner.move_to(box))
    g.box = box
    return g


def tag_label(L_, text, color, size=22):
    lt = lat(L_, size + 4, color=BG, weight=BOLD)
    disc = Circle(radius=0.22 * size / 22, fill_color=color, fill_opacity=1, stroke_width=0)
    t = lat(text, size, color=color, weight=BOLD)
    row = VGroup(VGroup(disc, lt.move_to(disc)), t).arrange(RIGHT, buff=0.18)
    box = RoundedRectangle(corner_radius=0.12, width=row.width + 0.36, height=row.height + 0.22, stroke_color=color,
                           stroke_width=3, fill_color=BG, fill_opacity=1)
    g = VGroup(box, row.move_to(box))
    g.box = box
    return g.set_z_index(8)


TAGS = [("A", "political involvement", C_POL), ("B", "the actual cause", C_CAUSE),
        ("C", "social disintegration", C_SOC), ("D", "ugly lifestyle", C_UGLY)]


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · English · Q4"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: a claim nothing holds up
    def beat_hook(self, c):
        cl = claim_card(G["claim_w"], G["claim_size"]).move_to([L["cx"], G["hook_claim_y"], 0])
        self.hk_claim = cl
        q = lat("?", 110 if not PORTRAIT else 96, color=C_ACC, weight=BOLD)
        q.next_to(cl, DOWN, buff=0.35)
        exp = pill("personal experience · ¶3", C_EVI, 24 if not PORTRAIT else 22)
        if PORTRAIT:
            exp.move_to([L["cx"], 4.75, 0])
        else:
            exp.next_to(cl, UP, buff=0.3)
        self.sfx("whoosh", -8)
        self.play(FadeIn(cl, shift=DOWN * 0.3), FadeIn(exp, shift=DOWN * 0.2), run_time=0.5)
        clock = ValueTracker(0.0)
        clock.add_updater(lambda m, dt: m.increment_value(dt))
        cl.ang = 0.0
        piv = cl.get_bottom().copy()

        def upd(m):
            a = 5 * DEGREES * np.sin(TAU * 0.9 * clock.get_value())
            m.rotate(a - m.ang, about_point=piv)
            m.ang = a
        cl.add_updater(upd)
        self.add(clock)
        self.play(FadeIn(q, scale=0.4), run_time=0.4)
        cam = VGroup(camera(0.95), lat("describe?", 30, color=C_UGLY, weight=BOLD)).arrange(DOWN, buff=0.2)
        col = VGroup(column_icon(0.95), lat("prove?", 30, color=C_EVI, weight=BOLD)).arrange(DOWN, buff=0.2)
        dx = 2.6 if not PORTRAIT else 1.75
        yy = q.get_bottom()[1] - 0.35 - cam.height / 2
        if not PORTRAIT:
            yy = max(yy, L["sub_top"] + 0.2 + cam.height / 2)
        cam.move_to([L["cx"] - dx, yy, 0])
        col.move_to([L["cx"] + dx, yy, 0])
        c.until(self.at(c, "ለመግለጽ"))
        self.sfx("pop", -10)
        self.play(FadeIn(cam, shift=UP * 0.3, scale=0.7), run_time=0.4)
        c.until(self.at(c, "ለማረጋገጥ"))
        self.sfx("pop", -10)
        self.play(FadeIn(col, shift=UP * 0.3, scale=0.7), run_time=0.4)
        self.sfx("boing", -10)
        self.play(Wiggle(q), run_time=max(1 / 30, c.left(0.7)))
        self.hook = Group(cl, q, exp, cam, col, clock)

    def end_hook(self, rt):
        for mob in self.hook.get_family():
            mob.clear_updaters()
        self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=rt)
        self.remove(*self.hook)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_EVI)
        self.purpose_g = VGroup()
        for ln in self.q_stem:
            g = find_word(ln, "purpose")
            if g is not None:
                g.set_color(C_ACC)
                self.purpose_g.add(g)

    def beat_opts(self, c, marks, start):
        for j, mk in enumerate(marks):
            row = self.opts[start + j]
            c.until(self.at(c, mk) if j else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the trap: WHAT it says vs WHY it is there
    def beat_trap(self, c):
        self.qcard.save_state()
        A, B, C_, D = self.opts
        self.play(self.qcard.animate.scale(0.55).move_to([-3.45, 0.2, 0]), run_time=0.5)
        self.play(D[0].animate.set_stroke(C_UGLY, width=5), A.animate.set_opacity(0.35), B.animate.set_opacity(0.35),
                  C_.animate.set_opacity(0.35), run_time=0.4)

        def side_card(icon, en, amh, col):
            inner = VGroup(icon, lat(en, 30, color=col, weight=BOLD), am(amh, 26, weight=BOLD)).arrange(DOWN, buff=0.2)
            box = RoundedRectangle(corner_radius=0.18, width=2.9, height=inner.height + 0.5, stroke_color=col,
                                   stroke_width=3, fill_color=C_CARD, fill_opacity=1)
            return VGroup(box, inner.move_to(box))
        what = side_card(camera(0.75), "WHAT?", "ምን ይላል?", C_UGLY)
        why = side_card(column_icon(0.75), "WHY?", "ለምን መጣ?", C_EVI)
        cards = VGroup(what, why).arrange(RIGHT, buff=0.45).move_to([3.55, 0.75, 0])
        self.play(FadeIn(what, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "አንቀጹ"))
        dtag = tag_label("D", "harsh on them ✓", C_UGLY, 20).next_to(what, DOWN, buff=0.3)
        self.sfx("pop", -12)
        self.play(TransformFromCopy(D[1], dtag), run_time=0.5)
        c.until(self.at(c, "ጥያቄው"))
        self.play(FadeIn(why, shift=UP * 0.2), run_time=0.4)
        hl = list(self.purpose_g)
        arr = Arrow(self.q_stem.get_right() + RIGHT * 0.1, why.get_left(), buff=0.1, color=C_ACC, stroke_width=5)
        self.sfx("boing", -10)
        self.play(GrowArrow(arr), *[Indicate(g, color=C_ACC, scale_factor=1.3) for g in hl],
                  what.animate.set_opacity(0.35), dtag.animate.set_opacity(0.35),
                  why[0].animate.set_stroke(C_ACC, width=5), run_time=0.6)
        cap = am("ጥያቄው = purpose (ለምን?)", 28, weight=BOLD, color=C_ACC).next_to(cards, DOWN, buff=1.1)
        if cap.get_bottom()[1] < L["sub_top"] + 0.1:
            cap.shift(UP * (L["sub_top"] + 0.1 - cap.get_bottom()[1]))
        self.play(FadeIn(cap, shift=UP * 0.2), run_time=max(1 / 30, min(0.4, c.left(0.5))))
        self.play(Wiggle(cap), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ the claim (¶2), wobbling
    def beat_claim(self, c):
        self.clear(c.t(0.05))
        B = Builder(self)
        self.B = B
        cl = B.claim
        q2 = quote_chip("¶2", "… the group most responsible for the homeless being the way they are received the least "
                        "blame. That group is the homeless themselves.", C_CLAIM, 11.2, 24,
                        hl="That group is the homeless themselves.")
        q2.move_to([0, 2.2, 0])
        self.sfx("whoosh", -10)
        self.play(FadeIn(q2, shift=DOWN * 0.2), run_time=0.5)
        c.until(self.at(c, "ዋናው"))
        target = cl.copy()
        cl.move_to([0, -0.4, 0])
        self.sfx("pop", -10)
        self.play(TransformFromCopy(q2.body, cl), run_time=0.7)
        c.until(self.at(c, "ራሳቸው"))
        self.play(Indicate(cl.box, color=C_CLAIM, scale_factor=1.04), run_time=0.5)
        self.play(FadeOut(q2, shift=UP * 0.3), cl.animate.move_to(target), run_time=max(0.3, min(0.7, c.left(0.6))))
        q = lat("?", 72, color=C_ACC, weight=BOLD).move_to([G["px"], -0.6, 0])
        B.wobble()
        self.play(FadeIn(q, scale=0.4), run_time=max(1 / 30, min(0.4, c.left(0.6))))
        self.claim_q = q
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ "How can I say this?" in the ¶3 panel
    def p3_panel(self, width, size, top_y, x=0.0):
        tg = self.badge("¶3", color=C_EVI, size=18)
        lines = pwrap(P3, width - 0.6, size, line_buff=0.16)
        inner = VGroup(tg, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        box = RoundedRectangle(corner_radius=0.18, width=width, height=inner.height + 0.45, stroke_color=C_EVI,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
        inner.move_to(box)
        panel = VGroup(box, inner).move_to([x, 0, 0]).align_to(UP * top_y, UP)
        panel.lines = lines
        return panel

    def beat_howcan(self, c):
        B = self.B
        self.drop(self.claim_q, rt=0.2)
        panel = self.p3_panel(13.4, 20, B.claim.get_bottom()[1] - 0.2, x=0.0)
        self.sfx("whoosh", -10)
        self.play(FadeIn(panel, shift=UP * 0.3), run_time=0.5)
        self.panel3 = panel
        c.until(self.at(c, "ሃው"))
        g = seek(panel.lines, K_ASK)
        h = marker(g, C_ASK, 0.4)
        box = SurroundingRectangle(g, color=C_ASK, buff=0.07, corner_radius=0.06, stroke_width=4)
        self.sfx("pop", -10)
        self.play(GrowFromEdge(h, LEFT), g.animate.set_color(C_ASK), Create(box), run_time=0.5)
        c.until(self.at(c, "በምን"))
        need = pill("proof?", C_ASK, 26).move_to([(box.get_x() + B.claim.get_left()[0]) / 2 - 0.3, B.claim.get_y() + 0.3, 0])
        arr = VGroup(CurvedArrow(box.get_top() + UP * 0.05, need.get_left() + LEFT * 0.05, angle=-PI / 3, color=C_ASK,
                                 stroke_width=4),
                     Arrow(need.get_right(), B.claim.get_left(), buff=0.08, color=C_ASK, stroke_width=4))
        self.play(Create(arr), FadeIn(need, scale=0.6), run_time=0.6)
        self.play(Indicate(need, color=C_ASK, scale_factor=1.15), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.ask = VGroup(h, box, arr, need)
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ evidence brick 1 (+ the meter appears)
    def beat_pillar(self, c):
        B, panel = self.B, self.panel3
        c.until(self.at(c, "ለሁለት") - 0.5)
        hs = VGroup()
        gl = []
        for k in (K_YRS, K_SA, K_SK):
            g = seek(panel.lines, k)
            gl.append(g)
            hs.add(marker(g, C_EVI))
        self.play(*[GrowFromEdge(h, LEFT) for h in hs], *[g.animate.set_color(C_EVI) for g in gl], run_time=0.5)
        b1 = B.bricks[0]
        ghost = VGroup(*[g.copy() for g in gl])
        self.add(ghost)
        self.play(FadeOut(panel), FadeOut(hs), FadeOut(self.ask), run_time=0.4)
        self.remove(panel, hs, self.ask)
        self.sfx("whoosh", -12)
        self.play(FadeIn(B.base(), shift=UP * 0.2), FadeIn(B.meter), run_time=0.45)
        self.sfx("thud", -10)
        self.play(ReplacementTransform(ghost, b1.txt), FadeIn(b1.box, shift=DOWN * 0.4), run_time=0.6)
        n1 = B.meter_note("2 years", 35)
        self.play(B.cred.animate.set_value(35), FadeIn(n1), run_time=0.5)
        c.until(self.at(c, "በምግብ"))
        n2 = B.meter_note("soup kitchen", 55)
        self.play(B.cred.animate.set_value(55), FadeIn(n2), Indicate(b1.txt, color=C_EVI, scale_factor=1.05),
                  run_time=max(0.3, min(0.6, c.left(0.6))))
        self.notes = VGroup(n1, n2)
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ brick 2: what he did (meter rises per verb)
    def beat_meter(self, c):
        B = self.B
        b2 = B.bricks[1]
        self.sfx("thud", -10)
        self.play(FadeIn(b2.box, shift=DOWN * 0.4), run_time=0.35)
        self.play(Write(b2.txt), run_time=0.5)
        for mk, v in (("አዳምጧል", 65), ("መክሯል", 78)):
            c.until(self.at(c, mk))
            self.play(B.cred.animate.set_value(v), run_time=0.35)
        n3 = B.meter_note("counseled", 78)
        self.play(FadeIn(n3), run_time=0.25)
        c.until(self.at(c, "ዓይን"))
        eye = pill("eyewitness", C_CRED, 22).next_to(B.meter_bg, LEFT, buff=0.25).set_y(B.meter_bg.get_top()[1] - 0.15)
        if PORTRAIT:
            eye.next_to(B.meter[2], UP, buff=0.12).set_x(B.meter_bg.get_x() - 0.6)
        self.sfx("ding", -12)
        self.play(B.cred.animate.set_value(88), FadeIn(eye, scale=0.6), run_time=0.5)
        self.play(Indicate(B.meter[3], color=C_CRED, scale_factor=1.2), run_time=max(1 / 30, min(0.5, c.left(0.6))))
        self.notes.add(n3, eye)
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ brick 3 + the cap: the claim locks
    def beat_seen(self, c):
        B = self.B
        b3 = B.bricks[2]
        self.sfx("thud", -10)
        self.play(FadeIn(b3, shift=DOWN * 0.4), B.cred.animate.set_value(95), run_time=0.5)
        c.until(self.at(c, "ብዙዎቹ"))
        self.sfx("thud", -8)
        self.play(FadeIn(B.cap.box, shift=DOWN * 0.4), run_time=0.35)
        self.play(Write(B.cap.txt), run_time=0.9)
        c.until(self.at(c, "ማስረጃው"))
        B.settle(0.35)
        self.sfx("thud", -6)
        self.play(B.claim.animate.shift(DOWN * 0.06), rate_func=there_and_back, run_time=0.25)
        lock = check_mark(C_CLAIM, r=0.24).move_to(B.claim.box.get_corner(UR) + DL * 0.22).set_z_index(9)
        pil = VGroup(*B.bricks, B.cap)
        lab = lat("EVIDENCE", 24, color=C_EVI, weight=BOLD).rotate(PI / 2)
        lab.next_to(VGroup(*B.bricks), LEFT, buff=0.15)
        if PORTRAIT:
            lab.scale(0.85).next_to(VGroup(*B.bricks), LEFT, buff=0.08)
        self.sfx("ding", -10)
        self.play(FadeIn(lock, scale=0.4), Flash(B.claim.box.get_bottom(), color=C_CLAIM, line_length=0.3, num_lines=14),
                  FadeIn(lab, shift=RIGHT * 0.2), run_time=0.5)
        self.play(Indicate(pil, color=C_EVI, scale_factor=1.02), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.lock, self.evi_lab = lock, lab
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the name plate tests
    def tray(self):
        tags = VGroup(*[tag_label(*t, 20) for t in TAGS]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        tags.move_to([-4.8, 1.2, 0])
        return tags

    def try_tag(self, tag, fits, tilt=False):
        """tag flies into the plate on the plinth; bounces back (✗) or snaps (✓)."""
        B = self.B
        home = tag.get_center().copy()
        w0 = tag.width
        slot = B.slot
        tgt = slot.get_center()
        scale = min(1.0, (slot.width - 0.1) / tag.width, (slot.height + 0.08) / tag.height)
        self.play(tag.animate.scale(scale).move_to(tgt + UP * 0.9), run_time=0.45)
        if fits:
            self.sfx("ding", -8)
            self.play(tag.animate.move_to(tgt), FadeOut(B.slot_t), rate_func=rate_functions.ease_in_quad, run_time=0.3)
            return None
        if tilt:   # D: it half-fits, then tips over and falls out
            self.play(tag.animate.move_to(tgt + UP * 0.25), run_time=0.3)
            self.sfx("wrong", -12)
            self.play(Rotate(tag, -16 * DEGREES, about_point=tag.get_corner(DR)), run_time=0.35)
        else:
            self.play(tag.animate.move_to(tgt + UP * 0.3), rate_func=rate_functions.ease_in_quad, run_time=0.2)
            self.sfx("wrong", -12)
            self.play(Wiggle(tag, scale_value=1.05, rotation_angle=0.06 * TAU), run_time=0.4)
        x = x_mark(r=0.2).move_to(tag.get_right() + LEFT * 0.3).set_z_index(12)
        self.play(FadeIn(x, scale=0.4), run_time=0.2)
        if tilt:
            self.play(Rotate(tag, 16 * DEGREES), run_time=0.15)
        self.play(tag.animate.scale(1 / scale).move_to(home).set_opacity(0.4),
                  x.animate.move_to(home + RIGHT * (w0 / 2 - 0.3)), run_time=0.5)
        return x

    def beat_testA(self, c):
        B = self.B
        self.drop(self.notes, rt=0.25)
        tags = self.tray()
        self.tags = {t[0]: g for t, g in zip(TAGS, tags)}
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in tags], lag_ratio=0.15),
                  Indicate(B.slot_t, color=C_ACC), run_time=0.8)
        c.until(self.at(c, "ኤ፣"))
        tA = self.tags["A"]
        self.play(Indicate(tA, color=C_POL, scale_factor=1.08), run_time=0.4)
        c.until(self.at(c, "በአንቀጽ"))
        # scan the ¶3 bricks for any politics
        P = ValueTracker(0)
        cnt = VGroup(lat("politics in ¶3:", 22, color=C_POL, weight=BOLD),
                     self.readout("", P, "", decimals=0, color=C_POL, size=34)).arrange(RIGHT, buff=0.2)
        cnt.move_to([-4.8, -1.35, 0])
        pil = VGroup(*B.bricks, B.cap)
        scan = Rectangle(width=pil.width + 0.2, height=0.22, stroke_width=0, fill_color=C_POL, fill_opacity=0.35)
        scan.move_to([pil.get_x(), pil.get_top()[1], 0]).set_z_index(9)
        self.add(P)
        self.play(FadeIn(scan), FadeIn(cnt), run_time=0.25)
        self.play(scan.animate.set_y(pil.get_bottom()[1]), run_time=1.1, rate_func=linear)
        self.play(FadeOut(scan), Indicate(cnt[1], color=C_POL, scale_factor=1.5), run_time=0.4)
        xA = self.try_tag(tA, False)
        self.xs = VGroup(xA)
        self.side = cnt
        self.wait(max(1 / 30, c.left(0.6)))

    def beat_testC(self, c):
        self.drop(self.side, rt=0.25)
        tC = self.tags["C"]
        self.play(Indicate(tC, color=C_SOC, scale_factor=1.08), run_time=0.4)
        q2 = quote_chip("¶2", "The public also blames … “the breakdown of society”.", C_SOC, 4.0, 18,
                        hl="“the breakdown of society”.", hl_color=C_SOC)
        q2.move_to([-4.8, -1.2, 0])
        eq = MathTex("=", font_size=40, color=C_SOC).next_to(q2, UP, buff=0.08).set_x(q2.get_x() + 1.3)
        self.play(FadeIn(q2, shift=UP * 0.2), FadeIn(eq), run_time=0.45)
        c.until(self.at(c, "ሌሎች"))
        oth = pill("others' scapegoat", C_SOC, 18).next_to(q2, DOWN, buff=0.08)
        if oth.get_bottom()[1] < L["sub_top"] + 0.05:
            VGroup(q2, eq).shift(UP * (L["sub_top"] + 0.05 - oth.get_bottom()[1]))
            oth.next_to(q2, DOWN, buff=0.08)
        self.sfx("pop", -12)
        self.play(FadeIn(oth, scale=0.6), run_time=0.35)
        c.until(self.at(c, "ጸሐፊው"))
        xC = self.try_tag(tC, False)
        self.xs.add(xC)
        self.side = VGroup(q2, eq, oth)
        self.wait(max(1 / 30, c.left(0.6)))

    def beat_testD(self, c):
        self.drop(self.side, rt=0.25)
        tD = self.tags["D"]
        self.play(Indicate(tD, color=C_UGLY, scale_factor=1.08), run_time=0.4)
        cam = VGroup(camera(0.55), lat("describe", 22, color=C_UGLY, weight=BOLD)).arrange(DOWN, buff=0.1)
        col = VGroup(column_icon(0.55), lat("prove", 22, color=C_EVI, weight=BOLD)).arrange(DOWN, buff=0.1)
        ne = MathTex(r"\neq", font_size=48, color=INK)
        cmp_ = VGroup(cam, ne, col).arrange(RIGHT, buff=0.35).move_to([-4.8, -1.2, 0])
        c.until(self.at(c, "አይገልጽም") - 0.6)
        self.play(FadeIn(cam, shift=UP * 0.2), run_time=0.35)
        xD = self.try_tag(tD, False, tilt=True)
        c.until(self.at(c, "ልምዱ"))
        self.play(FadeIn(ne), FadeIn(col, shift=UP * 0.2), run_time=0.4)
        self.play(Indicate(col, color=C_EVI, scale_factor=1.15), Indicate(VGroup(*self.B.bricks), color=C_EVI, scale_factor=1.02),
                  run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.xs.add(xD)
        self.side = cmp_
        self.wait(max(1 / 30, c.left(0.6)))

    def beat_snapB(self, c):
        B = self.B
        self.drop(self.side, rt=0.25)
        tB = self.tags["B"]
        self.play(Indicate(tB, color=C_CAUSE, scale_factor=1.1), run_time=0.4)
        self.try_tag(tB, True)
        self.play(Flash(tB, color=C_CAUSE, line_length=0.3, num_lines=16, flash_radius=1.3),
                  B.slot.animate.set_stroke(C_CAUSE, width=4), run_time=0.5)
        c.until(self.at(c, "ልምዱ"))
        self.sfx("sparkle", -10)
        self.play(B.claim.box.animate.set_stroke(C_CAUSE, width=6), Indicate(B.claim, color=C_CAUSE, scale_factor=1.03),
                  run_time=0.7)
        x = B.cap.get_right()[0] + 0.35
        up = Arrow([x, B.slot.get_y(), 0], [x, B.claim.get_bottom()[1] + 0.05, 0], buff=0, color=C_CAUSE,
                   stroke_width=7, max_tip_length_to_length_ratio=0.08)
        why = lat("why?", 24, color=C_CAUSE, weight=BOLD).next_to(up, RIGHT, buff=0.12)
        self.play(GrowArrow(up), FadeIn(why, shift=UP * 0.2), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ exam rule: purpose → which claim?
    def beat_rule(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        q = pill("purpose?", C_ACC, 34)
        arr = Arrow(LEFT, RIGHT, color=C_ACC, stroke_width=6).scale(0.55)
        ask = am("ይህ ክፍል የትኛውን CLAIM ይደግፋል?", 34, weight=BOLD, color=C_CLAIM)
        row1 = VGroup(q, arr, ask).arrange(RIGHT, buff=0.25)
        if PORTRAIT:
            arr = Arrow(UP, DOWN, color=C_ACC, stroke_width=6).scale(0.4)
            row1 = VGroup(q, arr, ask).arrange(DOWN, buff=0.2)
        mini_c = RoundedRectangle(corner_radius=0.08, width=2.2, height=0.5, stroke_color=C_CLAIM, stroke_width=3,
                                  fill_color="#1E1638", fill_opacity=1)
        mini_c.add(lat("CLAIM", 22, color=C_CLAIM, weight=BOLD).move_to(mini_c))
        col = column_icon(0.6)
        ev = lat("evidence", 24, color=C_EVI, weight=BOLD)
        pic = VGroup(mini_c, VGroup(col, ev).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.08)
        row2 = VGroup(pic, MathTex(r"\Rightarrow", font_size=48), am("ዓላማው = CLAIM-ን ማረጋገጥ", 34, weight=BOLD, color=C_CAUSE)).arrange(RIGHT, buff=0.3)
        if PORTRAIT:
            row2 = VGroup(pic, am("ዓላማው = CLAIM-ን ማረጋገጥ", 30, weight=BOLD, color=C_CAUSE)).arrange(DOWN, buff=0.2)
        items = [head, row1] if short else [head, row1, row2]
        content = VGroup(*items).arrange(DOWN, buff=0.5)
        if content.width > L["max_w"] - 0.8:
            content.scale_to_fit_width(L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.3))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=0.5)
        if not short:
            c.until(self.at(c, "የዓላማ"))
        self.play(FadeIn(q, scale=0.8), run_time=0.35)
        if not short:
            c.until(self.at(c, "ይህ ክፍል"))
        self.play(GrowArrow(arr), FadeIn(ask, shift=RIGHT * 0.2), run_time=0.5)
        self.play(Indicate(ask, color=C_CLAIM, scale_factor=1.05), run_time=0.5)
        if not short:
            self.play(FadeIn(row2, shift=UP * 0.2), run_time=max(0.3, min(0.6, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ TikTok: the builder in one go
    def beat_tt_build(self, c):
        B = Builder(self)
        self.B = B
        self.sfx("whoosh", -10)
        self.play(FadeIn(B.claim, shift=DOWN * 0.3), FadeIn(B.base(), shift=UP * 0.2), FadeIn(B.meter), run_time=0.5)
        B.wobble()
        c.until(self.at(c, "ማስረጃው"))
        for i, (b, v) in enumerate(zip(B.bricks, (35, 65, 85))):
            self.sfx("thud", -10)
            self.play(FadeIn(b, shift=DOWN * 0.5), B.cred.animate.set_value(v), run_time=0.4)
        self.play(FadeIn(B.cap, shift=DOWN * 0.5), B.cred.animate.set_value(95), run_time=0.4)
        B.settle(0.3)
        self.sfx("thud", -6)
        lock = check_mark(C_CLAIM, r=0.22).move_to(B.claim.box.get_corner(UR) + DL * 0.2).set_z_index(9)
        self.play(FadeIn(lock, scale=0.4), Flash(B.claim.box.get_bottom(), color=C_CLAIM, line_length=0.25, num_lines=12),
                  run_time=max(0.3, min(0.5, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.6)))

    def beat_tt_test(self, c):
        B = self.B
        marks = ("ፖለቲካ", "ማህበራዊ", "አኗኗርም")
        for (L_, txt, col), mk in zip([TAGS[0], TAGS[2], TAGS[3]], marks):
            c.until(self.at(c, mk) - 0.1)
            t = tag_label(L_, txt, col, 20)
            t.move_to(B.slot.get_center() + UP * 0.95)
            if t.width > B.slot.width - 0.1:
                t.scale_to_fit_width(B.slot.width - 0.1)
            self.play(FadeIn(t, shift=DOWN * 0.3), run_time=0.25)
            self.play(t.animate.move_to(B.slot.get_center() + UP * 0.3), run_time=0.2)
            self.sfx("wrong", -12)
            x = x_mark(r=0.18).move_to(t.get_right()).set_z_index(12)
            self.play(Wiggle(t), FadeIn(x, scale=0.4), run_time=0.4)
            self.play(FadeOut(t, shift=RIGHT * 1.2 + DOWN * 0.3), FadeOut(x), run_time=0.3)
        c.until(self.at(c, "ትክክለኛው"))
        tB = tag_label("B", "the actual cause", C_CAUSE, 20)
        if tB.width > B.slot.width - 0.1:
            tB.scale_to_fit_width(B.slot.width - 0.1)
        tB.move_to(B.slot.get_center() + UP * 0.95)
        self.play(FadeIn(tB, shift=DOWN * 0.3), run_time=0.25)
        self.sfx("ding", -8)
        self.play(tB.animate.move_to(B.slot), FadeOut(B.slot_t), run_time=0.3)
        self.sfx("sparkle", -10)
        self.play(Flash(tB, color=C_CAUSE, line_length=0.3, num_lines=14, flash_radius=1.1),
                  B.claim.box.animate.set_stroke(C_CAUSE, width=6), B.slot.animate.set_stroke(C_CAUSE, width=4),
                  run_time=max(0.3, min(0.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.6)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


VERDICT = {"A": False, "B": True, "C": False, "D": False}
WHY = {"A": "politics ¶3 ላይ የለም",
       "C": "'breakdown of society' — ጸሐፊው አይቀበለውም",
       "D": "describe ሳይሆን prove ነው"}
HL = ("purpose", "personal", "experience")


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.end_hook(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=HL)
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            self.play(Indicate(self.q_hl, color=C_EVI, scale_factor=1.2), run_time=c.left(0.6))
        with self.cue("optAB", subtitle=False) as c:   # options are on screen; a 2-line caption would cover them
            self.beat_opts(c, ("ኤ፣", "ቢ፣"), 0)
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, ("ሲ፣", "ዲ፣"), 2)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("claim") as c:
            self.beat_claim(c)
        with self.cue("howcan") as c:
            self.beat_howcan(c)
        with self.cue("pillar") as c:
            self.beat_pillar(c)
        with self.cue("meter") as c:
            self.beat_meter(c)
        with self.cue("seen") as c:
            self.beat_seen(c)
        with self.cue("testA") as c:
            self.beat_testA(c)
        with self.cue("testC") as c:
            self.beat_testC(c)
        with self.cue("testD") as c:
            self.beat_testD(c)
        with self.cue("snapB") as c:
            self.beat_snapB(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.qcard.restore()
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["CLAIM፦ ተጠያቂዎቹ ራሳቸው ናቸው (¶2)",
                                "personal experience = EVIDENCE",
                                "purpose → the actual cause → B"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "ጥያቄ 5 · 'haggard' (¶1) ትርጉም")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=HL)
        self.color_stem()
        with self.cue("tt_q") as c:
            self.end_hook(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_EVI, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_build") as c:
            self.clear(0.3)
            self.beat_tt_build(c)
        with self.cue("tt_test") as c:
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c, short=True)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 5", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
