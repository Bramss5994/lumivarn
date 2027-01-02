"""Livre III : désert, vallée des pharaons, mer, banquise, grand large ; grottes et pyramides. Usage : python3 decor2.py dossier [préfixes]"""
import sys, os; from multiprocessing import get_context
import decor; from decor import *; import inside, labo as LB
from nouveaux import GO, BL as BLEU, TQ, SA, LIN, scarabee
NB = {'desert': ('#ecc683', '#c0a052', '#5aa04a', '#2fb4b8', '#f6e2b4', '#ff6a8a', '#9a6a3e'), 'pharaon': ('#dca864', '#b08a44', '#6a9a4a', '#2a9cae', '#efd9a8', '#3a7ae0', '#a87444'), 'mer': ('#f6e7b6', '#7cc46a', '#3fb060', '#18a8dc', '#fff4d6', '#ff7a5a', '#a8783e'), 'banquise': ('#e8f4fc', '#a8d4ec', '#8fd0f0', '#2f86c8', '#cfe2f2', '#8ab4ff', '#6a7a98'), 'large': ('#d8cfa8', '#5a9a8a', '#3a8a6a', '#1660b0', '#c8a878', '#ffb04a', '#7a5a42')}
BIO.update(NB); ICE = M('#9fdcf8', '#ffffff', TIP, gloss=1, emi=.18); GR = M('#e0b478', '#b88a50', BRICK, 4.5); GR2 = M('#e8c48c', '#c89a5c', BRICK, 3)
def palmier(s, v, lf, tk, H=1.05, n=10, fr='#c8502a', x=0, z=0):
    P = s.tube([(x, 0, z), (x + .12 - .1 * v, H * .5, z), (x + .04 + .1 * (v - 1), H, z)], [.1, .072, .058], M(tk, dark(tk, .35), RING, 26), 10); [s.cone((x, .07, z), (x + math.cos(a) * .2, 0, z + math.sin(a) * .2), .07, .03, tk, .04) for a in (.4, 2, 3.6, 5.2)]; c = P[-1]
    for i in range(n): a = i * 6.283 / n + v; d = V(math.cos(a), 0, math.sin(a)); s.group(); s.leaf(c, nrm(d + V(0, .62 - .25 * (i % 2), 0)), .66, .11, M((lf, light(lf, .18))[i % 2], light(lf, .45), VEIN), .016, -.3, .45, up=(0, 1, 0))
    [s.group().ball(c + V(.09 * math.cos(a), -.07, .09 * math.sin(a)), .055, M(fr, gloss=.6)) for a in (.5, 1.6, 2.6, 4.2)]
def hiero(s, x, y0, y1, z, w):
    n = int((y1 - y0) / .13)
    for i in range(n): y = y0 + (i + .5) * (y1 - y0) / n; s.group(); k = (i * 5 + 3) % 4; m = (BLEU, GO, TQ, M('#b8452e'))[k]; (s.ell((x, y, z), (w * .5, .025, .012), m) if k == 0 else s.ball((x, y, z), .03, m) if k == 1 else s.box((x, y, z), (w * .5, .014, .01), m, .004) if k == 2 else s.cone((x - w * .4, y, z), (x + w * .4, y, z), .02, .006, m))
