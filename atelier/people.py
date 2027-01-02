from anat import *
H_, K_, C_, T_, P_ = ((1, .5, .5), (.5, 1, .5), (.5, .5, 1), (1, 1, .5), (.5, 1, 1)) # couleurs repères recolorées par le jeu
BASE = '#d6d6d6'
def lock(s, a, d, L, w, m):
    """Mèche effilée, ronde à la racine et pointue au bout, légèrement recourbée vers la tête."""
    d = V(*d); b = V(-.16 * L * (1 if d[1] < 0 else -1.6), 0, -.22 * L * d[2]); s.tube([a, a + d * L * .5 - b * .6, a + d * L * 1.08 + b], [w * .72, w * .74, .003], m, 6, .016)
class Loupe:
    """Dessine dans le repère de la tête (échelle k), pour garder les coiffures quelle que soit la taille du corps."""
    def __init__(o, s, k, off): o.s = s; o.k = k; o.o = off
    def __setattr__(o, n, v): object.__setattr__(o, n, v) if n in ('s', 'k', 'o') else setattr(o.s, n, v)
    def __getattr__(o, n): return getattr(o.s, n)
    def q(o, a): return np.asarray(a, float) * o.k + o.o
    def group(o): o.s.group(); return o
    def cone(o, a, b, r1, r2, m, k=.05): o.s.cone(o.q(a), o.q(b), r1 * o.k, r2 * o.k, m, k * o.k); return o
    def ell(o, c, r, m, k=.05, **w): o.s.ell(o.q(c), tuple(x * o.k for x in r), m, k * o.k, **w); return o
    def ball(o, c, r, m, k=.05): return o.ell(c, (r, r, r), m, k)
    def leaf(o, a, d, L, w, m, th=.02, *z, **kw): kw = {q: (v * o.k if q == 'k' else v) for q, v in kw.items()}; o.s.leaf(o.q(a), d, L * o.k, w * o.k, m, th * o.k, *z, **kw); return o
    def box(o, c, r, m, rd=.02, **w): o.s.box(o.q(c), tuple(x * o.k for x in r), m, rd * o.k, **w); return o
    def ring(o, c, R, r, m, n=(0, 1, 0), k=0): o.s.ring(o.q(c), R * o.k, r * o.k, m, n, k * o.k); return o
    def gem(o, a, d, L, w, m, k=0): o.s.gem(o.q(a), d, L * o.k, w * o.k, m, k * o.k); return o
    def cyl(o, c, R, h, m, rd=.01, **w): o.s.cyl(o.q(c), R * o.k, h * o.k, m, rd * o.k, **w); return o
    def eye(o, c, r, *z, **w): o.s.eye(o.q(c), r * o.k, *z, **w); return o
    def tube(o, pts, rs, m, n=9, k=.04): return o.s.tube([o.q(x) for x in pts], [x * o.k for x in rs], m, n, k * o.k)
HK = .7 # taille de la tête par rapport à l'ancien modèle
FOULEE = .27
def pas(ph, z):
    """Position, hauteur et inclinaison du pied dans le cycle : appui (0 à .5) puis passage vers l'avant (.5 à 1)."""
    u = (ph / (2 * math.pi) + (0 if z > 0 else .5)) % 1
    if u < .5: k = u * 2; return FOULEE * (1 - 2 * k), .045 * max(0, k - .6) / .4, .22 * max(0, 1 - k * 5) - .5 * max(0, k - .6) / .4
    k = (u - .5) * 2; e = k * k * (3 - 2 * k); return FOULEE * (2 * e - 1), .045 * (1 - k) + .12 * math.sin(math.pi * k), -.75 * (1 - k) ** 1.5 + .22 * k ** 3
def man(s, L, ph=0):
    homme(s, L, ph); compact(s, assis=ph == 'sit')
def compact(s, K=.76, T=1.5, Y=1.185, assis=False):
    """Silhouette ramassée des jeux sur console portable : grande tête lisible, corps court, pieds nets."""
    from evo import echelle; Y -= .36 * assis; c = np.array([0., Y, 0.]); dy = np.array([0., Y * (1 - K), 0.])
    for i, p in enumerate(s.p):
        p = np.array(p, float)
        if p[33] > Y + .035 and abs(p[34]) < .3: echelle(p, c, T); p[8:11] -= dy; p[32:35] -= dy; (p[0] in (0, 7)) and p.__setitem__(slice(11, 14), p[11:14] - dy); (p[0] == 7) and p.__setitem__(slice(14, 17), p[14:17] - dy)
        else:
            pied = p[33] < .1; p[9] *= K if not pied else 1; p[33] *= K if not pied else 1
            if p[0] in (0, 7): p[12] *= K
            if p[0] == 7: p[15] *= K
            if pied or p[33] < .25: # bottes un peu plus larges
                if p[0] in (1, 3): p[14:17] *= 1.15; p[35] *= 1.15
                if p[0] == 0: p[14:16] *= 1.15; p[35] *= 1.15
        s.p[i] = list(p)
