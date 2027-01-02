"""Décors : face avant vers +z, caméra plongeante."""
from fam5 import *
BIO = { # sol, herbe haute, feuillage, eau, chemin, fleur, tronc
 'prairie': ('#86cc5c', '#3f9c48', '#4fae46', '#3a9ee6', '#e6c98e', '#ff7f9a', '#86593a'), 'forest': ('#5fa653', '#2c7549', '#2f8452', '#3a88bd', '#b99a68', '#c9a0ff', '#6a4630'), 'beach': ('#f4e2a8', '#a2c45a', '#58b362', '#34bcdc', '#fff2cc', '#ff8f6a', '#a87850'), 'gold': ('#e8c45c', '#c08a30', '#e09a3a', '#4aa6cc', '#f5e4b0', '#e0553a', '#7a4f36'),
 'canyon': ('#e39d60', '#b0783e', '#6fa04e', '#3fa8b0', '#f4cc98', '#ffd75a', '#8a5a3a'), 'swamp': ('#74926a', '#486a52', '#4f7a60', '#5b789a', '#a89c76', '#b98fe8', '#4f4a44'), 'ash': ('#7c6e82', '#a0524a', '#a04a3a', '#ff7a30', '#ab9ca4', '#ffb84a', '#40333f'), 'snow': ('#ecf4fc', '#a4cfe4', '#4f93a8', '#66b6e8', '#cdd6ec', '#7fa0ff', '#6a5248'),
 'ice': ('#d2e8f7', '#8fbce4', '#6a9ad8', '#4a96e0', '#aebbd8', '#f0f8ff', '#5a5a7a'), 'storm': ('#827eb2', '#5a5596', '#6a5ac0', '#4a78c8', '#b8adc2', '#ffe05a', '#3e3656'), 'star': ('#5c559e', '#8a68cc', '#a868d8', '#3f66d8', '#b2a4e6', '#ffe28a', '#4a3a72'), 'drowned': ('#4f9a8a', '#2f6a78', '#3aa890', '#2f7ab0', '#a8c0a0', '#ff9ac8', '#4a5a5a'),
 'mecha': ('#a89a8a', '#7a8a6a', '#8a9a5a', '#4a8a9a', '#8c98a8', '#5af0ff', '#6a5a4a'), 'orchard': ('#9ad890', '#3fa583', '#ff9ac8', '#45a8f0', '#f3dca8', '#ff8fc0', '#7a5a5a'), 'glass': ('#f0d0b8', '#d89a8a', '#8fd8d0', '#6ad0e0', '#fbeee0', '#c88aff', '#8a6a70'), 'abyss': ('#2f4a7a', '#3a7aa0', '#4ad0c0', '#1f3a8a', '#6a80b0', '#ff8af0', '#3a3a6a'),
 'cloud': ('#dceef4', '#9fcfe6', '#ffc4da', '#6aaef4', '#fbe9c6', '#ffcf4a', '#a88fb0'), 'coral': ('#ffdcb4', '#ff8f8a', '#ff6a86', '#22c4c4', '#fff3de', '#ffe04a', '#d8566a'), 'fungi': ('#8f9a62', '#7a56a4', '#e0506a', '#5a76c0', '#ccb49e', '#7affd0', '#f2e4d0'), 'ember': ('#6a4450', '#e88a2a', '#ffb43a', '#ff9a1e', '#dcbc80', '#fff0a0', '#3c2638')}