def t2(s, b, v):
    g, hg, lf, wa, pa, fl, tk = BIO[b]
    if b == 'desert':
        if v < 2: palmier(s, v, lf, tk)
        else:
            m = M('#4f9a52', '#a4d878', RIB, 9); s.tube([(0, 0, 0), (0, 1.12, 0)], [.16, .14], m, 4); [(s.group(), s.tube([(0, y, 0), (.3 * z, y + .02, 0), (.34 * z, y + .36, 0)], [.085, .09, .08], m, 9), flower(s, (.34 * z, y + .44, .02), .1, 7, M('#ff6a9a', '#fff0c0', TIP), '#ffe07a', (0, 1, .5))) for y, z in ((.42, 1), (.6, -1))]; flower(s, (0, 1.22, .03), .15, 9, M('#ff6a9a', '#fff0c0', TIP), '#ffe07a', (0, 1, .5), layers=2)
    elif b == 'pharaon':
        if v == 0: s.group(); s.box((0, .07, 0), (.3, .07, .26), GR, .02); s.group(); s.box((0, .17, 0), (.23, .05, .2), GR2, .02); s.group(); s.cone((0, .2, 0), (0, 1.32, 0), .17, .115, M('#e8c48c', '#b88a50', BRICK, 2)) if 0 else [s.group().box((0, .31 + .22 * i, 0), (.155 - .012 * i, .111, .13 - .01 * i), M('#e8c48c', gloss=.1), .012) for i in range(5)]; hiero(s, 0, .26, 1.2, .135, .16); s.group(); s.gem((0, 1.3, 0), (0, 1, 0), .24, .11, GO)
        elif v == 1:
            s.group(); s.box((0, .06, 0), (.27, .06, .24), GR, .02); H = .78; s.group(); s.cone((0, .1, 0), (0, H, 0), .155, .14, M('#ecc890', '#c89a5c', RIB, 9)); [s.group().ring((0, y, 0), .155, .03, m) for y, m in ((.2, BLEU), (.62, GO), (.7, TQ))]; s.group(); s.cone((.0, H, 0), (.0, H + .16, 0), .13, .25, M('#4aa890', '#f0c860', RIB, 8)); s.group(); s.box((.06, H + .21, 0), (.24, .05, .2), GR2, .02, d=(1, .12, 0)); s.group(); s.box((.34, .06, .2), (.12, .06, .1), GR2, .02, d=(1, .3, .4))
        else: palmier(s, 2, lf, tk, .95, 9)
    elif b == 'mer':
        palmier(s, v, lf, tk, (1.0, 1.12, .8)[v], 11, '#8a5a38')
        if v == 2: palmier(s, 0, light(lf, .1), tk, .62, 8, '#8a5a38', .34, .1); s.group(); s.ell((-.25, .05, .2), (.14, .07, .1), M('#ff8a6a', '#fff0e0', RIB, 8))
    elif b == 'banquise':
        if v == 1: s.cone((0, 0, 0), (0, .5, 0), .1, .07, tk); [(s.group(), s.leaf((0, .6 + i * .25, 0), nrm(V(math.cos(a), -.42, math.sin(a))), .62 - i * .14, .15, M('#dff2ff', '#8fc4e8', VEIN), .05, -.03, .6)) for i in range(4) for a in np.arange(i * .35, 6.2 + i * .35, .7)]; s.group(); s.cone((0, 1.3, 0), (0, 1.58, 0), .08, .004, '#ffffff')
        else: [s.group().gem((.15 * i, .02, .06 * abs(i)), (.24 * i + (v - 1) * .1, 1, .08), (1.25 if v == 0 else .95) - .26 * abs(i), .19 - .03 * abs(i), ICE) for i in (0, -1, 1, 2, -2)]; fluff(s, (0, .05, .1), .3, .1, 16, M('#ffffff', '#cfe4f8', BELLY), 2, .05, (1.4, .35, .9))
    else:
        if v == 0: m = M('#8a8a94', '#5f6674', PATCH, 5); [(s if i else s.group()).box((x, y, 0), (w, h, w * .8), m, .09, d=(1, .1 * i, .2)) for i, (x, y, w, h) in enumerate(((0, .25, .34, .25), (.05, .65, .25, .24), (-.03, .98, .17, .2)))]; fluff(s, (0, 1.16, 0), .13, .08, 12, M(lf, light(lf, .35), PATCH, 14), 2, .04, (1.3, .5, 1.1)); fluff(s, (0, .04, .18), .26, .07, 14, M('#ffffff', '#bfe4f8', BELLY), 4, .05, (1.5, .25, .6))
        elif v == 1: # balise du large
            s.cone((0, .1, 0), (0, .95, 0), .2, .1, M('#f4f0e8', '#d8402e', RING, 9, gloss=.5), .01); s.group(); s.cyl((0, .98, 0), .17, .03, '#4a5068', .01); s.group(); s.ell((0, 1.12, 0), (.1, .12, .1), LED('#ffe08a')); s.group(); s.cone((0, 1.22, 0), (0, 1.38, 0), .15, .02, M('#d8402e', gloss=.6)); s.group(); s.ring((0, .5, .17), .12, .035, M('#ffffff', '#ff6a3a', STRIPE, 14), (0, .25, 1)); fluff(s, (0, .05, .05), .22, .09, 14, M('#8a8a94', '#5f6674', PATCH, 9), 2, .05, (1.4, .5, 1))
        else: palmier(s, 1, lf, tk, .9, 9, '#8a5a38')