def homme(s, L, ph=0):
    """Dresseur vu de face = +x, proportions d'adulte. ph : phase de marche (radians) ou None."""
    sit = ph == 'sit'; ph = None if sit else ph; w = 0 if ph is None else 1; sw = pas(ph, 1)[0] / FOULEE if w else 0; bob = (.006 - .034 * abs(sw)) * w; X = L.get('x', ''); cus = L.get('cus'); tag = lambda n: setattr(s, 'tag', n if cus else 0)
    hair, skin, coat, trim, pant = (L[q] for q in ('hair', 'skin', 'coat', 'trim', 'pants')); bt = L.get('boots', '#4a3540'); big = L.get('big', 1.); fem = L.get('fem', 0); y0 = (-.36 if sit else 0) + bob; long = 'coat' in X or 'robe' in X; sh_ = (.168 if not fem else .142) * big; ch = (.118 if not fem else .1) * big; wa = (.1 if not fem else .078) * big; hp = (.105 if not fem else .112) * big; ink = lambda c, t=.3: dark(c, t) if not cus else c
    for z in (1, -1): # jambes : le pied posé recule avec le sol, le pied levé passe vers l'avant ; genou calculé
        hip = V(0, .72 + y0, .062 * z * big); x, lift, pit = pas(ph, z) if w else (0, 0, 0); ft = V(x, .055 + lift, .075 * z * big); ank = ft + V(-.005, .1, 0)
        q = ank - hip; d_ = min(.596, np.linalg.norm(q)); q = nrm(q); kn = hip + q * d_ / 2 + nrm(np.cross(V(0, 0, 1), q)) * math.sqrt(max(.0004, .3 ** 2 - d_ * d_ / 4))
        if sit: ft = V(.33, .055, .085 * z); kn = V(.3, .4, .085 * z); ank = ft + V(-.005, .1, 0)
        fd = V(math.cos(pit), math.sin(pit), 0); fu = V(-math.sin(pit), math.cos(pit), 0); P_ = lambda a, b: ank + fd * (a + .005) + fu * (b - .1); up_ = nrm(kn - ank)
        s.group(); tag(5); s.cone(hip, kn, .082 * big, .06 * big, pant, .03).cone(kn, ank + up_ * .13, .058 * big, .047, pant, .02); tag(0); s.group(); s.cone(ank + up_ * .1, ank + up_ * .01, .059, .05, bt, .02).cone(ank + up_ * .01, P_(0, .03), .05, .047, bt, .02).ell(P_(.05, -.018), (.095, .036, .046), bt, .03, d=fd, up=fu); s.group(); s.ring(ank + up_ * .1, .056, .012, light(bt, .3), n=up_); s.group(); s.box(P_(.03, -.047), (.105, .01, .046), dark(bt, .5), .01, d=fd, up=fu)
    tag(3); s.group(); ly = y0; s.cone((0, .78 + ly, 0), (0, .88 + ly, 0), hp * .9, wa, coat, .04); s.ell((.005, .9 + ly, 0), (wa * .86, .1, wa * 1.12), coat, .05); s.ell((.008, 1.04 + ly, 0), (ch * .86, .12, ch * 1.28), coat, .06); s.ell((-.005, 1.13 + ly, 0), (.07 * big, .045, sh_ * .92), coat, .05)
    if fem: s.ell((.05, 1.03 + ly, .042), (.05, .05, .05), coat, .05).ell((.05, 1.03 + ly, -.042), (.05, .05, .05), coat, .05)
    if long: # pans de manteau souples
        bas = .2 if 'robe' in X else .42
        for i in range(12): q = i * .5236; c = V(math.cos(q), 0, math.sin(q)); sway = V(-.06 * w + .05 * sw * math.sin(q), 0, .03 * sw); op = .03 if (i == 0 and 'robe' not in X) else 0; s.cone(c * hp * .86 + V(0, .8 + ly, 0), c * (.17 if 'robe' not in X else .2) * big + V(-op * 2, max(.1, bas) + op + (ly if sit else 0), 0) + sway, .05, .04, coat, .045)
    else: s.group(); s.ell((0, .745 + ly, 0), (hp * .9, .075, hp * 1.08), pant, .04); s.group(); s.cyl((0, .79 + ly, 0), hp * 1.08, .052, coat, .02)
    tag(3); s.group(); s.tube([(ch * .93, 1.13 + ly, 0), (ch * .95, 1. + ly, 0), (wa * .98, .86 + ly, 0), (hp * 1.08, .72 + ly, 0)], [.004, .004, .004, .004], ink(coat, .35), 12, .004); tag(0); [s.group().ball((ch * .97 - .018 * abs(i - .6), 1.07 - .075 * i + ly, -.022), .01, M('#ffd45a', gloss=.9)) for i in range(3)]
    for z in (1, -1): tag(4); s.group(); s.box((ch * .72, 1.115 + ly, .042 * z), (.014, .052, .02), trim, .01, d=(1, .5, .1 * z), up=(-.35, 1, .55 * z)) # revers
    tag(4); s.group(); s.ring((0, .845 + ly, 0), wa * 1.0, .019, trim); tag(0); s.group(); s.box((wa * 1.12, .845 + ly, 0), (.012, .024, .026), M('#ffd45a', gloss=.9), .005)
    for z in (1, -1): # bras : épaule, coude, poignet, main avec pouce et doigts
        a = -sw * z; sh = V(-.005, 1.125 + ly, sh_ * .93 * z); el = V(.1 * a - .012, .93 + ly, (sh_ + .035) * z); hnd = V(.22 * a + .05, .765 + ly + abs(a) * .04, (sh_ + .045) * z)
        if L.get('staff') and z > 0: el, hnd = V(.09, .94 + ly, sh_ + .05), V(.21, .98 + ly, sh_ + .055)
        if sit: el, hnd = V(.06, .94 + ly, (sh_ + .03) * z), V(.25, .83 + ly, .09 * z)
        if L.get('jet') is not None: # lancer : armé derrière l'épaule, puis fouetté vers l'avant
            q = L['jet']; kf = [(0, (.06, .93, .2), (.16, 1.0, .1)), (.3, (-.16, 1.12, .3), (-.3, 1.3, .22)), (.5, (-.06, 1.34, .24), (-.1, 1.62, .18)), (.62, (.14, 1.32, .17), (.36, 1.5, .1)), (.8, (.2, 1.1, .1), (.44, 1.0, .02)), (1, (.1, .95, .12), (.28, .84, .0))]; i = max(j for j, k in enumerate(kf) if k[0] <= q); A, B = kf[i], kf[min(i + 1, len(kf) - 1)]; u = (q - A[0]) / max(1e-6, B[0] - A[0]); u = u * u * (3 - 2 * u)
            if z < 0: el, hnd = (V(*A[j]) * (1 - u) + V(*B[j]) * u for j in (1, 2)); el, hnd = el * V(1, 1, -1), hnd * V(1, 1, -1)
            else: w_ = math.sin(min(1, q * 1.5) * math.pi); el, hnd = V(.12 * w_, .96, sh_ + .05), V(.3 * w_ + .05, .86 + .2 * w_, sh_ + .02)
        tag(3); s.group(); s.ball(sh, .058 * big, coat).cone(sh, el, .054 * big, .042 * big, coat, .03).cone(el, el * .15 + hnd * .85, .042 * big, .036 * big, coat, .02); tag(4); s.group(); s.cone(hnd * .84 + el * .16, hnd * .97 + el * .03, .041 * big, .043 * big, trim); gl = 'glove' in X; m = skin if not gl else '#3a2f3f'; tag(0 if gl else 2); d = nrm(hnd - el); s.group(); s.ell(hnd + d * .035, (.036, .024, .03), m, .02, d=d, up=(0, 0, 1)); [s.cone(hnd + d * .055 + V(.012 * (q - 1), 0, 0), hnd + d * .09 + V(.014 * (q - 1) + .01, 0, -.004 * z), .0125, .009, m, .008) for q in range(3)]; s.cone(hnd + d * .02 + V(.022, 0, 0), hnd + d * .05 + V(.042, 0, 0), .012, .008, m, .01)
    if 'bag' in X: tag(0); s.group(); s.tube([(.02, 1.16 + ly, -.1), (ch * .98, 1.0 + ly, .0), (.03, .8 + ly, .135)], [.013, .013], '#7a5236', 10); s.group(); s.box((-.0, .74 + ly, .165 * big), (.065, .062, .032), M('#a06a40', '#7a4f30', PLANK, 9), .015); s.group(); s.box((.0, .775 + ly, .175 * big), (.067, .028, .03), '#7a5236', .012); s.group(); s.ell((-.125, .99 + ly, 0), (.06, .13, .105), M('#a06a40', '#7a4f30', PLANK, 7)); s.group(); s.cyl((-.125, 1.14 + ly, 0), .038, .1, trim if not cus else '#d8a860', .02, d=(0, 1, 0), up=(0, 0, 1)); s.group(); s.ell((-.18, .86 + ly, -.06), (.022, .036, .022), M('#ffd86a', emi=.8))
    if 'scarf' in X: tag(4); s.group(); [s.cone(V(.005, 1.185 + ly, 0) + V(math.cos(a) * 1.05, -.1 * math.cos(a), math.sin(a)) * .062, V(.005, 1.185 + ly, 0) + V(math.cos(a + .5) * 1.05, -.1 * math.cos(a + .5), math.sin(a + .5)) * .062, .031, .031, trim, .02) for a in np.arange(0, 6.3, .5)]; s.group(); s.tube([(-.06, 1.17 + ly, .05), (-.15 - .07 * w, 1.07 + ly + .02 * sw, .07), (-.18 - .15 * w, .9 + ly + .09 * w, .08 + .03 * sw)], [.028, .032, .026], trim, 8)
    if 'cape' in X: tag(0); s.group(); cc = L['cape']; [s.leaf((-.055, 1.15 + ly, 0), nrm(V(-.26 - .3 * w - .08 * math.cos(a), -1, math.sin(a) * .42 + .05 * sw)), .95 if not sit else .7, .1, M(cc, dark(cc, .45), VEIN), .016, 0, .8, up=(0, .2, 1), k=.03) for a in np.linspace(-1.35, 1.35, 7)]; s.group(); s.tube([(-.01, 1.17 + ly, -sh_ * .8), (.06, 1.16 + ly, -.06), (.078, 1.15 + ly, 0), (.06, 1.16 + ly, .06), (-.01, 1.17 + ly, sh_ * .8)], [.018, .018, .024, .018, .018], trim, 8); s.group(); s.ball((.1, 1.15 + ly, 0), .02, M('#ffd45a', gloss=1))
    if 'pads' in X: tag(0); mt_ = M(L.get('metal', '#9aa4b8'), gloss=.9); [(s.group().ell((0, 1.155 + ly, sh_ * 1.04 * z), (.068, .052, .068), mt_), s.group().ell((0, 1.115 + ly, sh_ * 1.16 * z), (.062, .035, .05), mt_), s.group().cone((0, 1.19 + ly, sh_ * 1.15 * z), (-.01, 1.29 + ly, (sh_ + .075) * z), .022, .003, mt_)) for z in (1, -1)]
    if 'fur' in X: tag(0); [s.ball(V(-.01, 1.175 + ly, 0) + V(math.cos(a) * .08, .0, math.sin(a) * .115), .043, M('#fbf6ee', '#d0d8e8', BELLY), .03) if i else (s.group(), s.ball(V(-.01, 1.175 + ly, 0) + V(.08, 0, 0), .043, M('#fbf6ee', '#d0d8e8', BELLY))) for i, a in enumerate(np.arange(0, 6.2, .5))]
    tag(2); s.group(); s.cone((-.012, 1.12 + ly, 0), (-.004, 1.26 + ly, 0), .047 * (1 if not fem else .86), .042 * (1 if not fem else .84), skin) # cou
    b0 = s; s = Loupe(b0, HK, V(.012, 1.335 + ly * 1.02, 0) - V(.015, 1.0, 0) * HK); hd = V(.015, 1.0, 0); r = .2; ly = 0; fz = .86 if not fem else .82
    s.group(); s.ell(hd + V(-.01, .02, 0), (r * .98, r * 1.0, r * fz), skin, .04).ell(hd + V(.045, -.085, 0), (r * .7, r * .62, r * fz * .78), skin, .06).ell(hd + V(.085, -.165, 0), (r * .36, r * .24, r * (.36 if not fem else .27)), skin, .05); [s.ell(hd + V(-.005, -.035, r * fz * .97 * z), (.03, .05, .018), skin, .015) for z in (1, -1)]
    s.cone(hd + V(r * .93, .0, 0), hd + V(r * 1.1, -.075, 0), .012, .021, skin, .025); [s.ell(hd + V(r * .98, -.082, .017 * z), (.014, .011, .012), skin, .012) for z in (1, -1)]; tag(0); [s.group().ell(hd + V(r * 1.055, -.097, .013 * z), (.008, .004, .006), M(dark(skin, .55) if not cus else '#8a5a4a', ink=0)) for z in (1, -1)]
    if 'mask' not in X: lp = '#b0564e' if not fem else '#d0505e'; s.group(); md = -.006 if L.get('mad') else .006; s.tube([hd + V(r * .86, -.128 + md, -.044), hd + V(r * .985, -.134, 0), hd + V(r * .86, -.128 + md, .044)], [.003, .0075 if not fem else .011, .003], M(lp, ink=0), 8, 0); s.group(); s.ell(hd + V(r * .955, -.15, 0), (.012, .0075, .022), M(light(lp, .2), ink=0))
    for z in (1, -1):
        d = pol(24 * z, 0); g = nrm(d + V(1.1, 0, 0)); c = hd + V(r * .81, -.008, .066 * z); s.eye(c, .034 if not fem else .038, g, L.get('eye', '#3f7ac0'), .74, .82 if not fem else .95); s.group(); s.tube([c + V(.014, .02, -.034 * z), c + V(.034, .033, 0), c + V(.006, .024, .04 * z)], [.005, .0075 if not fem else .011, .004], M('#2a1a24', ink=0), 7, 0)
        tag(1); s.group(); m = .018 if L.get('mad') else -.004; s.tube([hd + V(r * .98, .05 - m, .026 * z), hd + V(r * .955, .064, .066 * z), hd + V(r * .8, .052 + m * .4, .108 * z)], [.0105, .0105, .004] if not fem else [.007, .007, .003], hair, 7); tag(0)
    st = L.get('style', 0); G = lambda p, d, LL, ww, b=.0: lock(s, hd + V(*p) * r, d, LL, ww, hm); hm = M(hair, light(hair, .35) if not isinstance(hair, tuple) else hair, FUR, 9) if not cus else hair; tag(1); s.group(); top = not ('hood' in X)
    if top:
        s.ell(hd + V(-.035, .045, 0), (r * 1.05, r * 1.04, r * .98), hm)
        for a in np.linspace(-1.2, 1.2, 7): G((.55 - .18 * abs(a) * .6, .82, math.sin(a) * .74), nrm(V(.72 * math.cos(a) + .12, -.95 - .12 * math.cos(a * 3), math.sin(a) * .34)), .165 if abs(a) < .9 else .27, .05, .01 * a) # frange
        if st != 2: [G((-.45, .5 - .1 * (i % 2), math.sin(a) * .95), nrm(V(-.5 * math.cos(a) - .15, -1, math.sin(a) * .42)), (.27, .5, .2, .24)[st], .065) for i, a in enumerate(np.linspace(-1.7, 1.7, 9))]
        if st == 0: [G((.35 - .2 * i, 1.0 - .03 * i, .24 * (-1) ** i + .05), nrm(V(-1, .34, .12 * (-1) ** i)), .15, .05) for i in range(5)]
        if st == 1: [(s.group(), s.tube([hd + V(-.03, .05, r * 1.02 * z), hd + V(-.02 - .05 * w, -.14, r * 1.28 * z), hd + V(.0 - .07 * w, -.33, r * 1.1 * z)], [.05, .06, .012], hm, 8)) for z in (1, -1)]; tag(4); [s.group().ring(hd + V(-.02, -.1, r * 1.25 * z), .05, .014, trim) for z in (1, -1)]; tag(1)
        if st == 2: s.group(); s.ell(hd + V(-.07, r * 1.35, 0), (.095, .09, .095), hm); tag(4); s.group(); s.ring(hd + V(-.05, r * 1.02, 0), .055, .018, trim, (-.3, 1, 0)); tag(1)
    if st == 3 and not any(q in X for q in ('hood', 'helm', 'crown', 'fur', 'hat')): tag(4); s.group(); s.cyl(hd + V(-.02, r * .62, 0), r * 1.62, .014, trim, .012); s.group(); s.ell(hd + V(-.03, r * .8, 0), (r * .98, r * .78, r * 1.0), trim); tag(3); s.group(); s.ring(hd + V(-.03, r * .74, 0), r * .99, .02, coat); tag(0); s.group(); s.leaf(hd + V(-.03, r * .9, r * .98), (-.7, 1, .25), .2, .035, M('#ffb0c0', '#fff0e0', VEIN), .012)
    tag(0)
    if 'goggles' in X: s.group(); s.ring(hd + V(-.01, .11, 0), r * 1.07, .018, '#5a4a5f', (-.25, 1, 0)); [(s.group().cyl(hd + pol(22 * z, 36) * r * 1.14, .068, .03, M('#b98a4a', gloss=.9), .01, d=(0, 1, 0), up=pol(20 * z, 30)), s.group().cyl(hd + pol(22 * z, 36) * r * 1.2, .052, .024, M('#ff9a3a', '#ffe08a', GRADY, gloss=1, emi=.35, p={2: hd[1] + .04, 3: hd[1] + .18}), .01, d=(0, 1, 0), up=pol(20 * z, 30))) for z in (1, -1)]
    if 'hood' in X: hc = M(L['hood'], dark(L['hood'], .3), FUR, 7); s.group(); [s.cone(hd + V(-.02, 0, 0) + V(.09, math.cos(a) * .215, math.sin(a) * .205), hd + V(-.02, 0, 0) + V(.09, math.cos(a + .35) * .215, math.sin(a + .35) * .205), .042, .042, hc, .03) for a in np.arange(0, 6.3, .35)]; s.ell(hd + V(-.07, .02, 0), (.19, .235, .225), hc, .03); s.cone(hd + V(-.1, .17, 0), hd + V(-.3, .2, 0), .12, .012, hc, .06); tag(1); s.group(); [lock(s, hd + V(.09, .17, .05 * a), nrm(V(.5, -1, .35 * a)), .13, .04, hair) for a in (-2, -1, 0, 1, 2)]; tag(0)
    if 'band' in X: s.group(); s.ring(hd + V(-.015, .085, 0), r * 1.1, .03, trim, (-.18, 1, 0)); s.group(); s.gem(hd + V(r * 1.1, .12, 0), (.1, 1, 0), .05, .03, M('#ffd45a', gloss=1)); [(s.group(), s.tube([hd + V(-r * 1.05, .1, .02 * z), hd + V(-.34 - .05 * w, .04 + .03 * sw, .05 * z), hd + V(-.42 - .08 * w, -.1, .07 * z)], [.02, .03, .006], trim, 7)) for z in (1, -1)]
    if 'beard' in X: s.group(); [lock(s, hd + V(.1, -.1, .035 * a), nrm(V(.35, -1, .13 * a)), .2 - .015 * abs(a), .05, hm) for a in range(-4, 5)]; s.tube([hd + V(r * .93, -.095, -.07), hd + V(r * 1.0, -.08, 0), hd + V(r * .93, -.095, .07)], [.012, .024, .012], hm, 6)
    if 'mask' in X: s.group(); s.ell(hd + V(.065, -.105, 0), (.155, .085, .175), M(trim, dark(trim, .4), RING, 50)); s.group(); s.cone(hd + V(-.1, -.1, .1), hd + V(-.26 - .05 * w, -.2, .15), .03, .012, trim)
    if 'helm' in X: mm = M(L['metal'], light(L['metal'], .3), PLATE, 9, gloss=.9); s.group(); s.ell(hd + V(-.03, .075, 0), (r * 1.13, r * 1.0, r * 1.15), mm); s.group(); s.ring(hd + V(-.02, .06, 0), r * 1.13, .026, M(trim, gloss=.8), (-.15, 1, 0)); s.group(); s.box(hd + V(r * 1.08, .01, 0), (.02, .07, .018), M(trim, gloss=.8), .008); [(s.group(), s.tube([hd + V(-.02, .12, r * 1.05 * z), hd + V(-.02, .15, r * 1.75 * z), hd + V(.03, .38, r * 1.9 * z)], [.05, .042, .004], M('#f4e8d0', '#b89a78', RING, 46), 9)) for z in (1, -1)]
    if 'crown' in X: gd = M('#ffc63a', gloss=1); s.group(); s.ring(hd + V(-.03, .15, 0), r * 1.0, .03, gd, (-.12, 1, 0)); [(s.group().gem(hd + V(-.03, .16, 0) + V(math.cos(a), 0, math.sin(a)) * r, (math.cos(a) * .2, 1, math.sin(a) * .2), .2 if i % 2 == 0 else .12, .035, gd), s.group().ball(hd + V(-.03, .155, 0) + V(math.cos(a), 0, math.sin(a)) * (r + .03), .02, M('#d04cff', emi=.8))) for i, a in enumerate(np.arange(0, 6.2, .785))]
    if 'bolt' in X: from fam2 import bolt; [bolt(s, hd + V(-.02, .1, r * .9 * z), (-.3, 1, .75 * z), .3, .035, M('#ffe14a', emi=.6)) for z in (1, -1)]
    if 'hat' in X: s.group(); s.cyl(hd + V(-.02, r * .75, 0), r * 1.5, .014, L['hood'], .012); s.group(); s.cyl(hd + V(-.03, r * 1.25, 0), r * .82, r * .55, L['hood'], .03); s.group(); s.cyl(hd + V(-.03, r * .9, 0), r * .85, .03, trim, .01)
    if L.get('staff'): c = L['staff']; s = b0; zz = sh_ + .055; s.group(); s.cone((.225, .05, zz), (.225, 1.42, zz), .015, .015, '#6a4a5a'); s.group(); s.ring((.225, 1.52, zz), .09, .019, M(c, gloss=.9), (1, 0, .2)); s.group(); s.ball((.225, 1.52, zz), .045, M(c, emi=.95))
