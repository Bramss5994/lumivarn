import json, os, sys
from multiprocessing import get_context
import fam1, fam2, fam3, fam4, fam5, fam6, fam7, people
from kit import *; from view import bounds
OUT = sys.argv[1]; os.makedirs(OUT + '/c', exist_ok=True); os.makedirs(OUT + '/p', exist_ok=True)
def fam(i):
    for m in (fam7, fam6, fam4, fam3, fam2, fam1):
        if hasattr(m, f'f{i}'): return getattr(m, f'f{i}')
def crea(j):
    n, f, t = j; s = S(); f(s, t); a, b, c, d = bounds(s, 50); size = (138, 176, 214, 250)[t if t < 3 else 3]; sp = max(b - a, d - c) * 1.05; W = H = size; o = img(rig(s, W * 2, H * 2, 2, ((a + b) / 2, c + sp * .5 - sp * .02), sp, 50, 14, line=2.5)); bx = o.getbbox(); bx = (bx[0] // 2 * 2, bx[1] // 2 * 2, (bx[2] + 1) // 2 * 2, (bx[3] + 1) // 2 * 2); o = o.crop(bx); o.save(f'{OUT}/c/{n}.webp', quality=92, method=6); return n, [o.width // 2, o.height // 2, round(W / 2 - bx[0] / 2)]
PH = [None] + [i * math.pi / 4 for i in range(8)] + ['sit']; CW, CH = 192, 256
def row(j):
    nm, L, yaw, k = j; f = []; g = []
    for ph in PH:
        s = S(); people.man(s, L, ph); o, x = rig(s, CW, CH, 2, (0, .79), 1.86, yaw, 17, 2.0, True); f.append(img(o))
        if L.get('cus'): t = np.array(s.names + [0]); mm = x[..., 0].astype(int); q = np.where(mm >= 0, t[mm], 0); g.append(Image.fromarray((q * 40).astype(np.uint8), 'L'))
    return nm, k, f, g
if __name__ == '__main__':
    J = [(i * 3 + t, fam(i), t) for i in range(64) for t in range(3)] + [(192 + i, getattr(fam5, f'L{i}'), 3) for i in range(20)] + [(212 + i * 3 + t, fam(64 + i), t) for i in range(16) for t in range(3)] + [(260 + i, getattr(fam7, f'L{20 + i}'), 3) for i in range(6)]
    P_ = [(n, L) for n, L in people.BOSS.items()] + [(f'style{i}', people.PAL(i)) for i in range(4)]; slug = {n: f'boss{i}' if i < 20 else ['grey', 'maelle', 'shop', 'nurse'][i - 20] if i < 24 else n for i, (n, _) in enumerate(P_)}
    with get_context('fork').Pool(2) as P:
        R = P.map(row, [(slug[n], L, y, k) for n, L in P_ for k, y in enumerate((90, 0, -90))], 1)
        for nm in slug.values():
            a = Image.new('RGBA', (CW * 10, CH * 3)); m = Image.new('L', (CW * 10, CH * 3)); cu = 0
            for n, k, f, g in R:
                if n == nm: [a.paste(q, (i * CW, k * CH)) for i, q in enumerate(f)]; [m.paste(q, (i * CW, k * CH)) for i, q in enumerate(g)]; cu = len(g)
            a.save(f'{OUT}/p/{nm}.webp', quality=93, method=6); cu and m.save(f'{OUT}/p/{nm}m.png', optimize=True)
        print('personnages ok', flush=True); C = dict(P.map(crea, J, 1)); json.dump(C, open(f'{OUT}/c.json', 'w')); print('creatures ok', len(C), flush=True)
