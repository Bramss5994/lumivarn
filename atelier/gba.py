"""Échos façon console portable 32 bits : 64 pixels au plus, rampes de couleurs franches, contour net, yeux redessinés au pixel.
Usage : gba.py dossier [ids]   Les 81 premiers partent des dessins du joueur (face) ; les autres de sculptures simplifiées."""
import sys; AR0 = sys.argv[:]; sys.argv[1:] = ['/tmp/vide']
import modele, export3, os, json; from modele import adulte, CORPS; from export3 import proj, faire; from kit import *; from evo import ancres, EYE; from view import bounds; from multiprocessing import get_context; from scipy.ndimage import median_filter, label
from pixel16 import lab, rvb, palette; AR = AR0; K = 4; PXF, PXD = (46, 55, 64, 66), (50, 58, 66, 68); DES = '/tmp/des'
def rampes(C, n=5, tons=4):
    """Peu de teintes, chacune en tons nets : ombre vers le violet, lumière vers le jaune."""
    X = C.copy(); X[:, 0] *= .38; P = palette(X, min(n, len(X))); k = ((X[:, None] - P[None]) ** 2).sum(2).argmin(1); out = np.zeros_like(C)
    for i in range(len(P)):
        m = k == i
        if not m.any(): continue
        L = C[m, 0]; a, b = np.percentile(L, [6, 95]); e = b - a; t = tons if e > .2 and m.sum() > 60 else 3 if e > .09 and m.sum() > 16 else 2 if e > .05 else 1; lv = [L.mean()] if t == 1 else np.linspace(a, b, t); j = np.abs(L[:, None] - np.array(lv)[None]).argmin(1); ab = C[m, 1:].mean(0)
        u = np.array([[-.012, -.02], [-.004, -.01], [0, 0], [.0, .014]])[-t:] if t > 1 else np.zeros((1, 2)); sat = np.array([1.0, 1.12, 1.1, .92])[-t:] if t > 1 else np.ones(1); out[m, 0] = np.array(lv)[j]; out[m, 1:] = ab * sat[j][:, None] + u[j] * (1 if np.hypot(*ab) > .03 else .6)
    return out
