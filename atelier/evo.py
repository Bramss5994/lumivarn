"""Évolutions : transforme une sculpture selon son stade (proportions, couleurs) et lui greffe des attributs propres à sa famille."""
from anat import *
A_, B_, R_, M_, C_, D_, K_, Q_ = slice(8, 11), slice(11, 14), slice(14, 17), slice(17, 26), slice(26, 29), slice(29, 32), slice(32, 36), slice(36, 40)
EYE = 20
def ancres(s):
    """Tête, corps, dos et queue d'après les pièces posées."""
    P = [np.array(p, float) for p in s.p]; ey = [p for p in P if p[3] == EYE]; E = np.mean([p[A_] for p in ey], 0) if ey else V(.2, .6, 0); sep = max([abs(p[A_][2]) for p in ey] + [.06]); er = np.mean([p[R_][0] for p in ey]) if ey else .05
    best = None
    for p in P:
        if p[0] != 1 or p[3] == EYE: continue
        r = p[R_]; q = np.linalg.norm(p[A_] - E) / max(r)
        if min(r) > max(.05, sep * .8) and q < 1.5 and (best is None or q - min(r) * 2 < best[0]): best = (q - min(r) * 2, p[A_].copy(), float(np.mean(r)))
    H, hr = (best[1], best[2]) if best else (E - V(.06, 0, 0), sep * 1.7); H = H * V(1, 1, 0)
    big = max((p for p in P if p[0] == 1 and p[3] != EYE and np.linalg.norm(p[A_] * V(1, 1, 0) - H) > .03), key=lambda p: p[R_][0] * p[R_][1] * p[R_][2], default=None)
    con = [p for p in P if p[0] == 0 and p[R_][0] > .07]; C, br = (big[A_] * V(1, 1, 0), big[R_]) if big is not None else ((np.mean([p[A_] for p in con], 0) * V(1, 1, 0), V(.14, .14, .14)) if con else (H - V(.15, .2, 0), V(hr, hr, hr)))
    if con and big is not None and big[R_].max() < .11: q = max(con, key=lambda p: p[R_][0]); C, br = (q[A_] + q[B_]) / 2 * V(1, 1, 0), V(1, 1, 1) * q[R_][0]
    return dict(H=H, hr=hr, E=E, er=er, C=C, br=np.array(br, float), b=float(np.mean(br)))
def echelle(p, c, f):
    """Agrandit une pièce autour d'un point."""
    c = np.asarray(c, float); p[A_] = c + (p[A_] - c) * f
    if p[0] in (0, 7): p[B_] = c + (p[B_] - c) * f
    if p[0] == 7: p[R_] = c + (p[R_] - c) * f; p[36] *= f
    else:
        p[R_] = p[R_] * f
        if p[0] in (2,): p[36] *= f; p[38] *= f
        if p[0] in (3, 6): p[36] *= f
    p[2] *= f; p[32:35] = c + (p[32:35] - c) * f; p[35] *= f; p[4] /= max(.2, f) if p[3] not in (EYE,) else 1
def proportions(s, t):
    a = ancres(s); H, hr = a['H'], a['hr']; neck = H - V(.3, .9, 0) * hr; f = (1.24, 1.0, .9)[t]; out = []
    for p in s.p:
        p = np.array(p, float); m = p[32:35]; d = np.linalg.norm((m - H) * V(1, 1, .8)); av = m[0] > H[0] + hr * .5; w = 1 - min(1, max(0, (d - hr * (2.5 if av else 1.3)) / (hr * (.6 if av else .9)))); 
        if p[35] > hr * 2.6: w = 0
        if w > 0 and abs(f - 1) > .01: echelle(p, neck, 1 + (f - 1) * w)
        out.append(list(p))
    s.p = out
def teinte(s, dh=0, sat=1, val=1):
    for p in s.p:
        if p[3] == EYE: continue
        for sl in (C_, D_):
            r, g, b = p[sl]; h, l, q = colorsys.rgb_to_hls(r, g, b)
            if q < .14 or l > .93: 
                if l > .93: continue
            h = (h + dh / 360) % 1; c = colorsys.hls_to_rgb(h, max(0, min(1, l * val)), max(0, min(1, q * sat))); p[sl] = list(c)
