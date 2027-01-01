"""Boîte à outils de sculpture : x = avant, y = haut, z = vers le spectateur (symétrie gauche/droite)."""
import ctypes, math, os, colorsys
import numpy as np
from PIL import Image
_l = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'forge.so'))
_f = np.ctypeslib.ndpointer(np.float32, flags='C')
_l.render.argtypes = [_f, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int] + [ctypes.c_float] * 6 + [_f, _f]
V = lambda *a: np.array(a, float)
def hx(c):
    if not isinstance(c, str): return tuple(c)
    c = c.lstrip('#'); return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
def mix(a, b, t): a, b = hx(a), hx(b); return tuple(x + (y - x) * t for x, y in zip(a, b))
def dark(c, t=.35): return mix(c, '#2a1440', t)
def light(c, t=.35): return mix(c, '#fffbe6', t)
def nrm(a): a = np.asarray(a, float); l = np.linalg.norm(a); return a / l if l > 1e-9 else V(1, 0, 0)
def frame(d, up=(0, 1, 0)):
    x = nrm(d); u = np.asarray(up, float)
    if abs(np.dot(x, nrm(u))) > .98: u = V(0, 0, 1) if abs(x[2]) < .9 else V(1, 0, 0)
    z = nrm(np.cross(x, u)); return np.array([x, np.cross(z, x), z])
class M:
    """Matière : couleur, seconde couleur, motif, échelle, brillance, lueur, encre."""
    def __init__(s, c, c2=None, pat=0, ps=6, gloss=0, emi=0, ink=1, p=None): s.c, s.c2, s.pat, s.ps, s.gloss, s.emi, s.ink, s.p = hx(c), hx(c2 if c2 is not None else c), pat, ps, gloss, emi, ink, p
    def w(s, **k): n = M(s.c, s.c2, s.pat, s.ps, s.gloss, s.emi, s.ink, s.p); [setattr(n, a, hx(b) if a in ('c', 'c2') else b) for a, b in k.items()]; return n
def mt(m): return m if isinstance(m, M) else M(m)
SPOT, STRIPE, SCALE, FUR, BELLY, GLOW, GRADY, VEIN, TIP, RING, LIMB, PATCH, RIB, PLATE, BRICK, TILE, PLANK = range(1, 18)
class S:
    def __init__(s): s.p = []; s.g = 0; s.names = []; s.tag = 0
    def group(s): s.g += 1; return s
    def _add(s, t, a, b, r, m, k, mat, bs, p):
        mat = mt(mat); q = list(p) + [0] * (4 - len(p))
        if mat.p is not None:
            for i, v in mat.p.items(): q[i] = v
        s.p.append([t, s.g, k, mat.pat, mat.ps, mat.gloss, mat.emi, mat.ink, *a, *b, *r, *np.asarray(m).ravel(), *mat.c, *mat.c2, *bs, *q]); s.names.append(s.tag)
    def cone(s, a, b, r1, r2, mat, k=.05): a, b = np.asarray(a, float), np.asarray(b, float); s._add(0, a, b, (r1, r2, 0), np.eye(3), k, mat, (*(a + b) / 2, np.linalg.norm(b - a) / 2 + max(r1, r2)), ()); return s
    def ell(s, c, r, mat, k=.05, d=(1, 0, 0), up=(0, 1, 0)): s._add(1, c, (0, 0, 0), r, frame(d, up), k, mat, (*c, max(r)), ()); return s
    def ball(s, c, r, mat, k=.05): return s.ell(c, (r, r, r), mat, k)
    def leaf(s, a, d, L, w, mat, th=.02, bend=0, wide=.4, up=(0, 1, 0), k=0, curl=0): m = frame(d, up); a = np.asarray(a, float); s._add(2, a, (0, 0, 0), (L, w, th), m, k, mat, (*(a + m[0] * L / 2 + m[1] * bend / 2 + m[2] * curl / 2), L / 2 + w + abs(bend) + abs(curl)), (bend, wide, curl)); return s
    def box(s, c, r, mat, rd=.02, d=(1, 0, 0), up=(0, 1, 0), k=0): s._add(3, c, (0, 0, 0), r, frame(d, up), k, mat, (*c, np.linalg.norm(r)), (rd,)); return s
    def ring(s, c, R, r, mat, n=(0, 1, 0), k=0): f = frame(n); s._add(4, c, (0, 0, 0), (R, r, 0), np.array([f[1], f[2], f[0]]), k, mat, (*c, R + r), ()); return s
    def gem(s, a, d, L, w, mat, k=0): a = np.asarray(a, float); s._add(5, a, (0, 0, 0), (L, w, w), frame(d), k, mat, (*a, L + w), ()); return s
    def cyl(s, c, R, h, mat, rd=.01, d=(1, 0, 0), up=(0, 1, 0), k=0): s._add(6, c, (0, 0, 0), (R, h, 0), frame(d, up), k, mat, (*c, math.hypot(R, h)), (rd,)); return s
    def tri(s, a, b, c, mat, th=.008, k=0): a, b, c = (np.asarray(q, float) for q in (a, b, c)); o = (a + b + c) / 3; s._add(7, a, b, c, np.eye(3), k, mat, (*o, max(np.linalg.norm(q - o) for q in (a, b, c)) + th), (th,)); return s
    def tube(s, pts, rs, mat, n=9, k=.04):
        """Courbe lisse passant par les points, rayon interpolé."""
        P = [np.asarray(p, float) for p in pts]; R = list(np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(rs)), rs)); Q = []
        ext = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
        for i in range(len(P) - 1):
            m = max(2, n // (len(P) - 1) + 1)
            for j in range(m + (i == len(P) - 2)):
                t = j / m; a, b, c, d = ext[i:i + 4]; Q.append((.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3), R[i] + (R[i + 1] - R[i]) * t))
        for (a, r), (b, q) in zip(Q, Q[1:]): s.cone(a, b, r, q, mat, k)
        return [q[0] for q in Q]
    def eye(s, c, r, d, iris, ring=.62, tall=1.15, white='#ffffff', slit=0, hl=1, k=0):
        mat = M(iris, white, 20, 1); s.group(); s._add(1, c, (0, 0, 0), (r, r * tall, r), frame(d), k, mat, (*c, r * tall), (ring, tall, slit, hl)); return s
    def arr(s): return np.array(s.p, np.float32)
def mz(p): p = np.array(p, float); p[2] *= -1; return p
def rig(s, W=160, H=160, SS=3, c=(0, .62), span=1.7, yaw=50, pitch=14, line=1.5, aux=False):
    a = s.arr(); o = np.zeros((H, W, 4), np.float32); x = np.zeros((H, W, 4), np.float32); _l.render(a, len(a), W, H, SS, c[0], c[1], span, math.radians(yaw), math.radians(pitch), line, o, x); return (o, x) if aux else o
def img(o): return Image.fromarray((np.clip(o, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA')
def sheet(ims, cols, bg=(150, 205, 130), pad=4):
    w, h = ims[0].size; r = math.ceil(len(ims) / cols); o = Image.new('RGB', (cols * (w + pad), r * (h + pad)), bg)
    for i, m in enumerate(ims): o.paste(m, (i % cols * (w + pad), i // cols * (h + pad)), m)
    return o
