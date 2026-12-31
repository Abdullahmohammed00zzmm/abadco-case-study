import sys, os, time, math, subprocess as sp
from math import sin, cos, pi, radians as rad
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageFont, ImageDraw

os.environ.setdefault("LP_NUM_THREADS", "3")
os.environ["MESA_SHADER_CACHE_DIR"] = str(Path("v2/cache").resolve())
sys.path.insert(0, "v2/cache")
import moderngl as gl

W = int(os.getenv("WIDTH", 1920))
H = W * 9 // 16
ctx = gl.create_standalone_context(backend="egl")
fb = ctx.simple_framebuffer((W, H), components=4)
fb.use()
ctx.enable(gl.DEPTH_TEST | gl.BLEND)
ctx.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA
ctx.depth_func = "<="
p = ctx.program(
    vertex_shader="""#version 330
in vec3 pos,norm; in vec2 uv;out vec3 N,P;out vec2 U;
uniform mat4 m,vp; uniform int mode;uniform float curl;
void main(){
vec3 q=pos;
if(curl!=0.)q.z+=curl*sin(3.14159*uv.x);
N=normalize(transpose(inverse(mat3(m)))*norm);
P=(m*vec4(q,1)).xyz;U=vec2(uv.x,1.-uv.y);
gl_Position=mode==5?vec4(pos.xy*2.,.99999,1.):vp*vec4(P,1.);
}""",
    fragment_shader=open("v2/stage.frag").read(),
)
geo = {}
for file in Path("v2/cache").glob("*.bin"):
    geo[file.stem] = ctx.vertex_array(
        p, [(ctx.buffer(file.read_bytes()), "3f 3f 2f", "pos", "norm", "uv")]
    )
root = Path("abadco/assets")
ink = "092036"
amber = "ff872c"
ice = "77dceb"
white = "fff8e8"
brass = "bf8450"
steel = "a7bdc9"
dark = "102e42"


def E(x, a=0, d=16):
    t = min(1, max(0, (x - a) / d))
    return t * t * (3 - 2 * t)


def pop(f, a=0, d=17):
    t = min(1, max(0, (f - a) / d))
    return 1 + 2.25 * (t - 1) ** 3 + 1.25 * (t - 1) ** 2


def T(x=0, y=0, z=0, ry=0, rx=0, rz=0):
    a, b, c = map(rad, (ry, rx, rz))
    A, B, C = cos(a), cos(b), cos(c)
    a, b, c = sin(a), sin(b), sin(c)
    return np.array(
        [
            [A * C + a * b * c, a * b * C - A * c, a * B, x],
            [B * c, B * C, -b, y],
            [A * b * c - a * C, a * c + A * b * C, A * B, z],
            [0, 0, 0, 1],
        ],
        "f",
    )


def S(x, y=None, z=None):
    return np.diag([x, y if y != None else x, z if z != None else x, 1]).astype("f")


I = T()


def col(c):
    return tuple(b / 255 for b in bytes.fromhex(c))


def obj(g, M, w, h, d, c=white, mode=0, alpha=1, tex=None, metal=0, curl=0, mask=1):
    if alpha < 0.001 or min(w, h, d) < 0.0001:
        return
    p["m"].write((M @ S(w, h, d)).T.copy())
    p["mode"].value = mode
    p["tint"].value = (*col(c), alpha)
    p["spec"].value = metal
    p["curl"].value = curl
    p["mask"].value = mask
    if tex:
        tex.use()
    if mode in (2, 3, 4, 5, 6):
        fb.depth_mask = False
    geo[g].render()
    if mode in (2, 3, 4, 5, 6):
        fb.depth_mask = True


def cam(f, warm=False, x=0, y=0, z=21, yaw=0, pitch=0, roll=0):
    global view
    fb.clear()
    view = T(x, y, 0, yaw, -pitch, roll) @ T(z=z)
    proj = np.array(
        [
            [21 / 9.6, 0, 0, 0],
            [0, 21 / 5.4, 0, 0],
            [0, 0, -1.002, -0.2002],
            [0, 0, -1, 0],
        ],
        "f",
    )
    p["vp"].write((proj @ np.linalg.inv(view)).T.copy())
    p["eye"].value = tuple(view[:3, 3])
    p["warm"].value = float(warm)
    p["phase"].value = f / 30
    obj("plane", I, 1, 1, 1, mode=5)