def tree(s, b, v):
    g, hg, lf, wa, pa, fl, tk = BIO[b]; bk = M(tk, dark(tk, .35), FUR, 9); R = np.random.RandomState(v * 7 + len(b)); ms = [M(lf, light(lf, .3), PATCH, 7), M(dark(lf, .18), lf, PATCH, 7), M(light(lf, .14), light(lf, .4), PATCH, 7)]
    root = lambda r, n=5: [s.cone((0, .1, 0), (math.cos(a) * r * 2.4, .0, math.sin(a) * r * 2.4), r * .7, r * .25, bk, .05) for a in np.arange(.3, 6.3, 6.28 / n)]
    if b in ('prairie', 'forest', 'gold', 'orchard', 'drowned', 'swamp', 'star', 'mecha'):
        H = (.62, .72, .55)[v]; s.tube([(0, 0, 0), (.04 * (v - 1), H * .5, 0), (0, H, 0)], [.13, .095, .08], bk, 8); root(.11); [s.cone((0, H * .75, 0), (math.cos(a) * .3, H + .15, math.sin(a) * .3), .05, .03, bk, .04) for a in (.4, 2.6, 4.6)]; n = 20 + 5 * v; W = .44 + .03 * v
        for i in range(n): t = (i + .5) / n; ph = math.acos(1 - 2 * t); a = i * 2.4; p = V(math.sin(ph) * math.cos(a) * W, H + .42 + math.cos(ph) * (.34 if b != 'swamp' else .24), math.sin(ph) * math.sin(a) * W); s.group(); s.ball(p, R.uniform(.15, .215), ms[i % 3]); [s.ball(p + nrm(R.randn(3)) * .13, .085, ms[i % 3], .03) for _ in range(2)]
        s.group(); s.ell((0, H + .4, 0), (W, .33, W), ms[1])
        if v == 1:
            for i in range(9): a = i * 2.4; p = V(math.cos(a) * .5, H + .42 + .33 * math.sin(i * 1.9), abs(math.sin(a)) * .48 + .08); (flower(s, p, .1, 5, M(fl, '#ffffff', TIP), '#ffe07a', (0, .3, 1)) if b in ('forest', 'star', 'drowned', 'swamp') else (s.group(), s.ball(p, .06, M(fl, gloss=.8))))
        if b == 'swamp': [(s.group(), s.tube([(math.cos(a) * .42, H + .3, math.sin(a) * .42), (math.cos(a) * .46, H, math.sin(a) * .46), (math.cos(a) * .44, H - .25 - .08 * (i % 2), math.sin(a) * .44)], [.035, .025, .006], M('#8aa070'), 7)) for i, a in enumerate(np.arange(.2, 6.2, .7))]
        if b == 'mecha' and v != 1: [s.group().ball((.4 * math.cos(a), H + .5, .45 * abs(math.sin(a)) + .05), .035, LED('#5af0ff')) for a in (1, 2.2, 3.6)]
    elif b == 'beach':
        P = s.tube([(0, 0, 0), (.1 - .1 * v, .5, 0), (.05 + .1 * (v - 1), 1., 0)], [.1, .075, .06], M(tk, dark(tk, .35), RING, 26), 10); root(.07, 4); c = P[-1]
        for i in range(9): a = i * .7 + v; d = V(math.cos(a), 0, math.sin(a)); (s.group(), s.leaf(c, nrm(d + V(0, .55, 0)), .62, .1, M(lf, light(lf, .35), VEIN), .016, -.28, .45, up=(0, 1, 0)))
        [s.group().ball(c + V(.08 * math.cos(a), -.05, .08 * math.sin(a)), .065, M('#8a5a38')) for a in (.5, 2.2, 4)]
    elif b in ('canyon', 'glass'):
        m = M(lf, dark(lf, .3), RIB, 1, gloss=.9 if b == 'glass' else 0)
        if b == 'canyon': s.tube([(0, 0, 0), (0, .95 + .1 * v, 0)], [.15, .13], m, 4); [(s.group(), s.tube([(0, .4 + .14 * i, 0), (.3 * z, .42 + .14 * i, 0), (.33 * z, .72 + .12 * i, 0)], [.085, .09, .08], m, 9), flower(s, (.33 * z, .8 + .12 * i, .02), .1, 6, M(fl, '#ffffff', TIP), '#ff8a5a', (0, 1, .4))) for i, z in enumerate((1, -1)[:1 + (v > 0)])]; flower(s, (0, 1.08 + .1 * v, .02), .15, 7, M(fl, '#ffffff', TIP), '#ff8a5a', (0, 1, .4)); [s.group().cone((.14 * math.sin(a), y, .14 * math.cos(a)), (.19 * math.sin(a), y + .02, .2 * math.cos(a)), .008, .002, '#fff8e0') for y in np.arange(.2, .95, .17) for a in (-.9, 0, .9)]
        else: [s.group().gem((.12 * i, .1, .05 * abs(i)), (.3 * i, 1, .1), .95 - .22 * abs(i) + .1 * v, .15 - .02 * abs(i), M(lf, '#ffffff', GRADY, gloss=1, emi=.2, p={2: .2, 3: 1.2})) for i in (0, -1, 1, 2, -2)]
    elif b in ('snow', 'ice'):
        s.cone((0, 0, 0), (0, .5, 0), .1, .07, bk); root(.08, 4); n = 4
        for i in range(n):
            y = .32 + i * .27; W = .5 - i * .115
            for j in range(9): a = j * .698 + i * .35; d = V(math.cos(a), -.5, math.sin(a)); s.group(); s.leaf((0, y + .26, 0), nrm(d), W * 1.25, .15 - .02 * i, M(lf, dark(lf, .25), VEIN), .05, -.03, .6, up=(0, 1, 0)); s.leaf((0, y + .3, 0), nrm(d), W * .95, .115 - .018 * i, M('#ffffff', '#cfe4f8', BELLY), .05, -.03, .55, up=(0, 1, 0))
        s.group(); s.cone((0, 1.35, 0), (0, 1.62, 0), .08, .004, '#ffffff')
    elif b == 'cloud': # arbres à nuages roses
        H = (.55, .7, .5)[v]; s.tube([(0, 0, 0), (.06 * (v - 1), H * .5, 0), (0, H, 0)], [.1, .07, .06], bk, 8); root(.085, 4)
        for i, (x, y, z, q) in enumerate(((0, .42, 0, .34), (-.34, .28, .08, .24), (.34, .3, .06, .25), (.02, .22, .24, .24), (0, .74, -.02, .22))): s.group(); fluff(s, (x, H + y, z), q * .72, q * .55, 15, M(('#ffffff', lf, light(lf, .4))[(i + v) % 3], (lf, light(lf, .5), '#ffffff')[(i + v) % 3], BELLY), i + v, .06, (1.15, .8, 1))
        if v == 1: [s.group().gem((.3 * math.cos(a), H + .1, .32 * abs(math.sin(a)) + .08), (0, -1, 0), .16, .03, M(fl, '#ffffff', TIP, emi=.5)) for a in (.6, 1.5, 2.5)]
    elif b == 'coral': # coraux géants
        cs = [M(lf, light(lf, .5), TIP), M('#ff9a5a', '#ffe8b0', TIP), M('#c86ae0', '#ffd0ff', TIP)][v]; R2 = np.random.RandomState(v + 2)
        def br(p, d, L, r, n):
            e = p + nrm(d) * L; s.group(); s.tube([p, (p + e) / 2 + V(.02, .02, 0), e], [r, r * .85, r * .7], cs, 5); [br(e, nrm(d) + V(q, .25, R2.uniform(-.25, .35)), L * .76, r * .68, n - 1) for q in ((-.62, .6) if n % 2 else (-.5, .05, .62))] if n else s.ball(e, r * 1.05, light(lf, .55) if v == 0 else '#fff0c0')
        [br(V(x, 0, .0), V(x * 2.4, 1, 0), .42 - .05 * abs(x) * 4, .085, 2) for x in (-.13, .13)]
        if v == 2: s.group(); s.ell((.0, .1, .16), (.3, .13, .16), M('#ffb06a', '#ffe8c0', PATCH, 9))
    elif b == 'fungi': # champignons géants
        for i, (x, z, H, W) in enumerate((((0, 0, .95, .5),), ((-.12, -.04, 1.05, .38), (.26, .1, .62, .28)), ((.1, 0, .8, .42), (-.27, .08, .5, .24), (.36, .14, .36, .17)))[v]):
            cp = M((lf, '#8a5ae0', '#ffa02e')[(i + v) % 3], '#fff4e8', SPOT, 3.2, emi=.08); s.group(); s.tube([(x, 0, z), (x + .04, H * .5, z), (x, H, z)], [.17 * W * 2, .1 * W * 2, .11 * W * 2], M(tk, '#cbb0a0', RIB, 9), 7); s.group(); s.ell((x, H + W * .12, z), (W, W * .62, W), cp); s.group(); s.cyl((x, H - .0, z), W * .9, .025, M('#fff0e0', '#d8a8b8', STRIPE, 44), .02); s.group(); s.ring((x, H * .7, z), .13 * W * 2, .03, M('#fff8ec')); [s.group().ball((x + W * .8 * math.cos(a), H - .1 - .04 * (q % 2), z + W * .75 * abs(math.sin(a))), .024, M(fl, emi=.9)) for q, a in enumerate((.4, 1.1, 1.8, 2.6))]
    elif b == 'ember': # arbres-braises, feuilles de lumière
        P = s.tube([(0, 0, 0), (.06 * (v - 1), .4, 0), (0, .78, 0)], [.13, .09, .06], bk, 9); root(.1); lv = [M(lf, '#fff6c0', VEIN, emi=.45), M('#ff7a2a', '#ffe08a', VEIN, emi=.4), M('#ffd86a', '#ffffff', VEIN, emi=.5)]; g2 = np.random.RandomState(v + 9); s.group(); s.ell((0, 1.04, 0), (.3, .26, .28), M('#c8501e', '#ffb03a', PATCH, 6, emi=.3)); [(s.group(), s.leaf(q * .7 + V(0, 1.02, 0), nrm(q + V(0, .2, 0)), .3, .085, lv[i % 3], .018, 0, .5, up=g2.randn(3))) for i in range(46 + 8 * v) for q in [nrm(g2.randn(3) + V(0, .15, .3)) * V(.5, .42, .46)]]; [s.group().ball((.55 * math.cos(a), 1.05 + .4 * math.sin(a * 2), .4 * math.sin(a)), .022, LED('#fff0a0')) for a in np.arange(.3, 6.2, .9)]
    else: # cendre, orage, abysses : arbres tordus
        P = s.tube([(0, 0, 0), (.08 * (v - 1) + .04, .35, 0), (-.06, .68, 0)], [.13, .09, .065], bk, 9); root(.1); tips = []
        for i, a in enumerate(np.arange(.2, 6.2, 1.05)): e = V(math.cos(a) * .44, .98 + .15 * math.sin(i * 2.3), math.sin(a) * .36); s.tube([P[-2], (P[-1] + e) / 2 + V(0, .08, 0), e], [.05, .035, .015], bk, 6); tips.append(e)
        for i, e in enumerate(tips): (fluff(s, e, .08, .08, 9, ms[i % 3], i, .04, (1.3, .8, 1.2)) if b != 'abyss' else (s.group(), s.ball(e, .11, M(lf, '#ffffff', SPOT, 12, emi=.55)))) ; (s.group().ball(e + V(.05, .1, .1), .045, M(fl, emi=.7)) if v == 1 else None)
