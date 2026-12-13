"""
Ninja Kedi ve Lazer Noktası  -  30 saniyelik Manim animasyonu

Çalıştırmak için:
    manim -r 1920,1080 --fps 30 scene.py CatNinja

Zaman çizelgesi (toplam 30 sn):
    0:00 - 0:10  Giriş   : kedi lazer noktasını görür, av pozisyonuna geçer
    0:10 - 0:20  Gelişme : koltuk, perde, vaz... nokta durur
    0:20 - 0:26  Zirve   : ağır çekim sıçrayış, patiler açılır, altı boş
    0:26 - 0:30  Final   : kamera geri çekilir, fare + buldog, ekran kararır
"""
from manim import *
import numpy as np

# ---------------------------------------------------------------- sabitler
CAT = "#e8933a"
CAT_DARK = "#8a4b12"
CAT_LIGHT = "#f6c389"
OUTLINE = "#2a1608"

FLOOR_Y = -3.0      # zemin çizgisi
SOFA_TOP = -1.7     # koltuk oturma yüzeyi
TABLE_TOP = -1.9    # masa / sehpa yüzeyi

SOFA_X = -0.6
TABLE_X = 3.2
TABLE_W = 4.0
VASE_X = 4.7
TABLE2_X = 8.6
CURTAIN_X = -6.6


def styled(m, fill, stroke="#2a1608", width=3, opacity=1):
    return m.set_fill(fill, opacity=opacity).set_stroke(stroke, width=width)


# ---------------------------------------------------------------- kedi
def build_cat():
    hc = np.array([1.0, 0.7, 0.0])  # kafa merkezi

    body = styled(Ellipse(width=2.4, height=1.5), CAT)
    stripes = VGroup(*[
        Line([x, 0.55, 0], [x, 0.2, 0], stroke_width=6, color=CAT_DARK)
        for x in (-0.7, -0.25, 0.2)
    ])
    tail = ArcBetweenPoints(
        [-1.1, -0.1, 0], [-1.75, 0.95, 0], angle=-PI / 2,
        stroke_width=16, color=CAT,
    )
    feet = VGroup(*[
        styled(Ellipse(width=0.55, height=0.3), CAT_LIGHT, width=2).move_to([x, -0.75, 0])
        for x in (-0.5, 0.5)
    ])

    ears = VGroup()
    for sx, ang in ((-1, 0.35), (1, -0.35)):
        ear = styled(Triangle(), CAT).scale(0.28).rotate(ang).move_to(hc + [sx * 0.42, 0.58, 0])
        inner = (
            Triangle().set_fill("#f4a6b8", 1).set_stroke(width=0)
            .scale(0.15).rotate(ang).move_to(hc + [sx * 0.42, 0.55, 0])
        )
        ears.add(ear, inner)

    head = styled(Circle(radius=0.7), CAT).move_to(hc)

    eyes = []
    for sx in (-0.27, 0.27):
        white = Ellipse(width=0.34, height=0.38).set_fill(WHITE, 1).set_stroke(OUTLINE, 2)
        pupil = Dot(radius=0.075, color=BLACK)
        eyes.append(VGroup(white, pupil).move_to(hc + [sx, 0.1, 0]))

    nose = (
        Triangle().set_fill("#ff8fa3", 1).set_stroke(width=0)
        .scale(0.07).rotate(PI).move_to(hc + [0, -0.12, 0])
    )

    whisker_lines = []
    for sx in (-1, 1):
        for y0, y1 in ((-0.17, -0.05), (-0.2, -0.2), (-0.23, -0.35)):
            whisker_lines.append(
                Line(hc + [sx * 0.22, y0, 0], hc + [sx * 0.85, y1, 0],
                     stroke_width=2, color=WHITE)
            )
    whiskers = VGroup(*whisker_lines)

    # başta görünmez: ciddi kaşlar ve zafer gülümsemesi
    brows = VGroup(
        Line(hc + [-0.45, 0.38, 0], hc + [-0.1, 0.26, 0], stroke_width=7, color="#1a0d04"),
        Line(hc + [0.1, 0.26, 0], hc + [0.45, 0.38, 0], stroke_width=7, color="#1a0d04"),
    ).set_stroke(opacity=0)
    smile = (
        Arc(radius=0.22, start_angle=PI + 0.4, angle=PI - 0.8, stroke_width=5, color="#1a0d04")
        .move_to(hc + [0, -0.3, 0])
        .set_stroke(opacity=0)
    )

    cat = VGroup(tail, body, stripes, feet, ears, head,
                 eyes[0], eyes[1], nose, whiskers, smile, brows)
    cat.scale(0.7)
    parts = dict(tail=tail, head=head, eyes=eyes, pupils=[e[1] for e in eyes],
                 whiskers=whiskers, brows=brows, smile=smile)
    return cat, parts


