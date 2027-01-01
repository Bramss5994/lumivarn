"""Illustration de l'écran d'accueil, par plans séparés (le jeu les anime). Usage : python3 titre.py dossier [noms]"""
import sys; from multiprocessing import get_context; from inside import *; import people; from export import fam, bounds; import fam5, fam7
RK = M('#8a7a98', '#5f5278', PATCH, 2.2); GR = M('#5fae58', '#8ed070', PATCH, 3.2); GR2 = M('#4a9a52', '#78c466', PATCH, 3)
def herbe(s, pts, h=.34, seed=1):
    R = np.random.RandomState(seed)
    for (x, y, z) in pts:
        for i in range(5): s.group(); s.leaf((x + R.uniform(-.08, .08), y, z + R.uniform(-.05, .05)), nrm(V(R.uniform(-.5, .5), 1, .15)), h * R.uniform(.7, 1.2), .03, M(('#4fae50', '#3a9448', '#86d066')[i % 3], '#c8f09a', TIP), .01, R.uniform(-.06, .06), .35)
def sous(s, R, D, n=16, seed=3): # roche suspendue
    r = np.random.RandomState(seed); s.group(); s.ell((0, -.3, 0), (R * .93, .42, R * .74), RK, .15)
    for i in range(n): a = i * 2.4; q = r.uniform(.1, .8); x, z = math.cos(a) * R * q, math.sin(a) * R * q * .75; w = R * .2; s.cone((x, -.12 - w, z), (x * .55, -D * r.uniform(.6, 1.) * (1.12 - q), z * .5), w, R * .03, RK, .14)
def ile(s, k=0):
    sous(s, 1.7, 1.9, 16, 3 + k); s.group(); s.ell((0, 0, 0), (1.72, .26, 1.4), GR, .05); r = np.random.RandomState(k)
    for i, (x, z) in enumerate(((-.9, -.3), (.95, -.2), (.5, .5), (-.35, .6))[:3 + k]): H = .55; s.group(); s.cone((x, .15, z), (x, .15 + H, z), .07, .05, M('#7a5038')); fluff(s, (x, .25 + H + .18, z), .24, .17, 16, M(('#ff9ac8', '#8fd66a')[(i + k) % 2], ('#ffd6ea', '#cff2a0')[(i + k) % 2], PATCH, 7), i, .05)
    if k == 0: s.group(); s.box((0, .42, -.1), (.34, .26, .26), M('#fff0d8', emi=.3), .02); [(s.group(), s.box((0, .8, -.1 + .17 * q), (.42, .035, .24), M('#d8604a', '#8a3040', TILE, 6), .02, up=(0, .7, q * .7))) for q in (1, -1)]; s.group(); s.box((0, .34, .17), (.08, .16, .02), '#6a4028', .01); [s.group().box((x, .46, .17), (.06, .07, .02), LED('#ffdc8a'), .01) for x in (-.2, .2)]
    s.group(); s.tube([(1.3, .1, .8), (1.55, -.1, 1.0), (1.6, -1.2, 1.05), (1.6, -2.3, 1.05)], [.09, .12, .1, .02], M('#bfeeff', '#ffffff', STRIPE, 9, emi=.5, ink=.2), 14); herbe(s, [(r.uniform(-1.3, 1.3), .18, r.uniform(.3, 1.1)) for _ in range(16)], .2, 4)
def ilechateau(s):
    chateau(s, '#4a62c8', 0); g = s.g; off = V(0, -.15, -1.4); R = 6.6; r = np.random.RandomState(8); s.group(); s.ell(off, (R, .75, 4.6), GR, .1); s.group(); s.ell(off + V(0, -.9, 0), (6.1, 1.25, 4.1), RK, .3)
    for i in range(38): a = i * 2.4; q = r.uniform(.05, .85); x, z = math.cos(a) * R * q * .9, math.sin(a) * 3.6 * q; s.cone(off + V(x, -1.5, z), off + V(x * .5, -6.6 * r.uniform(.55, 1.) * (1.15 - q), z * .5), 1.0, .12, RK, .35)
    for i, (x, z) in enumerate(((-5.4, .6), (-4.6, 1.7), (5.3, .4), (4.5, 1.6), (-5.6, -1.6), (5.7, -1.5), (2.9, 2.3), (-2.6, 2.4))): s.group(); s.cone((x, .2, z), (x, 1.1, z), .14, .1, M('#7a5038')); fluff(s, (x, 1.55, z), .5, .36, 18, M(('#4fae50', '#ff9ac8')[i % 2], ('#a5dc78', '#ffd6ea')[i % 2], PATCH, 5), i, .08)
    for x, q in ((-3.6, 0), (4.2, 1)): s.group(); s.tube([(x, .3, 2.2), (x, -.3, 3.1), (x, -3.5, 3.25), (x, -7.2, 3.25)], [.2, .32, .26, .05], M('#bfeeff', '#ffffff', STRIPE, 6, emi=.5, ink=.2), 16)
    s.group(); [s.box((.5, .5 - .02 * i, .9 + .55 * i), (.6, .05, .25), ST, .03) for i in range(4)]
