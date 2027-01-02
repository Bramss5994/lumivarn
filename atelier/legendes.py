"""Légendaires animés : 8 images de battement d'ailes, même cadrage et mêmes couleurs pour toutes."""
import sys; D_ = sys.argv[1]; sys.argv[1:] = ['/tmp/vide']; from gba import *; import betes; from fiches import fiche
NB = 8
def une(j):
    n, k, yaw, pit, cad, Sx, Sy, span = j; f, t = fiche(n); a = k / NB * 2 * math.pi; f = {**f, 'bat': math.radians(24 - 46 * math.cos(a)) if f.get('vole') else math.radians(14 - 30 * math.cos(a)), 'pli': math.sin(a), 'qz': .07 * math.sin(a + .8), 'ho': .07 * math.sin(a + 2), 'ai': 1.12}; s = S(); betes.bete(s, f, t)
    if cad is None: return bounds(s, yaw)
    dy = (.05 * math.cos(a)) if f.get('vole') else 0; return np.array(img(rig(s, Sx, Sy, 1, (cad[0], cad[1] - dy), span, yaw, pit, line=2.6)))
def planche(P, n, yaw, pit, haut): # haut : taille en pixels du plus grand côté
    B = np.array(P.map(une, [(n, k, yaw, pit, None, 0, 0, 0) for k in range(NB)])); x0, x1, y0, y1 = B[:, 0].min(), B[:, 1].max(), B[:, 2].min() - .1, B[:, 3].max() + .1; sp = max(x1 - x0, y1 - y0) * 1.05; F = -(-(haut + 6) // 4) * 4; G = F * 6
    im = P.map(une, [(n, k, yaw, pit, ((x0 + x1) / 2, (y0 + y1) / 2), G, G, sp) for k in range(NB)]); st = np.concatenate(im, 1); st[0, 0] = st[-1, -1] = [0, 0, 0, 1]; o, (dx, dy, W, H, bx) = gros(Image.fromarray(st), G * NB // 6, [], 3); fr = [o.crop((dx + k * F - 1, dy - 1, dx + k * F + F - 1, dy + F - 1)) for k in range(NB)]
    b = [f.getbbox() for f in fr]; b = (min(q[0] for q in b), min(q[1] for q in b), max(q[2] for q in b), max(q[3] for q in b)); w, h = -(-(b[2] - b[0]) // 4) * 4, -(-(b[3] - b[1]) // 4) * 4; return [f.crop((b[0], b[3] - h, b[0] + w, b[3])) for f in fr]
if __name__ == '__main__':
    import os; os.makedirs(D_ + '/n', exist_ok=True); T = {}
    with get_context('fork').Pool(2) as P:
        for n in (314, 315):
            for c, yaw, pit, h in (('c', 36, 10, 76), ('b', -38, 14, 80)):
                L = planche(P, n, yaw, pit, h); w, h_ = L[0].size; T[f'{n}{c}'] = [w * 2, h_ * 2, w]
                for k, f in enumerate(L): f.resize((w * 4, h_ * 4), 0).save(f'{D_}/n/{c}{n}_{k}.webp', lossless=True, method=6)
                L[0].resize((w * 4, h_ * 4), 0).save(f'{D_}/{c}{n}.webp', lossless=True, method=6)
        L = planche(P, 314, 30, 6, 196); w, h_ = L[0].size; o = Image.new('RGBA', (w * NB, h_)); [o.paste(f, (k * w, 0)) for k, f in enumerate(L)]; o.save(D_ + '/embleme.webp', lossless=True, method=6); T['e'] = [w, h_]
    json.dump(T, open(D_ + '/t.json', 'w')); print(T)
