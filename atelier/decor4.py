"""Pièces du monde HD-2D : murets, escaliers, balustrades, piliers, bannières, tonneaux, puits, buissons."""
from anat import *; from decor import *
PC, PS = '#e9d9bb', '#b89f7e'; GOLD_ = M('#e8b23a', '#fff0b0', gloss=.8); BOIS = M('#a86c3c', '#6f4426', PLANK, 9); H_ = .85
def mur4(s, v=0):
    s.box((0, .36, .30), (.5, .43, .2), M('#cdb793', '#8f7757', BRICK, 3.4), .012); s.group(); s.box((0, H_ - .03, .31), (.5, .05, .25), M(PC, '#cdb995', PATCH, 5), .018); s.group(); s.box((0, .02, .33), (.5, .07, .24), M(PC, '#bda583', PATCH, 5), .02)
def esc4(s): # quatre marches, du haut (z = -.5) au bas (z = .5)
    for i in range(4): h = H_ * (4 - i) / 4; s.group(); s.box((0, h / 2 - .05, -.375 + .25 * i), (.497, h / 2 + .05, .135), M((PC, '#dfcba6')[i % 2], '#c2aa84', PATCH, 4 + i), .022)
def joue4(s): s.box((0, .3, .05), (.13, .42, .52), M('#d6c19c', '#9a815f', BRICK, 3.6), .02); s.group(); s.box((0, H_ * .84, -.02), (.16, .05, .56), M(PC, '#cdb995', PATCH, 5), .02, d=(1, 0, 0), up=(0, 1, .0))
def balus4(s):
    st = M('#f3e6cc', '#d8c5a2', PATCH, 5); s.box((0, .05, 0), (.5, .05, .1), st, .015); s.group(); s.box((0, .5, 0), (.5, .05, .11), st, .02)
    for i in range(4): x = -.375 + .25 * i; s.group(); s.tube([(x, .08, 0), (x, .2, 0), (x, .3, 0), (x, .46, 0)], [.03, .066, .036, .05], st, 9)
def pil4(s):
    st = M('#f3e6cc', '#cdb995', PATCH, 5); s.box((0, .1, 0), (.17, .12, .17), st, .02); s.group(); s.box((0, .36, 0), (.125, .32, .125), M('#e6d5b4', '#b69d78', BRICK, 4), .02); s.group(); s.box((0, .7, 0), (.17, .05, .17), st, .02); s.group(); s.ball((0, .83, 0), .11, st)
def colonne4(s):
    st = M('#efe1c4', '#c8b18a', RIB, 12); s.box((0, .1, 0), (.24, .12, .24), M(PC, PS, PATCH, 5), .02); s.group(); s.cyl((0, 1.1, 0), .15, .95, st, .02); s.group(); s.box((0, 2.08, 0), (.22, .06, .22), M(PC, PS, PATCH, 5), .02); s.group(); s.box((0, 2.2, 0), (.27, .07, .27), M(PC, PS, PATCH, 5), .02); s.group(); s.ring((0, .24, 0), .16, .03, GOLD_); s.group(); s.ring((0, 2.0, 0), .16, .03, GOLD_)
def drap(s, c, x, y1, L, w, z): # bannière brodée
    s.group(); s.box((x, y1 - L / 2, z), (w, L / 2, .016), M(c, dark(c, .3), PATCH, 7), .008); [(s.group(), s.tri((x + w * a, y1 - L, z), (x + w * b, y1 - L, z), (x + w * (a + b) / 2, y1 - L - w * .8, z), M(c), .014)) for a, b in ((-1, 0), (0, 1))]
    for e in (-1, 1): s.group(); s.box((x + e * w * .86, y1 - L / 2, z + .016), (w * .07, L / 2 - .02, .008), GOLD_, .004)
    s.group(); s.ring((x, y1 - L * .42, z + .02), w * .42, .016, GOLD_, n=(0, 0, 1)); [(s.group(), s.leaf((x, y1 - L * .42, z + .024), (math.cos(a), math.sin(a), 0), w * .36, w * .13, GOLD_, .01, 0, .5, up=(0, 0, 1) if 0 else (-math.sin(a), math.cos(a), 0))) for a in np.arange(.785, 6.3, 1.571)]; s.group(); s.box((x, y1 - L * .8, z + .016), (w * .6, .014, .008), GOLD_, .004)
