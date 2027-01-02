from kit import *
def pol(az, el): a, e = math.radians(az), math.radians(el); return V(math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e))
def eyes(s, hd, R, iris, r=.06, az=38, el=8, tall=1.15, ring=.64, white='#ffffff', slit=0, lid=None, mad=0, gaze=.45):
    """Deux yeux posés sur une tête ellipsoïdale ; lid = couleur de paupière, mad = inclinaison."""
    R = V(R, R, R) if np.isscalar(R) else V(*R)
    for z in (1, -1):
        d = pol(az * z, el); c = np.asarray(hd) + d * (R * .93 - r * .42); g = nrm(d * (1 - gaze) + V(1, .02, 0) * gaze); s.eye(c, r, g, iris, ring, tall, white, slit)
        if lid is not None:
            up = V(0, 1, 0); sd = nrm(np.cross(g, up)) * z; n = nrm(up * .85 + sd * mad * .8 + g * .25); q = c + n * r * .62 - g * r * .1; s.group(); s.ell(q, (r * 1.2, r * .62, r * 1.22), lid, d=np.cross(n, np.cross(g, n)), up=n)
def nose(s, c, r=.03, col='#2a1830'): s.group(); s.ell(c, (r, r * .8, r * 1.15), M(col, gloss=.9))
def mouth(s, c, w=.07, h=.03, col='#3a1a30', r=.008): s.group(); c = np.asarray(c, float); s.tube([c + V(-.03, 0, -w), c + V(.0, -h, -w * .5), c + V(.008, -h * .5, 0), c + V(.0, -h, w * .5), c + V(-.03, 0, w)], [r * .5, r, r * .5], M(col, ink=0), 10, 0)
def smile(s, c, w=.09, h=.04, col='#3a1a30', r=.008): s.group(); c = np.asarray(c, float); s.tube([c + V(-.05, h, -w), c + V(0, 0, -w * .45), c + V(0, 0, w * .45), c + V(-.05, h, w)], [r * .5, r, r * .5], M(col, ink=0), 10, 0)
def fang(s, c, L=.06, col='#fff8ea', d=(0, -1, 0)): s.group(); c = np.asarray(c, float); s.cone(c, c + nrm(d) * L, L * .28, .003, col)
def leg(s, hip, foot, r1, r2, mat, paw=None, pr=.06, style='paw', knee=.04, k=.07, far=0):
    """Patte articulée : masse de l'épaule ou de la cuisse, genou ou jarret marqué, canon fin, paturon."""
    hip, foot = np.asarray(hip, float), np.asarray(foot, float); D = foot - hip; L = np.linalg.norm(D); pm = paw if paw is not None else mat
    if style == 'pillar' or L < .14: kn = (hip + foot) / 2 + V(knee, .02, 0); rm = (r1 + r2) / 2; s.cone(hip, kn, r1, rm, mat, k).cone(kn, foot, rm, r2, mat, k * .7)
    else:
        e = np.sign(knee) or 1; r2 = min(r2, r1 * .8) * .78; pr = pr * .92
        if e > 0: a, c = hip + D * .5 + V(.05 * L, 0, 0), hip + D * .88 + V(-.02 * L, 0, 0); s.cone(hip + D * .04, hip + D * .3 + V(-.02 * L, 0, 0), r1 * 1.12, r1 * .82, mat, k)
        else: a, c = hip + D * .56 + V(-.17 * L, 0, 0), hip + D * .9 + V(-.03 * L, 0, 0); s.cone(hip + D * .02, hip + D * .32 + V(.07 * L, 0, 0), r1 * 1.22, r1 * .85, mat, k)
        m = hip + D * .3 + V((-.02 if e > 0 else .07) * L, 0, 0); s.cone(m, a, r1 * .8, r2 * 1.12, mat, k * .7).ball(a, r2 * 1.26, mat, k * .4).cone(a, c, r2 * 1.02, r2 * .86, mat, k * .4).cone(c, foot, r2 * .98, r2 * .9, mat, k * .3)
    if style == 'paw': s.ell(foot + V(pr * .45, 0, 0), (pr * 1.25, pr * .8, pr), pm, .025)
    elif style == 'hoof': s.group(); s.cone(foot + V(0, r2 * .6, 0), foot + V(pr * .25, -pr * .5, 0), r2 * 1.02, pr, M(pm, gloss=.3) if not isinstance(pm, M) else pm)
    elif style == 'claw':
        s.ell(foot + V(pr * .3, 0, 0), (pr * 1.1, pr * .7, pr), mat, .03)
        for q in (-.6, 0, .6): s.group(); s.cone(foot + V(pr * 1.1, -.005, q * pr), foot + V(pr * 1.9, -pr * .35, q * pr * 1.25), pr * .3, .004, pm)
    elif style == 'pillar': s.cyl(foot + V(0, pr * .1, 0), pr * 1.15, pr * .6, pm, pr * .3, k=.03)