def r2(s, b, v):
    R = np.random.RandomState(v + 4)
    if b == 'banquise': [s.group().box((.2 * i, .13 + .07 * (i == 0), .03 * i), (.2, .15 + .09 * (i == 0), .18), M('#bfe6fa', '#ffffff', PATCH, 4, gloss=1, emi=.1), .05, d=(1, .2 * i, .3)) for i in (-1, 0, 1)]; fluff(s, (0, .36, 0), .18, .06, 12, '#ffffff', 2, .05, (1.4, .35, 1)); return
    if b == 'pharaon' and v: s.group(); s.cone((0, .06, 0), (0, .36, 0), .13, .17, M('#f4e2bc', '#d0a868', RIB, 6)); s.group(); s.ball((0, .46, 0), .12, M('#3a3040')); [s.group().cone((0, .52, .05 * z), (-.02, .7, .09 * z), .04, .01, '#3a3040') for z in (1, -1)] if 0 else [s.group().cone((.07 * z, .53, 0), (.1 * z, .68, 0), .04, .01, '#3a3040') for z in (1, -1)]; s.group(); s.ring((0, .36, 0), .15, .03, GO); hiero(s, 0, .1, .34, .17, .1); return
    c = {'desert': '#d8a260', 'pharaon': '#d09a58', 'mer': '#b8a890', 'large': '#848a98'}[b]; m = M(c, light(c, .35), PATCH, 5); [(s.group() if i == 0 else s).box((.2 * math.cos(a) * (i > 0), .15 + .07 * (i == 0), .14 * math.sin(a) * (i > 0)), (.2 - .03 * i, .17 - .02 * i, .17), m, .08, d=(1, R.uniform(-.25, .25), R.uniform(-.4, .4)), k=.03) for i, a in enumerate((0, .5, 2.6, 4.4))]
    if b == 'mer': s.group(); [s.cone((.06, .3, .16), V(.06, .3, .17) + V(math.cos(a), math.sin(a), .1) * .13, .045, .015, M('#ff8a4a', '#ffd8a0', SPOT, 16), .02) for a in np.arange(.3, 6.3, 1.257)]
    if b == 'large': [s.group().ball((.18 * math.cos(a), .18 + .1 * math.sin(a * 2), .17), .035, M('#e8e0d0', '#8a7a70', RING, 30)) for a in np.arange(0, 6, .8)]