def build_laser(pos):
    glow = Circle(radius=0.3).set_fill(RED, 0.25).set_stroke(width=0)
    dot = Dot(radius=0.1, color=RED)
    return VGroup(glow, dot).move_to(pos)


def build_exclam():
    return VGroup(
        Line([0, 0.35, 0], [0, -0.05, 0], stroke_width=9, color=YELLOW),
        Dot([0, -0.25, 0], radius=0.07, color=YELLOW),
    )


# ---------------------------------------------------------------- dekor
def build_backdrop():
    wall = (Rectangle(width=80, height=30).set_fill("#232338", 1).set_stroke(width=0)
            .move_to([0, 5, 0]))
    floor = (Rectangle(width=80, height=12).set_fill("#2a2133", 1).set_stroke(width=0)
             .move_to([0, FLOOR_Y - 6, 0]))
    base = Line([-40, FLOOR_Y, 0], [40, FLOOR_Y, 0], stroke_width=5, color="#4a3a5a")
    carpet = (Ellipse(width=11, height=1.3).set_fill("#5a2a3a", 1).set_stroke("#7a3a4e", 3)
              .move_to([-1.5, -3.1, 0]))
    window = VGroup(
        Rectangle(width=2.4, height=2.6).set_fill("#2f3f6e", 1).set_stroke("#9aa0c0", 6),
        Line([0, -1.3, 0], [0, 1.3, 0], stroke_width=4, color="#9aa0c0"),
        Line([-1.2, 0, 0], [1.2, 0, 0], stroke_width=4, color="#9aa0c0"),
        Circle(radius=0.3).set_fill("#f0eecb", 1).set_stroke(width=0).move_to([-0.45, 0.5, 0]),
    ).move_to([0.6, 1.9, 0])
    return VGroup(wall, floor, base, carpet, window)


def build_sofa():
    back = (RoundedRectangle(width=2.8, height=1.3, corner_radius=0.25)
            .set_fill("#5b3555", 1).set_stroke("#2e1a2b", 3).move_to([SOFA_X, -1.4, 0]))
    seat = (RoundedRectangle(width=2.8, height=1.3, corner_radius=0.2)
            .set_fill("#7a4a72", 1).set_stroke("#2e1a2b", 3).move_to([SOFA_X, -2.35, 0]))
    arms = VGroup(*[
        RoundedRectangle(width=0.4, height=1.5, corner_radius=0.18)
        .set_fill("#6b3f63", 1).set_stroke("#2e1a2b", 3).move_to([x, -2.25, 0])
        for x in (SOFA_X - 1.4, SOFA_X + 1.4)
    ])
    return VGroup(back, seat, arms)


def build_curtain():
    cloth = (Rectangle(width=1.5, height=6.6).set_fill("#7a2e3b", 1).set_stroke("#4a1822", 3)
             .move_to([CURTAIN_X, 0.3, 0]))
    folds = VGroup(*[
        Line([CURTAIN_X + dx, -3.0, 0], [CURTAIN_X + dx, 3.6, 0], stroke_width=4, color="#5e202c")
        for dx in (-0.4, 0.0, 0.4)
    ])
    rod = Line([CURTAIN_X - 0.9, 3.6, 0], [CURTAIN_X + 0.9, 3.6, 0], stroke_width=8, color="#d4af37")
    return VGroup(cloth, folds, rod)