def rock(s, b, v):
    g = BIO[b][0]; c = mix(g, '#8a8698', .7) if b != 'ash' else hx('#54465c'); m = M(c, light(c, .3), PATCH, 5); R = np.random.RandomState(v + 3); [(s.group() if i == 0 else s).box((.2 * math.cos(a) * (i > 0), .15 + .07 * (i == 0), .14 * math.sin(a) * (i > 0)), (.2 - .03 * i, .17 - .02 * i + .06 * (i == 0), .17 - .02 * i), m, .07, d=(1, R.uniform(-.4, .4), R.uniform(-.5, .5)), k=.04) for i, a in enumerate((0, .6, 3.6, 5)[:3 + v])]
    if b in ('snow', 'ice'): s.ell((0, .38, 0), (.2, .07, .16), '#ffffff', .06)
    elif b in ('glass', 'abyss', 'star', 'ember'): [s.group().gem((.1 * i, .2, .05), (.3 * i, 1, .3), .35, .07, M(BIO[b][5], '#ffffff', TIP, gloss=1, emi=.35)) for i in (-1, 0, 1)]
    elif b == 'cloud': fluff(s, (0, .1, .12), .2, .09, 16, M('#ffffff', '#cfe4f8', BELLY), 2, .05, (1.6, .5, .9))
    elif b == 'coral': [(s.group(), s.tube([(.12 * i, .2, .1), (.17 * i, .42, .1), (.22 * i, .56, .12)], [.035, .03, .022], M(('#ff6a86', '#ffb04a', '#c86ae0')[i + 1], '#fff0d0', TIP), 5)) for i in (-1, 0, 1)]; flower(s, (.12, .24, .2), .1, 7, M('#ffe04a', '#ffffff', TIP), '#ff8a5a', (0, .5, 1))
    elif b == 'mecha': gear(s, (.05, .26, .17), .15, M('#b8763a', gloss=.7), (0, .3, 1))
    else: fluff(s, (-.08, .36, .0), .1, .05, 12, M(BIO[b][2], light(BIO[b][2], .35), PATCH, 14), 2, .04, (1.5, .35, 1.1))
