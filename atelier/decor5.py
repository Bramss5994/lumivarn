"""Val Perdu : jungle préhistorique. Cycas, fougères géantes, araucarias, ossements, ambre, nids, volcan, porte-crâne."""
import decor, decor2; from decor import *; from anat import *; from decor2 import palmier; from betes import courbe, SIDE
B5 = {'prehisto': ('#7fae4e', '#4f8f3a', '#4c9a44', '#2f9a94', '#c8a878', '#ff8a4a', '#7a5638')}; decor.BIO.update(B5); OS = M('#f0e4c8', '#c0a888', PATCH, 6); AMB = M('#ffae2a', '#ffe890', TIP, gloss=1, emi=.6)
def t5(s, v):
    g, hg, lf, wa, pa, fl, tk = BIO['prehisto']
    if v == 0: # cycas : tronc écailleux, couronne de palmes raides
        s.tube([(0, 0, 0), (.03, .35, 0), (0, .68, 0)], [.19, .17, .15], M(tk, dark(tk, .4), SCALE, 9), 8); s.group(); s.ell((0, .8, 0), (.1, .17, .1), M('#e88a3a', '#ffd88a', SCALE, 14))
        for i in range(22): a = i * 2.4; d = V(math.cos(a), 0, math.sin(a)); s.group(); s.leaf((0, .68, 0), nrm(d + V(0, .3 + .5 * (i % 3), 0)), .78, .1, M((lf, light(lf, .16), dark(lf, .15))[i % 3], light(lf, .4), RIB, 1), .018, -.3, .4, up=(0, 1, 0))
    elif v == 1: # fougère arborescente
        P = s.tube([(0, 0, 0), (.08, .55, 0), (.02, 1.15, 0)], [.13, .09, .08], M('#5a4430', '#3a2a20', FUR, 9), 10); c = P[-1]
        for i in range(13): a = i * .483; d = V(math.cos(a), 0, math.sin(a)); s.group(); s.leaf(c, nrm(d + V(0, .75 - .3 * (i % 2), 0)), .88, .17, M((lf, light(lf, .2))[i % 2], light(lf, .5), RIB, 1), .018, -.42, .45, up=(0, 1, 0))
        [(s.group(), s.tube([c, c + V(.1 * z, .22, .06), c + V(.2 * z, .3, .1), c + V(.17 * z, .2, .12)], [.03, .026, .022, .03], M('#8ab84a', '#c8e07a', RING, 14), 8)) for z in (1, -1)]
    else: # araucaria étagé
        s.tube([(0, 0, 0), (0, .8, 0), (0, 1.5, 0)], [.13, .09, .04], M('#6a4a3a', '#4a3028', RING, 20), 8)
        for j in range(5):
            y = .5 + .24 * j; W = .58 - .085 * j
            for i in range(8): a = i * .785 + j * .4; d = V(math.cos(a), .12, math.sin(a)); e = V(0, y, 0) + d * W; s.group(); s.cone((0, y, 0), e, .045, .025, M(dark(lf, .1))); s.ball(e, .115 - .01 * j, M(dark(lf, .05), light(lf, .25), SCALE, 12), .03)
        s.group(); s.ball((0, 1.55, 0), .12, M(lf, light(lf, .3), SCALE, 12))
def r5(s, v):
    if v == 0: # ambre dans la roche
        m = M('#8a7a68', '#b8a488', PATCH, 5); [(s.group() if i == 0 else s).box((x, h / 2, z), (w, h / 2, w), m, .07, d=(1, .2 * i, .4 * i), k=.05) for i, (x, z, w, h) in enumerate(((0, 0, .24, .34), (.2, .1, .15, .22), (-.2, .08, .16, .2)))]; [(s.group(), s.gem((x, .18, .1), d, L, L * .26, AMB)) for x, d, L in ((0, (.1, 1, .2), .5), (.14, (.6, 1, .3), .36), (-.14, (-.6, 1, .3), .34))]
    else: # crâne à demi enfoui
        s.group(); s.ell((-.05, .2, 0), (.26, .2, .2), OS); s.cone((.08, .18, 0), (.36, .08, .04), .15, .09, OS, .07); [(s.group(), s.ell((.06, .25, .17 * e), (.07, .065, .05), M('#2a1c20'))) for e in (1, -1)]; s.group(); s.ell((.33, .14, .08), (.03, .025, .03), M('#2a1c20')); [(s.group(), s.cone((.14 + .07 * i, .08, .13), (.15 + .07 * i, -.03, .14), .022, .004, OS)) for i in range(4)]; [(s.group(), s.cone((-.2, .3, .1 * e), (-.42, .5, .18 * e), .05, .008, OS)) for e in (1, -1)]