def build_table(cx, width):
    top = (Rectangle(width=width, height=0.2).set_fill("#6b4a2f", 1).set_stroke("#2e1f12", 3)
           .move_to([cx, TABLE_TOP - 0.1, 0]))
    legs = VGroup(*[
        Rectangle(width=0.16, height=0.9).set_fill("#573b25", 1).set_stroke("#2e1f12", 3)
        .move_to([x, -2.55, 0])
        for x in (cx - width / 2 + 0.2, cx + width / 2 - 0.2)
    ])
    return VGroup(legs, top)


def build_vase():
    body = (Ellipse(width=0.7, height=0.9).set_fill("#3a9ad9", 1).set_stroke("#14527a", 3)
            .move_to([0, 0.45, 0]))
    neck = (Rectangle(width=0.28, height=0.35).set_fill("#3a9ad9", 1).set_stroke("#14527a", 3)
            .move_to([0, 1.0, 0]))
    stems = VGroup(
        Line([0, 1.15, 0], [-0.25, 1.65, 0], stroke_width=4, color="#2e8b3d"),
        Line([0, 1.15, 0], [0.25, 1.7, 0], stroke_width=4, color="#2e8b3d"),
    )
    flowers = VGroup(
        Dot([-0.25, 1.7, 0], radius=0.1, color="#ff5c8a"),
        Dot([0.25, 1.75, 0], radius=0.1, color="#ffd166"),
    )
    vase = VGroup(stems, flowers, neck, body)  # vase[2] = boyun
    return vase.move_to([VASE_X, TABLE_TOP, 0], aligned_edge=DOWN)


def build_mouse():
    g, s = "#9aa0a6", "#3c4043"
    body = Ellipse(width=0.8, height=0.9).set_fill(g, 1).set_stroke(s, 2).move_to([0, 0.45, 0])
    head = Circle(radius=0.32).set_fill(g, 1).set_stroke(s, 2).move_to([0, 1.1, 0])
    ears = VGroup(*[Circle(radius=0.2).set_fill(g, 1).set_stroke(s, 2).move_to([sx * 0.3, 1.38, 0])
                    for sx in (-1, 1)])
    ears_in = VGroup(*[Circle(radius=0.11).set_fill("#f4a6b8", 1).set_stroke(width=0)
                       .move_to([sx * 0.3, 1.38, 0]) for sx in (-1, 1)])
    glasses = VGroup(
        Ellipse(width=0.26, height=0.17).set_fill(BLACK, 1).set_stroke(width=0).move_to([-0.15, 1.15, 0]),
        Ellipse(width=0.26, height=0.17).set_fill(BLACK, 1).set_stroke(width=0).move_to([0.15, 1.15, 0]),
        Line([-0.03, 1.15, 0], [0.03, 1.15, 0], stroke_width=3, color=BLACK),
    )
    grin = Arc(radius=0.17, start_angle=PI + 0.5, angle=PI - 1.0, stroke_width=3, color=BLACK).move_to([0, 1.0, 0])
    snout = Dot([0, 1.06, 0], radius=0.04, color="#f4a6b8")
    tail = ArcBetweenPoints([-0.35, 0.2, 0], [-0.9, 0.5, 0], angle=PI / 2, stroke_width=3, color="#c58f9b")
    mouse = VGroup(tail, ears, ears_in, body, head, glasses, grin, snout)
    mouse.move_to([TABLE2_X, TABLE_TOP, 0], aligned_edge=DOWN)

    # lazer kalem: kırmızı uç başta solda (kediye doğru)
    pen = VGroup(
        Rectangle(width=0.6, height=0.12).set_fill("#444444", 1).set_stroke("#111111", 2),
        Dot(radius=0.07, color=RED).move_to([-0.3, 0, 0]),
    ).move_to([TABLE2_X + 0.7, -1.35, 0])
    return mouse, pen