decor_tree, decor_rock = decor.tree, decor.rock
# ---------- maisons de terre crue, pour les sables ----------
def adobe(s, kind, w, h, _=0):
    W = w / 2 - .12; D = h * .3; zc = -D; H = 1.95; wl = {'heal': '#f8e8cc', 'shop': '#f2d4a4', 'market': '#eccc9c', 'house': '#f0d4a6', 'hall': '#f0d0b0', 'atelier': '#e2bd8c', 'labo': '#f0e0c8'}[kind]; rc = ROOF.get(kind, '#7a8a9a'); m = M(wl, dark(wl, .12), PATCH, 2.2, emi=.35); cr = M(light(wl, .25), emi=.2); dx = .5 if w % 2 == 0 else 0
    s.group(); s.box((0, H / 2, zc), (W, H / 2, D - .08), m, .09); s.group(); s.box((0, .1, zc), (W + .05, .11, D - .03), GR, .04); s.group(); s.box((0, H + .02, zc), (W + .06, .07, D - .02), cr, .04)
    [s.group().box((x, H + .17, -.1), (.13, .12, .07), cr, .03) for x in np.arange(-W + .15, W, .42)]; [s.group().cyl((x, H - .22, .0), .045, .12, M('#7a5230'), .01, d=(1, 0, 0), up=(0, 0, 1)) for x in np.arange(-W + .3, W - .1, .5)]
    dm = M(rc, light(rc, .4), RIB, 5, gloss=.9); s.group(); s.cyl((-W * .36, H + .22, zc), .72, .2, m, .03); s.group(); s.ell((-W * .36, H + .42, zc), (.74, .66, .74), dm); s.group(); s.ring((-W * .36, H + .42, zc), .74, .05, GO); s.group(); s.cone((-W * .36, H + 1.05, zc), (-W * .36, H + 1.4, zc), .035, .01, GO); s.group(); s.ball((-W * .36, H + 1.14, zc), .07, GO)
    s.group(); s.cyl((W * .6, H + .42, zc), .25, .46, m, .03); s.group(); s.cyl((W * .6, H + .9, zc), .31, .04, GR2, .02); s.group(); s.ell((W * .6, H + .96, zc), (.25, .28, .25), dm); s.group(); s.cone((W * .6, H + 1.2, zc), (W * .6, H + 1.42, zc), .025, .005, GO)
    def arche(x, y, a, b, mm, z=0.0): s.group(); s.box((x, y + b * .3, z), (a, b * .62, .05), mm, .02); s.ell((x, y + b * .86, z), (a, a * 1.15, .05), mm, .01)
    arche(dx, .18, .44, .95, M(rc, light(rc, .3)), -.02); arche(dx, .14, .33, .85, M('#7a4a2c', '#a8693c', PLANK, 6), .03); s.group(); s.ball((dx + .2, .5, .1), .035, GO); s.group(); s.box((dx, .03, .18), (.5, .04, .2), GR2, .03)
    for i in range(w):
        x = i - w / 2 + .5
        if abs(x - dx) < .9 or abs(x) > W - .25: continue
        arche(x, .72, .25, .52, M(rc, light(rc, .35)), -.03); arche(x, .74, .18, .44, M('#2a6a90', '#ffe0a0', GRADY, emi=.35, p={2: 1.3, 3: .7}), .01); [s.group().box((x + q, .98, .06), (.012, .28, .012), '#8a5a34', .003) for q in (-.08, 0, .08)]; s.group(); s.ell((x, .58, .1), (.3, .05, .09), M('#c8763e')); 
    [s.group().ell((dx + .58 * z, 1.05, .14), (.075, .11, .075), LED('#ffcf6a')) for z in (1, -1)]
    if kind != 'house':
        c = V(dx, H + .5, .1); d = V(0, .25, 1); q = c + nrm(d) * .1; s.group(); s.cyl(c, .34, .05, M('#ffc94a', gloss=.9), .02, d=(1, 0, 0), up=d); s.group(); s.cyl(c + nrm(d) * .03, .28, .05, '#fff8ea', .02, d=(1, 0, 0), up=d)
        if kind == 'heal': s.group(); s.ball(q + V(-.075, .05, 0), .1, '#ff6b80'); s.ball(q + V(.075, .05, 0), .1, '#ff6b80', .03); s.cone(q, q + V(0, -.16, 0), .12, .012, '#ff6b80', .05)
        if kind == 'shop': s.group(); s.box(q + V(0, -.04, 0), (.14, .11, .04), M('#b5703c'), .03); s.ring(q + V(0, .08, 0), .075, .018, '#7a4a28', (0, 0, 1)); s.ball(q + V(0, -.03, .05), .03, '#ffc94a')
        if kind == 'market': s.group(); s.cone(q + V(0, -.16, 0), q + V(0, .16, 0), .018, .018, '#6a4028'); s.cone(q + V(-.16, .11, 0), q + V(.16, .11, 0), .016, .016, '#6a4028'); [s.group().ell(q + V(.16 * z, -.04, .02), (.085, .04, .05), M('#ffc94a', gloss=1)) for z in (1, -1)]
        if kind == 'atelier': gear(s, q + V(0, -.01, .02), .19, M('#8a7a98', gloss=.8), d)
    for x in (-W + .05, W - .05): s.group(); s.cone((x, .02, .2), (x, .3, .2), .1, .15, M('#c8643a', '#f0b070', RING, 22)); [s.leaf((x, .3, .2), nrm(V(math.cos(a), 1.1, math.sin(a))), .3, .05, M('#5aa04a', '#a8d870', VEIN), .012, -.05, .5) for a in np.arange(0, 6.2, 1.05)]
