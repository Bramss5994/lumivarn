"""Décors en volume : chaque sculpture devient un maillage allégé, à l'échelle d'une case. Usage : python3 decor3d.py dossier [préfixes]"""
import sys; AR = sys.argv[:]; sys.argv[1:] = ['/tmp/vide']
AR0 = AR; import modele, decor, decor2, inside, os, json; from modele import *; from multiprocessing import get_context
AR = AR0; J = dict(decor.JOBS); J.update(inside.I); J.update(decor2.J); import decor4; J.update(decor4.J4); import decor5; J.update(decor5.J5); J = {k: v for k, v in J.items() if not k.startswith(('grass_', 'flower_', 'o_', 'pousse_', 'sphere', 'roule', 'ouvre'))}
def budget(k):
    if k.startswith('tree_'): return 1900, 90
    if k == 'volcan': return 9000, 170
    if k == 'x_cotes': return 3600, 130
    if k == 'x_nid': return 2200, 110
    if k.startswith('x_'): return dict(x_mur=900, x_esc=420, x_joue=420, x_balus=1100, x_pil=700, x_banmur=900, x_banmat=1700, x_puits=2600, x_lierre_0=1100, x_lierre_1=1100, x_fougere=420, x_rocher_0=700, x_rocher_1=700, x_rocher_2=700, x_buisson_0=1100, x_buisson_1=1400, x_buisson_2=800).get(k, 1300), 120
    if k.startswith(('rock_', 'stal_')): return 650, 70
    if k.startswith('b_castle') or k == 'pyramide': return 15000, 230
    if k.startswith('b_circle'): return 12000, 210
    if k.startswith('b_'): return 8500, 190
    if k.startswith('grotte_'): return 5200, 130
    return 1700, 100
def nz3(P, f, sd=0):
    def h(i, j, l): q = np.sin(i * 127.1 + j * 311.7 + l * 74.7 + sd * 13.1) * 43758.5453; return q - np.floor(q)
    X = P * f + 50; I = np.floor(X); F = X - I; F = F * F * (3 - 2 * F); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + h(I[:, 0] + a, I[:, 1] + b, I[:, 2] + c) * np.where(a, F[:, 0], 1 - F[:, 0]) * np.where(b, F[:, 1], 1 - F[:, 1]) * np.where(c, F[:, 2], 1 - F[:, 2])
    return r
def patine(o, k):
    """Matières vieillies : couleurs rabattues, tuiles en ardoise nuancée, pierre humide en bas, mousse, usure."""
    P, N, c, e = o[:, :3], o[:, 3:6], o[:, 6:9].copy(), o[:, 10]; L = (c @ [.3, .59, .11])[:, None]; S = c.max(1) - c.min(1); bat = k.startswith(('b_', 'grotte', 'pyr')) and k != 'grotte_prehisto'; veg = k.startswith(('tree_', 'x_buisson', 'x_lierre', 'x_foug')); feu = (e > .6) | ((c[:, 0] > .8) & (c[:, 2] < .45) & (c[:, 1] > .35) & (e > .3))
    n1, n2 = nz3(P, 1.7, 1), nz3(P, 6.5, 2); sat, val = (.66, .92) if bat else (.86, 1.0) if veg else (.72, .9); sat, val = (.95, 1.5) if k.startswith('x_ban') else (sat, val); d = L + (c - L) * sat; froid = np.clip((c[:, 2] - c[:, 0]) * 2.2, 0, 1)[:, None] * (S > .15)[:, None] * (.0 if veg else 1)
    d = d * (1 - .5 * froid) + np.array([.27, .30, .38]) * (.55 + .9 * L) * .5 * froid; d *= val * (.68 + .42 * n1 + .26 * n2)[:, None]
    if not veg:
        bas = np.exp(-np.maximum(P[:, 1], 0) * 2.3); d *= (1 - .42 * bas)[:, None]; mo = np.clip((n1 * .6 + n2 * .4 - .52) * 5, 0, 1) * np.clip(bas * 1.5 + np.maximum(N[:, 1], 0) * .25, 0, 1) * (S < .3) * .6; d = d * (1 - mo[:, None]) + np.array([.24, .31, .15]) * mo[:, None]
    if k in ('fountain', 'x_puits'): ea = (c[:, 2] > c[:, 0] * .99) & (c[:, 2] > .62) & (np.hypot(P[:, 0], P[:, 2]) < .8); d[ea] = np.where(P[ea][:, 1:2] > .44, np.array([.42, .58, .66]), np.array([.09, .2, .27])); o[:, 11] = np.where(ea, 1, o[:, 11])
    o[:, 6:9] = np.clip(np.where(feu[:, None], c, d), 0, 1); o[:, 10] = np.where(feu, np.maximum(e, .8), np.where(bat & (e > .15) & (e < .35), .22, 0)); return o
def go(k):
    f, a, W, H, ppu, *_ = J[k]; out = f'{AR[1]}/{k}.json'
    if os.path.exists(out): return k, 0
    s = S(); f(s, *a); e = ppu / 64; n, N = budget(k); a_ = np.array(s.p, np.float32); MV, MT = 400000, 800000; o = np.zeros((MV, 12), np.float32); ix = np.zeros((MT, 3), np.int32); nt = ctypes.c_int(); nv = modele._m.mailler(a_, len(a_), N, o, MV, ix, MT, ctypes.byref(nt))
    if nv <= 0: return k, nv
    o, ix = simplifie(o[:nv].copy(), ix[:nt.value].copy(), n); o[:, :3] *= e; o = patine(o, k)
    d = emballe(o, ix, [], dict(H=V(0, 0, 0), hr=1, C=V(0, 0, 0), br=V(1, 1, 1)), ''); d = {q: d[q] for q in ('v', 't', 'lo', 'e', 'd')}; hi = o[:, :3].max(0); d['hi'] = [round(float(x), 3) for x in hi]; json.dump(d, open(out, 'w'), separators=(',', ':')); return k, len(o)
if __name__ == '__main__':
    os.makedirs(AR[1], exist_ok=True); ks = [k for k in J if len(AR) < 3 or any(k.startswith(q) for q in AR[2].split(','))]
    with get_context('fork').Pool(2) as P:
        for i, r in enumerate(P.imap_unordered(go, ks, 1)): (i % 15 == 0 or r[1] < 0) and print(i, *r, flush=True)
    print('ok', len(ks))