def tuftg(s, b, v): # touffe d'herbe haute
    hg = BIO[b][1]; R = np.random.RandomState(v + 11); ms = [M(hg, light(hg, .4), TIP), M(dark(hg, .2), hg, TIP), M(light(hg, .15), light(hg, .55), TIP)]
    for i in range(26): x = (i % 9 - 4) * .115 + R.uniform(-.03, .03); z = (i // 9 - 1) * .16; s.group(); s.leaf((x, 0, z), nrm(V(R.uniform(-.45, .45) + (.25 if v else 0), 1, .12)), R.uniform(.34, .52), .045, ms[i % 3], .012, R.uniform(-.08, .08), .35, up=(1, .1, .1))
def blossom(s, b, v):
    g, hg, lf, wa, pa, fl, tk = BIO[b]
    for i, (x, z) in enumerate(((-.2, .05), (.16, .12), (.02, -.14))): H = .2 + .05 * (i % 2); s.group(); s.tube([(x, 0, z), (x + .02, H, z)], [.014, .01], '#4f9a4a', 3); s.leaf((x, .05, z), (1, .6, .2), .13, .035, '#5cae50', .01).leaf((x, .04, z), (-1, .7, .2), .12, .035, '#5cae50', .01); flower(s, (x + .02, H, z), .12, 6, M(fl if v == 0 else '#fff3d8', '#ffffff' if v == 0 else fl, TIP), '#ffd04a', (.1, 1, .8), .42, .35)
ROOF = {'heal': '#3fb8a4', 'shop': '#ee9436', 'circle': '#6a4ac0', 'market': '#3d7ad8', 'house': '#cc5a42', 'hall': '#b8426a'}
def house(s, kind, w, h, cold=0):
    """w x h cases ; 1 unité = 1 case. Base du mur avant à z = 0."""
    W = w / 2 - .12; D = h * .3; zc = -D; H = 1.75 if kind != 'circle' else 2.5; wl = {'heal': '#fff3de', 'shop': '#ffeccb', 'circle': '#d8d0f0', 'market': '#f6eede', 'house': '#f6e4c6', 'hall': '#f4dce0', 'atelier': '#ecd8c4', 'labo': '#e4eef6'}[kind]; wd = M('#8a5a3a', '#6a4028', PLANK, 4); st = M('#a8a0b8', '#7a7290', BRICK, 3.2); rc = ROOF[kind]; rf = M(rc, dark(rc, .42), TILE, 3.4)
    s.group(); s.box((0, H / 2, zc), (W, H / 2, D - .08), M(wl, emi=.5), .03); s.group(); s.box((0, .16, zc), (W + .06, .17, D - .02), st, .03)
    [s.group().box((x, H / 2, .0 - .06), (.065, H / 2, .065), wd, .02) for x in (-W, W)]; s.group(); s.box((0, H * .66 if kind == 'circle' else .78, -.06), (W, .05, .05), wd, .015)
    if kind != 'circle':
        rise = 1.25; [(s.group(), s.tri((W * z, H - .1, zc - D), (W * z, H - .1, zc + D), (W * z, H + rise - .06, zc), M(wl), .05), s.group(), s.cone((W * z * 1.01, H, zc), (W * z * 1.01, H + rise - .1, zc), .05, .05, wd), s.cone((W * z * 1.01, H, zc - D), (W * z * 1.01, H, zc + D), .05, .05, wd)) for z in (1, -1)]; [(s.group(), s.box((0, H + rise / 2 - .02, zc + q * (D * .5 + .04)), (W + .24, .06, math.hypot(D * .5, rise * .5) + .07), rf, .03, d=(1, 0, 0), up=(0, D, q * rise))) for q in (1, -1)]; s.group(); s.cyl((0, H + rise - .0, zc), .085, W + .32, M(light(rc, .25)), .03, d=(0, 1, 0), up=(1, 0, 0)); s.group(); s.box((W * .55, H + rise * .9, zc - .2), (.16, .42, .16), M('#b0705a', '#7a4a44', BRICK, 5), .02); s.box((W * .55, H + rise * .9 + .42, zc - .2), (.2, .05, .2), st, .02)
        if cold: [(s.group(), s.ell((x, H + .1, .1), (.3, .1, .16), M('#ffffff', '#cfe2f6', BELLY))) for x in np.arange(-W, W + .1, .42)]; s.group(); s.box((0, H + rise + .03, zc), (W + .28, .1, .26), M('#ffffff', '#d8e8f8', BELLY), .09)
    else:
        s.group(); s.box((0, H + .1, zc), (W + .18, .12, D + .08), st, .04); [(s.group(), s.box((0, H + .3 + .52 * i, zc), (W * (.84 - .2 * i), .26, D * (.84 - .2 * i)), M('#e2dcf4', '#a89ad0', BRICK, 3), .03), s.group().box((0, H + .56 + .52 * i, zc), (W * (.9 - .2 * i), .06, D * (.92 - .2 * i)), M(rc, light(rc, .25), TILE, 4), .03), [s.group().box((x * W * (.62 - .16 * i), H + .3 + .52 * i, zc + D * (.84 - .2 * i) + .01), (.11, .14, .03), LED('#ffd98a'), .02) for x in (-1, -.5, 0, .5, 1)]) for i in range(3)]; s.group(); s.cone((0, H + 1.85, zc), (0, H + 2.5, zc), .42, .02, M(rc, light(rc, .3), RIB, 7)); s.group(); s.ball((0, H + 2.55, zc), .1, M('#ffc63a', gloss=1)); flame(s, (0, H + 2.6, zc), .5, .12); [(s.group(), s.box((x, H * .62, .1), (.24, .5, .02), M(rc, '#ffd98a', STRIPE, 11), .01)) for x in (-W * .67, W * .1, W * .67)]; [(s.group(), s.cyl((x, H / 2, .22), .17, H / 2, M('#f0ecfa', '#b8b0d8', RIB, 8), .02), s.box((x, .1, .22), (.25, .1, .25), st, .03), s.box((x, H - .06, .22), (.25, .09, .25), st, .03), flame(s, (x, H + .2, .22), .5, .13)) for x in (-W * .92, -W * .42, W * .42, W * .92)]; s.group(); s.box((0, H + .06, .18), (W + .16, .1, .28), st, .03)
    off = .5 if w % 2 == 0 else 0; dx = off; s.group(); s.box((dx, .56, -.04), (.42, .58, .07), wd, .05); s.group(); s.box((dx, .54, .02), (.33, .52, .05), M('#a8693c' if kind != 'circle' else '#3a2468', '#7a4628' if kind != 'circle' else '#5a3a90', PLANK, 5), .04); s.group(); s.ball((dx + .22, .5, .09), .04, M('#ffc94a', gloss=1)); s.group(); s.box((dx, .03, .18), (.5, .04, .2), st, .03)
    if kind == 'circle': s.group(); s.ell((dx, .6, .08), (.2, .34, .04), LED('#c88aff'))
    else: aw = M(rc, '#fff6e6', STRIPE, 9); (s.group(), s.box((dx, 1.2, .2), (.62, .035, .28), aw, .02, d=(1, 0, 0), up=(0, 1, .45)))
    for i in range(w):
        x = i - w / 2 + .5
        if abs(x - dx) < (.9 if kind != 'circle' else 1.4) or abs(x) > W - .25: continue
        s.group(); s.box((x, .98, -.05), (.3, .3, .06), wd, .03); s.group(); s.box((x, .98, .0), (.24, .24, .03), M('#8fd0f0', '#ffe9a8', GRADY, gloss=.5, emi=.25, p={2: 1.2, 3: .75}), .01); s.group(); s.box((x, .98, .035), (.02, .24, .015), wd, .004); s.box((x, .98, .035), (.24, .02, .015), wd, .004); s.group(); s.box((x, .62, .1), (.32, .07, .09), M('#9a6238'), .03); fluff(s, (x, .73, .1), .1, .06, 9, M('#4fa850', '#8fd870', PATCH, 14), i, .03, (2.6, .5, .9)); [s.group().ball((x + .1 * j, .78, .17), .038, ('#ff6f8f', '#ffd45a', '#ffffff', '#ff9a5a', '#c88aff')[(j + i) % 5]) for j in (-2, -1, 0, 1, 2)]
    [(s.group(), s.tube([(dx + .58 * z, 1.05, 0), (dx + .6 * z, 1.1, .16)], [.018, .018], '#4a3a4a', 3), s.group().ell((dx + .6 * z, .95, .17), (.07, .1, .07), LED('#ffdf8a')), s.group().cone((dx + .6 * z, 1.04, .17), (dx + .6 * z, 1.13, .17), .08, .02, '#4a3a4a')) for z in (1, -1)]
    if kind not in ('house',):
        c = V(dx, (H + .5) if kind != 'circle' else H * .74, .1 if kind != 'circle' else .1); d = V(0, .25, 1); s.group(); s.cyl(c, .34, .05, M('#ffc94a', gloss=.9), .02, d=(1, 0, 0), up=d); s.group(); s.cyl(c + nrm(d) * .03, .28, .05, '#fff8ea', .02, d=(1, 0, 0), up=d); q = c + nrm(d) * .1
        if kind == 'heal': s.group(); s.ball(q + V(-.075, .05, 0), .1, '#ff6b80'); s.ball(q + V(.075, .05, 0), .1, '#ff6b80', .03); s.cone(q + V(0, .0, 0), q + V(0, -.16, 0), .12, .012, '#ff6b80', .05)
        if kind == 'shop': s.group(); s.box(q + V(0, -.04, 0), (.14, .11, .04), M('#b5703c'), .03); s.ring(q + V(0, .08, 0), .075, .018, '#7a4a28', (0, 0, 1)); s.ball(q + V(0, -.03, .05), .03, '#ffc94a')
        if kind == 'market': s.group(); s.cone(q + V(0, -.16, 0), q + V(0, .16, 0), .018, .018, '#6a4028'); s.cone(q + V(-.16, .11, 0), q + V(.16, .11, 0), .016, .016, '#6a4028'); [s.group().ell(q + V(.16 * z, -.04, .02), (.085, .04, .05), M('#ffc94a', gloss=1)) for z in (1, -1)]
        if kind == 'labo': s.group(); s.cone(q + V(0, -.16, .02), q + V(0, .03, .02), .15, .05, M('#7affd8', '#3a9cff', GRADY, gloss=1, emi=.4)); s.cyl(q + V(0, .1, .02), .045, .08, '#ffffff'); s.group(); s.ball(q + V(.02, -.09, .1), .03, '#ffffff')
        if kind == 'atelier': gear(s, q + V(0, -.01, .02), .19, M('#8a7a98', gloss=.8), d)
        if kind in ('circle', 'hall'): flame(s, q + V(0, -.16, .02), .34, .09)
    [fluff(s, (x, .1, .12), .13, .08, 10, M('#4fa850' if not cold else '#8ab8c0', '#8fd870' if not cold else '#ffffff', PATCH, 9), 3, .04, (1.2, .8, .7)) for x in (-W - .02, W + .02)]
def altar(s, lit): st = M('#a99cca', '#7a6a9a', BRICK, 4); s.cyl((0, .08, 0), .56, .08, st, .03); s.group(); s.cyl((0, .2, 0), .42, .06, st, .02); s.group(); s.cone((0, .24, 0), (0, .75, 0), .2, .15, M('#c8bce4', '#8a7ab0', RIB, 8)); s.group(); s.cyl((0, .8, 0), .28, .06, st, .03); [s.group().gem((math.cos(a) * .48, .16, math.sin(a) * .48), (math.cos(a) * .2, 1, math.sin(a) * .2), .34, .07, M('#b46cff' if lit else '#7a7088', '#ffffff' if lit else '#a098b0', TIP, emi=.5 if lit else 0)) for a in (.5, 2.6, 4.1, 5.6)]; (flame(s, (0, .84, 0), .5, .13, '#a04aff', '#ffc0ff') if lit else None)
def statue(s, v): # statue d'Écho gardien, socle gravé
    st = M('#9fb0b8', '#6f8290', PATCH, 4); s.group(); s.box((0, .13, 0), (.36, .13, .3), M('#8a98a4', '#5f7080', BRICK, 5), .03); s.group(); s.box((0, .3, 0), (.28, .05, .24), st, .02); q = S(); [f27, f21, f29][v](q, 1); g0 = s.g + 1
    for p, n in zip(q.p, q.names): # recopie en pierre, tournée vers le spectateur
        p = list(p); rot = lambda a: [a[2] * .62, a[1] * .62 + .34, a[0] * .62]; rv = lambda a: [a[2], a[1], a[0]]; p[1] += g0; p[2] *= .62; eye = p[3] == 20; p[3:8] = [12, 6, .15, 0, .8]
        if p[0] == 7: p[14:17] = rot(p[14:17])
        else: p[14:17] = [x * .62 for x in p[14:17]] if p[0] != 2 else [x * .62 for x in p[14:17]]
        if p[0] == 2: p[36:40] = [p[36] * .62, p[37], p[38] * .62, p[39]]
        elif p[0] in (3, 6, 7): p[36] *= .62
        p[8:11] = rot(p[8:11]); p[11:14] = rot(p[11:14]); m = [rv(p[17 + 3 * i:20 + 3 * i]) for i in range(3)]; p[17:26] = sum(m, []); c, d = ((.62, .7, .74), (.42, .52, .6)) if not eye else ((.5, .95, .85), (.3, .8, .8)); p[26:29] = c; p[29:32] = d; p[6 + 0] = .8 if eye else .0; p[7] = .8; p[32:36] = rot(p[32:35]) + [p[35] * .62]; s.p.append(p); s.names.append(0)
    s.g = g0 + q.g + 1; fluff(s, (-.25, .28, .2), .07, .04, 8, M('#6fae4a', '#a5d66a', PATCH, 14), 2, .03, (1.2, .5, 1))
def bench(s): wd = M('#b8763f', '#8a5230', PLANK, 6); [(s.group(), s.box((.38 * z, .16, .0), (.05, .16, .18), M('#6a5a78'), .02), s.box((.38 * z, .48, -.18), (.045, .22, .04), M('#6a5a78'), .02)) for z in (1, -1)]; [s.group().box((0, .34, -.13 + .12 * i), (.5, .03, .05), wd, .015) for i in range(3)]; [s.group().box((0, .5 + .13 * i, -.2), (.5, .05, .025), wd, .015) for i in range(2)]; s.group(); s.ell((.0, .4, .0), (.2, .05, .15), M('#e0607a', '#ffd8a0', STRIPE, 24))
def crystal(s): [s.group().gem((0, .12, 0), d, L, .1, M('#ffd95a', '#ffffff', TIP, gloss=1, emi=.45)) for d, L in (((0, 1, 0), .5), ((.6, 1, .2), .32), ((-.6, 1, .2), .3))]
def chest(s, op=0): wd = M('#b8703a', '#7a4426', PLANK, 6); gd = M('#ffc63a', gloss=1); s.group(); s.box((0, .17, 0), (.32, .17, .21), wd, .03); s.group(); s.cyl((0, .34 + .12 * op, -.0 - .2 * op), .21, .32, wd, .03, d=(0, 1, 0), up=(1, 0, 0)); [s.group().cyl((x, .34 + .12 * op, -.2 * op), .22, .03, gd, .01, d=(0, 1, 0), up=(1, 0, 0)) for x in (-.24, .24)]; s.group(); s.box((0, .3, .215), (.06, .07, .02), gd, .015); (s.group().ell((0, .36, .02), (.26, .07, .15), LED('#fff0a0')) if op else None)
def portal(s): # entrée de donjon
    st = M('#8a8298', '#5a5270', BRICK, 3.5); [(s.group(), s.box((.62 * z, .75, 0), (.2, .75, .24), st, .05), s.group().box((.62 * z, 1.52, 0), (.27, .08, .3), st, .03), flame(s, (.62 * z, 1.6, .05), .4, .11, '#3ac0d0', '#e0fff8')) for z in (1, -1)]; [(s.group().box((math.cos(a) * .6, 1.25 + math.sin(a) * .55, 0), (.17, .13, .2), st, .04, d=(-math.sin(a), math.cos(a), 0))) for a in np.arange(.15, 3.1, .45)]; s.group(); s.ell((0, .7, -.05), (.46, .95, .06), M('#2a1a5a', '#7affe8', PATCH, 3.5, emi=.75)); s.group(); s.gem((0, 1.82, .1), (0, 1, 0), .3, .1, M('#7affe8', '#ffffff', TIP, emi=.6)); [s.group().box((0, .05 + .0 * i, .3 + .18 * i), (.6 - .0 * i, .06 - .02 * i, .1), st, .02) for i in range(2)]
def lamp(s): s.cyl((0, .05, 0), .13, .05, '#5a5068', .02); s.cone((0, .05, 0), (0, 1.05, 0), .04, .03, '#5a5068'); s.group(); s.cyl((0, 1.07, 0), .1, .015, '#4a4058'); s.group(); s.ell((0, 1.2, 0), (.09, .12, .09), LED('#ffe29a')); s.group(); s.cone((0, 1.3, 0), (0, 1.45, 0), .13, .01, '#4a4058')
def fountain(s): st = M('#c0b8d4', '#8a80a8', BRICK, 4); s.cyl((0, .16, 0), .92, .16, st, .04); s.group(); s.cyl((0, .28, 0), .78, .06, M('#5ab8f0', '#e8fbff', PATCH, 5, gloss=1, emi=.25), .02); s.group(); s.cone((0, .2, 0), (0, .8, 0), .16, .1, st); s.group(); s.cyl((0, .84, 0), .4, .06, st, .04); s.group(); s.cyl((0, .9, 0), .32, .03, M('#5ab8f0', '#e8fbff', PATCH, 6, emi=.25), .01); [(s.group(), s.tube([(0, 1.12, 0), (.24 * math.cos(a), 1.1, .24 * math.sin(a)), (.5 * math.cos(a), .6, .5 * math.sin(a)), (.58 * math.cos(a), .32, .58 * math.sin(a))], [.035, .035, .03], M('#bfeeff', emi=.5, ink=.3), 9)) for a in np.arange(.3, 6.2, 1.05)]; flame(s, (0, .95, 0), .4, .09, '#ffb02e', '#fff6c0')
def shot(fn, a, W, H, ppu, cy=None, pit=33): # ppu : pixels par case
    s = S(); fn(s, *a); return img(rig(s, W * HD, H * HD, 2, (0, (H / 2 - 10) / ppu), H / ppu, 0, pit, 1.3 * HD * .85)) # HD : double définition
HD = 2; JOBS = {}
for b in BIO:
    for v in range(3): JOBS[f'tree_{b}_{v}'] = (tree, (b, v), 128, 160, 82)
    for v in range(2): JOBS[f'rock_{b}_{v}'] = (rock, (b, v), 72, 68, 82); JOBS[f'grass_{b}_{v}'] = (tuftg, (b, v), 80, 62, 66); JOBS[f'flower_{b}_{v}'] = (blossom, (b, v), 56, 52, 72)
for k, w, h in (('heal', 5, 4), ('shop', 5, 4), ('circle', 8, 6), ('market', 6, 4), ('house', 4, 4), ('hall', 5, 4)):
    for c in (0, 1): JOBS[f'b_{k}_{c}'] = (house, (k, w, h, c), w * 64 + 64, 270 if k != 'circle' else 440, 64, None, 20)
JOBS.update(altar_0=(altar, (0,), 110, 130, 76), altar_1=(altar, (1,), 110, 130, 76), bench=(bench, (), 84, 76, 72), crystal=(crystal, (), 60, 66, 76), chest_0=(chest, (0,), 64, 60, 72), chest_1=(chest, (1,), 64, 72, 72), portal=(portal, (), 150, 190, 84), lamp=(lamp, (), 40, 110, 66), fountain=(fountain, (), 150, 130, 66), **{f'statue_{v}': (statue, (v,), 90, 130, 80) for v in range(3)})
if __name__ == '__main__':
    import sys; from multiprocessing import get_context; import os
    def run(k): f, a, W, H, *p = JOBS[k]; return k, shot(f, a, W, H, *p)
    ks = list(JOBS) if len(sys.argv) < 3 else [k for k in JOBS if any(k.startswith(q) for q in sys.argv[2].split(','))]
    with get_context('fork').Pool(2) as P:
        res = P.map(run, ks, 1)
    if sys.argv[1] == 'view':
        W = 1500; o = Image.new('RGB', (W, 2600), (150, 205, 130)); x = y = r = 0
        for k, m in res:
            if x + m.width > W: x = 0; y += r; r = 0
            o.paste(m, (x, y), m); x += m.width; r = max(r, m.height)
        o.crop((0, 0, W, min(2600, y + r))).save('/tmp/dv.png')
    else:
        os.makedirs(sys.argv[1], exist_ok=True); [m.save(f'{sys.argv[1]}/{k}.webp', quality=92, method=6) for k, m in res]