def banmur(s, c='#a8282c'): s.cyl((0, .8, .52), .022, .3, GOLD_, .008, d=(0, 1, 0), up=(1, 0, 0)); drap(s, c, 0, .79, .52, .24, .53)
def banmat(s, c='#a8282c'): s.box((0, .06, 0), (.16, .07, .16), M(PC, PS, PATCH, 5), .02); s.group(); s.cone((0, .1, 0), (0, 2.5, 0), .035, .028, BOIS); s.group(); s.ball((0, 2.56, 0), .06, GOLD_); s.group(); s.cyl((0, 2.34, .03), .022, .36, GOLD_, .008, d=(0, 1, 0), up=(1, 0, 0)); drap(s, c, 0, 2.33, 1.05, .28, .05)
def tonneau(s): w = M('#b0743e', '#7a4a28', RIB, 9); s.tube([(0, .02, 0), (0, .3, 0), (0, .6, 0)], [.17, .235, .18], w, 12); s.group(); s.cyl((0, .62, 0), .17, .02, BOIS, .01); [(s.group(), s.ring((0, y, 0), r, .016, M('#6a6470', '#a8a4b0', gloss=.6))) for y, r in ((.08, .2), (.22, .232), (.4, .232), (.54, .206))]
def caisse4(s): s.box((0, .24, 0), (.25, .24, .25), BOIS, .015); [(s.group(), s.box((x * .24, .24, z * .24), (.035, .25, .035), M('#8a5630', '#6a3f22', PLANK, 12), .01)) for x in (1, -1) for z in (1, -1)]; [(s.group(), s.box((0, y, z * .25), (.25, .03, .02), M('#8a5630', '#6a3f22', PLANK, 12), .008)) for y in (.05, .44) for z in (1, -1)]; [(s.group(), s.ball((.09 * math.cos(a), .49, .09 * math.sin(a)), .075, M(('#d8402c', '#f0a030', '#8ab83a')[i % 3], gloss=.6))) for i, a in enumerate(np.arange(0, 6.2, 1.25))]
def puits(s):
    st = M('#c9b8a0', '#85735c', BRICK, 5); [(s.group() if i == 0 else s).ell((.38 * math.cos(a), .2, .38 * math.sin(a)), (.13, .22, .13), st, .03) for i, a in enumerate(np.arange(0, 6.28, .449))]; s.group(); s.ring((0, .42, 0), .4, .07, M(PC, PS, PATCH, 5)); s.group(); s.cyl((0, .28, 0), .34, .02, M('#2f6a9a', '#8ad0f0', PATCH, 6, gloss=1), .01)
    for z in (1, -1): s.group(); s.box((.4 * z, .85, 0), (.045, .5, .05), BOIS, .01)
    s.group(); s.cyl((0, 1.0, 0), .05, .38, BOIS, .01, d=(0, 1, 0), up=(1, 0, 0)); [(s.group(), s.box((0, 1.42, .21 * z), (.56, .03, .31), M('#b8503a', '#7a2c24', PLANK, 8), .012, d=(1, 0, 0), up=(0, .8, .6 * z))) for z in (1, -1)]; s.group(); s.cone((0, 1, 0), (0, .66, 0), .012, .012, '#d8c090'); s.group(); s.cone((0, .52, 0), (0, .66, 0), .07, .085, BOIS)
