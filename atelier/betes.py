"""Nouvelle anatomie des Échos : prédateurs, wyvernes, cuirassés, léviathans, oiseaux de proie, insectes... Chaque famille suit une fiche."""
from kit import *; import math
SIDE = (1, -1); W_ = lambda p, z=0: V(p[0], p[1], z)
class G_: pass
def mats(f, t):
    c, b, a, h = f['c']; pat = {'rai': STRIPE, 'tac': SPOT, 'eca': SCALE, 'poi': FUR}.get(f.get('peau', 'eca'), SCALE); m = G_(); m.c = M(c, dark(c, .42) if pat != SPOT else a, pat, 9 if pat == STRIPE else 13); m.b = M(b, dark(b, .25), RIB, 15); m.a = M(a, dark(a, .35), GRADY); m.h = M(h, dark(h, .4), TIP); m.os = M('#f2e6c8', '#b89a6a', TIP); m.g = M('#2c2430', '#584a50'); m.n = M(dark(c, .5)); m.f = M('#ff7a20', '#ffe070', GRADY, emi=.6); m.m = M(mix(a, c, .25), dark(a, .45), RIB, 7); return m
def courbe(P, n=40): # points d'une courbe lisse
    P = [np.asarray(p, float) for p in P]; E = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(len(P) - 1):
        for j in range(n // (len(P) - 1)): t = j / (n // (len(P) - 1)); a, b, c, d = E[i:i + 4]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [P[-1]]
MARCHE = None # phase du pas, de 0 à 2 pi : None au repos
def pas(hip, foot, avant, A=.26, H=.2, dec=None):
    """Pied en marche : il glisse vers l'arrière au sol, puis se lève et revient devant."""
    hip, foot = np.asarray(hip, float), np.asarray(foot, float)
    if MARCHE is None: return foot
    q = MARCHE + (dec if dec is not None else 0 if (hip[2] > 0) == (avant > 0) else math.pi); L = max(.3, hip[1] - foot[1]); return V(hip[0] + (.03 if avant > 0 else -.03) + A * 1.15 * L / .6 * math.cos(q), foot[1] + max(0, -math.sin(q)) * H * L / .6, foot[2])
def patte(s, hip, foot, r, m, avant=1, grif=3, L=.1, mc=None, k=.06):
    """Cuisse musclée, genou, jarret, pied à griffes."""
    hip = np.asarray(hip, float); foot = pas(hip, foot, avant); D = foot - hip; l = np.linalg.norm(D); gn = hip + D * .46 + V(.2 * l if avant < 0 else -.1 * l, .02 * l, 0); ja = hip + D * .8 + V(-.17 * l if avant < 0 else .03 * l, 0, 0)
    s.cone(hip, (hip + gn) / 2, r * 1.15, r * .95, m.c, k).cone((hip + gn) / 2, gn, r * .95, r * .6, m.c, k).cone(gn, ja, r * .6, r * .36, m.c, .04).cone(ja, foot + V(0, .045, 0), r * .36, r * .4, m.c, .03); s.ell(foot + V(.03, .035, 0), (.075 + r * .25, .04 + r * .08, .05 + r * .2), m.c, .03)
    for i in range(grif): z = (i - (grif - 1) / 2) * (.045 + r * .14); s.group(); s.cone(foot + V(.07 + r * .2, .035, z), foot + V(.07 + r * .2 + L, .005, z * 1.5), .022 + r * .05, .004, m.os, 0)
def bras(s, ep, co, ma, r, m, grif=3, L=.09):
    s.cone(ep, co, r, r * .7, m.c, .05).cone(co, ma, r * .7, r * .5, m.c, .04).ball(ma, r * .6, m.c, .03); d = nrm(np.asarray(ma) - np.asarray(co))
    for i in range(grif): s.group(); s.cone(np.asarray(ma) + d * r * .4 + V(0, 0, (i - 1) * r * .5), np.asarray(ma) + nrm(d + V(.35, -.5, (i - 1) * .4)) * (r * .5 + L), r * .26, .004, m.os, 0)
def aile(s, ep, E, ouv, m, plume=0, z=1, bat=0, pli=0):
    """Aile membraneuse à trois doigts, ou aile de plumes."""
    ep = np.asarray(ep, float); S_ = V(1, 1, z); el = ep + V(-.2, .3, .28) * E * S_ * V(1, ouv, 1); po = el + V(.16, .34, .2) * E * S_ * V(1, ouv, 1)
    def tour(p, k=1): a = bat * k; d = np.asarray(p, float) - ep; y, w = d[1], d[2] * z; return ep + V(d[0], y * math.cos(a) - w * math.sin(a), z * (w * math.cos(a) + y * math.sin(a))) # battement autour de l'épaule
    po0 = po; el = tour(el); po = tour(po, 1 + pli * .25)
    if plume:
        td = lambda d: tour(ep + np.asarray(d, float) * V(1, 1, 1)) - ep; uz = td((0, 0, z)); s.group(); s.cone(ep, el, .075 * E, .06 * E, m.c, .03).cone(el, po, .06 * E, .04 * E, m.c, .03)
        for i in range(9): u = i / 8; b = el + (po - el) * u if i > 2 else ep + (el - ep) * (i / 3 + .15); d = td(nrm(V(-.9 + .5 * u, -.15 + 1.1 * u * ouv, .45 * z))); s.group(); s.leaf(b, d, (.42 + .26 * math.sin(u * 2.4)) * E, .075 * E, m.a if i % 2 else m.h, .018, -.05, .5, up=uz)
        for i in range(6): u = i / 5; b = ep + (el - ep) * u; s.group(); s.leaf(b + V(.03, 0, .02 * z), td(nrm(V(-.8, .25, .4 * z))), .22 * E, .06 * E, m.c, .02, 0, .5, up=uz)
        return
    T = [tour(po0 + V(a, b * ouv, c * z) * E, 1 - pli * .22) for a, b, c in ((.1, .46, .3), (-.3, .34, .46), (-.62, -.02, .4), (-.6, -.42, .18))]; s.group(); s.cone(ep, el, .07 * E, .05 * E, m.c, .03).cone(el, po, .05 * E, .036 * E, m.c, .03); s.group(); s.cone(po, po + V(.1, .07, 0) * E, .024, .004, m.os)
    for q in T[:3]: s.group(); s.cone(po, q, .026 * E, .007, m.c)
    ba = ep + V(-.42, -.1, .03 * z) * E; L = [*T, ba]
    for a, b in zip(L, L[1:]): mi = (a + b) / 2 + (po - (a + b) / 2) * .2; s.group(); s.tri(po, a, mi, m.m, .01); s.tri(po, mi, b, m.m, .01)
    s.tri(po, ba, el, m.m, .01); s.tri(el, ba, ep, m.m, .01)
def tete(s, p, d, R, f, m, t, w=1):
    """Crâne, museau, mâchoire ouverte, crocs, yeux, cornes. p : base du crâne, d : direction du regard."""
    ty = f.get('tete', 'rex'); L, H, Wd, ouv, cro = dict(rex=(1.5, .62, .62, .5, 7), raptor=(1.45, .42, .42, .38, 6), loup=(1.15, .46, .44, .3, 4), felin=(.8, .52, .55, .28, 3), sanglier=(1.25, .5, .5, .1, 0), ours=(.95, .5, .5, .3, 4), croco=(2.1, .36, .44, .42, 9), dragon=(1.35, .48, .48, .36, 6), cerf=(1.15, .38, .36, .0, 0), singe=(.5, .55, .62, .3, 4), serpent=(1.0, .42, .6, .45, 2), bec=(1.2, .46, .36, .25, 0), belier=(1.0, .5, .46, .0, 0), tortue=(.9, .5, .5, .25, 0), poisson=(1.0, .7, .5, .45, 6))[ty]
    R = R * w * 1.24 * f.get('hk', 1); d = nrm(d); u = nrm(V(-d[1], d[0], 0)); z = V(0, 0, 1); A = lambda a, b, c=0: np.asarray(p) + d * a * R + u * b * R + z * c * R; s.group(); hm = m.c; be = ty in ('bec', 'tortue'); mus = m.h if be else m.c
    s.ell(A(0, 0), (R * .98, R * .86, R * .84), hm, .05, d=d, up=u); [s.ell(A(.28, .36, .5 * e), (R * .42, R * .2, R * .2), hm, .04, d=d, up=u) for e in SIDE]; s.ell(A(-.05, -.35, 0), (R * .75, R * .55, R * .78), m.b if ty not in ('bec',) else hm, .08, d=d, up=u)
    if be: s.group(); s.cone(A(.55, .12), A(.55 + L * .75, -.02), R * H, R * .2, mus, 0).cone(A(.55 + L * .75, -.02), A(.6 + L, -.42), R * .2, R * .03, mus, .02); s.group(); dj = nrm(d - u * ouv); q = A(.45, -.38); s.cone(q, q + dj * R * L * .75, R * H * .5, R * .06, M(dark(mus.c, .15)), 0)
    else:
        b = A(.6, .02); e = A(.6 + L, -.08); s.cone(b, e, R * H, R * H * .58, hm, .07); s.ell(A(.6 + L * .96, .05), (R * .26, R * H * .5, R * Wd * .62), hm, .05, d=d, up=u); s.ell(A(.6 + L * .45, .22), (R * L * .5, R * .14, R * Wd * .4), hm, .05, d=d, up=u)
        dj = nrm(d - u * ouv); q = A(.35, -.42); s.group(); s.cone(q, q + dj * R * (L * .98 + .1), R * H * .66, R * H * .36, m.b, .03); ch = q + dj * R * (L * .98 + .1)
        if ouv > .2: s.group(); s.tri(A(.5, -.25, .3), A(.5, -.25, -.3), (A(.6 + L * .8, -.4) + ch) / 2, M('#7a1e2c'), R * .16); s.group(); s.leaf(A(.5, -.5), nrm(dj + u * .12), R * L * .8, R * .2, M('#d8606a'), R * .05)
        for i in range(cro):
            v = (i + .6) / cro
            for e_ in SIDE: lon = (.3 if i in (cro - 1, cro - 2) else .2) * (1.2 if ty == 'rex' else 1) * (.7 + .3 * min(t, 2) / 2); a = A(.65 + L * .92 * v, -.05 - H * .62 + .1 * v, Wd * (.62 - .18 * v) * e_); s.group(); s.cone(a, a - u * R * lon, R * .085, .003, m.os); v > .25 and (s.group(), s.cone(q + dj * R * L * v + z * R * Wd * .4 * e_ + u * R * .12, q + dj * R * L * v + z * R * Wd * .44 * e_ + u * R * (.12 + lon * .85), R * .07, .003, m.os))
        for e_ in SIDE: s.group(); s.ell(A(.6 + L * 1.06, .2, Wd * .3 * e_), (R * .08, R * .06, R * .06), m.g)
    if ty == 'sanglier': [(s.group(), s.tube([A(.5 + L * .55, -.35, .45 * e), A(.6 + L * .7, -.3, .8 * e), A(.6 + L * .85, .1 + .25 * t, .92 * e), A(.45 + L * .8, .45 + .4 * t, .85 * e)], [R * .17, R * .13, R * .08, .006], m.os, 8)) for e in SIDE]; s.group(); s.ell(A(.66 + L, -.02), (R * .12, R * .34, R * .36), M(mix(m.b.c, '#c07060', .5)), d=d, up=u)
    if ty in ('ours', 'felin', 'loup', 'cerf', 'belier'): s.group(); s.ell(A(.66 + L, .16), (R * .13, R * .13, R * .16), m.g, d=d, up=u)
    if ty in ('loup', 'felin', 'ours', 'cerf', 'belier', 'sanglier') or 'ore' in f['x']: lo = dict(loup=1.1, felin=.75, ours=.5, cerf=1.05, belier=.7, sanglier=.8).get(ty, 1.6) * (1.6 if 'ore' in f['x'] else 1); [(s.group(), s.leaf(A(-.25, .55, .55 * e), nrm(u * (1 if ty in ('loup', 'felin', 'ours') or 'ore' in f['x'] else .35) + z * e * (.35 if ty == 'loup' else .9) - d * .45), R * lo, R * .32, m.c, R * .1, 0, .4, up=d), s.leaf(A(-.18, .6, .58 * e), nrm(u * (1 if ty in ('loup', 'felin', 'ours') or 'ore' in f['x'] else .35) + z * e * (.35 if ty == 'loup' else .9) - d * .45), R * lo * .75, R * .17, m.b, R * .1, 0, .4, up=d)) for e in SIDE]
    s.gueule = A(.7 + L, -.2)
    # yeux sous l'arcade
    for e in SIDE: c = A(.5, .2, .66 * e); g = nrm(d * .55 + z * e * .85 + u * .12); s.eye(c, R * (.3 if t == 0 else .24), g, f.get('oeil', '#f0b020'), .7, 1.0, '#fff0c8', .5 if ty in ('rex', 'raptor', 'dragon', 'croco', 'serpent', 'felin') else 0); s.group(); s.ell(A(.46, .46, .68 * e), (R * .42, R * .13, R * .24), M(dark(m.c.c, .25)), .02, d=nrm(d - u * .28), up=u)
    cornes(s, A, d, u, z, R, f, m, t)
def cornes(s, A, d, u, z, R, f, m, t):
    k = (.45, .8, 1.15, 1.25)[t]; X = f['x']
    for e in SIDE:
        if 'cor2' in X: s.group(); s.tube([A(-.1, .6, .5 * e), A(-.7 * k, 1.1 * k, .75 * e), A(-1.6 * k, 1.35 * k, .85 * e), A(-2.3 * k, 1.9 * k, .8 * e)], [R * .24, R * .18, R * .1, .005], m.h, 10)
        if 'cor3' in X: s.group(); s.tube([A(-.1, .45, .6 * e), A(0, .7, 1.2 * k * e), A(.5 * k, 1.1 * k, 1.5 * k * e), A(1.1 * k, 1.7 * k, 1.25 * k * e)], [R * .28, R * .22, R * .12, .005], m.h, 10)
        if 'bel' in X: s.group(); s.tube([A(-.1, .5, .5 * e), A(-.7 * k, .95 * k, .8 * e), A(-1.25 * k, .2, 1.0 * e), A(-.6 * k, -.55 * k, 1.1 * e), A(.15 * k, -.2, 1.2 * e)], [R * .36, R * .34, R * .28, R * .16, .01], m.h.w(pat=RIB, ps=16), 14)
        if 'bois' in X:
            P = [A(-.1, .6, .3 * e), A(-.6 * k, 1.5 * k, .8 * k * e), A(-.5 * k, 2.6 * k, 1.5 * k * e), A(.3 * k, 3.5 * k, 1.7 * k * e)]; s.group(); s.tube(P, [R * .24, R * .2, R * .15, .012], m.h, 10); [(s.group(), s.cone(a, a + nrm(d * dx + u * dy + z * e * .3) * R * l * k, R * .15, .008, m.h)) for a, dx, dy, l in ((P[1], .9, .5, 1.1), (P[2], .9, .45, 1.2), (P[2], -.7, .8, 1.0))]
            if 'feu' in X: [(s.group(), s.leaf(P[3] + V(0, -.02, 0), nrm(V(.3 * i, 1, .2 * e)), R * .9 * k, R * .3, m.a, .02, 0, .5)) for i in (-1, 1)]
        if 'crete' in X: pass
        if 'col' in X: [(s.group(), s.leaf(A(-.35, .1 + .0 * i, .5 * e), nrm(-d * .45 + u * math.sin(a) + z * e * math.cos(a)), R * 1.9 * k, R * .5, m.a if i % 2 else m.h, R * .08, 0, .45, up=d)) for i, a in enumerate((-.9, -.35, .2, .75, 1.3))]
        if 'ant' in X: s.group(); s.tube([A(.3, .6, .3 * e), A(.5, 1.5 * k, .6 * e), A(1.2 * k, 2.3 * k, .9 * e), A(1.9 * k, 2.2 * k, 1.0 * e)], [R * .09, R * .07, R * .06, R * .05], m.h, 8); s.ball(A(1.9 * k, 2.2 * k, 1.0 * e), R * .16, m.a)
    if 'fri' in X: # collerette osseuse
        for i, a in enumerate(np.linspace(-1.9, 1.9, 9)): dr = nrm(-d * .42 + u * math.cos(a) * 1.05 + z * math.sin(a)); s.group(); s.leaf(A(-.2, .0), dr, R * 1.75 * (k + .25), R * .6, m.a, R * .12, 0, .75, up=d); s.group(); s.cone(A(-.2, .0) + dr * R * 1.6 * (k + .25), A(-.2, .0) + dr * R * 2.0 * (k + .25), R * .14, .005, m.os)
    if 'tri' in X: [(s.group(), s.tube([A(.35, .5, .5 * e), A(1.0, 1.0 + .2 * k, .62 * e), A(1.5 + .7 * k, 1.1 + .6 * k, .6 * e)], [R * .26, R * .18, .006], m.os, 10)) for e in SIDE]
    if 'huppe' in X: s.group(); s.tube([A(.35, .55), A(-.6 * k, 1.15 * k), A(-1.7 * k, 1.9 * k), A(-2.7 * k, 2.2 * k)], [R * .3, R * .34, R * .22, .01], m.a, 12)
    if 'casque' in X: s.group(); s.ell(A(-.05, .62), (R * .78 * k, R * .7 * k, R * .62 * k), m.h, .04, d=d, up=u); [(s.group(), s.cone(A(.75 * math.cos(q) - .1, .5, .75 * math.sin(q)), A(1.15 * math.cos(q) - .1, .75, 1.1 * math.sin(q)), R * .13, .005, m.os)) for q in np.arange(.5, 6.2, .8)]
    if 'trompe' in X:
        s.group(); s.tube([A(1.0, .1), A(1.75, -.35), A(2.0, -1.3), A(2.1, -2.2), A(2.7, -2.6), A(3.0, -2.1)], [R * .46, R * .4, R * .31, R * .25, R * .19, R * .15], m.c.w(pat=RIB, ps=18), 16)
        for e in SIDE: s.group(); s.tube([A(.9, -.35, .5 * e), A(1.3, -1.3 * k, .85 * e), A(2.1 + .4 * k, -1.7 * k, .95 * e), A(2.5 + 1.0 * k, -.9 * k, .7 * e)], [R * .22, R * .19, R * .13, .006], m.os, 12); s.group(); s.ell(A(-.35, .1, .95 * e), (R * .55, R * .75, R * .14), m.c, .03, d=nrm(d - z * e * .8), up=u)
    if 'sab' in X: [(s.group(), s.tube([A(1.05, -.1, .34 * e), A(1.2, -.85 * k - .3, .36 * e), A(1.0, -1.7 * k - .3, .32 * e)], [R * .17, R * .13, .004], m.os, 8)) for e in SIDE]
    if 'cor1' in X: s.group(); s.cone(A(.55, .55), A(1.2 * k, 2.3 * k), R * .26, .005, m.h.w(pat=RIB, ps=14))
    if 'nez' in X: s.group(); s.cone(A(1.5, .25), A(1.9, .6 + 1.1 * k), R * .26, .005, m.h)
    if 'crete' in X: [(s.group(), s.leaf(A(.5 - .32 * i, .6 + .05 * i), nrm(u * (1 - .1 * i) - d * (.35 + .28 * i)), R * (1.0 + .2 * i) * k, R * .34, m.a, R * .07, 0, .5, up=d)) for i in range(5)]
    if 'cou' in X: pass
def dos(s, P, Rr, f, m, t, i0=.12, i1=.92):
    """Ce qui pousse le long de l'échine."""
    k = (.45, .8, 1.15, 1.2)[t]; X = f['x']; n = len(P); N = {0: 5, 1: 7, 2: 9, 3: 9}[t]
    if not hasattr(s, 'echine'): s.echine = [np.asarray(P[int((n - 1) * u)], float) + V(0, Rr[int((n - 1) * u)] * .9, 0) for u in (.22, .4, .57, .73, .87)]
    def le(u): i = min(n - 2, int(u * (n - 1))); a = P[i]; tg = nrm(P[i + 1] - a); up = nrm(V(-tg[1], tg[0], 0)); up = -up if up[1] < 0 and abs(up[1]) > .2 else up; return a, tg, up, Rr[i]
    U = [i0 + (i1 - i0) * (j + .5) / N for j in range(N)]
    for j, u in enumerate(U):
        a, tg, up, r = le(u); g = math.sin(math.pi * (.12 + .8 * u)) ** .8; o = a + up * r * .85
        if 'epi' in X: s.group(); s.cone(o, o + nrm(up - tg * .55) * (.1 + .2 * g) * k, .045 * (.5 + g) * k, .004, m.h)
        if 'epi2' in X: [(s.group(), s.cone(a + nrm(up + V(0, 0, e * .9)) * r * .85, a + nrm(up * .8 + V(0, 0, e) - tg * .5) * (r + (.08 + .2 * g) * k), .04 * k, .004, m.h)) for e in SIDE]
        if 'pla' in X: [(s.group(), s.leaf(o + V(0, -.02, .05 * e), nrm(up + V(0, 0, e * .35) - tg * .15), (.12 + .3 * g) * k, (.07 + .1 * g) * k, m.a, .03, 0, .45, up=tg)) for e in ((1, -1)[j % 2],)]
        if 'cri' in X: [(s.group(), s.gem(o + V(0, 0, e * r * .4), nrm(up + V(0, 0, e * .6) - tg * .35 * e), (.12 + .2 * g) * k, .05 * k, M(m.a.c, light(m.a.c, .5), GRADY, gloss=1, emi=.15))) for e in (0, (1, -1)[j % 2])]
        if 'feu' in X: [(s.group(), s.leaf(o + V(0, -.02, e * .05), nrm(up * 1.0 - tg * (.5 + .2 * e) + V(0, 0, e * .4)), (.14 + .26 * g) * k, .07 * k, m.a if e else M(light(m.a.c, .2), m.a.c, VEIN), .016, .03, .4, up=(0, .2, 1))) for e in (-1, 0, 1)]
        if 'fla' in X: [(s.group(), s.leaf(o - up * .03 + V(0, 0, e * .05), nrm(up - tg * .75 + V(0, 0, e * .25)), (.16 + .26 * g) * k, .065 * k, m.f, .025, .05, .35, up=(0, .1, 1))) for e in (-1, 1)]
        if 'nag' in X and j < N - 1: a2, _, u2, r2 = le(U[j + 1]); h1 = (.06 + .2 * g) * k; s.group(); s.tri(o - up * .04, o + nrm(up - tg * .4) * h1, a2 + u2 * r2 * .8, m.m, .012); s.group(); s.cone(o, o + nrm(up - tg * .4) * h1 * 1.12, .018, .005, m.h)
        if 'crin' in X and u > .45: [(s.group(), s.leaf(a + nrm(up * math.cos(q) + V(0, 0, math.sin(q))) * r * .8, nrm(up * math.cos(q) * .8 + V(0, 0, math.sin(q)) - tg * 1.0), (.14 + .14 * g) * (.6 + .5 * k), .06, m.a, .025, -.05, .4, up=(0, 1, .2))) for q in (-1.5, -.75, 0, .75, 1.5)]
        if 'plu' in X: s.group(); s.leaf(o, nrm(up - tg * .9), (.1 + .18 * g) * k, .05, m.a if j % 2 else m.h, .018, 0, .5, up=(0, 0, 1))
        if 'arm' in X: s.group(); s.ell(a + up * r * .35, (.13 * (1 + g * .4), r * .85, r * 1.16), m.a, .02, d=tg, up=up)
        if 'mou' in X: [(s.group() if e == 0 else s).ball(a + nrm(up * .7 + V(0, 0, e)) * r * .9, r * .5, m.a, .05) for e in (0, .9, -.9)]
        if 'cha' in X and j % 2 == 0: h = .12 * k * (1 + g); s.group(); s.cone(o, o + up * h, .03 * k, .024 * k, m.b); s.group(); s.ell(o + up * h, (.11 * k, .06 * k, .11 * k), m.a.w(pat=SPOT, c2=light(m.a.c, .6), ps=14), d=tg, up=up)
def queue(s, P, f, m, t):
    k = (.5, .85, 1.15, 1.2)[t]; X = f['x']; a = P[0]; d = nrm(P[0] - P[3]); s.bout = np.asarray(a, float) + d * .06; up = V(-d[1], d[0], 0); up = up if up[1] > 0 else -up
    if 'mas' in X: s.group(); s.ell(a + d * .05, (.13 * k, .1 * k, .13 * k), m.h, d=d, up=up); [(s.group(), s.cone(a + d * .05 + v * .07 * k, a + d * .05 + v * .2 * k, .04 * k, .004, m.os)) for v in (up, -up, V(0, 0, 1), V(0, 0, -1), nrm(d + up))]
    if 'lam' in X: s.group(); s.leaf(a - d * .05, nrm(d + up * .25), .42 * k, .11 * k, M('#e6e2da', m.a.c, GRADY, gloss=.5), .018, .1 * k, .35, up=up)
    if 'tou' in X: [(s.group(), s.leaf(a - d * .03, nrm(d + up * b + V(0, 0, c)), .24 * k, .07 * k, m.a, .03, 0, .5)) for b, c in ((0, 0), (.5, .2), (-.5, .2), (.2, -.5), (.7, -.2))]
    if 'qfl' in X: [(s.group(), s.leaf(a - d * .04, nrm(d * .7 + V(0, .8, 0) + V(.25 * b, 0, c)), .34 * k, .09 * k, m.f, .03, .05, .4)) for b, c in ((0, 0), (1, .2), (-1, .2), (.5, -.4))]
    if 'ven' in X: [(s.group(), s.leaf(a + d * -.04, nrm(d * math.cos(q) + up * math.sin(q)), .36 * k, .09 * k, m.a if i % 2 else m.h, .016, 0, .6, up=(0, 0, 1))) for i, q in enumerate((-.9, -.45, 0, .45, .9))]
    if 'dar' in X: s.group(); s.ball(a, .07 * k, m.c); s.group(); s.tube([a, a + d * .1 * k + up * .08, a + d * .2 * k - up * .06], [.05 * k, .03 * k, .004], m.os, 5)
    if 'nqu' in X: s.group(); s.tri(a - d * .16, a + d * .2 * k + up * .24 * k, a + d * .06, m.m, .014); s.tri(a - d * .16, a + d * .2 * k - up * .22 * k, a + d * .06, m.m, .014)
def corps(s, P, R, m, ventre=1):
    """P, R : de la queue à la tête. Rend la courbe et ses rayons."""
    Q = courbe(P, 44); rr = np.interp(np.linspace(0, 1, len(Q)), np.linspace(0, 1, len(R)), R); s.group()
    for a, b, x, y in zip(Q, Q[1:], rr, rr[1:]): s.cone(a, b, x, y, m.c, .03)
    if ventre:
        for i, (a, b, x, y) in enumerate(zip(Q, Q[1:], rr, rr[1:])):
            if i < len(Q) * .12: continue
            tg = nrm(b - a); dn = V(tg[1], -tg[0], 0); dn = dn if dn[1] < 0 or abs(dn[1]) < .25 and dn[0] > 0 else -dn; s.cone(a + dn * x * .3, b + dn * y * .3, x * .78, y * .78, m.b, .012)
    return Q, rr
# ---------- plans d'organisation ----------
def sc(t, a, b, c): return (a, b, c, c)[t]
def vouivre(s, f, m, t):
    h = sc(t, 1.35, 1.1, 1); qz = f.get('qz', 0); Q, r = corps(s, [(-1.1, .42 + qz, qz * .8), (-.72, .3 + qz * .5, qz * .4), (-.34, .48, 0), (0, .66, 0), (.24, .86, 0), (.36, 1.08, 0), (.5, 1.24, 0)], [.02, .055, .1, .19, .21, .11, .1], m); [s.ell((-.02, .62, .1 * e), (.17, .18, .1), m.c, .06) for e in SIDE]
    for e, fx in ((1, .16), (-1, -.14)): patte(s, (-.02, .58, .13 * e), (fx, 0, .2 * e) if not f.get('vole') else (-.5 + .1 * e, .2, .16 * e), .12 if not f.get('vole') else .1, m, -1, 3, .11)
    for e in SIDE: aile(s, (.16, .92, .13 * e), sc(t, .68, .92, 1.12) * f.get('ai', 1), 1, m, 'plume' in f['x'], e, f.get('bat', 0), f.get('pli', 0))
    dos(s, Q, r, f, m, t); queue(s, Q, f, m, t); ho = f.get('ho', 0); tete(s, (.56, 1.27 + ho * .1, 0), (1, -.22 + ho, 0), .135 * h, f, m, t)
def raptor(s, f, m, t):
    h = sc(t, 1.3, 1.08, 1); Q, r = corps(s, [(-1.12, .98, 0), (-.72, .8, 0), (-.36, .74, 0), (-.04, .7, 0), (.22, .78, 0), (.38, .98, 0), (.52, 1.12, 0)], [.014, .045, .085, .17, .15, .09, .085], m); [s.ell((-.06, .66, .1 * e), (.15, .17, .09), m.c, .06) for e in SIDE]
    for e, fx in ((1, .22), (-1, -.22)): patte(s, (-.05, .64, .12 * e), (fx, 0, .14 * e), .11, m, -1, 3, .13)
    for e in SIDE: bras(s, (.24, .76, .12 * e), (.3, .6, .18 * e), (.46, .62, .18 * e), .05, m, 3, .1)
    if 'plume' in f['x']: [aile(s, (.16, .84, .11 * e), sc(t, .5, .65, .85), .7, m, 1, e, f.get('bat', 0), f.get('pli', 0)) for e in SIDE]
    dos(s, Q, r, f, m, t); queue(s, Q, f, m, t); tete(s, (.6, 1.15, 0), (1, -.12, 0), .125 * h, f, m, t)
def brute(s, f, m, t):
    h = sc(t, 1.25, 1.05, 1); Q, r = corps(s, [(-1.08, .5, 0), (-.72, .46, 0), (-.36, .6, 0), (-.04, .74, 0), (.24, .84, 0), (.42, .98, 0), (.54, 1.04, 0)], [.03, .1, .17, .25, .23, .17, .15], m); [s.ell((-.08, .66, .14 * e), (.2, .22, .12), m.c, .07) for e in SIDE]
    for e, fx in ((1, .18), (-1, -.2)): patte(s, (-.06, .62, .17 * e), (fx, 0, .22 * e), .16, m, -1, 3, .12)
    for e in SIDE: bras(s, (.32, .78, .19 * e), (.36, .62, .24 * e), (.48, .6, .22 * e), .055, m, 2, .08)
    dos(s, Q, r, f, m, t); queue(s, Q, f, m, t); tete(s, (.64, 1.08, 0), (1, -.06, 0), .2 * h, f, m, t)
def fauve(s, f, m, t, gr=1, hau=1, lourd=0):
    h = sc(t, 1.3, 1.08, 1); g = gr * (1 + .0 * t); y = .62 * hau; Q, r = corps(s, [(-1.02, (.86 * hau if not lourd else .5) + f.get('qz', 0), f.get('qz', 0)), (-.78, .66 * hau if not lourd else .52, 0), (-.46, y, 0), (-.14, y * .99, 0), (.2, y * 1.06, 0), (.42, y * 1.14, 0), (.56, y * 1.16, 0)], [.03, .055, .15 * g, .15 * g, .21 * g, .15 * g, .12 * g], m)
    for e in SIDE: s.ell((.24, y * 1.02, .11 * g * e), (.15 * g, .2 * g, .1 * g), m.c, .07); s.ell((-.44, y * .96, .1 * g * e), (.15 * g, .18 * g, .1 * g), m.c, .07)
    for e, fa, ba in ((1, .42, -.34), (-1, .14, -.66)): patte(s, (.24, y * .95, .14 * g * e), (fa, 0, .17 * g * e), .1 * g, m, 1, 3, .09); patte(s, (-.44, y * .95, .13 * g * e), (ba, 0, .17 * g * e), .11 * g, m, -1, 3, .09)
    if 'vol' in f['x']: [aile(s, (.12, y + .17, .13 * e), sc(t, .55, .8, 1.02) * f.get('ai', 1), 1, m, 'plume' in f['x'], e, f.get('bat', 0), f.get('pli', 0)) for e in SIDE]
    dos(s, Q, r, f, m, t); queue(s, Q, f, m, t); ho = f.get('ho', 0); tete(s, (.62, y * 1.18 + .02 + ho * .1, 0), (1, -.2 + ho, 0), .15 * g ** .5 * h, f, m, t)
def lourd(s, f, m, t): fauve(s, f, m, t, 1.45, .98, 1)
def cuir(s, f, m, t): # cuirassé bas et large
    h = sc(t, 1.25, 1.05, 1); Q, r = corps(s, [(-1.05, .4, 0), (-.72, .36, 0), (-.4, .46, 0), (-.08, .52, 0), (.22, .48, 0), (.44, .44, 0), (.58, .46, 0)], [.05, .08, .22, .27, .23, .14, .12], m)
    for e, fa, ba in ((1, .42, -.28), (-1, .2, -.5)): patte(s, (.24, .42, .2 * e), (fa, 0, .28 * e), .11, m, 1, 3, .07); patte(s, (-.34, .42, .2 * e), (ba, 0, .28 * e), .12, m, -1, 3, .07)
    k = sc(t, .85, .95, 1.05); s.group(); s.ell((-.1, .56, 0), (.46 * k, .3 * k, .37 * k), m.a.w(pat=SCALE, ps=8, c2=dark(m.a.c, .45)), .03)
    for i in range(5 + t * 2):
        for j in range(3): a = -1 + j; x = -.48 + .8 * i / (4 + t * 2); q = V(x * k - .0, .5, 0); rr = math.sqrt(max(.02, 1 - (x + .1) ** 2 / .24)); n = nrm(V((x + .1) * .8, 1.0 - abs(a) * .45, a * .9)); o = V(-.1 + (x + .1) * k, .56 + .28 * k * rr * (1 - .42 * abs(a)), .3 * k * rr * a); 'epi' in f['x'] and (s.group(), s.cone(o, o + n * (.1 + .07 * t), .06, .005, m.h)); 'epi' in f['x'] or (s.group(), s.ell(o, (.085, .05, .085), m.h, d=(1, 0, 0), up=n))
    f2 = {**f, 'x': [q for q in f['x'] if q not in ('epi', 'pla', 'arm')]}; dos(s, Q, r, f2, m, t, .05, .3); dos(s, [q + V(0, .1, 0) for q in Q], r, f2, m, t, .35, .8); queue(s, Q, f, m, t); tete(s, (.64, .48, 0), (1, -.08, 0), .145 * h, f, m, t)
def cerf(s, f, m, t):
    h = sc(t, 1.35, 1.1, 1); Q, r = corps(s, [(-.78, .9, 0), (-.62, .94, 0), (-.4, .88, 0), (-.1, .84, 0), (.2, .92, 0), (.34, 1.16, 0), (.44, 1.38, 0)], [.03, .05, .14, .135, .165, .095, .08], m); [s.ell((.2, .86, .07 * e), (.12, .17, .08), m.c, .06) for e in SIDE]
    for e, fa, ba in ((1, .34, -.3), (-1, .08, -.56)): patte(s, (.2, .82, .1 * e), (fa, 0, .11 * e), .082, m, 1, 2, .05); patte(s, (-.38, .84, .09 * e), (ba, 0, .11 * e), .095, m, -1, 2, .05)
    if 'vol' in f['x']: [aile(s, (.1, 1.0, .12 * e), sc(t, .55, .75, .95), 1, m, 1, e, f.get('bat', 0), f.get('pli', 0)) for e in SIDE]
    dos(s, Q, r, f, m, t); queue(s, Q, f, m, t); tete(s, (.5, 1.44, 0), (1, -.25, 0), .112 * h, f, m, t)
def singe(s, f, m, t): # colosse voûté, poings au sol
    h = sc(t, 1.2, 1.02, 1); Q, r = corps(s, [(-.5, .34, 0), (-.36, .4, 0), (-.2, .56, 0), (-.02, .8, 0), (.16, .98, 0), (.28, 1.06, 0)], [.1, .17, .23, .28, .24, .15], m)
    for e, fa in ((1, .52), (-1, .36)): s.group(); ep = V(.12, .94, .27 * e); s.ell(ep, (.16, .16, .14), m.c, .06); co = V(fa - .14, .58, .44 * e); ma = V(fa + .04, .13, .36 * e); s.cone(ep, co, .125, .1, m.c, .06).cone(co, ma, .12, .13, m.c, .05).ell(ma, (.13, .12, .12), m.c, .05); [(s.group(), s.cone(ma + V(.08, -.04, z_ * .06), ma + V(.2, -.12, z_ * .08), .04, .005, m.os)) for z_ in (-1, 0, 1)]; 'arm' in f['x'] and (s.group(), s.ell(ma + (co - ma) * .5, (.1, .2, .14), m.a, d=(1, 0, 0), up=nrm(co - ma)), s.group(), s.ell(ep + V(0, .05, .04 * e), (.18, .13, .15), m.a))
    for e, ba in ((1, .0), (-1, -.3)): patte(s, (-.24, .46, .18 * e), (ba, 0, .25 * e), .13, m, -1, 3, .07)
    dos(s, Q, r, {**f, 'x': [q for q in f['x'] if q != 'arm']}, m, t, .3, .9); queue(s, Q, f, m, t) if any(q in f['x'] for q in ('mas', 'qfl', 'tou')) else None; tete(s, (.38, 1.08, 0), (1, -.18, 0), .165 * h, f, m, t)
def levia(s, f, m, t):
    h = sc(t, 1.3, 1.08, 1); Q, r = corps(s, [(-1.12, .74, 0), (-.86, .42, 0), (-.56, .26, 0), (-.2, .3, 0), (.14, .4, 0), (.38, .62, 0), (.5, .84, 0)], [.03, .075, .13, .18, .18, .125, .11], m)
    for e, fa, ba in ((1, .36, -.3), (-1, .16, -.56)): patte(s, (.16, .36, .14 * e), (fa, 0, .3 * e), .075, m, 1, 3, .08); patte(s, (-.36, .28, .12 * e), (ba, 0, .28 * e), .075, m, -1, 3, .08)
    dos(s, Q, r, f, m, t, .03, .93); queue(s, Q, f, m, t); tete(s, (.6, .9, 0), (1, -.12, 0), .14 * h, f, m, t)
def serp(s, f, m, t):
    h = sc(t, 1.3, 1.08, 1); Q, r = corps(s, [(-.72, .46, .2), (-.62, .16, .3), (-.1, .1, .4), (.36, .12, .2), (.3, .16, -.2), (-.2, .2, -.3), (-.36, .36, 0), (-.06, .6, .04), (.12, .9, 0), (.2, 1.14, 0)] if MARCHE is None else [(x + .05 * math.sin(MARCHE + i * .9), y, z + .09 * math.sin(MARCHE - i * 1.0)) for i, (x, y, z) in enumerate([(-.72, .46, .2), (-.62, .16, .3), (-.1, .1, .4), (.36, .12, .2), (.3, .16, -.2), (-.2, .2, -.3), (-.36, .36, 0), (-.06, .6, .04), (.12, .9, 0), (.2, 1.14, 0)])], [.012, .04, .085, .11, .13, .14, .15, .14, .11, .1], m, 0); [s.cone(a + V(.05, -.01, 0), b + V(.05, -.01, 0), x * .78, y * .78, m.b, .012) for a, b, x, y in list(zip(Q, Q[1:], r, r[1:]))[30:]]
    if 'hoo' in f['x']: [(s.group(), s.ell((.12, 1.0, .15 * e), (.05, .24, .16), m.c, .05, d=nrm(V(1, -.1, .25 * e))), s.group(), s.ell((.16, 1.0, .16 * e), (.035, .16, .09), m.a, d=nrm(V(1, -.1, .25 * e)))) for e in SIDE]
    dos(s, Q, r, f, m, t, .62, .97); queue(s, Q, f, m, t); tete(s, (.28, 1.2, 0), (1, -.18, 0), .14 * h, f, m, t)
def oiseau(s, f, m, t):
    h = sc(t, 1.35, 1.08, .96); Q, r = corps(s, [(-.66, .62, 0), (-.46, .66, 0), (-.2, .72, 0), (.06, .84, 0), (.22, 1.06, 0), (.32, 1.24, 0)], [.05, .1, .2, .2, .115, .1], m); [(s.group(), s.leaf((-.5, .66, 0), nrm(V(-1, a * .5 - .05, b)), sc(t, .3, .46, .62), .09, m.a if i % 2 else m.h, .02, 0, .6, up=(0, .3, 1))) for i, (a, b) in enumerate(((0, 0), (.35, .2), (-.35, .2), (.7, -.15), (-.6, -.15)))]
    for e, fx in ((1, .2), (-1, -.08)): patte(s, (-.06, .62, .1 * e), (fx, 0, .15 * e), .095, m, -1, 3, .12)
    for e in SIDE: aile(s, (.06, .92, .15 * e), sc(t, .6, .86, 1.08), sc(t, .75, .95, 1.05), m, 1, e, f.get('bat', 0), f.get('pli', 0))
    dos(s, Q, r, f, m, t, .4, .95); tete(s, (.38, 1.3, 0), (1, -.15, 0), .13 * h, {'tete': 'bec', **f}, m, t)
def insecte(s, f, m, t):
    ba_ = f.get('bat', 0) * .9
    k = sc(t, .8, .92, 1.05); Ab = V(-.42, .52, 0); s.group(); s.ell(Ab, (.36 * k, .24 * k, .25 * k), m.a.w(pat=RING, ps=8), .05, d=nrm(V(1, .25, 0))); s.group(); s.ell((.02, .66, 0), (.2, .17, .19), m.c, .05); s.group(); hd = V(.28, .74, 0); R = .14 * sc(t, 1.25, 1.1, 1); s.ell(hd, (R, R * .9, R * 1.05), m.c)
    for e in SIDE: s.eye(hd + V(.05, .04, .1 * e), R * .5, nrm(V(.5, .2, e)), f.get('oeil', '#f0b020'), .75, 1.1, '#ffe8b0', .3); s.group(); s.tube([hd + V(.1, -.05, .05 * e), hd + V(.24, -.06, .11 * e), hd + V(.3 + .06 * t, -.14, .03 * e)], [.035, .03, .005], m.os, 6)
    for e in SIDE:
        for i, (x, fx) in enumerate(((.12, .46), (0, .02), (-.12, -.46))): a, b, c = V(x, .6, .15 * e), V(x + (fx - x) * .55, .62 + .12 * (i == 1), .4 * e), V(fx, 0, .5 * e); mq = None if MARCHE is None else MARCHE + math.pi * ((i + (e > 0)) % 2); c = c if mq is None else c + V(.13 * math.cos(mq), max(0, -math.sin(mq)) * .14, 0); b = b if mq is None else b + V(.05 * math.cos(mq), max(0, -math.sin(mq)) * .07, 0); s.group(); s.cone(a, b, .045, .035, m.c).cone(b, c, .04, .012, m.c); s.ball(b, .045, m.c, .02)
        if 'faux' in f['x']: a, b, c = V(.16, .68, .14 * e), V(.5, .96, .3 * e), V(.44, .6, .3 * e); s.group(); s.cone(a, b, .05, .045, m.c).ball(b, .05, m.c); s.group(); s.leaf(b, nrm(V(.5, -.85, 0)), .34 + .2 * t * .5, .1, m.h, .025, .1, .3, up=(1, 0, 0))
        if 'ely' in f['x']: s.group(); s.ell((-.3, .72, .17 * e), (.36 * k, .1, .16), m.c, d=nrm(V(1, .3, .16 * e)), up=(0, 1, .6 * e))
        if 'vol' in f['x']: [(s.group(), s.leaf((.0, .8, .1 * e), nrm(V(a, b * math.cos(ba_) - c * math.sin(ba_), e * (c * math.cos(ba_) + b * math.sin(ba_)))), L * k, .17 * k, m.m.w(pat=VEIN), .01, 0, .65, up=(.3, .2, e))) for a, b, c, L in ((-.55, .75, .5, .95), (-.95, .25, .5, .8))]
    if 'dar' in f['x']: s.group(); s.tube([Ab + V(-.3, .06, 0) * k, V(-.95, .75, 0), V(-.9, 1.12, 0), V(-.6, 1.24, 0)], [.1, .075, .06, .05], m.c, 9); s.group(); s.cone((-.6, 1.24, 0), (-.38, 1.08, 0), .05, .004, m.os)
    R2 = .15; d = nrm(V(1, -.1, 0)); u = V(.1, 1, 0); z = V(0, 0, 1); A = lambda a, b, c=0: hd + d * a * R2 + u * b * R2 + z * c * R2; cornes(s, A, d, u, z, R2, f, m, t); dos(s, courbe([Ab + V(-.3, 0, 0), Ab + V(0, .05, 0), (0, .68, 0), (.16, .72, 0)], 20), np.interp(np.linspace(0, 1, 19), [0, .4, .8, 1], [.12, .22 * k, .17, .12]), f, m, t, .05, .9)
def crabe(s, f, m, t):
    k = sc(t, .9, 1, 1.08); s.group(); s.ell((0, .42, 0), (.36 * k, .2 * k, .46 * k), m.c.w(ps=10), .05); s.ell((.1, .34, 0), (.3 * k, .14, .38 * k), m.b, .03)
    for e in SIDE:
        for i in range(3): a = V(-.05 - .14 * i, .38, .36 * e); b = V(-.1 - .26 * i, .58, .66 * e); c = V(-.08 - .36 * i, 0, .8 * e); s.group(); s.cone(a, b, .06, .045, m.c).cone(b, c, .05, .01, m.c)
        K = sc(t, .8, 1, 1.25) * (1.25 if e > 0 else .9); a = V(.2, .42, .36 * e); b = V(.44, .5, .56 * e); c = V(.66, .44, .42 * e); s.group(); s.cone(a, b, .07, .08, m.c).cone(b, c, .08, .1, m.c); s.group(); s.ell(c + V(.1, .02, 0), (.18 * K, .13 * K, .1 * K), m.a, .04, d=(1, .2, -.2 * e)); s.cone(c + V(.18, .08, 0) * K, c + V(.46, .1, -.05 * e) * K, .08 * K, .012, m.a, .04); s.group(); s.cone(c + V(.16, -.05, 0) * K, c + V(.42, -.0, -.04 * e) * K, .06 * K, .01, m.h)
        s.group(); s.cone((.3, .5, .12 * e), (.38, .68, .14 * e), .028, .026, m.c); s.eye((.39, .71, .14 * e), .055, nrm(V(1, .1, .3 * e)), f.get('oeil', '#f0b020'), .7, 1.05, '#ffe8b0')
    s.group(); s.tri((.4, .36, .1), (.4, .36, -.1), (.46, .26, 0), m.g, .03); P = [V(-.5, .5, 0), V(-.3, .6, 0), V(0, .6, 0), V(.2, .56, 0)]
    if 'coq' in f['x']: [(s.group(), s.ell((-.16 - .1 * i, .66 + .16 * i * k, 0), (.34 * k * .78 ** i, .2 * k * .85 ** i, .34 * k * .78 ** i), m.h if i % 2 else m.b, .03, d=nrm(V(1, .5, 0)))) for i in range(3 + t)]
    dos(s, courbe([p + V(0, -.12 + .1, 0) for p in P], 20), [.05] * 20, f, m, t)
def poisson(s, f, m, t): # prédateur marin suspendu
    h = sc(t, 1.2, 1.05, 1); na = f.get('na'); on = lambda x: V(0, 0, 0) if na is None else V(0, .05 * math.sin(na) + .07 * (.4 - x) * math.sin(na - (.5 - x) * 2.2), .34 * max(0, .45 - x) ** 1.2 * math.sin(na - (.5 - x) * 3.0)); Y = .72; Q, r = corps(s, [V(-.9, Y + .1, 0) + on(-.9), V(-.66, Y + .02, 0) + on(-.66), V(-.36, Y, 0) + on(-.36), V(0, Y, 0) + on(0), V(.3, Y, 0) + on(.3), V(.46, Y, 0) + on(.46)], [.03, .07, .16, .24, .22, .18], m); k = sc(t, .7, .9, 1.15)
    for a, b in ((.9, .34), (-.7, .28)): s.group(); s.tri(V(-.82, Y + .08, 0) + on(-.85), V(-1.2, Y + .1 + a * .42 * k, 0) + on(-1.3) * V(1, 1, 1.5), V(-.96, Y + .08, 0) + on(-1.0), m.m, .016)
    rm = 0 if na is None else math.sin(na + .8)
    for e in SIDE: [(s.group(), s.tri((.1 - .04 * i, Y - .1, .18 * e), (-.1 - .1 * i - .1 * rm, Y - .3 + .06 * i + .2 * rm, (.5 + .1 * i) * k * e), (-.14, Y - .08, .2 * e), m.m, .014)) for i in range(2)]; s.group(); s.cone((.1, Y - .1, .18 * e), (-.12 - .1 * rm, Y - .3 + .2 * rm, .52 * k * e), .025, .006, m.h)
    dos(s, Q, r, {**f, 'x': [*f['x'], 'nag'] if not {'epi', 'pla', 'cri', 'fla'} & set(f['x']) else f['x']}, m, t, .15, .8); queue(s, Q, f, m, t); tete(s, V(.5, Y + .02, 0) + on(.46), (1, -.02, 0 if na is None else .16 * math.sin(na + 1.2)), .185 * h, {'tete': 'poisson', **f}, m, t)
def raie(s, f, m, t):
    k = sc(t, .7, .9, 1.1); na = f.get('na'); va = 0 if na is None else math.sin(na); vb = 0 if na is None else math.sin(na - 1.0); Y = .8 - .06 * va; Q, r = corps(s, [(-1.1, Y + .25 + .14 * vb, .12 * vb), (-.7, Y - .02 + .05 * vb, 0), (-.3, Y, 0), (.1, Y, 0), (.36, Y, 0)], [.015, .035, .1, .15, .1], m)
    for e in SIDE: T = [V(.34, Y, .08 * e), V(.1, Y + .22 * (1 if na is None else .2) + .42 * va, (.95 - .12 * abs(va)) * k * e), V(-.28, Y + .05 + .3 * vb, .62 * k * e), V(-.5, Y - .02, .1 * e)]; c = V(-.02, Y + .03, .1 * e); [(s.group() if i == 0 else s).tri(c, a, b, m.c, .03, .02) for i, (a, b) in enumerate(zip(T, T[1:]))]; s.group(); s.cone(T[0], T[1], .04, .01, m.h); [(s.group(), s.ell((-.08, Y + .1, .36 * k * e), (.1, .03, .09), m.a, up=nrm(V(0, 1, -.25 * e))))]
    dos(s, Q, r, f, m, t, .1, .8); queue(s, Q, f, m, t); tete(s, (.38, Y, 0), (1, -.05, 0), .12 * sc(t, 1.3, 1.1, 1), f, m, t)
def meduse(s, f, m, t): # cloche cuirassée et longs bras préhensiles
    k = sc(t, .85, .95, 1.05); na = f.get('na'); pu = 0 if na is None else math.sin(na); Y = .95 + (0 if na is None else .07 * math.sin(na - 1.1)); k0 = k; k = k * (1 + .1 * pu); s.group(); s.ell((0, Y, 0), (.34 * k, .3 * k0 * (1 - .12 * pu), .34 * k), m.c, .05); s.group(); s.ell((0, Y - .14, 0), (.37 * k, .09, .37 * k), m.a, .04)
    for i in range(7 + t): a = i * 6.283 / (7 + t) + .3; c, d = math.cos(a), math.sin(a); w1, w2, w3 = (0, 0, 0) if na is None else tuple(.11 * (j + 1) / 2 * math.sin(na - j * 1.1 + i * .9) - .05 * j * pu * 0 for j in (1, 2, 3)); L = (.55 + .2 * (i % 3) * .5) * (.8 + .15 * t); s.group(); s.tube([(.2 * c, Y - .16, .2 * d), (.3 * c * (1 + .3 * pu) + w1, Y - .16 - L * .4, .3 * d), (.18 * c + .08 * (-1) ** i + w2, Y - .16 - L * .75, .22 * d), (.34 * c + w3, max(.02, Y - .2 - L * 1.05), .36 * d)], [.065, .05, .036, .01], m.b.w(pat=RING, ps=14) if i % 2 else m.c, 9)
    for e in SIDE: s.eye((.28 * k, Y + .02, .15 * e), .075 * k, nrm(V(1, 0, .55 * e)), f.get('oeil', '#f0b020'), .7, 1, '#ffe8b0', .5); s.group(); s.ell((.29 * k, Y + .1, .16 * e), (.05, .03, .1), M(dark(m.c.c, .3)), d=nrm(V(1, -.2, 0)), up=nrm(V(0, 1, .5 * e)))
    s.group(); s.tri((.33 * k, Y - .07, .09), (.33 * k, Y - .07, -.09), (.36 * k, Y - .13, 0), M('#7a1e2c'), .03); [(s.group(), s.cone((.35 * k, Y - .05, z), (.37 * k, Y - .13, z), .016, .003, m.os)) for z in (-.07, -.025, .025, .07)]
    hd = V(.06, Y + .04, 0); R = .2 * k; A = lambda a, b, c=0: hd + V(a, b, c) * R; cornes(s, A, V(1, 0, 0), V(0, 1, 0), V(0, 0, 1), R * .8, f, m, t); P = courbe([(-.3 * k, Y + .05, 0), (-.18 * k, Y + .2 * k, 0), (0, Y + .27 * k, 0), (.14 * k, Y + .22 * k, 0)], 20); dos(s, P, [.02] * len(P), f, m, t)
def spectre(s, f, m, t): # bête d'ombre flottante, buste griffu sur traîne
    h = sc(t, 1.25, 1.05, 1); Q, r = corps(s, [(-.72, .2, 0), (-.5, .12, .1), (-.22, .3, 0), (-.06, .6, 0), (.06, .9, 0), (.16, 1.1, 0)], [.01, .06, .13, .17, .2, .11], m)
    for e in SIDE: bras(s, (.08, .96, .18 * e), (-.06, .74, .44 * e), (.34, .66, .42 * e), .075, m, 3, .15); [(s.group(), s.leaf((-.02, .98 - .1 * i, .14 * e), nrm(V(-.8, .25 - .35 * i, .7 * e)), sc(t, .3, .5, .7) * (1 - .12 * i), .12, m.a if i % 2 else m.c, .025, -.06, .5, up=(0, .3, e))) for i in range(4)]
    dos(s, Q, r, f, m, t, .3, .95); tete(s, (.24, 1.16, 0), (1, -.15, 0), .145 * h, f, m, t)
def dragon(s, f, m, t): fauve(s, {**f, 'x': [*f['x'], 'vol']}, m, t, 1.05, 1.1)
def sauropode(s, f, m, t): # long cou, corps en tonneau, pattes en colonnes
    h = sc(t, 1.5, 1.2, 1.05); k = sc(t, .6, .85, 1); Q, r = corps(s, [(-1.2, .34, 0), (-.9, .42, 0), (-.55, .6, 0), (-.15, .7, 0), (.2, .7, 0), (.42, .95 - .08 * (1 - k), 0), (.56, 1.05 + .3 * k, 0), (.72, 1.12 + .55 * k, 0)], [.02, .07, .2, .3, .25, .13, .095, .085], m)
    for e, fa, ba in ((1, .28, -.36), (-1, .1, -.56)):
        for x, fx, r0 in ((.16, fa, .115), (-.36, ba, .13)): s.cone((x, .6, .19 * e), (fx, .09, .21 * e), r0, r0 * .78, m.c, .07); s.ell((fx + .02, .06, .21 * e), (r0 * 1.0, .07, r0 * .95), m.c, .04); [(s.group(), s.ell((fx + .1, .04, .21 * e + q), (.035, .03, .03), m.os)) for q in (-.06, 0, .06)]
    dos(s, Q, r, f, m, t, .1, .93); queue(s, Q, f, m, t); tete(s, (.8, 1.16 + .57 * k, 0), (1, -.18, 0), .115 * h, {'tete': 'cerf', **f}, m, t)
def plesio(s, f, m, t): # reptile des mers, quatre rames
    h = sc(t, 1.5, 1.2, 1.05); k = sc(t, .65, .85, 1.05); Y = .5 + (0 if f.get('na') is None else .05 * math.sin(f['na'] + 2)); Q, r = corps(s, [(-1.05, Y + .12, 0), (-.72, Y, 0), (-.35, Y, 0), (0, Y + .02, 0), (.26, Y + .1, 0), (.42, Y + .3 * k, 0), (.5, Y + .58 * k, 0), (.64, Y + .8 * k, 0)], [.02, .08, .21, .27, .19, .11, .09, .08], m)
    for e in SIDE:
        for x, L, a in ((.1, .62, -.1), (-.45, .46, -.5)): rq = 0 if f.get('na') is None else f['na'] + (0 if x > 0 else 1.6); rp = 0 if f.get('na') is None else 1; s.group(); s.leaf((x, Y - .08, .17 * e), nrm(V(a - .25 + .45 * rp * math.cos(rq), -.42 + .55 * rp * math.sin(rq), e)), L * (.7 + .4 * k), .15, m.a, .045, -.1, .55, up=(0, 1, 0))
    dos(s, Q, r, f, m, t, .1, .93); queue(s, Q, f, m, t); tete(s, (.72, Y + .83 * k, 0), (1, -.1, 0), .115 * h, {'tete': 'raptor', **f}, m, t)
def spirale(s, f, m, t): # coquille enroulée, bras souples
    k = sc(t, .75, .92, 1.1); C = V(-.12, .68, 0); n = 46; P, R_ = [], []
    for i in range(n): q = i / (n - 1); a = -.5 - 11.0 * (1 - q); ra = (.05 + .4 * q ** 1.5) * k; P.append(C + V(math.cos(a) * ra, math.sin(a) * ra, 0)); R_.append((.05 + .17 * q ** 1.3) * k)
    s.group(); [s.cone(a, b, x, y, m.h.w(pat=RING, ps=9) if 0 else m.c, .01) for a, b, x, y in zip(P, P[1:], R_, R_[1:])]
    for i in range(14, n - 3, 3): o = nrm(P[i] - C); s.group(); s.ring(P[i], R_[i] * 1.02, .018 * k, m.a, nrm(P[i + 1] - P[i - 1])); ('epi' in f['x'] or t > 1) and i > 24 and (s.group(), s.cone(P[i] + o * R_[i] * .9, P[i] + o * (R_[i] + .15 * k), .045 * k, .004, m.h))
    hd = P[-1] + V(.16, -.02, 0) * k; R = .19 * k; s.group(); s.ell(hd, (R * 1.15, R, R * 1.05), m.b, .05); s.echine = [P[int(n * u)] + nrm(P[int(n * u)] - C) * R_[int(n * u)] for u in (.55, .65, .75, .85, .92)]; s.bout = P[int(n * .7)]; s.gueule = hd + V(.3, -.1, 0) * k
    for i in range(7): a = -1.25 + i * .42; z = math.sin(a * 1.2) * .5; w_ = [0, 0, 0] if f.get('na') is None else [.05 * j * math.sin(f['na'] - j * .9 + i * .8) for j in (1, 2, 3)]; c = hd + V(.1, -.06, .12 * math.sin(a)) * k; s.group(); s.tube([c, c + V(.24, -.12 - .05 * (i % 2) + w_[0], z * .5) * k, c + V(.42, -.26 + .05 * (i % 3) + w_[1], z * .8) * k, c + V(.56, -.12 + .14 * (i % 2) + w_[2], z * .9) * k], [.055 * k, .045 * k, .032 * k, .008], m.b.w(pat=RING, ps=14) if i % 2 else m.a, 10)
    for e in SIDE: s.eye(hd + V(.08, .06, .15 * e) * k, .07 * k, nrm(V(.5, .1, .8 * e)), f.get('oeil', '#f0b020'), .75, 1.05, '#ffe8b0', .3)
    A = lambda a, b, c=0: hd + V(a, b, c) * R; cornes(s, A, V(1, 0, 0), V(0, 1, 0), V(0, 0, 1), R * .8, f, m, t)
def heraut(s, f, m, t): # pose légendaire : arrière-train ramassé, poitrail haut, patte sur le rocher, ailes levées
    b, o = f.get('br', 0), f.get('ou', 0); R_ = M('#6a4438', '#a87048', PATCH, 3); s.group(); s.ell((.62, .1, .1), (.3, .26, .32), R_, .05); s.ell((.84, .0, -.06), (.2, .16, .24), R_, .05)
    y = .018 * b + .03 * o; Q, r = corps(s, [V(-1.5, -.5 + .03 * b, .1), V(-1.3, -.12 + .02 * b, .1), V(-1.0, .14, .04), V(-.66, .3, 0), V(-.34, .52, 0), V(-.02, .8 + y, 0), V(.14, 1.12 + y, 0), V(.16 - .04 * o, 1.42 + y * 1.4, 0), V(.28 - .03 * o, 1.66 + y * 1.6, 0)], [.03, .05, .09, .15, .25, .28 + .012 * b, .2, .13, .11], m)
    for e in SIDE: s.ell((-.36, .46, .16 * e), (.22, .24, .14), m.c, .07); s.ell((.0, .86 + y, .14 * e), (.18, .24, .13), m.c, .07)
    patte(s, (-.38, .46, .2), (-.06, 0, .28), .15, m, -1, 3, .1); patte(s, (-.38, .46, -.2), (-.4, 0, -.28), .15, m, -1, 3, .1); patte(s, (.06, .8 + y, .17), (.58, .36, .2), .105, m, 1, 3, .1); patte(s, (.06, .8 + y, -.17), (.3, .02, -.22), .105, m, 1, 3, .1)
    for e in SIDE: aile(s, (-.06, 1.02 + y, .15 * e), 1.18 + .05 * o, 1.0, m, 0, e, math.radians(4 + 4 * b - 30 * o), .25 * b - .5 * o)
    dos(s, Q, r, f, m, t, .1, .95); queue(s, Q, f, m, t); tete(s, (.36 - .03 * o, 1.76 + y * 1.7, 0), (1, -.12 + .03 * b + .5 * o, 0), .165, f, m, t)
PLANS = dict(her=heraut, sau=sauropode, ple=plesio, spi=spirale, vou=vouivre, rap=raptor, bru=brute, fau=fauve, lou=lourd, cui=cuir, cer=cerf, sin=singe, lev=levia, ser=serp, ois=oiseau, ins=insecte, cra=crabe, poi=poisson, rai=raie, med=meduse, spe=spectre, dra=dragon)
def bete(s, f, t): PLANS[f['plan']](s, f, mats(f, t), t)