# matières par type : principale, claire, lueur
EL = [('#e8481c', '#ffd24a', '#ffb03a'), ('#2f7ad8', '#bff0ff', '#6ae4ff'), ('#3f9a44', '#c8f07a', '#eaff8a'), ('#f0a818', '#fff6a0', '#fff27a'), ('#8a5a34', '#e8c088', '#ffcf7a'), ('#5a3a9a', '#d0a0ff', '#c478ff'), ('#5ab4e8', '#f0fcff', '#a8f4ff'), ('#d85ab0', '#ffe6fa', '#ffe28a'), ('#5a6a80', '#dfe8f2', '#5af0ff')]
def mats(e): a, b, c = EL[e]; return M(a, b, TIP, gloss=.4), M(b, a, TIP, gloss=.6), M(c, '#ffffff', GLOW, emi=.9, ink=.5)
OR = M('#f2b632', '#fff0a8', gloss=1)
def pointe(s, c, d, L, w, e, i=0):
    """Une pointe dans la matière du type : flamme, goutte, feuille, éclair, roche, plume, cristal, étoile, lame."""
    m, n, g = mats(e); c = np.asarray(c, float); d = nrm(d); s.group()
    if e == 0: s.tube([c, c + d * L * .5 + V(-.02, .03, 0), c + d * L + V(-.06, .07, 0)], [w * .8, w * .6, .004], M('#ff5a1c', '#ffe45a', TIP, emi=.7, ink=.6), 6, .03)
    elif e == 1: s.leaf(c, d, L, w * 1.15, M('#3a9af0', '#d8fbff', TIP, gloss=1, emi=.15), .016, -.05, .5, up=(0, .2, 1))
    elif e == 2: s.leaf(c, d, L, w * 1.1, M(('#3a9444', '#58b848')[i % 2], '#b8ea78', VEIN), .018, -.04, .45, up=(0, .3, 1))
    elif e == 3: k = nrm(np.cross(d, V(0, 0, 1)) + V(1e-4, 0, 0)); s.cone(c, c + d * L * .45 + k * L * .12, w * .62, w * .5, g, 0); s.cone(c + d * L * .38 - k * L * .1, c + d * L, w * .56, .004, g, 0)
    elif e == 4: s.gem(c - d * L * .1, d, L, w * .95, M('#9a6a42', '#e0b27c', gloss=.15))
    elif e == 5: s.leaf(c, d, L, w, M('#3e2a72', '#b07af0', TIP), .02, -.06, .5, up=(0, .2, 1))
    elif e == 6: s.gem(c, d, L, w * .8, M('#7fd0f4', '#ffffff', TIP, gloss=1, emi=.25))
    elif e == 7: s.leaf(c, d, L, w * .95, M('#f08ad0', '#fff4c0', TIP, gloss=.7, emi=.3), .016, -.03, .6, up=(0, .2, 1))
    else: s.box(c + d * L * .45, (L * .5, w * .55, .018), m, .012, d=d, up=(0, .2, 1)); s.group(); s.cone(c + d * L * .8, c + d * L * 1.15, w * .4, .004, g)
def criniere(s, a, e, k=1, n=13, lay=2):
    H, r = a['H'], a['hr']
    for l in range(lay):
        for i in range(n): w = (i + .5 * l) * 2 * math.pi / n; u = V(0, math.cos(w), math.sin(w)); c = H + V(-.25 - .3 * l, 0, 0) * r + u * r * .8; L = r * (1.05 + .35 * l + .3 * max(0, math.cos(w))) * k; pointe(s, c, u + V(-.55 - .25 * l, 0, 0), L, r * .34 * k, e, i + l)
def aigrette(s, a, e, k=1, n=5):
    H, r = a['H'], a['hr']
    for i in range(n): f = i / max(1, n - 1) - .5; pointe(s, H + V(-.25, .82, f * .9) * r, V(-.55 - .2 * abs(f), 1, f * 1.3), r * (1.35 - 1.1 * abs(f)) * k, r * .3 * k, e, i)