def four(s, xf, xb, y, zf, zb, r1, r2, mat, paw=None, pr=.06, style='paw', gy=.05, kf=.03, kb=-.05):
    for z in (1, -1): leg(s, (xf, y, zf * z), (xf + .02, gy, zf * z * 1.08), r1, r2, mat, paw, pr, style, kf); leg(s, (xb, y, zb * z), (xb, gy, zb * z * 1.08), r1 * 1.15, r2, mat, paw, pr, style, kb)
def ear(s, c, d, L, w, mat, inner=None, up=(1, .2, 0), bend=0, th=.03):
    for z in (1, -1):
        q = np.asarray(c, float) * V(1, 1, z); e = nrm(np.asarray(d, float)) * V(1, 1, z); s.group(); s.leaf(q, e, L, w, mat, th, bend * z, .42, up=up)
        if inner is not None: s.leaf(q + V(.022, .01, 0), e, L * .78, w * .55, inner, th, bend * z, .42, up=up)
def horn(s, pts, r, mat, both=True, n=12):
    for z in ((1, -1) if both else (1,)): s.group(); s.tube([np.asarray(p, float) * V(1, 1, z) for p in pts], [r, r * .62, r * .12], mat, n, 0)
def fwing(s, c, L, up, mats, n=6, w=.07, back=.55, both=True, th=.018):
    """Aile emplumée : grandes plumes en éventail + couverture."""
    for z in ((1, -1) if both else (1,)):
        q = np.asarray(c, float) * V(1, 1, z)
        for i in range(n):
            f = i / (n - 1); d = nrm(V(-back - .5 * f, up - 1.05 * f * (abs(up) + .35), (.62 - .25 * f) * z)); s.group(); s.leaf(q + V(-.05 * f, -.02 * f, .01 * i * z), d, L * (1 - .32 * f), w, mats[i % len(mats)], th, -.05, .62, up=(0, .2, z))
        s.group()
        for i in range(n - 1): f = i / (n - 1); d = nrm(V(-back - .4 * f, up - 1. * f * (abs(up) + .35), (.7 - .2 * f) * z)); s.leaf(q + V(.01, .0, .03 * z), d, L * (.52 - .12 * f), w * .95, mats[0], th * 1.5, -.02, .55, up=(0, .2, z), k=.02)
        s.ell(q, (w * 1.1, w * .9, w * .7), mats[0], .05)