def build_bulldog():
    c, d = "#c9a27e", "#7a5a3a"
    body = Ellipse(width=4.6, height=2.3).set_fill(c, 1).set_stroke(d, 3).move_to([13.4, -1.85, 0])
    ear = (Ellipse(width=0.7, height=1.0).set_fill("#8a6a48", 1).set_stroke(d, 3)
           .rotate(-0.5).move_to([12.4, -1.0, 0]))
    head = Circle(radius=1.05).set_fill(c, 1).set_stroke(d, 3).move_to([11.7, -1.95, 0])
    jowl = Ellipse(width=1.3, height=0.75).set_fill("#d9b794", 1).set_stroke(d, 3).move_to([10.95, -2.5, 0])
    nose_pos = np.array([10.75, -2.05, 0.0])
    nose = Ellipse(width=0.55, height=0.32).set_fill("#1a1210", 1).set_stroke(width=0).move_to(nose_pos)
    eyes = VGroup(*[
        Arc(radius=0.15, start_angle=PI, angle=PI, stroke_width=4, color="#1a1210").move_to([x, -1.7, 0])
        for x in (11.3, 11.95)
    ])
    parts = [body, ear, head, jowl, nose, eyes]
    try:
        zzz = Text("Z z z", font_size=40, color=WHITE).move_to([11.9, -0.2, 0])
        parts.append(zzz)
    except Exception:
        pass
    return VGroup(*parts), nose_pos


