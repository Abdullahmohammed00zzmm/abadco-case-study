from stage import *

stop = "stop-further"
fuel = "fuel-gauge"
home = "sweets-home"
allin = "complex-one-stop"
maj = ["majlis-friends", "majlis-guests", "majlis-wedding"]
hot = ["hotel-home", "hotel-rest", "sweets-lahj"]
road = ["road-station", fuel, "road-start"]


def art(n):
    return "posters/" + n + ".webp"


def raw(n):
    return "layers/" + n + "/background.webp"


def layer(n, i):
    return "layers/" + n + "/" + ("footer" if not i else "headline-" + str(i)) + ".png"


def build(n, m, w, t, keys):
    if t >= keys[-1] + 10:
        card(m, w, w * 1.25, art(n))
        return
    card(m, w, w * 1.25, raw(n))
    for i, k in enumerate(keys):
        e = E(t, k, 10)
        if e:
            flat(
                m @ T(0.35 * (1 - e), 0, 0.012 * (i + 1) + 0.52 * (1 - e), 8 * (1 - e)),
                w,
                w * 1.25,
                layer(n, i + 1 if i < len(keys) - 1 else 0),
                mask=e,
            )


def dial(m, d, t, clock=False):
    m = m @ S(d / 6)
    disk(m, 6, 0.65, "314553")
    disk(m @ T(z=0.31), 5.86, 0.12, "889daa")
    disk(m @ T(z=0.4), 5.61, 0.12, "091c31", 0.07)
    ring(m @ T(z=0.45), 5.92, steel)
    ring(m @ T(z=0.46), 5.39, "536777", True)
    for j in range(60 if clock else 45):
        a = -6 * j if clock else 132 - j * 6
        big = j % 5 == 0
        m1 = m @ T(rz=a) @ T(y=2.39, z=0.49)
        box(
            m1,
            0.048 if not big else 0.082,
            0.12 if not big else 0.24,
            0.05,
            amber if (j <= 15 and clock or j <= 4 and not clock) else white,
            "box",
        )
    if clock:
        disk(m @ T(0, 3.19, 0, rx=90), 0.77, 0.38, steel)
        for x in range(-4, 5):
            box(
                m @ T(x * 0.075, 3.2, 0.31 - abs(x) * 0.024),
                0.036,
                0.32,
                0.07,
                ink,
                "box",
            )
        a = -90 * E(t, 13, 55)
        box(m @ T(rz=a) @ T(0, 2.12, 0.52), 0.19, 0.3, 0.1, amber)
        text(str(round(15 * E(t, 23, 34))), m @ T(y=0.23, z=0.57), 2.18, amber, thick=5)
        text("دقيقة", m @ T(y=-1.12, z=0.55), 0.59, white, t - 53)
    else:
        for i in range(2):
            g = m @ T(i * 2.15 - 1.16, -1.33, 0.55)
            box(g, 0.045, 0.34, 0.03, white, "box")
            for j in range(3 - i):
                box(g @ T(0.088, 0.15 - 0.15 * j), 0.21, 0.04, 0.03, white, "box")
        needle = m @ T(z=0.6, rz=126 - 252 * E(t, 3, 32))
        box(needle @ T(y=0.86), 0.114, 2.35, 0.09, amber)
        disk(m @ T(z=0.68), 0.52, 0.16)
        disk(m @ T(z=0.78), 0.32, 0.1, ink)


def opening(f):
    pull = E(f, 106, 62)
    re = E(f, 245, 23)
    a = pull * (1 - re)
    push = E(f, 267, 18)
    cam(
        f,
        x=-3.83 * push,
        y=-0.62 * push,
        z=20.9 - 2 * (1 - E(f, 0, 34)) - 1.05 * a - 16 * push,
        yaw=6 * sin(f * 0.022) - 12 * a,
        pitch=4 - 3 * a,
    )
    x = -3.55 - 1.61 * a + (0.85 * re)
    ground(x, 0, 7)
    if f < 269:
        b = E(f, 173, 36)
        y = -0.08 - 11 * b
        ground(3.7, 0, 5)
        glow(T(4, 0, -2), 10, 10, amber, 0.24)
        dial(T(3.74 + 0.92 * pull, y, -0.1, -13 + 8 * sin(f * 0.02), 5), 6.36, f, True)
        if b:
            m = T(5.24, 0, 0.4, -7)
            text("يوم كامل", m @ T(y=0.65), 1.31, amber, f - 196, 6.1, thick=7)
            text(
                "لفهم ما يحتاجه المشروع",
                m @ T(y=-0.93),
                0.47,
                white,
                f - 206,
                6.1,
                False,
            )
    w = 6.18 - 0.88 * a
    m = T(
        x,
        0.04,
        0,
        12 - 10 * E(f, 0, 64) - 54 * (1 - E(f, 0, 18)) + 13 * a,
        1,
        -4 + 4 * a,
    )
    if f < 110 or f >= 268:
        card(m, w, w * 1.25, art(stop))
    else:
        card(m, w, w * 1.25, raw(stop))
        for i, k in enumerate([112, 126, 140]):
            e = E(f, k, 28) * (1 - E(f, 245 + i * 3, 16))
            g = m @ T(
                (i + 1) * 1.32 * e, 0, 0.02 * (i + 1) + (i + 1) * 0.59 * e, -5 * e
            )
            if e:
                glass(g, w, w * 1.25, 0.24 * e)
            flat(g @ T(z=0.035), w, w * 1.25, layer(stop, [1, 2, 0][i]))


def draw(f):
    if f < 284:
        opening(f)
    elif 1673 <= f < 1981:
        study(f)
    elif 3402 <= f < 3726:
        gauge(f)
    elif 3726 <= f < 4333:
        gallery(f)
    else:
        story(f)


def sheet(i):
    return "direction/assets/study-pages/page-%02d.jpg" % i