# ---------- grottes ----------
def grotte(s, b):
    g, hg, lf, wa, pa, fl, tk = BIO[b]; c = mix(g, '#7a7488', .72) if b not in ('ash', 'ember') else hx('#5a4658'); m = M(c, light(c, .28), PATCH, 1.9); R = np.random.RandomState(len(b) * 3 + 1); s.group()
    for i, (x, y, z, w, h, d) in enumerate(((-1.55, .7, -.8, .95, .75, .85), (1.55, .75, -.8, .95, .8, .85), (-.85, 1.55, -1.1, .95, .8, .9), (.9, 1.6, -1.1, .9, .75, .9), (0, 2.25, -1.3, 1.0, .65, .85), (-2.05, .35, -.35, .5, .4, .45), (2.05, .32, -.35, .5, .38, .45), (0, 1.95, -.55, .95, .42, .45), (-1.05, .75, -.35, .36, .8, .36), (1.05, .75, -.35, .36, .8, .36), (-.55, 2.75, -1.35, .5, .4, .5))): s.box((x, y, z), (w, h, d), m, .3, d=(1, R.uniform(-.16, .16), R.uniform(-.3, .3)), k=.16)
    s.group(); s.ell((0, .7, -.28), (.72, .98, .34), M('#1a1028')); s.group(); s.ell((0, .55, -.02), (.5, .72, .03), M(mix('#0a0614', wa, .35), '#0a0614', GRADY, emi=.5, p={2: .1, 3: 1.1}, ink=0)); s.group(); s.box((0, .03, .1), (.7, .05, .28), M(pa), .04)
    col = M(fl, '#ffffff', TIP, gloss=1, emi=.55); [s.group().gem((x, y, z), d, L, L * .24, col) for x, y, z, d, L in ((-1.1, .3, .05, (-.3, 1, .4), .55), (-1.32, .22, .1, (-.7, 1, .4), .36), (1.15, .28, .05, (.35, 1, .4), .48), (.9, 2.45, -.75, (.3, 1, .4), .42), (-.35, 2.5, -.7, (-.2, 1, .5), .34))]
    [(s.group(), s.cone((x, 1.5 - .1 * (i % 2), -.02), (x, 1.15 - .12 * (i % 3), .0), .07, .006, M(light(c, .12)))) for i, x in enumerate((-.45, -.18, .12, .38))]
    gm = M('#ffffff', '#cfe4f8', BELLY) if b in ('snow', 'ice', 'banquise', 'cloud') else M(lf, light(lf, .35), PATCH, 9); [fluff(s, p, .3, .13, 15, gm, i, .05, (1.5, .35, .9)) for i, p in enumerate(((-.9, 2.35, -.9), (.55, 2.95, -1.2), (1.6, 1.58, -.75), (-1.8, 1.45, -.75), (-2.1, .1, .1), (2.1, .1, .1)))]
    [(s.group(), s.cone((.92 * z, .0, .22), (.92 * z, .62, .2), .035, .03, '#5a4038'), flame(s, (.92 * z, .6, .2), .34, .08, *(('#3ac0ff', '#e8fbff') if b in ('snow', 'ice', 'banquise', 'mer', 'large', 'drowned', 'abyss', 'beach', 'coral') else ('#ff8a2a', '#ffe67a')))) for z in (1, -1)]
def sph_st(s, x, z=.2): # sphinx de pierre, allongé
    m = M('#e0b070', '#b88a50', PATCH, 6); s.group(); s.box((x, .13, z - .3), (.34, .13, .8), GR, .03); s.group(); s.ell((x, .48, z - .55), (.26, .24, .5), m); [s.ell((x + .16 * q, .34, z + .12), (.085, .08, .36), m, .05) for q in (1, -1)]; s.cone((x, .5, z - .1), (x, .86, z - .02), .2, .16, m, .08); s.ell((x, .98, z + .02), (.18, .2, .18), m, .04); nm = M('#f0b428', '#2450b8', STRIPE, 13); s.group(); s.ell((x, 1.04, z - .07), (.25, .2, .2), nm); [(s.group(), s.leaf((x + .2 * q, 1.02, z - .02), (.25 * q, -1, .12), .46, .1, nm, .05, 0, .7, up=(0, 0, 1))) for q in (1, -1)]; [s.group().ell((x + .07 * q, .99, z + .185), (.035, .022, .015), '#2a2040') for q in (1, -1)]; s.group(); s.cone((x, .84, z + .14), (x, .66, z + .2), .035, .045, GO)