# ---------------------------------------------------------------- sahne
class CatNinja(MovingCameraScene):

    def jump(self, mob, target, rot=0.0, height=1.5, run_time=1.0,
             rate_func=smooth, extra=()):
        """Yay çizerek zıplat; rot kadar da döndür (taklalar için)."""
        start = mob.get_center().copy()
        end = np.array(target, dtype=float)
        state = {"prev": 0.0}

        def upd(m, alpha):
            d = rot * (alpha - state["prev"])
            state["prev"] = alpha
            if d != 0:
                m.rotate(d, about_point=m.get_center())
            pos = start + (end - start) * alpha + UP * height * 4 * alpha * (1 - alpha)
            m.move_to(pos)

        self.play(UpdateFromAlphaFunc(mob, upd, rate_func=rate_func),
                  *extra, run_time=run_time)

    def construct(self):
        self.camera.background_color = "#232338"

        # ---- nesneleri hazırla
        static_room = VGroup(build_backdrop(), build_sofa(),
                             build_table(TABLE_X, TABLE_W),
                             build_table(TABLE2_X, 2.4))
        bulldog, nose_pos = build_bulldog()
        static_room.add(bulldog)
        curtain = build_curtain()
        vase = build_vase()
        mouse, pen = build_mouse()
        cat, parts = build_cat()
        eyes, pupils = parts["eyes"], parts["pupils"]

        H2 = cat.height / 2
        cat_floor_y = FLOOR_Y + H2
        cat_sofa_y = SOFA_TOP + H2
        cat_table_y = TABLE_TOP + H2
        cat.move_to([-4.6, cat_floor_y, 0])

        veil = (Rectangle(width=80, height=50).set_fill(BLACK, 1).set_stroke(width=0))
        veil.set_z_index(100)

        self.add(static_room, curtain, mouse, pen, vase)
        self.add(veil)

        # =========================================================
        # 0:00 - 0:10  GİRİŞ
        # =========================================================
        # 0:00-0:01  ışıklar açılır, kedi görünür
        self.play(FadeOut(veil), FadeIn(cat), run_time=1.0)
        # 0:01-0:02  kuyruk sallanır
        self.play(Wiggle(parts["tail"], scale_value=1.0, rotation_angle=0.06 * TAU,
                         n_wiggles=4), run_time=1.0)
        # 0:02-0:02.5  lazer noktası belirir, gözler ona kayar
        laser = build_laser([-2.6, -3.15, 0])
        look = [p.animate.shift(RIGHT * 0.05 + DOWN * 0.03) for p in pupils]
        self.play(FadeIn(laser, scale=0.2), *look, run_time=0.5)
        # 0:02.5-0:04  gözler kısılır, kaşlar çatılır, bıyıklar titrer
        self.play(*[e.animate.stretch(0.35, 1) for e in eyes],
                  parts["brows"].animate.set_stroke(opacity=1),
                  Wiggle(parts["whiskers"], scale_value=1.0, rotation_angle=0.05 * TAU,
                         n_wiggles=6),
                  run_time=1.5)
        # 0:04-0:05  av pozisyonu (çömelme)
        self.play(cat.animate.stretch(0.8, 1, about_edge=DOWN), run_time=1.0)
        # 0:05-0:07  kalça sallama
        self.play(Wiggle(cat, scale_value=1.0, rotation_angle=0.04 * TAU,
                         n_wiggles=10), run_time=2.0)
        # 0:07-0:08  ünlem + nokta titrer
        exclam = build_exclam().move_to(parts["head"].get_top() + UP * 0.6)
        self.play(FadeIn(exclam, scale=0.3), run_time=0.4)
        self.play(Wiggle(laser, scale_value=1.3, rotation_angle=0, n_wiggles=4),
                  run_time=0.6)
        # 0:08-0:09.5  sinsice yaklaş
        self.play(cat.animate.shift(RIGHT * 0.5), FadeOut(exclam),
                  run_time=1.5, rate_func=linear)
        # 0:09.5-0:10  doğrul
        self.play(cat.animate.stretch(1 / 0.8, 1, about_edge=DOWN), run_time=0.5)

        # =========================================================
        # 0:10 - 0:20  GELİŞME
        # =========================================================
        # 0:10-0:11  koltuğa takla
        self.jump(cat, [SOFA_X, cat_sofa_y, 0], rot=-TAU, height=1.8, run_time=1.0,
                  extra=[laser.animate.move_to([SOFA_X, SOFA_TOP - 0.05, 0])])
        # 0:11-0:12  perdeye atla (kafa yukarı)
        self.jump(cat, [CURTAIN_X + 0.4, 0.3, 0], rot=PI / 2 + TAU, height=1.2, run_time=1.0,
                  extra=[laser.animate.move_to([CURTAIN_X + 0.3, 1.9, 0])])
        # 0:12-0:13  perdeye tırman
        self.play(cat.animate.shift(UP * 1.6),
                  laser.animate.move_to([CURTAIN_X + 0.3, 3.4, 0]),
                  run_time=1.0, rate_func=linear)
        # 0:13-0:14  perde sallanır
        self.play(Wiggle(curtain, scale_value=1.0, rotation_angle=0.015 * TAU, n_wiggles=6),
                  Wiggle(cat, scale_value=1.0, rotation_angle=0.03 * TAU, n_wiggles=6),
                  laser.animate.move_to([CURTAIN_X + 0.7, 3.4, 0]),
                  run_time=1.0)
        # 0:14-0:15  masaya devasa sıçrayış, nokta vazoya
        self.jump(cat, [2.0, cat_table_y, 0], rot=-PI / 2 - TAU, height=2.5, run_time=1.0,
                  extra=[laser.animate.move_to(vase[3].get_center())])
        # 0:15-0:15.7  vaz devrilir
        pivot = vase.get_corner(DR).copy()
        neck_up = vase[2].get_center().copy()
        self.play(Rotate(vase, angle=-PI / 3, about_point=pivot), run_time=0.7)
        # 0:15.7-0:16.5  kedi patisiyle vazı son anda kurtarır
        paw = styled(Ellipse(width=0.8, height=0.55), CAT_LIGHT, width=3)
        paw_start = parts["head"].get_center() + RIGHT * 0.45 + DOWN * 0.15
        paw.move_to(paw_start)
        arm = always_redraw(lambda: Line(parts["head"].get_center() + DOWN * 0.1,
                                         paw.get_center(), stroke_width=18, color=CAT))
        self.add(arm, paw)
        self.play(paw.animate.move_to(vase[2].get_center() + LEFT * 0.3), run_time=0.4)
        self.play(Rotate(vase, angle=PI / 3, about_point=pivot),
                  paw.animate.move_to(neck_up + LEFT * 0.3), run_time=0.4)
        # 0:16.5-0:17  pati geri çekilir
        self.play(paw.animate.move_to(paw_start), run_time=0.5)
        self.remove(arm, paw)
        # 0:17-0:18.5  nokta kedinin önüne süzülür ve durur
        dot_x = TABLE_X + 0.6
        self.play(laser.animate.move_to([dot_x, TABLE_TOP + 0.1, 0]), run_time=1.5)
        # 0:18.5-0:19  nokta titrer, kedi gözlerini kocaman açar
        self.play(Wiggle(laser, scale_value=1.3, rotation_angle=0, n_wiggles=4),
                  *[e.animate.stretch(1 / 0.35, 1) for e in eyes],
                  run_time=0.5)
        # 0:19-0:20  sıçrayış öncesi çömelme
        self.play(cat.animate.stretch(0.7, 1, about_edge=DOWN), run_time=1.0)

        # =========================================================
        # 0:20 - 0:26  ZİRVE
        # =========================================================
        # 0:20-0:20.4  yaylanma
        self.play(cat.animate.stretch(1 / 0.7, 1, about_edge=DOWN), run_time=0.4)
        # 0:20.4-0:22.8  ağır çekim dev sıçrayış
        self.jump(cat, [dot_x - 0.9, cat_table_y, 0], rot=0, height=2.6,
                  run_time=2.4, rate_func=smooth)
        # 0:22.8-0:23.3  patilerle yakala + zafer gülümsemesi
        paws = VGroup(*[
            styled(Ellipse(width=0.55, height=0.4), CAT_LIGHT, width=3).move_to([x, TABLE_TOP + 0.18, 0])
            for x in (dot_x - 0.2, dot_x + 0.22)
        ])
        self.play(FadeIn(paws, shift=DOWN * 0.4),
                  laser.animate.set_opacity(0),
                  parts["smile"].animate.set_stroke(opacity=1),
                  run_time=0.5)
        # 0:23.3-0:24.5  caka satar
        self.play(Wiggle(parts["tail"], scale_value=1.0, rotation_angle=0.06 * TAU,
                         n_wiggles=4), run_time=1.2)
        # 0:24.5-0:26  patiler yavaşça açılır... altı boş
        self.play(paws[0].animate.shift(LEFT * 0.5),
                  paws[1].animate.shift(RIGHT * 0.5),
                  parts["smile"].animate.set_stroke(opacity=0),
                  run_time=1.5)

        # =========================================================
        # 0:26 - 0:30  FİNAL
        # =========================================================
        # 0:26-0:28  kamera geri çekilir: güneş gözlüklü fare + horlayan buldog
        self.play(self.camera.frame.animate.scale(1.3).move_to([7.0, 0.4, 0]),
                  run_time=2.0)
        # 0:28-0:28.5  fare lazeri çevirip buldogun burnuna tutar
        tip_after = 2 * pen.get_center() - pen[1].get_center()
        beam = Line(tip_after, nose_pos, color=RED, stroke_width=3)
        nose_dot = build_laser(nose_pos)
        self.play(Rotate(pen, angle=PI), Create(beam), FadeIn(nose_dot), run_time=0.5)
        # 0:28.5-0:29.4  kedi içgüdülerine yenilir, buldoga fırlar
        self.jump(cat, [9.5, cat_floor_y, 0], rot=-TAU, height=2.4, run_time=0.9)
        # 0:29.4-0:30  ekran kararır
        self.play(FadeIn(veil), run_time=0.6)