B = lambda **k: dict(dict(style=0, pants='#4b4a6e'), **k)
BOSS = {
 'Dr Boom': B(hair='#eceaf6', skin='#f8d2ac', coat='#f4f2ea', trim='#d8483a', x='coat goggles glove', eye='#3a9a6a', pants='#5a5a6a'), 'Pixar': B(hair='#8a5530', skin='#e6b087', coat='#2f7d52', trim='#e0b04a', hood='#25623f', cape='#1f5236', x='hood cape bag', eye='#5fae3a'),
 'Waiizy': B(fem=1, hair='#3f86d8', skin='#e6b087', coat='#2aa7bd', trim='#ff8a5c', pants='#f0e2c0', style=1, x='band scarf', eye='#2a90c0'), 'Bylkus': B(hair='#f0b83e', skin='#b27a48', coat='#c9602a', trim='#ffcf4a', pants='#5a3a3a', style=2, x='pads scarf glove', metal='#e0a84a', eye='#b8801f', mad=1, big=1.12),
 'Bramss': B(hair='#43303a', skin='#e0a880', coat='#8a5a3a', trim='#9aa3b5', cape='#b5452f', x='beard pads cape', eye='#8a5a2a', big=1.15), 'Baji': B(hair='#33283a', skin='#b27a48', coat='#4a3f86', trim='#8fe0b0', cape='#2e2a5a', style=1, x='mask cape coat', eye='#4fd088'),
 'Mkouz': B(hair='#d4502f', skin='#b27a48', coat='#5a3036', trim='#ff7a30', metal='#6a5560', x='helm beard pads glove', eye='#ff8a30', mad=1, big=1.18), 'Mbouz': B(hair='#eceaf6', skin='#77502f', coat='#5a8fd0', trim='#e8f2ff', cape='#3f6cb0', style=2, x='fur cape coat', eye='#5ac8ff'),
 'Vexor': B(hair='#4a6cc4', skin='#f8d2ac', coat='#4d6a94', trim='#a8e4ff', metal='#b8c8e6', cape='#2f4470', x='helm pads cape', eye='#3ab8f0', mad=1, big=1.1), 'Tyrka': B(fem=1, hair='#b25ab0', skin='#b27a48', coat='#3c3a78', trim='#ffe14a', cape='#6a4fc0', style=1, x='bolt cape coat', eye='#f0b81a', mad=1),
 'Zarkane': B(hair='#eceaf6', skin='#e0a880', coat='#2e2348', trim='#b94cff', cape='#7a1f54', style=1, x='crown cape robe pads', metal='#5a4a8a', eye='#c03cff', mad=1, staff='#c45cff', big=1.1),
 'Naëlis': B(fem=1, hair='#2f9a8a', skin='#b27a48', coat='#2f6a78', trim='#ff9ac8', cape='#1f4a5a', style=1, x='fur cape coat', eye='#2ad0a8'), 'Rouagor': B(hair='#b8703a', skin='#e0a880', coat='#6a5a4a', trim='#5af0ff', metal='#b8763a', x='goggles pads beard glove', eye='#3ac0d0', big=1.14), 'Florane': B(fem=1, hair='#ff8fc0', skin='#f8d2ac', coat='#4fa868', trim='#ffe0f0', cape='#ff9ac8', style=1, x='band cape robe scarf', eye='#3fa583'),
 'Mirajh': B(hair='#43303a', skin='#8a5a3a', coat='#f0e0d8', trim='#c88aff', cape='#d89a8a', hood='#f8ece4', x='hood mask cape coat', eye='#6ad0e0'), 'Abyssia': B(fem=1, hair='#5af0e0', skin='#77502f', coat='#1f2a6a', trim='#ff8af0', cape='#2a3a9a', style=2, x='crown cape coat', eye='#5affe8', mad=1), 'Zéphira': B(fem=1, hair='#ffffff', skin='#fbd6b0', coat='#7ab8f0', trim='#ffd04a', cape='#e8f4ff', style=1, x='bolt fur cape', eye='#4a90f0'),
 'Korrax': B(hair='#ff6a5a', skin='#e0a880', coat='#1f9a9a', trim='#ffd0a0', metal='#ff8a7a', cape='#0f6a7a', x='helm pads cape', eye='#22c4c4', mad=1, big=1.18), 'Mycéa': B(fem=1, hair='#8a5ae0', skin='#e6b087', coat='#5a3a6a', trim='#7affd0', hood='#c83a5a', style=1, x='hat coat scarf bag', eye='#3ad0a0'), 'Ashkaran': B(hair='#ffd86a', skin='#77502f', coat='#4a1f2a', trim='#ffb03a', cape='#c8381e', metal='#ffc63a', style=1, x='crown cape robe pads', eye='#ff8a1e', staff='#ffb03a', mad=1, big=1.12),
 'Éteigneur': B(hair='#8a8a9a', skin='#d8b090', coat='#6a6a7c', hood='#565668', trim='#3a3a4a', cape='#48485a', x='hood mask cape', eye='#8a8aa8'), 'Maëlle': B(fem=1, hair='#f0d0a0', skin='#f8d2ac', coat='#8a4a8a', trim='#ffd86a', style=1, x='robe scarf', eye='#8a5ac0', staff='#ffd86a'),
 'Marchand': B(hair='#8a5530', skin='#e6b087', coat='#e0913a', trim='#3f7a5a', hood='#3f5a4a', x='hat bag coat', eye='#5a8a3a'), 'Soigneuse': B(fem=1, hair='#ff9ab0', skin='#fbd6b0', coat='#f4fbf4', trim='#3fb8a4', style=2, x='coat scarf', eye='#3fa890'),
 'Sahir': B(hair='#2a2030', skin='#a86a40', coat='#f2e6c8', trim='#c8403a', hood='#f6eeda', cape='#c89a4a', x='hood mask cape coat', eye='#e0a020'), 'Néfira': B(fem=1, hair='#1c1826', skin='#b27a48', coat='#f4ecd8', trim='#f0b428', metal='#f0b428', cape='#2450b8', x='crown pads cape robe', eye='#1fa89a', staff='#ffd24a'), 'Corail': B(fem=1, hair='#ff8a5a', skin='#8a5a3a', coat='#18a8c8', trim='#fff0d0', pants='#f6e2b4', style=2, x='band scarf', eye='#1fb0c8'), 'Borée': B(hair='#dff2ff', skin='#f8d2ac', coat='#3a6ab0', trim='#ffffff', cape='#8fc4e8', style=1, x='fur cape coat beard', eye='#3ab8f0', big=1.15), 'Léviane': B(fem=1, hair='#2a5ad8', skin='#e6b087', coat='#12306a', trim='#5af0e0', metal='#3a8ad8', cape='#0f4a8a', style=1, x='crown pads cape coat', eye='#2ae0d8', mad=1, staff='#5af0ff'),
 'Professeur': B(hair='#dfe3ee', skin='#e6b087', coat='#f2e8d4', trim='#2f9a8a', pants='#5a4a5e', x='coat beard bag goggles', eye='#3a8ac0'),
}
PAL = lambda st: dict(fem=int(st in (1, 2)), hair=BASE, skin=BASE, coat=BASE, trim=BASE, pants=BASE, style=st, x='bag scarf', cus=1, eye='#4a80c8')
if __name__ == '__main__':
    import multiprocessing as mp
    def one(a): L, yaw, ph = a; s = S(); man(s, L, ph); return img(rig(s, 170, 230, 2, (0, .8), 1.85, yaw, 16, 1.3))
    J = [(L, y, None if y == 90 else 1.57) for L in BOSS.values() for y in (90, 0, -90)] + [(PAL(i), 90, None) for i in range(4)]
    with mp.get_context('fork').Pool(2) as P: I = P.map(one, J, 1)
    sheet(I, 12).save('/tmp/p1.png')