def nuage(s, k): fluff(s, (0, 0, 0), .5, .34, 26, M('#ffffff', ('#ffc8d8', '#ffd8b8', '#d8c8ff')[k], BELLY), k, .12, (2.1, .5, .8)); fluff(s, (-.5 + .5 * k, .22, .05), .34, .26, 18, M('#ffffff', ('#ffd8e4', '#ffe4cc', '#e4d8ff')[k], BELLY), k + 5, .12, (1.3, .7, .8))
def falaise(s):
    r = np.random.RandomState(5); s.group(); s.ell((0, -.55, 0), (5.6, .78, 2.2), GR, .1); s.ell((-2.6, -.3, -.3), (2.4, .62, 1.5), GR, .3); s.ell((3.1, -.5, .2), (2.6, .66, 1.6), GR2, .3); s.group(); [s.box((x, -1.5 - .1 * (i % 3), .9 + .1 * (i % 2)), (.75, .7, .6), RK, .2, d=(1, r.uniform(-.2, .2), r.uniform(-.2, .2)), k=.1) for i, x in enumerate(np.arange(-5.2, 5.4, 1.1))]
    for x, z, q in ((-4.4, .9, .42), (4.4, 1., .5), (1.9, 1.5, .28)): s.group(); s.box((x, .0, z), (q, q * .8, q * .7), M('#9a8cae', '#6a5e88', PATCH, 3), .12, d=(1, .2, .3)); fluff(s, (x - .1, q * .7, z), q * .45, q * .2, 9, GR2, 2, .05, (1.5, .4, 1))
    herbe(s, [(x + r.uniform(-.2, .2), .18 - .016 * x * x * .55 - .22 * max(0, z), z) for x in np.arange(-4.9, 5, .2) for z in (r.uniform(.5, 1.5),)], .42, 9)
    for i in range(34): x = r.uniform(-4.8, 4.8); z = r.uniform(.5, 1.7); y = .16 - .009 * x * x - .22 * z + .1; s.group(); s.tube([(x, y - .15, z), (x + .02, y + .16, z)], [.012, .009], '#4f9a4a', 3); flower(s, (x + .02, y + .17, z), .085, 6, M(('#ff8fb0', '#ffe07a', '#ffffff', '#b8a0ff')[i % 4], '#ffffff', TIP), '#ffb04a', (.1, .8, 1), .42, .35)
HERO = dict(hair='#8a3a2a', skin='#f0c49a', coat='#2a7f9a', trim='#ffb84a', pants='#4b4a6e', style=0, x='bag scarf cape', cape='#c8402f', eye='#4a80c8', staff='#ffd86a')
def pers(s): people.man(s, HERO, 1.1)
def bete(f, t, yaw, W, pit):
    def go():
        s = S(); f(s, t); a, b, c, d = bounds(s, yaw); sp = max(b - a, d - c) * 1.06; return img(rig(s, W, W, 2, ((a + b) / 2, (c + d) / 2), sp, yaw, pit, line=2.6))
    return go
def vue(fn, a, W, H, cx, cy, sp, yaw=0, pit=10, line=2.4):
    def go(): s = S(); fn(s, *a); return img(rig(s, W, H, 2, (cx, cy), sp, yaw, pit, line))
    return go
J = {'heros': vue(pers, (), 620, 820, 0, .86, 2.05, -62, 8, 3), 'bete0': bete(fam(0), 1, -30, 620, 10), 'bete1': bete(fam(16), 1, -42, 460, 8), 'bete2': bete(fam(31), 1, -34, 460, 8), 'volant': bete(fam7.L20, 3, 28, 620, 2), 'chateau': vue(ilechateau, (), 1300, 1300, 0, -.2, 15.6, 0, 11, 2), 'ile0': vue(ile, (0,), 560, 620, 0, -.55, 4.3, 0, 10, 2), 'ile1': vue(ile, (1,), 520, 580, 0, -.55, 4.3, 0, 10, 2), **{f'nuage{k}': vue(nuage, (k,), 760, 340, 0, .05, 1.5, 0, 4, 0) for k in range(3)}, 'falaise': vue(falaise, (), 2200, 620, 0, -.15, 3.1, 0, 13, 2.4)}
def run(k): t = J[k](); bx = t.getbbox(); print(k, t.size, bx, flush=True); t.save(f'{sys.argv[1]}/{k}.webp', quality=92, method=6); return k
if __name__ == '__main__':
    import os; os.makedirs(sys.argv[1], exist_ok=True); ks = [k for k in J if len(sys.argv) < 3 or k in sys.argv[2].split(',')]
    with get_context('fork').Pool(4) as P: P.map(run, ks, 1)
