"""Lancer d'Échosphère : dresseur animé, sphère qui tourne et s'ouvre, nouveaux boss. Usage : python3 jet.py dossier"""
import sys; AR = sys.argv[:]; sys.argv[1:] = [AR[1]]
from export import *; import portrait, labo; from labo import *; import decor; from export import *
NF = 10; JW, JH = 300, 320
def jet(j):
    st, i = j; s = S(); L = dict(people.PAL(st), jet=i / (NF - 1)); people.man(s, L, None); o, x = rig(s, JW, JH, 2, (.0, .98), 1.86 * JH / 256, -62, 15, 2.0, True); t = np.array(s.names + [0]); mm = x[..., 0].astype(int); return st, i, img(o), Image.fromarray((np.where(mm >= 0, t[mm], 0) * 40).astype(np.uint8), 'L')
COL = [('#ff8a2a', '#ffe9a0', 0), ('#3a9cff', '#d8f4ff', 1), ('#b44cff', '#ffe0ff', 2)]; SZ = 132
def tourne(j): # un tour complet, caméra qui bascule
    k, i, n = j; s = S(); sphere(s, *COL[k]); c = V(0, .56, 0); [p.__setitem__(slice(8, 11), list(np.array(p[8:11]) - c)) or (p[0] in (0, 7) and p.__setitem__(slice(11, 14), list(np.array(p[11:14]) - c))) or p.__setitem__(slice(32, 35), list(np.array(p[32:35]) - c)) or (p[3] in (7, 9) and p.__setitem__(38, 0)) for p in s.p]; a = i / n * 2 * math.pi; R = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    for p in s.p:
        p[8:11] = list(R @ np.array(p[8:11]))
        if p[0] in (0, 7): p[11:14] = list(R @ np.array(p[11:14]))
        p[17:26] = list((np.array(p[17:26]).reshape(3, 3) @ R.T).ravel()); p[32:35] = list(R @ np.array(p[32:35]))
    return k, i, img(rig(s, SZ, SZ, 3, (0, .0), 1.28, 0, 8, 2.2))
def ouvre(j):
    k, i = j; u = i / 5; c1, c2, r = COL[k]; g = (GD, M('#c8d4e8', gloss=1), M('#ff9ad0', '#ffe0f0', STRIPE, 12, gloss=1))[r]; s = S(); s.group(); s.ell((0, -.06, 0), (.4, .3, .4), M(c1, c2, TIP, gloss=1, emi=.5)); s.group(); s.ring((0, .03, 0), .41, .04, g); h = V(0, .05, -.38); a = u * 1.9; d = V(0, math.cos(a), -math.sin(a)); c = h + V(0, math.sin(a) * .36 + math.cos(a) * .1, math.cos(a) * .38 - math.sin(a) * .05); s.group(); s.ell(c, (.4, .27, .4), M(c1, c2, TIP, gloss=1, emi=.5), d=(1, 0, 0), up=d); s.group(); s.ring(c - d * .08, .41, .035, g, d); s.group(); s.ball(c + d * .28, .05, g)
    if u > .15: s.group(); s.ell((0, .08, 0), (.33, .05, .33), LED('#ffffff')); flame(s, (0, .1, 0), .25 + .75 * u, .1 + .1 * u, c1, '#ffffff')
    return k, i, img(rig(s, SZ, 200, 3, (0, .33), 1.28 * 200 / SZ, 0, 20, 2.2))
if __name__ == '__main__':
    os.makedirs(OUT + '/p', exist_ok=True); os.makedirs(OUT + '/d', exist_ok=True)
    with get_context('fork').Pool(2) as P:
        R = P.map(jet, [(st, i) for st in range(4) for i in range(NF)], 1)
        for st in range(4):
            a = Image.new('RGBA', (JW * NF, JH)); m = Image.new('L', (JW * NF, JH)); [(a.paste(q, (i * JW, 0)), m.paste(w, (i * JW, 0))) for s_, i, q, w in R if s_ == st]; a.save(f'{OUT}/p/jet{st}.webp', quality=92, method=6); m.save(f'{OUT}/p/jet{st}m.png', optimize=True)
        for nm, fn, n, h in (('roule', tourne, 16, SZ), ('ouvre', ouvre, 6, 200)):
            R = P.map(fn, [(k, i, n)[:3 if n == 16 else 2] for k in range(3) for i in range(n)], 1)
            for k in range(3): a = Image.new('RGBA', (SZ * n, h)); [a.paste(q, (i * SZ, 0)) for k_, i, q in R if k_ == k]; a.save(f'{OUT}/d/{nm}_{k}.webp', quality=92, method=6)
        B = ['Sahir', 'Néfira', 'Corail', 'Borée', 'Léviane']; R = P.map(row, [(f'boss{20 + i}', people.BOSS[n], y, k) for i, n in enumerate(B) for k, y in enumerate((90, 0, -90))], 1)
        for i in range(5): a = Image.new('RGBA', (CW * 10, CH * 3)); [a.paste(q, (j * CW, k * CH)) for n, k, f, g in R if n == f'boss{20 + i}' for j, q in enumerate(f)]; a.save(f'{OUT}/p/boss{20 + i}.webp', quality=93, method=6)
        P.map(portrait.one, [(f'boss{20 + i}', people.BOSS[n]) for i, n in enumerate(B)], 1)
    print('ok')