def buisson(s, v): # gris-vert neutre, teinté selon la zone
    R = np.random.RandomState(v + 4); ms = [M('#8fa87a', '#c8dcae', PATCH, 9), M('#7c966a', '#aac492', PATCH, 9), M('#a2ba8c', '#dcebc4', PATCH, 9)]; n = (16, 22, 12)[v]; W = (.34, .46, .26)[v]
    for i in range(n): t = (i + .5) / n; ph = math.acos(1 - 1.25 * t); a = i * 2.4; p = V(math.sin(ph) * math.cos(a) * W, .1 + max(0, math.cos(ph)) * W * .8, math.sin(ph) * math.sin(a) * W * .8); s.group(); s.ball(p, R.uniform(.1, .15), ms[i % 3]); [s.leaf(p + d * .07, d, .13, .05, ms[(i + 1) % 3], .016, -.02, .5, up=R.randn(3)) for d in [nrm(nrm(p + V(0, .1, 0)) + R.randn(3) * .6) for _ in range(4)]]
def sac(s): [(s.group(), s.ell((x, .15, z), (.17, .17, .14), M('#d8bd8a', '#a88a58', PATCH, 8), .03), s.cone((x, .28, z), (x + .01, .38, z), .05, .07, M('#d8bd8a', '#a88a58', PATCH, 8), .03)) for x, z in ((0, 0), (.24, .1), (-.16, .16))]
def lierre(s, v): # lierre qui retombe d'un muret
    R = np.random.RandomState(v + 11); ms = [M('#4c7a3a', '#86ac58', VEIN), M('#3a6432', '#6a9648', VEIN), M('#5e8a3e', '#a0c068', VEIN)]
    for k in range(5): x = -.4 + .2 * k + R.uniform(-.06, .06); L = R.uniform(.35, 1.); [(s.group(), s.leaf((x + .07 * math.sin(y * 9 + k) + R.uniform(-.06, .06), 1.27 - y, .53 + R.uniform(0, .05)), nrm((R.uniform(-.7, .7), -1, .35)), .15, .07, ms[i % 3], .016, 0, .4, up=(0, .3, 1))) for i, y in enumerate(np.arange(0, L, .07))]
def fougere(s):
    for i in range(13): a = i * 2.4; d = V(math.cos(a), 0, math.sin(a)); L = .42 + .16 * (i % 3); s.group(); s.leaf((0, .04, 0), nrm(d + V(0, 1.1, 0)), L, .075, M('#4f8440', '#96bc60', RIB, 1), .016, -.16, .35, up=(0, 1, 0))
def rocher(s, v): # bloc de falaise moussu
    R = np.random.RandomState(v + 21); m = M('#6f7276', '#4c5058', PATCH, 3); [(s.group() if i == 0 else s).box((R.uniform(-.25, .25), .28 + .22 * i, R.uniform(-.2, .2)), (R.uniform(.3, .48) - .05 * i, R.uniform(.26, .36), R.uniform(.28, .42) - .04 * i), m, .07, d=(1, R.uniform(-.3, .3), R.uniform(-.6, .6)), k=.05) for i in range(3)]; fluff(s, (0, .86, 0), .2, .07, 12, M('#56703c', '#86a050', PATCH, 9), v, .04, (1.5, .4, 1.2))
J4 = {'lierre_0': (lierre, (0,)), 'lierre_1': (lierre, (1,)), 'fougere': (fougere, ()), **{f'rocher_{v}': (rocher, (v,)) for v in range(3)}, 'mur': (mur4, ()), 'esc': (esc4, ()), 'joue': (joue4, ()), 'balus': (balus4, ()), 'pil': (pil4, ()), 'colonne': (colonne4, ()), 'banmur': (banmur, ()), 'banmat': (banmat, ()), 'tonneau': (tonneau, ()), 'caisse': (caisse4, ()), 'puits': (puits, ()), 'sac': (sac, ()), **{f'buisson_{v}': (buisson, (v,)) for v in range(3)}}
J4 = {f'x_{k}': (f, a, 0, 0, 64) for k, (f, a) in J4.items()}