def gros(im, dim, yeux=(), filt=5):
    bx = im.getbbox(); im = im.crop(bx); f = dim / max(im.size); W, H = max(8, round(im.width * f)), max(8, round(im.height * f)); q = 6; b = im.resize((W * q, H * q), Image.LANCZOS); a = np.array(b).astype(float) / 255; al = a[..., 3]; L = lab(a[..., :3].reshape(-1, 3)).reshape(H * q, W * q, 3)
    for c in range(3): L[..., c] = median_filter(L[..., c], filt)
    B = lambda x: x.reshape(H, q, W, q, *x.shape[2:]).swapaxes(1, 2).reshape(H, W, q * q, *x.shape[2:]); g, m = B(L), B(al); cov = m.mean(2); p = cov > .5; l, n = label(p, np.ones((3, 3))); t = np.bincount(l.ravel()); t[0] = 0; p &= t[l] >= max(12, t.max() * .02); w = m + 1e-6; C = (g * w[..., None]).sum(2) / w.sum(2)[..., None]; s = np.sort(np.where(m > .5, g[..., 0], 9), 2)[..., 4]; tr = (s < .33) & (C[..., 0] - s > .1) & (s < 9); C[..., 0] = np.where(tr, s * .7 + C[..., 0] * .3, C[..., 0])
    C[..., 0] = np.clip((C[..., 0] - .58) * 1.2 + .6, .1, .985); C[..., 1:] *= 1.14; X = C[p]; R = np.zeros((H, W, 3)); R[p] = rampes(X); k = np.zeros((H, W), int); u, inv = np.unique(np.round(R[p], 4), axis=0, return_inverse=True); k[p] = inv.ravel() + 1
    for _ in range(2): # aplats propres : un pixel seul prend la couleur de ses voisins
        Q = np.pad(k, 1); V = np.stack([Q[:-2, 1:-1], Q[2:, 1:-1], Q[1:-1, :-2], Q[1:-1, 2:]])
        for y, x in np.argwhere(((V == k).sum(0) == 0) & p):
            v = V[:, y, x]; v = v[v > 0]
            if len(v): a_, c = np.unique(v, return_counts=True); j = a_[c.argmax()]; k[y, x] = j if u[k[y, x] - 1][0] > .3 or c.max() > 2 else k[y, x]
    R[p] = u[k[p] - 1]; o = np.zeros((H + 2, W + 2, 4)); P = np.pad(p, 1); R2 = np.pad(R, ((1, 1), (1, 1), (0, 0))); o[P, :3] = rvb(R2[P]); o[P, 3] = 1
    D = np.pad(P, 1); ext = ~P & (D[:-2, 1:-1] | D[2:, 1:-1] | D[1:-1, :-2] | D[1:-1, 2:]); o[ext] = [.07, .05, .11, 1] # contour extérieur d'un pixel
    sel = lambda y, x: 0 <= y < H + 2 and 0 <= x < W + 2 and P[y, x]
    for (ex, ey, r, iris, vue) in yeux:
        x, y = int(round((ex * im.width / W / (im.width / W)) * W)) + 1, int(round(ey * H)) + 1; h = 4 if r * H > 2.6 else 3 if r * H > 1.5 else 2; lg = 3 if r * W > 2.4 and vue > .55 else 2; y0, x0 = y - h // 2, x - lg // 2; c = np.array([int(iris[i:i + 2], 16) / 255 for i in (1, 3, 5)])
        for j in range(h):
            for i in range(lg):
                if sel(y0 + j, x0 + i): o[y0 + j, x0 + i, :3] = (.05, .03, .08) if i == lg // 2 or j == 0 and h > 2 else (1, 1, 1) if j == (h > 2) and i == lg - 1 else np.clip(c * 1.05 + .04, 0, 1)
        for i in range(-1, lg + 1):
            if sel(y0 - 1, x0 + i): o[y0 - 1, x0 + i, :3] = o[y0 - 1, x0 + i, :3] * .45
    W2, H2 = -(-(W + 2) // 4) * 4, -(-(H + 2) // 4) * 4; z = np.zeros((H2, W2, 4)); dx = (W2 - W - 2) // 2; z[H2 - H - 2:, dx:dx + W + 2] = o; return Image.fromarray((z * 255).round().astype(np.uint8)), (dx + 1, H2 - H - 1, W, H, bx)
def oeil(im, e, ry): # retrouve la pupille dans le dessin du joueur, près de l'endroit prévu
    from scipy.ndimage import gaussian_filter as G; bx = im.getbbox(); a = np.array(im.crop(bx)).astype(float) / 255; H, W = a.shape[:2]; L = a[..., :3].mean(2) * a[..., 3] + (1 - a[..., 3]); r = max(2.5, ry * H); D = G(1 - L, r * .45) - G(1 - L, r * 1.7); y, x = np.mgrid[0:H, 0:W]; D = D + .25 * G(np.where(L > .85, 1., 0.) * (a[..., 3] > .9), r * .8); D = D - ((x - e[0] * W) ** 2 + (y - e[1] * H) ** 2) / (r * 3.2) ** 2 * .25; D[a[..., 3] < .5] = -9; j, i = np.unravel_index(D.argmax(), D.shape); d = math.hypot(i - e[0] * W, j - e[1] * H); return (i / W, j / H) if d < r * 4.5 and D.max() > .08 else None
import betes; from fiches import fiche
LARGE = {'vou': 1.0}
def go(n):
    f, t = fiche(n); s = S(); betes.bete(s, f, t); out = {}; a = dict(ancres(s)); n = str(n)
    yeux = [p for p in s.p if p[3] == EYE]
    if yeux: a['H'] = np.mean([p[8:11] for p in yeux], 0) * V(1, 1, 0); a['hr'] = .2
    P_ = np.array([p[32:35] for p in s.p]); a['C'] = V(float(np.median(P_[:, 0])), float(np.median(P_[:, 1])), 0); a['br'] = V(.3, .24, .2)
    for dos, yaw, pit in ((0, 36, 10), (1, -38, 14)):
        x0, x1, y0, y1 = bounds(s, yaw); sp = max(x1 - x0, y1 - y0) * 1.08; cx, cy = (x0 + x1) / 2, y0 + sp * .48; dim = (PXD if dos else PXF)[t]; S_ = 448
        o = img(rig(s, S_, S_, 1, (cx, cy), sp, yaw, pit, line=3.2)); P = lambda p: (lambda q: ((q[0] - cx) * S_ / sp + S_ / 2, S_ / 2 - (q[1] - cy) * S_ / sp))(proj(p, yaw, pit)); bx = o.getbbox(); nx = lambda p: ((p[0] - bx[0]) / (bx[2] - bx[0]), (p[1] - bx[1]) / (bx[3] - bx[1])); Y = []; ppu = S_ / sp
        if not dos:
            g = V(math.sin(math.radians(yaw)) * math.cos(math.radians(pit)), math.sin(math.radians(pit)), math.cos(math.radians(yaw)) * math.cos(math.radians(pit)))
            for p in yeux:
                if np.dot(p[17:20], g) > .3: e = nx(P(np.array(p[8:11], float) + np.array(p[17:20]) * p[14] * .6)); Y.append((e[0], e[1], max(p[14] * ppu / (bx[3] - bx[1]), 1.6 / dim), '#%02x%02x%02x' % tuple(int(max(0, min(1, q)) * 255) for q in p[26:29]), float(np.dot(p[17:20], g))))
        im, (dx, dy, W, H, b2) = gros(o, dim, Y, 3); d = f'{AR[1]}/{"b" if dos else "c"}'; os.makedirs(d, exist_ok=True); im.resize((im.width * K, im.height * K), 0).save(f'{d}/{n}.webp', lossless=True, method=6)
        q = lambda p: (lambda e: [round((dx + e[0] * W) / im.width, 3), round((dy + e[1] * H) / im.height, 3)])(nx(P(p))); kx, ky = W / (bx[2] - bx[0]) / im.width * ppu, H / (bx[3] - bx[1]) / im.height * ppu
        out['b' if dos else 'c'] = [im.width * 2, im.height * 2, im.width]; out['rb' if dos else 'rc'] = dict(t=q(a['H']) + [round(a['hr'] * kx, 3), round(a['hr'] * ky, 3)], c=q(a['C']) + [round(float(a['br'][0]) * kx, 3), round(float(a['br'][1]) * ky, 3)])
    return n, out
if __name__ == '__main__':
    J = [int(x) for x in AR[2].split(',')] if len(AR) > 2 else list(range(314)); os.makedirs(AR[1], exist_ok=True)
    with get_context('fork').Pool(2) as P: R = P.map(go, J, 2)
    json.dump(dict(R), open(f'{AR[1]}/t.json', 'w')); print('ok', len(R))