def pyramide(s):
    n = 15; H = 7.4; B = 5.25; zc = -5.2
    for i in range(n): q = 1 - i / (n + .0); m = M(mix('#e6ba78', '#f4d79c', i / n), '#b8864a', BRICK, 2.1); s.group(); s.box((0, H / n * (i + .5), zc), (B * q, H / n * .5, B * q), m, .035)
    s.group(); [s.tri((0, H + .35, zc), V(a, H * .865, zc + c), V(b, H * .865, zc + d), GO, .03) for a, c, b, d in ((-.85, .85, .85, .85), (.85, .85, .85, -.85), (-.85, -.85, -.85, .85))]
    s.group(); s.box((0, .95, -.25), (1.25, .95, .55), GR2, .05); s.group(); s.box((0, 1.98, -.2), (1.5, .16, .66), GR, .04); s.group(); s.box((0, 2.2, -.2), (1.35, .09, .6), GO, .03); s.group(); s.box((0, .68, .31), (.56, .72, .03), M('#1a1028'), .02); s.group(); s.ell((0, .6, .345), (.34, .5, .012), M('#4a2a10', '#ffb84a', GRADY, emi=.6, ink=0, p={2: 1.2, 3: .1})); scarabee(s, (0, 1.68, .36), .16, (0, 0, 1))
    for z in (1, -1): hiero(s, .82 * z, .2, 1.5, .32, .22); s.group(); s.cone((1.28 * z, 0, .3), (1.28 * z, 1.75, .3), .17, .15, M('#ecc890', '#c89a5c', RIB, 9)); [s.group().ring((1.28 * z, y, .3), .18, .035, m) for y, m in ((.25, BLEU), (1.4, GO), (1.52, TQ))]; s.group(); s.cone((1.28 * z, 1.72, .3), (1.28 * z, 1.95, .3), .15, .27, M('#4aa890', '#f0c860', RIB, 8)); sph_st(s, 2.6 * z, .35); s.group(); s.cone((1.85 * z, 0, .55), (1.85 * z, .55, .55), .05, .09, GO); flame(s, (1.85 * z, .55, .55), .5, .13)
    [fluff(s, (x, .05, .25), .5, .16, 14, M('#f0d090', '#dcae68', PATCH, 6), i, .06, (1.6, .22, .7)) for i, x in enumerate((-4.6, -3.7, 3.8, 4.7))]
# ---------- dans les grottes ----------
def stal(s, v, st): # stalagmites, colonnes de tombeau
    if st == 'tombe':
        if v: s.group(); s.box((0, .07, 0), (.26, .07, .22), GR, .02); s.group(); s.cone((0, .1, 0), (0, 1.15, 0), .17, .15, M('#dcb276', '#a87c48', RIB, 9)); [s.group().ring((0, y, 0), .17, .035, m) for y, m in ((.25, BLEU), (.9, GO), (1.02, TQ))]; s.group(); s.cone((0, 1.14, 0), (0, 1.34, 0), .14, .27, M('#4aa890', '#f0c860', RIB, 8)); s.group(); s.box((0, 1.4, 0), (.28, .06, .24), GR2, .02)
        else: s.group(); s.box((0, .07, 0), (.28, .07, .24), GR, .02); s.group(); s.cone((0, .1, 0), (.02, .55, 0), .17, .16, M('#dcb276', '#a87c48', RIB, 9)); s.group(); s.ring((0, .25, 0), .17, .035, BLEU); s.group(); s.box((.3, .09, .15), (.14, .08, .1), GR2, .03, d=(1, .4, .3))
        return
    c = {'roche': '#8a7f9a', 'glace': '#a8dcf4', 'lave': '#5a4650'}[st]; m = M(c, light(c, .4), RING, 9, gloss=1 if st == 'glace' else .2, emi=.1 if st == 'glace' else 0); s.group(); [s.cone((x, 0, z), (x + .03, h, z), r, .012, m, .06) for x, z, h, r in (((0, 0, 1.05, .2), (.24, .08, .62, .14), (-.24, .06, .48, .13)) if v else ((0, 0, .6, .18), (-.2, .1, .36, .12), (.22, .1, .28, .1)))]
    cm = M({'roche': '#b46cff', 'glace': '#6ae0ff', 'lave': '#ff8a2a'}[st], '#ffffff', TIP, gloss=1, emi=.6); [s.group().gem((x, .02, .16), d, L, L * .24, cm) for x, d, L in ((.12, (.4, 1, .4), .3), (-.1, (-.5, 1, .5), .22))]