def study(f):
    if f < 1789:
        t = f - 1673
        a = E(t, 40, 27)
        cam(f, x=-0.6 + 0.65 * a, z=19.8 + 1.3 * a, yaw=-9 + 12 * t / 116, pitch=4)
        ground(-4, 0, 5)
        for j in [2, 1]:
            m = T(-4 + j * (0.75 + 0.56 * a), -0.15, -1 * j, ry=-11 * j, rz=-8 * j)
            card(m, 4.45, 7.92, sheet(1 + j if j == 1 else 4))
        m = T(-3.4 - a, 0, 0, 10, 0, 4 - 4 * a)
        if t < 58:
            screen(m, 4.5, "field-station-night", 1673, 1731, 13, f)
        else:
            screen(m, 4.5, "field-sweets", 1731, 1789, 68, f)
        text("من الميدان", T(4.85, 1, -0.1, -9), 1.13, white, t, 7)
        text("إلى الدراسة", T(4.85, -0.47, 0, -9), 1.25, amber, t - 44, 7, thick=4)
        return
    t = f - 1789
    q = E(t, 24, 68)
    b = E(f, 1931, 32)
    cam(
        f,
        warm=E(t, 11, 28),
        yaw=-14 * (1 - E(t, 0, 36)),
        pitch=7 * (1 - E(t, 0, 32)),
        z=21.9 - 1.13 * E(t, 28, 74),
    )
    m = T(-0.54 * (1 - q) - 12 * b, 0.08, -0.1, -4 * (1 - q) - 84 * b, 0, 4 * (1 - q))
    ground(-2 * (1 - q) - 12 * b, 0, 8)
    w = 6.32
    h = 8.94
    for i, n in enumerate([1, 4, 5, 6, 9, 8]):
        x = -1 if i % 2 else 1
        a = E(t, 3 + i * 4, 66)
        g = m @ T(
            x * (4.4 + i * 0.53) * a,
            -0.37 * (1 - a),
            -2.8 + i * 0.35,
            -20 * x * a,
            0,
            -x * (9 - i) * a,
        )
        card(g, w * 0.82, h * 0.82, sheet(n), white, 0.038)
    box(m @ T(z=-0.27), w + 0.05, h + 0.05, 0.49, ink, "box")
    for i in range(9):
        box(
            m @ T(z=-0.42 + 0.046 * i),
            w,
            h,
            0.042,
            "fcf7ed" if i % 3 else "c8bcb0",
            "box",
        )
    flat(m, w, h, sheet(2))
    for j, (i, k) in enumerate([(6, 87), (5, 66), (4, 45), (1, 25)]):
        a = E(t, k, 18)
        if a >= 1:
            continue
        g = m @ T(-w / 2, 0, 0.025 + j * 0.035, ry=-173 * a) @ T(w / 2)
        flat(g, w, h, sheet(i), curl=0.78 * sin(a * pi))
    if b:
        text(
            "الإعلانات",
            T(5 - 5 * b, 0, 1, ry=70 * (1 - b)),
            1.99,
            ink,
            f - 1943,
            13,
            thick=3,
        )


def gauge(f):
    t = f - 3402
    if f < 3487:
        cam(f, z=14 + 8 * E(t, 0, 71), yaw=-15 + 24 * t / 85, pitch=8)
        glow(T(0, 0, -3), 19, 15, amber, 0.32)
        dial(T(-3.04, 0.03, 0, 12), 7.7, t, False)
        text("أصغر التفاصيل", T(3.66, 0.77, 0.4, -10), 0.75, white, t, 6.72)
        text("وراءها قرار", T(3.8, -0.65, 0.5, -10), 1.08, amber, t - 36, 7.1, thick=4)
        return
    a = E(f, 3527, 21) * (1 - E(f, 3600, 24))
    b = E(f, 3615, 20)
    c = E(f, 3706, 9)
    cam(f, x=0, z=21.4 - 1.2 * a, yaw=6 * sin((f - 3487) * 0.026), pitch=2)
    x = -0.1 - 3.95 * b - 3.91 * a
    ground(x, 0, 7)
    m = T(x + 0.6 * a, 0 + 2.16 * a, 0.05, -7 + 14 * b, 0, -2 + 2 * a)
    w = 7.05 + 4.88 * a
    if f < 3510:
        build(fuel, m, w, f - 3487, [0, 8])
    else:
        card(m, w, w * 1.25, art(fuel))
    for i, (u, v) in enumerate([(0.271, 0.626), (0.516, 0.752)]):
        k = E(f, 3532 + 33 * i, 10) * (1 - E(f, 3599, 10))
        if k:
            g = m @ T(w * (u - 0.5), w * 1.25 * (0.5 - v), 0.22)
            ring(g, k * (1.24 + i * 0.4), white, True)
            glow(g, 2.6, 2.6, amber, k * 0.27)
    if f >= 3532 and f < 3617:
        text(
            "الخط الأحمر",
            T(5.72, 1, 0.5, -9),
            0.74,
            amber,
            f - 3543,
            6.1,
            opacity=1 - E(f, 3594, 7),
        )
        text(
            "لمبة الوقود",
            T(5.72, -0.43, 0.5, -9),
            0.74,
            white,
            f - 3565,
            6.1,
            opacity=1 - E(f, 3594, 7),
        )
    if b:
        g = T(12 - 7.93 * b + 10 * c, 0, -0.22, -15 + 10 * b)
        dial(g, 5.95, f - 3617)
        text("لو الخزان ممتلئ", g @ T(y=3.82), 0.73, ice, f - 3617, 7)
        text("هل يبقى نفس التأثير؟", g @ T(y=-3.86), 0.72, white, f - 3656, 7.8)
    if c:
        text("لا", T(4.2, 0, 1), 2.92, amber, f - 3707, thick=8)