def cotes(s): # cage thoracique géante
    P = [V(-1.9, .1, 0), V(-1.3, .95, 0), V(-.5, 1.4, 0), V(.4, 1.4, 0), V(1.2, 1.05, 0), V(1.8, .55, 0)]; Q = courbe(P, 30); s.group(); [s.ball(q, .11 + .03 * (i % 2), OS, .03) for i, q in enumerate(Q)]
    for i in range(7):
        q = Q[4 + i * 3]; h = q[1]
        for e in (1, -1): s.group(); s.tube([q, q + V(.04, .02, .5 * e), V(q[0] + .08, h * .55, .78 * e), V(q[0] + .02, -.03, .55 * e)], [.075, .07, .06, .03], OS, 12)
    fluff(s, (-1.2, .05, .8), .2, .07, 12, M('#5f9a3c', '#9ac860', PATCH, 9), 3, .04, (1.6, .4, .8)); fluff(s, (1.3, .05, .7), .2, .07, 12, M('#5f9a3c', '#9ac860', PATCH, 9), 4, .04, (1.6, .4, .8))
def nid(s): # nid et œufs tachetés
    R = np.random.RandomState(3)
    for i in range(46): a = i * 2.4; r = .42 + .05 * (i % 3); p = V(math.cos(a) * r, .06 + .05 * (i % 4), math.sin(a) * r); d = nrm(V(-math.sin(a), R.uniform(-.15, .3), math.cos(a))); s.group(); s.cone(p - d * .17, p + d * .17, .028, .015, M(('#9a7448', '#7a5634', '#b8945c')[i % 3]))
    s.group(); s.cyl((0, .08, 0), .36, .05, M('#8a6a40', '#c8a868', FUR, 9), .02); [(s.group(), s.ell((x, .24, z), (.12, .17, .12), M(c, c2, SPOT, 9, gloss=.4), d=(1, q, 0))) for x, z, q, c, c2 in ((-.15, .05, .2, '#e8e0c0', '#6a9a78'), (.13, .1, -.2, '#d8c8b0', '#b8643c'), (.0, -.14, 0, '#c8dcd8', '#4a7a9a'))]
def volcan(s):
    R = np.random.RandomState(5); n = 30; ry = lambda u: 4.1 * (1 - u) ** 1.35 + .95
    for i in range(n): u = (i + .5) / n; s.group(); s.cyl((0, u * 5.4, -3.6), ry(u) * (1 + .03 * math.sin(i * 2.1)), .17, M(mix('#5c6a48', '#5a4448', min(1, u * 2.2)), mix('#7a8a58', '#3a2c34', min(1, u * 2.2)), PATCH, 1.4), .09)
    for i in range(16): a = i * .393; u = R.uniform(.05, .6); r = ry(u); s.group(); s.ell((math.cos(a) * r * .97, u * 5.4, -3.6 + math.sin(a) * r * .97), (R.uniform(.35, .7), R.uniform(.4, .9), R.uniform(.35, .7)), M(mix('#68704e', '#4a3a40', min(1, u * 2)), '#8a8064', PATCH, 2.2), .1)
    LV = M('#ff6a1a', '#ffe070', VEIN, 3, emi=.95); s.group(); s.cyl((0, 5.42, -3.6), .78, .06, LV, .02)
    for a, L in ((1.2, .95), (1.75, .7), (2.3, .5), (.75, .45)):
        P = []
        for j in range(8): u = 1 - L * j / 7; r = ry(u) + .06; b = a + .1 * math.sin(j * 1.9 + a * 5); P.append(V(math.cos(b) * r, u * 5.4, -3.6 + math.sin(b) * r))
        s.group(); s.tube(P, [.13 + .02 * j for j in range(7)] + [.06], LV, 22)