def bwing(s, c, L, up, bone, skin, n=3, both=True, drop=.75):
    """Aile de membrane à doigts."""
    for z in ((1, -1) if both else (1,)):
        q = np.asarray(c, float) * V(1, 1, z); el = q + V(-.10, up * .55, .32 * z) * L * 1.1; s.group(); s.tube([q, el], [.05 * L + .012, .03 * L + .01], bone, 3); tips = []
        for i in range(n + 1): f = i / n; tips.append(el + V(-.30 - .62 * f, up * (.75 - 1.05 * f) - .28 * f, (.62 - .5 * f) * z) * L)
        for i, tp in enumerate(tips): s.cone(el, tp, .022 * L + .006, .005, bone, .01)
        low = q + V(-.22, -.12, .03 * z) * L; pts = tips + [low]; s.group()
        for a, b in zip(pts, pts[1:]): m = (a + b) / 2 * .78 + el * .22; s.tri(el, a, m, skin).tri(el, m, b, skin)
        s.tri(el, low, q, skin); s.group(); s.cone(el, el + V(.03, .09, .02 * z) * L * 1.2, .02 * L, .003, '#fff2d8')
def iwing(s, c, L, w, d, mat, both=True, tw=.35):
    """Aile d'insecte, face tournée vers le spectateur."""
    for z in ((1, -1) if both else (1,)): e = nrm(np.asarray(d, float) * V(1, 1, z)); s.group(); s.leaf(np.asarray(c, float) * V(1, 1, z), e, L, w, mat, .012, 0, .6, up=(-e[1], e[0], tw * z))
def flame(s, c, h, r, c1='#ff7a24', c2='#ffe14a', lean=-.25, n=5):
    c = np.asarray(c, float); s.group(); m = M(c1, c2, GRADY, emi=.75, ink=.6, p={2: c[1] + h * .55, 3: c[1] - h * .1})
    for i in range(n): a = i * 2.4; f = .55 + .45 * ((i * 37) % 10) / 10; q = c + V(math.cos(a), 0, math.sin(a)) * r * .45; s.tube([q, q + V(lean * h * .3 + math.cos(a) * r * .4, h * .5 * f, math.sin(a) * r * .4), q + V(lean * h * f, h * f, math.sin(a) * r * .15)], [r * .62, r * .42, .006], m, 6, .05)
def leaves(s, pts, L, w, mats, seed=0, out=(0, 1, 0), spread=.6, th=.016):
    R = np.random.RandomState(seed)
    for i, p in enumerate(pts): d = nrm(np.asarray(out, float) + R.randn(3) * spread); s.group(); s.leaf(p, d, L * R.uniform(.75, 1.2), w * R.uniform(.8, 1.15), mats[i % len(mats)], th, R.uniform(-.03, .03), .45, up=R.randn(3))
def flower(s, c, R, n, petal, heart, d=(0, 1, 0), w=.45, open=.35, layers=1, th=.014, wide=.6):
    f = frame(d); c = np.asarray(c, float)
    for l in range(layers):
        for i in range(n): a = (i + l * .5) * 2 * math.pi / n; e = f[1] * math.cos(a) + f[2] * math.sin(a); dd = nrm(e + f[0] * (open + l * .55)); s.group(); s.leaf(c, dd, R * (1 - .2 * l), R * w, petal[l % 2] if isinstance(petal, tuple) else petal, th, 0, wide, up=f[0])
    if heart is not None: s.group(); s.ell(c + f[0] * R * .1, (R * .22, R * .3, R * .3), heart, d=d)
def fluff(s, c, R, r, n, mat, seed=0, k=.05, sq=(1, 1, 1)):
    g = np.random.RandomState(seed); c = np.asarray(c, float)
    for i in range(n): t = (i + .5) / n; ph = math.acos(1 - 2 * t); th = i * 2.39996; p = V(math.sin(ph) * math.cos(th), math.cos(ph), math.sin(ph) * math.sin(th)); s.ball(c + p * R * V(*sq), r * g.uniform(.85, 1.2), mat, k)
def tuft(s, c, d, L, r, mat, n=4, sp=.5, seed=1):
    g = np.random.RandomState(seed); c = np.asarray(c, float); s.group()
    for i in range(n): e = nrm(nrm(d) + g.randn(3) * sp * .5); s.tube([c, c + e * L * .5 + V(0, .02, 0), c + e * L], [r, r * .75, .004], mat, 5, .03)
T = lambda t, *a: a[min(t, len(a) - 1)]