def upload(im):
    tex = ctx.texture(im.size, 4, im.convert("RGBA").tobytes())
    tex.build_mipmaps()
    tex.repeat_x = False
    tex.repeat_y = False
    return tex


@lru_cache(None)
def asset(path):
    return upload(
        Image.open(path if str(path).startswith("direction") else root / path)
    )


@lru_cache(None)
def lettering(text, bold):
    font = ImageFont.truetype(
        str(
            root / ("fonts/NotoSansArabic-" + ("Bold" if bold else "Regular") + ".ttf")
        ),
        180,
    )
    a, b, c, d = font.getbbox(text)
    im = Image.new("RGBA", (c - a + 24, d - b + 24))
    ImageDraw.Draw(im).text((12 - a, 12 - b), text, font=font, fill="white")
    return upload(im)


def flat(M, w, h, tex, alpha=1, c="ffffff", curl=0, mask=1):
    obj(
        "page" if curl else "plane",
        M,
        w,
        h,
        1,
        c,
        1,
        alpha,
        asset(tex) if isinstance(tex, str) else tex,
        curl=curl,
        mask=mask,
    )


def text(s, M, size=1, c=white, t=30, limit=14, bold=True, thick=0, opacity=1):
    if t <= 0:
        return
    tex = lettering(s, bold)
    q = min(size / 180, limit / tex.width) * (0.88 + 0.12 * pop(t))
    m = M @ T(y=-0.32 * (1 - E(t, 0, 12)))
    for i in range(thick, 0, -1):
        flat(
            m @ T(z=-0.015 * i),
            q * tex.width,
            q * tex.height,
            tex,
            opacity,
            "994720" if c == amber else ink,
            mask=E(t, 0, 10),
        )
    flat(m, q * tex.width, q * tex.height, tex, opacity, c, mask=E(t, 0, 10))


def shadow(M, w, h, a=0.65):
    obj("plane", M, w, h, 1, "020f19", 2, a)


def glow(M, w, h, c=amber, a=0.6):
    obj("plane", M, w, h, 1, c, 3, a)


def box(m, w, h, d, c=ink, g="edge", metal=0.18):
    obj(g, m, w, h, d, c, metal=metal)


def disk(m, d, h, c=steel, metal=0.6):
    box(m, d, d, h, c, "disc", metal)


def ring(m, d, c=white, wire=False, metal=0.5):
    box(m, d, d, d, c, "wire" if wire else "ring", metal)


def ground(x, z, w, y=-4.55):
    m = T(x, y, z, rx=-90)
    shadow(m, w * 1.8, 6, 0.65)
    shadow(m @ T(y=0.1, z=0.01), w * 1.18, 1.6, 0.88)


def card(m, w, h, tex, edge=steel, d=0.12):
    box(m @ T(z=-d / 2 - 0.016), w + 0.048, h + 0.048, d, edge, "box", 0.33)
    flat(m, w, h, tex)


def glass(m, w, h, a=0.18):
    obj("plane", m, w, h, 1, "a1eaff", 4, a)
    for i in [-1, 1]:
        box(m @ T(i * w / 2), 0.027, h, 0.045, "aeeaf4", "box", 0.58)
        box(m @ T(0, i * h / 2), w, 0.027, 0.045, "aeeaf4", "box", 0.58)


def screen(m, w, video, start, end, offset, f):
    h = w * 16 / 9
    box(m @ T(z=-0.19), w + 0.31, h + 0.31, 0.36, steel, "soft", 0.78)
    box(m @ T(z=-0.058), w + 0.24, h + 0.24, 0.1, ink)
    flat(m, w, h, footage(video, start, end, offset, f))


vid = {}


def footage(name, start, end, offset, f):
    key = name, start
    if key not in vid or vid[key][0] != f:
        cmd = [
            "ffmpeg",
            "-loglevel",
            "error",
            "-ss",
            str((offset + f - start) / 30),
            "-i",
            str(root / ("footage/" + name + ".mp4")),
            "-vf",
            "fps=30",
            "-an",
            "-frames:v",
            str(end - f),
            "-pix_fmt",
            "rgba",
            "-f",
            "rawvideo",
            "-",
        ]
        vid[key] = (f, sp.Popen(cmd, stdout=sp.PIPE), ctx.texture((720, 1280), 4))
    _, proc, tex = vid[key]
    data = proc.stdout.read(720 * 1280 * 4)
    if len(data) != 720 * 1280 * 4:
        raise ValueError((key, f))
    tex.write(data)
    vid[key] = (f + 1, proc, tex)
    return tex