def crane(s, b=0): # porte : gueule béante d'un roi fossile
    c = M('#ecdcba', '#b89c78', PATCH, 2.6); K = M('#1c1018'); s.group(); s.ell((0, 2.25, -.9), (1.35, .95, 1.2), c); s.ell((0, 1.75, -.1), (1.05, .5, .8), c, .2); [s.ell((1.15 * e, 1.5, -.7), (.42, .95, .8), c, .2) for e in SIDE]
    [(s.group(), s.ell((.62 * e, 2.35, .12), (.36, .25, .2), K, d=(1, .4 * e, 0)), s.group(), s.ball((.56 * e, 2.27, .24), .085, M('#ffb030', '#fff0a0', TIP, emi=1))) for e in SIDE]; [(s.group(), s.ell((.2 * e, 1.9, .66), (.09, .13, .08), K)) for e in SIDE]; [(s.group(), s.ell((.66 * e, 2.68, .12), (.62, .15, .3), c, d=(1, .42 * e, 0))) for e in SIDE]
    s.group(); s.ell((0, .62, -.15), (.72, .85, .3), K); s.group(); s.ell((0, .5, .12), (.5, .66, .03), M('#7a3a08', '#ffc050', GRADY, emi=.7, ink=0, p={2: 1.1, 3: .2}))
    for i in range(7): x = -.78 + .26 * i; h = .55 if i in (0, 1, 5, 6) else .34; s.group(); s.cone((x, 1.42, .48 - .1 * abs(x)), (x * .96, 1.42 - h, .56 - .1 * abs(x)), .11, .008, OS)
    [(s.group(), s.tube([(1.5 * e, .15, -.9), (1.35 * e, .12, .2), (.95 * e, .1, .75)], [.24, .2, .14], c, 9), [(s.group(), s.cone((x * e, .18, z), (x * .97 * e, .62, z + .02), .085, .006, OS)) for x, z in ((1.38, .1), (1.2, .42), (1.0, .68))]) for e in SIDE]
    [(s.group(), s.tube([(.8 * e, 2.8, -.9), (1.35 * e, 3.15, -.8), (1.6 * e, 3.7, -.4), (1.45 * e, 4.25, .1)], [.32, .26, .17, .01], OS, 12)) for e in SIDE]; s.group(); s.cone((0, 2.25, .45), (0, 2.95, .95), .24, .01, OS); fl = M('#5f9a3c', '#9ac860', PATCH, 9); [fluff(s, p, .3, .12, 14, fl, i, .05, (1.4, .4, .9)) for i, p in enumerate(((0, 3.15, -1), (-1.5, .1, .3), (1.6, .1, .3), (-1.0, 2.9, -.6)))]
    [(s.group(), s.gem((x, .05, z), d, L, L * .24, AMB)) for x, z, d, L in ((-1.75, .5, (-.4, 1, .3), .7), (1.8, .5, (.4, 1, .3), .6), (-1.95, .2, (-.7, 1, .2), .45))]
J5 = {**{f'tree_prehisto_{v}': (t5, (v,), 128, 160, 82) for v in range(3)}, **{f'rock_prehisto_{v}': (r5, (v,), 72, 68, 82) for v in range(2)}, **{f'grass_prehisto_{v}': (tuftg, ('prehisto', v), 80, 62, 66) for v in range(2)}, **{f'flower_prehisto_{v}': (blossom, ('prehisto', v), 56, 52, 72) for v in range(2)}, 'x_cotes': (cotes, (), 300, 170, 64), 'x_nid': (nid, (), 90, 70, 72), 'volcan': (volcan, (), 768, 560, 64, None, 20), 'grotte_prehisto': (crane, (), 384, 300, 64, None, 20)}
if __name__ == '__main__':
    import sys, os; from multiprocessing import get_context; O = sys.argv[1]; os.makedirs(O, exist_ok=True); ks = [k for k in J5 if len(sys.argv) < 3 or any(k.startswith(q) for q in sys.argv[2].split(','))]
    def run(k): f, a, W, H, *p = J5[k]; shot(f, a, W, H, *p).save(f'{O}/{k}.webp', quality=92, method=6)
    with get_context('fork').Pool(2) as P: P.map(run, ks, 1)
    print('ok', len(ks))