def epines(s, a, e, k=1, n=6):
    C, b, H = a['C'], a['br'], a['H']; x0, x1 = C[0] + b[0] * .55, C[0] - b[0] * .95
    for i in range(n): f = i / (n - 1); x = x0 + (x1 - x0) * f; u = (x - C[0]) / max(.05, b[0]); y = C[1] + b[1] * math.sqrt(max(.05, 1 - u * u * .9)) * .92; pointe(s, (x, y, 0), V(-.45 - .5 * f, 1, 0), a['b'] * (.55 + .75 * math.sin((f * .8 + .15) * math.pi)) * k, a['b'] * .22 * k, e, i)
def cornes(s, a, e, k=1, col=None):
    H, r = a['H'], a['hr']; m = M(col or ('#fff0d0' if e != 8 else '#c8d4e0'), mats(e)[0].c, RING, 22 / max(.3, r * 6), gloss=.5); horn(s, [H + V(-.05, .72, .5) * r, H + V(-.55, 1.45 * k, .95) * r, H + V(-.35, 2.1 * k, 1.15) * r, H + V(.35, 2.5 * k, 1.0) * r], r * .24 * k, m)
def bois(s, a, e, k=1):
    H, r = a['H'], a['hr']; m, n, g = mats(e)
    for z in (1, -1):
        P = [H + V(-.1, .7, .4 * z) * r, H + V(-.4, 1.5 * k, .9 * z) * r, H + V(-.3, 2.3 * k, 1.35 * z) * r, H + V(.1, 2.95 * k, 1.5 * z) * r]; s.group(); s.tube(P, [r * .17, r * .12, r * .05], M(m.c, n.c, TIP, gloss=.5), 10, .02)
        for i, (q, d) in enumerate(((P[1], (.7, .8, .2 * z)), (P[2], (.9, .5, .1 * z)), (P[2], (-.8, .7, .5 * z)))): s.cone(q, q + nrm(d) * r * .75 * k, r * .1, .006, m, .02); pointe(s, q + nrm(d) * r * .7 * k, d, r * .5 * k, r * .2 * k, e, i)
def ailes(s, a, e, k=1, n=7):
    c = a['C'] + V(-.1, .6, .55) * a['br']; m, q, g = mats(e); L = a['b'] * 2.9 * k
    for z in (1, -1):
        o = c * V(1, 1, z)
        for i in range(n): f = i / (n - 1); pointe(s, o, V(-.55 - .55 * f, 1.15 - 1.35 * f, (.75 - .3 * f) * z), L * (1 - .36 * f), a['b'] * .36 * k, e, i)
        s.group(); s.ell(o, (a['b'] * .28, a['b'] * .26, a['b'] * .18), m)
def membranes(s, a, e, k=1): c = a['C'] + V(-.1, .6, .5) * a['br']; m, n, g = mats(e); bwing(s, c, a['b'] * 2.7 * k, 1.05, m.c, M(n.c, m.c, VEIN, 5), 3)
def nageoires(s, a, e, k=1):
    c = a['C'] + V(.05, -.1, .8) * a['br']; m, n, g = mats(e)
    for z in (1, -1):
        for i in range(4): s.group(); s.leaf(c * V(1, 1, z), V(-.7 - .2 * i, .5 - .42 * i, .8 * z), a['b'] * (1.5 - .18 * i) * k, a['b'] * .3 * k, M(m.c, n.c, VEIN, 7, gloss=.8), .012, -.04, .7, up=(0, .3, z))
def armure(s, a, e, k=1, met=None):
    m = M(met or mats(e)[0].c, mats(e)[1].c, GRADY if 0 else 0, gloss=1); C, b = a['C'], a['br']
    for z in (1, -1):
        o = C + V(.5, .45, .82 * z) * b
        for i in range(3): s.group(); s.ell(o + V(-.1 * i, -.28 * i, .05 * i * z) * a['b'], V(.5 - .05 * i, .26, .2) * a['b'] * k, m, d=(1, -.1, 0), up=(0, 1, .7 * z))
        s.group(); s.ell(o + V(0, .1, .13 * z) * a['b'], V(.15, .15, .1) * a['b'] * k, mats(e)[2]); pointe(s, o + V(0, .2, .05 * z) * a['b'], V(-.35, .9, .8 * z), a['b'] * .75 * k, a['b'] * .2 * k, e)
