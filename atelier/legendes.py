"""Battement d'ailes dessiné pour tous les Échos ailés : même échelle que le dessin fixe, même cadrage et mêmes couleurs pour toutes les images."""
import sys; D_ = sys.argv[1]; L_ = [int(q) for q in sys.argv[2].split(',')] if len(sys.argv) > 2 else None; sys.argv[1:] = ['/tmp/vide']; from gba import *; import betes; from fiches import fiche
LEG = (314, 315, 347)
def aile_(n): f, t = fiche(n); return f['plan'] in ('vou', 'ois', 'dra') or 'vol' in f['x'] and f['plan'] in ('fau', 'cer', 'lou', 'ins') or 'plume' in f['x'] and f['plan'] == 'rap'
def pose(f, k, NB): a = k / NB * 2 * math.pi; v = f.get('vole'); return {**f, 'na': a, 'bat': math.radians(24 - 46 * math.cos(a)) if v else math.radians((14, 22)[f['plan'] in ('ois', 'rap', 'cer', 'ins')] - 32 * math.cos(a)), 'pli': math.sin(a), 'qz': .07 * math.sin(a + .8), 'ho': .07 * math.sin(a + 2), **({'ai': 1.12} if n_leg(f) else {})}
NAGE = ('poi', 'rai', 'med', 'ple', 'spi')
def n_leg(f): return f.get('leg')
def un(j):
    n, NB = j; f, t = fiche(n); T = {'n': NB, **({'v': 7} if f['plan'] in NAGE else {})}; n_ = n; f = {**f, 'leg': n in LEG}
    for c, yaw, pit, dim in (('c', 36, 10, PXF[t]), ('b', -38, 14, PXD[t])):
        if n in LEG: dim = {'c': 76, 'b': 80}[c]
        s0 = S(); betes.bete(s0, f, t); x0, x1, y0, y1 = bounds(s0, yaw); ppu = dim / max(x1 - x0, y1 - y0); ss = []; B = []
        for k in range(NB): s = S(); betes.bete(s, pose(f, k, NB), t); ss.append(s); B.append(bounds(s, yaw))
        B = np.array(B); x0, x1, y0, y1 = B[:, 0].min(), B[:, 1].max(), B[:, 2].min() - .1, B[:, 3].max() + .1; E_ = max(x1 - x0, y1 - y0) * 1.04; F = -(-int(E_ * ppu + 4) // 4) * 4; sp = F / ppu; G = F * 6; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        st = np.concatenate([np.array(img(rig(s, G, G, 1, (cx, cy - (.05 * math.cos(k / NB * 6.283) if f.get('vole') else 0)), sp, yaw, pit, line=2.6))) for k, s in enumerate(ss)], 1); st[0, 0] = st[-1, -1] = [0, 0, 0, 1]; o, (dx, dy, W, H, bx) = gros(Image.fromarray(st), G * NB // 6, [], 3); fr = [o.crop((dx + k * F - 1, dy - 1, dx + k * F + F - 1, dy + F - 1)) for k in range(NB)]
        b = [q.getbbox() for q in fr]; b = (min(q[0] for q in b), min(q[1] for q in b), max(q[2] for q in b), max(q[3] for q in b)); w, h = -(-(b[2] - b[0]) // 4) * 4, -(-(b[3] - b[1]) // 4) * 4; r = Image.new('RGBA', (w * NB, h)); [r.paste(q.crop((b[0], b[3] - h, b[0] + w, b[3])), (k * w, 0)) for k, q in enumerate(fr)]; r.save(f'{D_}/n/{c}{n}.webp', lossless=True, method=6)
        P = lambda p: (lambda q: [round(((q[0] - cx) * ppu + F / 2 - b[0]) / w, 3), round((F / 2 - (q[1] - cy) * ppu - (b[3] - h)) / h, 3)])(proj(p, yaw, pit)); yx = [p for p in s0.p if p[3] == EYE]; hd = np.mean([p[8:11] for p in yx], 0) * V(1, 1, 0) if yx else V(.5, 1, 0); q_ = np.array([p[32:35] for p in s0.p]); md = V(float(np.median(q_[:, 0])), float(np.median(q_[:, 1])), 0)
        T[c] = [w, h]; T['r' + c] = dict(t=P(hd) + [round(.2 * ppu / w, 3), round(.2 * ppu / h, 3)], c=P(md) + [round(.3 * ppu / w, 3), round(.24 * ppu / h, 3)])
    return str(n_), T
if __name__ == '__main__':
    import os; os.makedirs(D_ + '/n', exist_ok=True); J = [(n, 8 if n in LEG or fiche(n)[0]['plan'] in NAGE else 6) for n in (L_ or [n for n in range(348) if aile_(n)])]; print(len(J), flush=True)
    with get_context('fork').Pool(2) as P: R = P.map(un, J, 1)
    json.dump(dict(R), open(D_ + '/a.json', 'w'), separators=(',', ':')); print('ok', len(R))
