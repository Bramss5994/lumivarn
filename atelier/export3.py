"""Vues de dos et points d'articulation (tête, corps, yeux) pour animer les combats. Usage : python3 export3.py dossier"""
import sys; AR = sys.argv[:]; sys.argv[1:] = ['/tmp/vide']
import export2, export, json, os; from kit import *; from evo import ancres, EYE, evoluer; from recettes import recette; from view import bounds; from multiprocessing import get_context
import fam5, fam7, nouveaux
OUT = AR[1]; os.makedirs(OUT + '/b', exist_ok=True)
def faire(n, i, t):
    s = S()
    if i is None: (getattr(fam5, f'L{n - 192}') if n < 212 else getattr(fam7, f'L{n - 240}'))(s, 3); return s, 3
    (getattr(nouveaux, f'f{i}') if i >= 80 else export.fam(i))(s, t); r, els = recette(i, t); evoluer(s, t, r, els) if i < 80 else None; return s, t
def proj(p, yaw, pit):
    y, q = math.radians(yaw), math.radians(pit); f = V(-math.sin(y) * math.cos(q), -math.sin(q), -math.cos(y) * math.cos(q)); r = V(math.cos(y), 0, -math.sin(y)); u = np.cross(r, f); return float(np.dot(p, r)), float(np.dot(p, u))
def go(j):
    n, i, t = j; s, t = faire(n, i, t); a = ancres(s); res = []
    for dos, yaw, pit in ((0, 50, 14), (1, -38, 16)):
        x0, x1, y0, y1 = bounds(s, yaw); size = ((150, 186, 220, 250) if dos else (138, 176, 214, 250))[t]; sp = max(x1 - x0, y1 - y0) * 1.05; cx, cy = (x0 + x1) / 2, y0 + sp * .48
        o = img(rig(s, size * 2, size * 2, 2 if dos and not os.path.exists(f'{OUT}/b/{n}.webp') else 1, (cx, cy), sp, yaw, pit, line=2.5)); bx = o.getbbox(); bx = (bx[0] // 2 * 2, bx[1] // 2 * 2, (bx[2] + 1) // 2 * 2, (bx[3] + 1) // 2 * 2); W, H = bx[2] - bx[0], bx[3] - bx[1]
        if dos and not os.path.exists(f'{OUT}/b/{n}.webp'): o.crop(bx).save(f'{OUT}/b/{n}.webp', quality=90, method=6)
        P = lambda p: (lambda q: [round(((q[0] - cx) * size * 2 / sp + size - bx[0]) / W, 3), round((size - (q[1] - cy) * size * 2 / sp - bx[1]) / H, 3)])(proj(p, yaw, pit)); k = size * 2 / sp
        d = dict(t=P(a['H']) + [round(a['hr'] * k / W, 3), round(a['hr'] * k / H, 3)], c=P(a['C']) + [round(float(max(a['br'][0], a['br'][2])) * k / W, 3), round(float(a['br'][1]) * k / H, 3)])
        if not dos: d['y'] = [P(np.array(p[8:11], float)) + [round(p[14] * k / W, 3), round(p[15] * k / H, 3)] for p in s.p if p[3] == EYE][:2]; best = min((p for p in s.p if p[0] == 1 and p[3] != EYE), key=lambda p: np.linalg.norm(np.array(p[8:11]) * V(1, 1, 0) - a['H']), default=s.p[0]); d['l'] = '#%02x%02x%02x' % tuple(int(max(0, min(1, c * .8)) * 255) for c in best[26:29])
        if dos: m = [W // 2, H // 2, round(size / 2 - bx[0] / 2)]
        res.append(d)
    return n, m, res
if __name__ == '__main__':
    J = export2.J + [(192 + i, None, 3) for i in range(20)] + [(260 + i, None, 3) for i in range(6)]
    if len(AR) > 2: J = [j for j in J if str(j[0]) in AR[2].split(',')]
    with get_context('fork').Pool(2) as P: R = P.map(go, J, 1)
    json.dump({n: m for n, m, _ in R}, open(OUT + '/b.json', 'w')); json.dump({n: r for n, _, r in R}, open(OUT + '/rig.json', 'w'), separators=(',', ':')); print('ok', len(R))