def plastron(s, a, e, k=1): C, b = a['C'], a['br']; s.group(); s.ell(C + V(.72, .1, 0) * b, V(.42, .62, .72) * b * k, M(mats(e)[0].c, mats(e)[1].c, PLATE, 5, gloss=.9)); s.group(); s.gem(C + V(1.08, .2, 0) * b, (1, .1, 0), a['b'] * .3, a['b'] * .22, mats(e)[2])
def queue(s, a, e, k=1, n=3):
    o = a['C'] + V(-.85, .1, 0) * a['br']; b = a['b']
    for i in range(n):
        z = (i - (n - 1) / 2) * .9; p = [o, o + V(-.9, .35, z * .5) * b * k, o + V(-1.35, 1.2, z) * b * k, o + V(-1.0, 2.1, z * 1.35) * b * k]; s.group(); s.tube(p, [b * .2, b * .27, b * .1], mats(e)[0], 12, .03)
        for j in range(3): pointe(s, p[3] - V(0, .25, 0) * b * k, V(.3 * (j - 1), 1, .2 * z), b * .75 * k, b * .24 * k, e, j)
def couronne(s, a, e, k=1, n=7):
    c = a['H'] + V(-.12, .95, 0) * a['hr']; r = a['hr'] * .62; s.group(); s.ring(c, r, r * .13, OR, (.15, 1, 0))
    for i in range(n): w = i * 2 * math.pi / n; u = V(math.cos(w), 0, math.sin(w)); s.group(); s.gem(c + u * r, u * .25 + V(0, 1, 0), r * .8 * k, r * .17, OR); s.group(); s.ball(c + u * r * 1.1, r * .12, mats(e)[2])
def halo(s, a, e, k=1):
    c = a['C'] + V(-.5, 1.0, 0) * a['br']; R = a['b'] * 1.9 * k; s.group(); s.ring(c, R, R * .035, mats(e)[2], (1, .25, .5))
    for i in range(8): w = i * math.pi / 4; f = frame((1, .25, .5)); u = f[1] * math.cos(w) + f[2] * math.sin(w); pointe(s, c + u * R, u, R * .32, R * .12, e, i)
def orbes(s, a, e, k=1, n=6):
    c = a['C'] + V(0, .5, 0) * a['br']; R = max(a['br'][0], a['br'][2]) * 1.75 * k
    for i in range(n): w = i * 2 * math.pi / n + .5; pointe(s, c + V(math.cos(w) * R, .35 * math.sin(w * 2) * a['b'] + .25 * a['b'], math.sin(w) * R), V(math.cos(w) * .2, 1, math.sin(w) * .2), a['b'] * .5, a['b'] * .19, e, i)
def collier(s, a, e, k=1, n=10):
    c = (a['H'] * .55 + a['C'] * .45); d = nrm(a['H'] - a['C'] + V(.01, .05, 0)); f = frame(d); r = max(a['hr'] * .75, .06)
    for i in range(n): w = i * 2 * math.pi / n; u = f[1] * math.cos(w) + f[2] * math.sin(w); pointe(s, c + u * r, u - d * .5, r * .95 * k, r * .36, e, i)
def socle(s, a, e, k=1, n=9):
    R = max(a['br'][0], a['br'][2]) * 1.35
    for i in range(n): w = i * 2 * math.pi / n; u = V(math.cos(w), 0, math.sin(w)); pointe(s, u * R + V(a['C'][0], .0, 0), u * .7 + V(0, 1, 0), a['b'] * (.65 + .3 * (i % 2)) * k, a['b'] * .24 * k, e, i)
PARTS = dict(cri=criniere, aig=aigrette, epi=epines, cor=cornes, boi=bois, ail=ailes, mem=membranes, nag=nageoires, arm=armure, pla=plastron, que=queue, cou=couronne, hal=halo, orb=orbes, col=collier, soc=socle)
def evoluer(s, t, spec, els):
    """spec : « teinte,saturation,clarté|pièce:type:taille ... » ; type = 0 ou 1 (premier ou second type de la famille)."""
    proportions(s, t)
    if not spec: return
    c, _, r = spec.partition('|')
    if c: q = [float(x) for x in c.split(',')] + [1, 1]; teinte(s, q[0], q[1], q[2])
    a = ancres(s)
    for w in r.split(): n, e, k = (w.split(':') + ['0', '1'])[:3] if w.count(':') < 2 else w.split(':'); PARTS[n](s, a, els[int(e) % len(els)] if int(e) < 10 else int(e) - 10, float(k))