def arc(names, offset, w=5.72, theta=0.47, y=0.26, z=0, fold=0, exitSide=0):
    # Cylindrical spacing is tied to the artwork width.
    for j, n in enumerate(names):
        a = (j - offset) * theta
        if abs(a) > 1.66:
            continue
        r = (w + 0.55) / theta
        x = sin(a) * r + (j - 1) * exitSide * 13
        depth = z + (cos(a) - 1) * r - abs(j - 1) * exitSide * 5
        g = T(x, y, depth, -a * 49 + fold, 0, 0)
        ground(x, depth, w, y - w * 0.625 - 0.38)
        card(g, w, w * 1.25, art(n), brass)


def gallery(f):
    if f < 3900:
        t = f - 3726
        cam(
            f,
            z=16 + 6 * E(t, 43, 53),
            yaw=-13 + 21 * E(t, 51, 116),
            pitch=-4 + 10 * E(t, 0, 140),
        )
        arc(
            [maj[2], hot[0], hot[1], hot[2], road[0], stop, road[2], maj[1], home],
            1 + 2.4 * E(t, 0, 75) + 2.6 * E(t, 73, 94),
            5.74,
            0.47,
            0.14,
        )
    elif f < 4093:
        t = f - 3900
        a = E(t, 0, 44)
        cam(
            f,
            z=21.3 + 1.1 * (1 - a),
            yaw=-17 * (1 - a) + 3 * sin(t * 0.025),
            pitch=3 * (1 - a),
        )
        x = -2.15 * (1 - E(t, 90, 33))
        for i in [-1, 1]:
            if a < 1:
                card(T(i * (6 + 10 * a), 0.25, -2, -i * 27), 5.65, 7.06, art(hot[i]))
        ground(x, 0, 7)
        m = T(x, 0, 0, 28 * (1 - a), 0, -3 * (1 - a))
        build(allin, m, 7.03, f, [4013, 4057, 4067, 4080])
        if t < 119:
            for i, s in enumerate(["كل الخدمات", "في عبارة واحدة"]):
                text(
                    s,
                    T(5.05, 1 - i * 1.42, 0.18, -10),
                    0.87,
                    [white, amber][i],
                    t - 32 - i * 16,
                    6.8,
                    opacity=1 - E(t, 83, 12),
                )
    else:
        i = min(3, (f - 4093) // 60)
        t = (f - 4093) % 60
        a = E(t, 0, 15)
        pull = E(t, 30, 29) if i == 3 else 0
        cam(
            f,
            z=21.6 + 0.85 * sin(t * 0.07) - 5.08 * pull,
            yaw=(-1) ** i * (15 - 19 * a + 4 * sin(t * 0.071)),
            pitch=6 - 8 * E(t, 0, 59),
        )
        arc(
            [maj, hot, road, [stop, allin, home]][i],
            1 + (-1) ** i * (0.81 * (1 - a) - 0.09 * sin(pi * t / 60)),
            5.43,
            0.49,
            0.05,
            fold=52 * (1 - a) * (-1) ** i,
            exitSide=pull,
        )


def pin(g, c=amber):
    ring(g, 1, c)
    ring(g, 0.92, c)
    ring(g, 0.84, c)
    ring(g, 0.76, c)
    box(g @ T(y=-0.51), 0.67, 0.92, 0.32, c, "cone")


def sofa(m, c="ce6333"):
    for j in [-1, 1]:
        for i in [-1, 1]:
            box(m @ T(0.72 * i, 0.15, 0.34 * j), 0.12, 0.25, 0.13, brass)
        box(m @ T(j * 0.85, 0.58, 0.04), 0.32, 0.59, 0.99, c, "soft")
        box(m @ T(j * 0.34, 0.57, 0.04), 0.664, 0.18, 0.88, "f7bf84", "soft")
        box(m @ T(j * 0.37, 0.92, -0.36, rx=-8), 0.72, 0.75, 0.29, c, "soft")
    box(m @ T(y=0.35), 1.84, 0.26, 0.99, c, "soft")


def pump(m):
    box(m @ T(y=0.77), 1, 1.54, 0.68, amber, "soft")
    box(m @ T(y=0.11), 1.23, 0.22, 0.8, ink)
    box(m @ T(y=1.09, z=0.34), 0.79, 0.54, 0.06, ink)
    box(m @ T(y=1.1, z=0.38), 0.62, 0.31, 0.05, ice)
    box(m @ T(y=0.57, z=0.35), 0.42, 0.07, 0.04, white)
    ring(m @ T(x=0.65, y=0.47), 0.55, ink)
    for x in [0.43, 0.88]:
        box(m @ T(x, 0.79, 0.04), 0.08, 0.73, 0.08, ink)
    box(m @ T(0.77, 1.24, 0.04, rz=-55), 0.11, 0.41, 0.16, ink)


def service(i, g):
    if i == 0:
        pump(g)
    if i == 1:
        box(g @ T(y=0.32), 1.85, 0.28, 1.56, brass)
        box(g @ T(y=0.56), 1.81, 0.28, 1.54, white, "soft")
        box(g @ T(0, 0.73, 0.33), 1.83, 0.18, 0.93, "367982", "soft")
        box(g @ T(0, 0.75, -0.78), 1.94, 1.31, 0.13, ink)
        for j in [-1, 1]:
            box(g @ T(j * 0.426, 0.87, -0.43, rx=18), 0.77, 0.27, 0.51, white, "soft")
    if i == 2:
        sofa(g)
    if i == 3:
        disk(g @ T(y=0.15, rx=90), 1.99, 0.18, brass)
        box(g @ T(y=0.23), 1.69, 1.74, 1.69, steel, "dome", 0.96)
        disk(g @ T(y=0.21, rx=90), 1.87, 0.28, ink)
        box(g @ T(y=1.19), 0.26, 0.26, 0.26, brass, "ball", 0.9)
    if i == 4:
        box(g @ T(y=0.7), 1.72, 1.38, 1, white)
        box(g @ T(y=0.63, z=0.51), 1.51, 1.06, 0.03, dark)
        for k in range(-3, 4):
            c = amber if k % 2 else white
            box(g @ T(0.27 * k, 1.4, 0.53, rx=21), 0.27, 0.1, 0.89, c)
            box(g @ T(0.27 * k, 1.19, 0.91), 0.27, 0.29, 0.13, c, "soft")
        box(g @ T(0.26, 0.58, 0.56), 0.056, 1.1, 0.053, brass)


def services(f):
    t = f - 284
    a = E(f, 359, 48)
    b = E(f, 522, 59)
    cam(f, True, z=20.2 + 2.5 * a, yaw=-13 + 21 * E(t, 0, 334), pitch=3 + 7 * a)
    x = -4.1 + 4.1 * a
    ground(x, -1, 6)
    m = T(x, 1.57 * a, -3.5 * a, 12 - 13 * a)
    if f < 398:
        screen(m, 4.42, "field-station-day", 284, 398, 138, f)
    elif b < 1:
        card(m @ T(y=b * 9), 4.43, 5.54, raw(allin))
    if not a:
        text("مجمع عبادكو", T(3.73, 0.85, 0, -9), 1.29, ink, t - 8, 8)
        text("لحج", T(3.76, -1.03, 0, -9), 1.66, amber, t - 41, 5, thick=6)
        pin(T(1.17, -0.83, 0.05, -12) @ S(0.85), ink)
    if a:
        for i, k in enumerate([371, 402, 433, 464, 495]):
            r = pop(f, k)
            if not r:
                continue
            x = (2 - i) * (3.58 + 0.23 * b)
            z = 2.65 - abs(i - 2) * 0.65
            g = T(x, -2.7, z, ry=-x * 4 + 14 * sin(0.025 * (f - k)))
            ground(x, z, 2.7, -2.93)
            disk(g @ T(y=-0.09, rx=90), 2.65, 0.18, ink)
            ring(g @ T(rx=90), 2.57, brass)
            service(i, g @ S(r * 1.13))
            text(
                ["وقود", "فندق", "مجالس", "مطعم", "محلات"][i],
                T(x, -3.69, z),
                0.53,
                ink,
                f - k,
                2.7,
            )
            if b:
                u = pop(f, 548 + 14 * i)
                if u:
                    o = T(x, 1.26 + abs(i - 2) * 0.54, z - 0.32)
                    box(o @ T(y=0.48), 0.48 * u, 0.48 * u, 0.48 * u, ink, "ball")
                    box(o, 0.85 * u, 0.5 * u, 0.45 * u, ink, "soft")
                    text(
                        ["تزوّد", "راحة", "لقاء", "استثمار", "تسوّق"][i],
                        o @ T(y=1.32),
                        0.53,
                        ink,
                        f - 548 - 14 * i,
                        2.6,
                    )


def auto(m, c):
    shadow(m @ T(y=0.013, rx=-90), 4.35, 2.25, 0.89)
    box(m @ T(y=0.53), 2.67, 0.58, 1.26, c, "soft")
    box(m @ T(0.14, 0.89), 1.66, 0.67, 1.13, "17354a", "soft", 0.72)
    box(m @ T(0.16, 1.22), 1.42, 0.11, 1.13, c, "soft")
    for j in [-1, 1]:
        box(m @ T(0.17, 0.97, 0.56 * j), 0.085, 0.49, 0.042, c)
        box(m @ T(-0.65, 0.8, j * 0.66), 0.18, 0.11, 0.21, c, "soft")
        for i in [-1, 1]:
            box(
                m @ T(i * 1.325, 0.59, j * 0.39),
                0.06,
                0.16,
                0.32,
                white if i < 0 else "e23c1c",
                "soft",
            )
            w = m @ T(i * 0.85, 0.348, j * 0.592)
            box(w, 0.72, 0.72, 0.72, "0c1522", "tire", 0.16)
            disk(w, 0.48, 0.28, steel)
            disk(w, 0.3, 0.31, dark)
            disk(w, 0.14, 0.33, brass)
    box(m @ T(-1.34, 0.4), 0.05, 0.19, 0.58, ink)


def station(m):
    shadow(m @ T(y=0.01, rx=-90), 7, 4.5, 0.72)
    box(m @ T(y=0.13), 4.6, 0.26, 2.47, white)
    for x in [-1.67, 1.67]:
        box(m @ T(x, 1.06, -0.5), 0.2, 2, 0.24, white)
        pump(m @ T(x * 0.58, 0.26, 0.29) @ S(0.71))
    box(m @ T(y=2), 4.92, 0.34, 2.65, "144363")
    box(m @ T(y=2.19), 4.96, 0.11, 2.68, amber)
    for j in [-1, 1]:
        box(m @ T(j * 1.1, 1.81, 0.58), 1.24, 0.071, 0.13, ice)
    box(m @ T(-2.8, 1.36, 0), 0.22, 2.65, 0.22, steel)
    box(m @ T(-2.8, 2.52, 0), 1.18, 1.68, 0.18, white)
    flat(m @ T(-2.8, 2.52, 0.1), 1.02, 1.46, "brand/abadco-logo.png")


def house(m):
    shadow(m @ T(y=0.01, rx=-90), 4.6, 3.78, 0.68)
    box(m @ T(y=0.8), 2.16, 1.6, 1.9, white)
    for i in [-1, 1]:
        box(m @ T(i * 0.59, 1.89, 0, rz=-i * 31), 1.47, 0.17, 2.3, "c45728")
        box(m @ T(i * 0.67, 0.93, 0.96), 0.42, 0.55, 0.044, "204962")
    box(m @ T(y=1.52, rz=45), 1.47, 1.47, 1.82, white)
    box(m @ T(y=0.51, z=0.96), 0.56, 1.01, 0.05, brass)
    for x in [1.5, -1.6]:
        box(m @ T(x, 0.52, -0.4), 0.17, 1, 0.18, brass)
        box(m @ T(x, 1.36, -0.4), 0.94, 1.84, 0.96, "34796e", "ball")


def route(m, x, z, x1, z1, a, c, width=0.09):
    length = math.hypot(x1 - x, z1 - z) * a
    angle = -math.degrees(math.atan2(z1 - z, x1 - x))
    box(m @ T(x, 0.04, z, angle) @ T(length / 2), length, 0.035, width, c, "box")


def board(f):
    n = max(
        i
        for i, k in enumerate(
            [654, 742, 878, 921, 1000, 1081, 1148, 1273, 1331, 1407, 1490, 1604]
        )
        if f >= k
    )
    t = f - [654, 742, 878, 921, 1000, 1081, 1148, 1273, 1331, 1407, 1490, 1604][n]
    a = E(t, 0, [84, 136, 43, 79, 81, 67, 101, 58, 76, 83, 114, 69][n])
    multi = n >= 7
    near = n in [1, 2]
    if near:
        cam(
            f,
            True,
            x=(4 - 6 * a if n == 1 else -2 - a),
            y=-0.42,
            z=12.8 + 1.2 * a,
            yaw=-19 + 24 * a,
            pitch=13 + 3 * a,
        )
    else:
        cam(
            f,
            not multi,
            z=(22 + 2 * a if n == 11 else 23.4 if multi else 22.7),
            yaw=-14 + 18 * a if n == 0 else 10 * sin(0.014 * f),
            pitch=(
                38 + 11 * a if n == 11 else 37 if multi else 29 + 5 * sin(0.018 * f)
            ),
        )
    m = T(y=-1.09 if not multi else -0.66)
    shadow(m @ T(y=-0.76, rx=-90), 25, 15, 0.82)
    box(m @ T(y=-0.37), 17.1, 0.65, 9.6, "1a4556" if multi else "e4ba86")
    box(m @ T(y=-0.07), 17.15, 0.12, 9.63, dark if multi else "f3dcad")
    lanes = [-2.89, 0, 2.9] if multi else [2.08]
    for z in lanes:
        box(m @ T(y=0.005, z=z), 17, 0.04, 1.84 if multi else 2.49, "243847", "box")
        for j in range(-7, 8):
            box(m @ T(j * 1.14, 0.032, z), 0.56, 0.01, 0.053, "bcd0c8", "box")
        for j in [-1, 1]:
            box(
                m @ T(0, 0.035, z + j * (0.85 if multi else 1.13)),
                16.97,
                0.01,
                0.034,
                white,
                "box",
            )
    if not multi:
        for k in range(-8, 9):
            box(
                m @ T(k * 0.98, 0.068, 0.73),
                0.96,
                0.124,
                0.15,
                white if k % 2 else ink,
                "box",
            )
        for j in (-1, 1):
            post = m @ T(j * 7.75, 0, -1.23)
            shadow(post @ T(rx=-90), 1.3, 1.4)
            box(post @ T(y=1.56), 0.072, 3.12, 0.072, dark)
            box(post @ T(y=3.12, z=0.45), 0.082, 0.08, 1, dark)
            box(post @ T(y=3.08, z=1.02), 0.245, 0.124, 0.59, steel)
            glow(post @ T(y=3, z=1.24), 0.77, 0.77, white, 0.9)
        station(m @ T(-2.43, 0, -0.88) @ S(1.14))
        if n not in (5, 6) and not near:
            pin(m @ T(-2.35, 3.89, -0.84) @ S(max(0.001, pop(f, 713)) if n == 0 else 1))
        if n == 0:
            x = 7 - 14 * a
            route(m, 7, 2.08, -7, 2.08, a, amber, 0.16)
            screen(
                m @ T(4.35, 2.5, -1.72, -14),
                2.72,
                "field-station-day",
                654,
                742,
                154,
                f,
            )
        elif n == 1:
            x = 7 - 11 * a
        elif n == 2:
            x = -4 - 0.89 * (1 - (1 - a) ** 3)
        elif n == 3:
            x = 7 - 5 * a
        elif n == 4:
            x = -4 + 10.9 * a
        elif n == 5:
            x = 6 - 13 * a
        else:
            u = E(t, 29, 61)
            x = 5.15 - 6.5 * u
            if t > 17:
                house(m @ T(5.33, 0, -2.41, -16) @ S(pop(t, 17)))
            route(m, 5.15, 0.32, -1.35, 0.32, u, amber, 0.15)
        auto(
            m @ T(x, 0.06, 0.32 if n == 6 else 2.08, 180 if n == 4 else 0) @ S(0.72),
            amber,
        )
        if not near and n != 6:
            for i, s in enumerate(["عدن", "لحج"]):
                text(s, m @ T(6.71 - 13.42 * i, 0.08, 4, rx=-90), 0.81, ink)
        if n in (3, 4, 5, 6):
            g = T(4.03, 2.8 if n != 6 else 3.91, 0, -7, rx=-19)
            text(
                [
                    "بداية الرحلة",
                    "قريب من وجهته",
                    "لماذا يتوقّف؟",
                    "كيف نجذب أهل المنطقة؟",
                ][n - 3],
                g,
                0.89,
                ink,
                t,
                8.8,
            )
        if n == 5:
            text("؟", m @ T(-2.26, 3.94, -0.7), 2.41, ink, t, thick=9)
    else:
        station(m @ T(-4.2, 0.04, -1.32) @ S(0.74))
        house(m @ T(6.52, 0.03, 2.92) @ S(0.68))
        for i, (z, k, c, s) in enumerate(
            zip(
                lanes,
                [1331, 1407, 1490],
                [ice, amber, white],
                ["العابر", "المتوقّف", "القاصد"],
            )
        ):
            u = E(f, k, [70, 60, 96][i])
            start = 7 if i != 2 else 4.82
            end = [-7.34, -3.14, -4.91][i]
            zz = z + [-0.1, -0.89, -2.46][i] * E(u, 0.66, 0.34)
            xx = start + (end - start) * u
            route(
                m, start, z, end + 0.33 * (start - end), z, min(u / 0.67, 1), c, 0.135
            )
            if u > 0.67:
                route(m, end + 0.33 * (start - end), z, xx, zz, 1, c, 0.135)
            if f >= k:
                auto(
                    m
                    @ T(xx, 0.08, zz, -35 * E(u, 0.66, 0.26) if i == 2 else 0)
                    @ S(0.64),
                    c,
                )
            text(s, m @ T(1.6, 0.11, z - 1.29, rx=-82), 0.73, c, f - 1273 - 8 * i, 2.74)
        if f >= 1465:
            text("توقّف", m @ T(-4.3, 3.08, -1.18), 0.71, white, f - 1465)


def story(f):
    if f < 654:
        services(f)
    elif f < 1673:
        board(f)
    else:
        later(f)


def restaurant(f):
    t = f - 1981
    i = sum(f >= k for k in [2038, 2102, 2158, 2200, 2255, 2310])
    cam(
        f,
        z=20 + 1.74 * E(t, 0, 36) - 0.95 * E(f, 2200, 160),
        yaw=-15 + 22 * E(t, 0, 350),
        pitch=2 + 2 * sin(t * 0.022),
    )
    x = -4.1 + 1.5 * (1 - E(t, 0, 22))
    m = T(x, 0, 0, 19 - 19 * E(t, 0, 205))
    ground(x, 0, 6)
    for j in [-1, 1]:
        g = m @ T(2.73 * j, 0, -0.4, -j * 19)
        box(g, 0.88, 8.77, 0.21, ink)
        for k in range(-3, 4):
            box(g @ T(y=k * 1.22, z=0.13), 0.4, 0.13, 0.032, steel, "soft")
    start = [1981, 2038, 2102, 2158, 2200, 2255, 2310][i]
    u = f - start
    screen(
        m,
        4.78,
        "restaurant-ad",
        start,
        [2038, 2102, 2158, 2200, 2255, 2310, 2365][i],
        [0, 286, 335, 367, 412, 464, 546][i],
        f,
    )
    g = T(3.92, 0.04, 0, -12 + 6 * sin(0.03 * t))
    if i < 2:
        text("إعلان المطعم", g @ T(y=2.41), 1.01, white, t, 7)
        service(3, g @ T(0, -1.18 - 9 * E(f, 2038, 26), 0) @ S(1.88))
        text("لمن؟", g @ T(y=-0.2), 1.83, amber, f - 2055, 6, thick=6)
    elif i == 2:
        g = g @ T(y=5 * (1 - pop(u, 0, 15)), rz=-4)
        for j in [-1, 1]:
            box(g @ T(j * 2.39, 2.79), 0.042, 5, 0.038, steel)
        box(g, 7.54, 2.93, 0.4, amber)
        for j in [-1, 1]:
            disk(g @ T(j * 2.39, 1.11, 0.22), 0.19, 0.072, steel)
        text("للإيجار", g @ T(z=0.26), 1.39, ink, u + 8, 6.5)
    else:
        if i == 3:
            ring(g @ T(-0.91, 1.11), 1.45, brass)
            box(g @ T(0.8, 1.11), 2.33, 0.18, 0.14, brass)
            for j in [1.28, 1.77]:
                box(g @ T(j, 0.93), 0.19, 0.5, 0.16, brass)
        else:
            text(["٠١", "٠٢", "٠٣"][i - 4], g @ T(y=1.66), 1.65, ice, u, thick=3)
        text(
            ["أصحاب المطاعم", "مطعم من طابقين", "مساحة داخلية", "إطلالة على"][i - 3],
            g @ T(y=-0.21),
            0.91,
            white,
            u,
            7.39,
        )
        text(
            ["والمستثمرون", "مدخل المشروع", "طابق علوي", "الخط العام"][i - 3],
            g @ T(y=-1.56),
            0.9,
            amber,
            u - 5,
            7.32,
        )


def councils(f):
    t = f - 2365
    if f < 2653:
        a = E(f, 2462, 27) * (1 - E(f, 2529, 26))
        b = E(f, 2533, 22)
        cam(
            f,
            True,
            x=-4 * a,
            z=21.9 - 8 * a + 1.32 * b,
            yaw=13 * sin(t * 0.022),
            pitch=4 + 3 * sin(t * 0.024),
        )
        for i, n in enumerate(maj[:2]):
            x = 4.33 * (i * 2 - 1) + i * a * 7
            ground(x, 0, 6)
            m = T(x, -0.26, 0, -x * 3, 0, 2 - 4 * i)
            card(m, 5.14, 6.43, raw(n), brass)
            text(
                ["مجلس صاحبك", "جلسة خاصة"][i],
                T(x, 3.69, 0.11),
                0.79,
                ink,
                t - 6 * i,
                6.9,
                opacity=1 - E(a, 0, 0.23),
            )
        if f < 2504:
            g = T(-4.1, -2.11 - 6 * E(f, 2462, 16), 1.02, 12, rz=-6)
            q = pop(f, 2411)
            if q:
                box(g, 4.26 * q, 1.35 * q, 0.22, amber)
                text("مجانًا", g @ T(z=0.13), 0.87, ink, f - 2412)
        if b:
            text(
                "؟",
                T(0, 0.94, 2, ry=22 * sin(t * 0.03)),
                3.2,
                ink,
                f - 2533,
                3.1,
                thick=9,
            )
            g = T(0, -2.68, 2)
            box(g, 6.25 * b, 1.37, 0.22, ink)
            text("لماذا يدفع؟", g @ T(z=0.16), 0.83, white, f - 2540)
        return
    t = f - 2653
    if f < 2750 or f >= 3001:
        rawOnly = f < 2750
        u = t if rawOnly else f - 3001
        cam(
            f,
            True,
            z=(26 - 4.53 * E(t, 0, 65) if rawOnly else 16 + 6 * E(u, 0, 26)),
            yaw=12 - 17 * E(u, 0, 78),
            pitch=3,
        )
        for i in range(3):
            x = (1 - i) * 5.9
            a = E(u, 9 * i, 36) if rawOnly else 1
            m = T(
                x,
                0.52 - 6 * (1 - a),
                -0.92 * abs(i - 1) - 4 * (1 - a),
                -3.6 * x + 41 * (1 - a),
            )
            ground(x, -0.92 * abs(i - 1), 5.66, -3.34)
            card(m, 5.42, 6.775, raw(maj[i]) if rawOnly else art(maj[i]), brass)
            text(
                (
                    ["الأصدقاء", "الضيوف", "المناسبة"]
                    if rawOnly
                    else ["نفس المجلس", "ثلاث مناسبات", "ثلاث رسائل"]
                )[i],
                T(x, -3.96, 0),
                0.61,
                ink,
                u - 10 - i * (12 if rawOnly else 27),
                5.21,
            )
    else:
        i = 0 if f < 2843 else 1 if f < 2910 else 2
        u = f - [2750, 2843, 2910][i]
        a = E(u, 0, 19 if i != 2 else 30)
        cam(
            f,
            True,
            z=21.82 - (7 if i == 2 else 2.5) * (1 - a),
            x=(1.16 if i == 2 else 0) * (1 - a),
            yaw=13 - 16 * E(u, 0, 62),
            pitch=2,
        )
        for j in [-1, 1]:
            x = j * (6.1 + 2.93 * a)
            card(
                T(x, 0.1, -2.7 - 4 * a, -j * 41),
                4.75,
                5.94,
                raw(maj[(i + j) % 3]),
                brass,
            )
        g = T(0, 0, 0.1, 13 * (1 - a), 0, 2 - 2 * a)
        ground(0, 0, 7)
        build(maj[i], g, 7.2, u, [[12, 30], [8, 23], [22, 43]][i])
        if i == 1 and u < 13:
            card(T(-12 * E(u, 0, 13), 0, 4, ry=75 * E(u, 0, 13)), 7, 8.75, art(maj[0]))


def sweets(f):
    t = f - 3095
    if f < 3186:
        cam(
            f,
            True,
            z=22 - 2 * E(t, 0, 88),
            yaw=-14 + 21 * E(t, 0, 90),
            pitch=12 + 8 * E(t, 0, 80),
        )
        m = T(-3.93, -1.5, 0, ry=-18 + t * 0.43)
        shadow(m @ T(y=-0.7, rx=-90), 9.4, 8, 0.69)
        box(m, 5.3, 1.42, 4.25, "912c28")
        box(m @ T(y=0.74), 5.2, 0.15, 4.15, brass)
        for i in range(5):
            for j in range(4):
                k = m @ T(i - 2, 0.94, j - 1.5, ry=45)
                box(k, 0.67, 0.34, 0.67, "eca749" if (i + j) % 2 else "d58132", "soft")
                box(k @ T(y=0.21), 0.22, 0.1, 0.28, "829345", "ball")
        a = E(t, 13, 40)
        lid = m @ T(0, 1.25, -2.12, rx=-96 * a) @ T(z=2.12)
        box(lid, 5.42, 0.55, 4.3, "ac3827")
        box(lid @ T(y=0.28), 5.35, 0.05, 0.29, brass)
        box(lid @ T(y=0.28), 0.31, 0.05, 4.3, brass)
        text("ما علاقة الحلويات", T(3.73, 1.01, 0, -10, -20), 0.83, ink, t, 7.8)
        text("بالسفر؟", T(3.73, -0.58, 0, -10, -20), 1.36, amber, t - 34, 7.36, thick=5)
        auto(T(6 - 4.7 * E(t, 4, 77), -2.72, 1.7, 12) @ S(0.74), ink)
    else:
        a = E(f, 3186, 111) * (1 - E(f, 3329, 25))
        b = E(f, 3290, 17) * (1 - E(f, 3330, 14))
        cam(
            f,
            True,
            z=20.96 - 7.46 * a,
            x=0.12 * b,
            y=-1.13 * a,
            yaw=-8 + 12 * E(t, 88, 167),
        )
        m = T(-3.12 * b, 0, 0, -4 + 6 * a)
        ground(-1.9 * b, 0, 7)
        build(home, m, 6.85, f, [3343, 3358])
        if b:
            g = T(2.96, -1.1, 1.08, -8)
            box(g, 4.9 * b, 1.28, 0.21, ink)
            text(
                "إيش جبت لي معك؟", g @ T(z=0.14), 0.46, white, f - 3299, 4.53, opacity=b
            )


def later(f):
    if f < 2365:
        restaurant(f)
    elif f < 3095:
        councils(f)
    elif f < 3402:
        sweets(f)
    else:
        outro(f)


def outro(f):
    if f < 4476:
        t = f - 4333
        a = E(t, 49, 26)
        b = E(t, 107, 28)
        cam(f, True, z=21.48, yaw=8 - 14 * E(t, 0, 120), pitch=4)
        x = -3.84 - 0.08 * a
        ground(x, 0, 6)
        m = T(x, 0, 0, 13 - 9 * b, 0, 3)
        if t < 50:
            card(m, 6.39, 7.99, art(stop))
            dial(T(3.72, 0, -0.32, -18 + 12 * E(t, 0, 49)), 6.22, 75, True)
        else:
            card(m, 6.25, 7.81, raw(stop))
            for i, k in enumerate([0, 1, 2]):
                d = (1 - b) * a
                g = m @ T(
                    (i + 1) * 0.52 * d,
                    0.23 * d * i,
                    (i + 1) * (0.61 * d + 0.022),
                    -7 * d,
                )
                if d:
                    glass(g, 6.25, 7.81, 0.16 * d)
                flat(g @ T(z=0.035), 6.25, 7.81, layer(stop, [1, 2, 0][i]))
                text(
                    ["فهم المشروع", "اختيار الرسالة", "ثم التصميم"][i],
                    T(4.91, 1.62 - 1.62 * i, 0.56, -7),
                    0.94 if i < 2 else 1.13,
                    amber if i == 2 else ink,
                    f - [4390, 4417, 4444][i],
                    6.68,
                    thick=4 if i == 2 else 0,
                )
        return
    end = f >= 4940
    f = min(f, 5049)
    t = f - 4476
    a = E(f, 4926, 58)
    cam(
        f,
        z=22 - 1 * E(t, 0, 84),
        yaw=9 * (1 - E(t, 0, 117)),
        pitch=3 * (1 - E(t, 0, 94)),
    )
    name = "عبدالله الوحيشي"
    if f < 4804 or end:
        m = T(-4.73, 0, -0.22, 10 * (1 - a) + 58 * (1 - E(t, 0, 23)), 0, 2 * (1 - a))
        ground(-4.73, -0.22, 7.3, -4.11)
        box(m @ T(z=-0.27), 7.61, 7.61, 0.31, brass, "edge", 0.73)
        card(m, 7.34, 7.34, "brand/abdullah-portrait.webp", ink)
        g = T(4.12, 0, 0.04, -6 * (1 - a))
        text(name, g @ T(y=2.79 if end else 2.17), 1.02, white, t - 17, 8.58)
        if f < 4587 or end:
            if end:
                text("واتساب", g @ T(y=1.53), 0.52, ice, f - 4940)
                text("967 772 975 212", g @ T(0.24, 0.56), 0.8, amber, f - 4947, 8.82)
                if f >= 4957:
                    left = (
                        0.24
                        - lettering("967 772 975 212", True).width * 0.4 / 180
                        - 0.235
                    )
                    for a0 in [0, 90]:
                        box(
                            g @ T(left, 0.56, 0.01, rz=a0),
                            0.35,
                            0.074,
                            0.024,
                            amber,
                            "box",
                        )
                q = pop(f, 4972, 27)
                if q:
                    card(
                        g @ T(y=-2.07, ry=-56 * (1 - q)),
                        3.74 * q,
                        3.74 * q,
                        "brand/abdullah-whatsapp-qr.png",
                        white,
                    )
            else:
                text(
                    "طالب تسويق رقمي ومصمم",
                    g @ T(y=0.14),
                    0.63,
                    ice,
                    t - 42,
                    8.5,
                    False,
                )
                text("وصانع محتوى إعلاني.", g @ T(y=-1), 0.67, white, t - 62, 8, False)
        elif f < 4729:
            for i in range(2):
                u = f - [4587, 4658][i]
                if u < 1:
                    continue
                m = (
                    g
                    @ T(1.92 - 4.28 * i, -0.72, ry=42 * (1 - E(u)), rz=3 - 6 * i)
                    @ S(pop(u))
                )
                if i:
                    box(m, 2.55, 2.42, 0.23, white)
                    box(m @ T(y=0.87, z=0.13), 2.55, 0.68, 0.08, amber)
                    for j in range(3):
                        for k in range(4):
                            box(
                                m @ T(-0.86 + 0.56 * k, 0.16 - 0.49 * j, 0.14),
                                0.33,
                                0.27,
                                0.04,
                                ink if j != k else amber,
                            )
                else:
                    card(m, 2.11, 2.64, raw(home))
                text(
                    ["إعلان واحد", "محتوى مستمر"][i],
                    g @ T(1.92 - 4.28 * i, -2.93),
                    0.53,
                    white,
                    u,
                    4,
                )
        else:
            for j, s in enumerate(["مش ضروري", "تجهّز أفكار"]):
                u = E(f, 4771 + j * 5, 23)
                text(
                    s,
                    g @ T(1.7 * u, 0.16 - 1.39 * j + u, 2 * u),
                    0.94,
                    [white, amber][j],
                    f - 4729 - j * 6,
                    7,
                    opacity=1 - u,
                )
    else:
        t = f - 4804
        m = T(-2.93 - 10 * E(t, 128, 15), 0, -0.11, 45 * (1 - E(t, 0, 31)) + 6, 0, 3)
        ground(-3, 0, 6.3)
        box(m, 6.32, 9.33, 0.36, steel, "soft", 0.7)
        box(m @ T(z=0.19), 6.19, 9.18, 0.14, ink, "soft")
        g = m @ T(z=0.28)
        box(g, 5.79, 8.76, 0.039, "e5efe5", "soft")
        box(g @ T(y=3.46, z=0.04), 5.77, 1.76, 0.056, "155d51", "soft")
        box(g @ T(y=4.12, z=0.09), 1.24, 0.16, 0.032, ink)
        text(name, g @ T(y=3.3, z=0.11), 0.54, white, t, 5)
        q = E(t, 52, 15)
        if q:
            y = -2.12 + 2.52 * E(t, 112, 16)
            box(g @ T(y=y, z=0.12), 5.18, 1.76 * q, 0.08, "a7dfbb", "soft")
            for j, s in enumerate(["يا عبدالله معي مشروع", "كذا وكذا، هل أنت فاضي؟"]):
                text(
                    s,
                    g @ T(y=y + 0.39 - 0.76 * j, z=0.19),
                    0.401,
                    ink,
                    t - 64 - j * 24,
                    4.94,
                )
        text("تواصل معي", T(4.17, 0.73, 0.09, -10), 0.92, white, t + 5, 6.85)
        text("على واتساب", T(4.17, -0.61, 0.09, -10), 1.05, ice, t - 24, 7)