def pousse(s, v, st): # ce qui pousse dans le noir : champignons lumineux, cristaux, os et jarres
    R = np.random.RandomState(v + 21)
    if st == 'tombe':
        for i in range(5): x, z = (i - 2) * .2 + R.uniform(-.05, .05), R.uniform(-.15, .2); s.group(); (s.tube([(x, .02, z), (x + .05, .16, z), (x + .16, .2, z)], [.028, .024, .03], '#f4ecd8', 5) if (i + v) % 2 else (s.ell((x, .1, z), (.075, .1, .075), M('#c8763e', '#f0b070', RING, 24)), s.cone((x, .18, z), (x, .25, z), .03, .045, '#c8763e')))
        [(s.group(), s.leaf((x, 0, .1), nrm(V(R.uniform(-.4, .4), 1, .1)), .3, .03, M('#c0a052', '#f0e0a0', TIP), .01, .05, .4)) for x in np.arange(-.45, .5, .13)]; return
    col = {'roche': '#4ad8c8', 'glace': '#8adcff', 'lave': '#ff9a3a'}[st]; cp = M(col, '#ffffff', SPOT, 9, emi=.55)
    for i in range(7): x, z = (i - 3) * .155 + R.uniform(-.03, .03), R.uniform(-.16, .2); h = R.uniform(.12, .32); s.group(); (s.gem((x, 0, z), (R.uniform(-.3, .3), 1, .1), h * 1.2, h * .26, M(col, '#ffffff', TIP, gloss=1, emi=.5)) if st == 'glace' or (i + v) % 3 == 0 else (s.tube([(x, 0, z), (x + .02, h, z)], [.022, .018], '#e8e0f0', 3), s.ell((x + .02, h, z), (.075 + h * .12, .05 + h * .08, .075 + h * .12), cp)))
J = {}
for b in NB:
    for v in range(3): J[f'tree_{b}_{v}'] = (t2, (b, v), 128, 160, 82)
    for v in range(2): J[f'rock_{b}_{v}'] = (r2, (b, v), 72, 68, 82); J[f'grass_{b}_{v}'] = (tuftg, (b, v), 80, 62, 66); J[f'flower_{b}_{v}'] = (blossom, (b, v), 56, 52, 72)
for b in BIO:
    if b not in ('desert', 'pharaon'): J[f'grotte_{b}'] = (grotte, (b,), 384, 300, 64, None, 20)
J['pyramide'] = (pyramide, (), 768, 620, 64, None, 20)
for st in ('roche', 'glace', 'lave', 'tombe'):
    for v in range(2): J[f'stal_{st}_{v}'] = (stal, (v, st), 96, 140, 82); J[f'pousse_{st}_{v}'] = (pousse, (v, st), 80, 62, 66)
for k, w, h in (('heal', 5, 4), ('shop', 5, 4), ('market', 6, 4), ('house', 4, 4), ('atelier', 5, 4)): J[f'b_{k}_2'] = (adobe, (k, w, h), w * 64 + 64, 300, 64, None, 20)
if __name__ == '__main__':
    O = sys.argv[1]; os.makedirs(O, exist_ok=True); ks = [k for k in J if len(sys.argv) < 3 or any(k.startswith(q) for q in sys.argv[2].split(','))]
    def run(k): f, a, W, H, *p = J[k]; i = shot(f, a, W, H, *p); i.save(f'{O}/{k}.webp', quality=92, method=6); return k
    with get_context('fork').Pool(2) as P: P.map(run, ks, 1)
    print('ok', len(ks))
