"""Vrai pixel art 16 bits à partir des dessins : gros pixels réguliers, 15 couleurs, contour net, pixels isolés nettoyés. Usage : pixel16.py [ids]"""
import sys, os, json, numpy as np; from PIL import Image; from multiprocessing import Pool
O, A, K = '/home/claude/originaux', '/home/claude/lumivarn/assets', 4
lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
M1 = np.array([[.4122, .5363, .0515], [.2119, .6807, .1074], [.0883, .2817, .6300]]); M2 = np.array([[.2105, .7936, -.0041], [1.978, -2.4286, .4506], [.0259, .7828, -.8087]])
lab = lambda c: np.cbrt(np.maximum(lin(c) @ M1.T, 0)) @ M2.T; rvb = lambda l: np.clip(srgb(np.clip(((l @ np.linalg.inv(M2).T) ** 3) @ np.linalg.inv(M1).T, 0, 1)), 0, 1)
def palette(X, n, seed=3):
    R = np.random.RandomState(seed); C = [X[R.randint(len(X))]]
    for _ in range(n - 1): d = np.min([((X - c) ** 2).sum(1) for c in C], 0); C.append(X[np.argmax(d * (R.rand(len(X)) * .5 + .5))])
    C = np.array(C)
    for _ in range(24):
        k = ((X[:, None] - C[None]) ** 2).sum(2).argmin(1)
        for i in range(n):
            if (k == i).any(): C[i] = X[k == i].mean(0)
    return C
def miettes(p):
    from scipy.ndimage import label; l, n = label(p, np.ones((3, 3))); t = np.bincount(l.ravel()); t[0] = 0; return p & (t[l] >= max(14, t.max() * .012))
def pixel(im, n=15, cont=True, cols=1):
    q = 4 if cont == 1 else 1; W, H = -(-im.width // (K * q)) * q, -(-im.height // (K * q)) * q; b = Image.new('RGBA', (W * K, H * K)); b.paste(im, ((W * K - im.width) // 2, H * K - im.height)); a = np.array(b).astype(float) / 255; al = a[..., 3]; L = lab(a[..., :3].reshape(-1, 3)).reshape(H * K, W * K, 3)
    B = lambda x: x.reshape(H, K, W, K, *x.shape[2:]).swapaxes(1, 2).reshape(H, W, K * K, *x.shape[2:]); g, m = B(L), B(al); cov = m.mean(2); plein = miettes(cov > .46) if cont == 1 else cov > .46; w = m + 1e-6; moy = (g * w[..., None]).sum(2) / w.sum(2)[..., None]; d = ((g - moy[..., None, :]) ** 2).sum(3) + (1 - m) * 9; med = np.take_along_axis(g, d.argmin(2)[..., None, None].repeat(3, 3), 2)[:, :, 0]; C = moy * .55 + med * .45 # couleur franche plutôt que moyenne
    s = np.sort(np.where(m > .5, g[..., 0], 9), 2)[..., 1]; fonce = (s < .36) & (C[..., 0] - s > .16); C[..., 0] = np.where(fonce & (s < 9), C[..., 0] * .6 + s * .4, C[..., 0]) # les traits fins survivent
    hi = np.sort(np.where(m > .5, g[..., 0], 0), 2)[..., -3]; C[..., 0] = np.where((hi > .93) & (hi - C[..., 0] > .15), C[..., 0] * .5 + hi * .5, C[..., 0])
    C[..., 0] = np.clip((C[..., 0] - .56) * 1.13 + .56, 0, 1); C[..., 1:] *= 1.1; X = C[plein]; P = palette(X, n - 1); k = np.full((H, W), -1); k[plein] = ((X[:, None] - P[None]) ** 2).sum(2).argmin(1)
    for _ in range(2): # pixels orphelins
        q = np.pad(k, 1, constant_values=-1); V = np.stack([q[:-2, 1:-1], q[2:, 1:-1], q[1:-1, :-2], q[1:-1, 2:], q[:-2, :-2], q[2:, 2:], q[:-2, 2:], q[2:, :-2]]); seul = (V == k).sum(0) == 0
        for y, x in np.argwhere(seul & plein):
            v = V[:, y, x]; v = v[v >= 0]
            if len(v): u, c = np.unique(v, return_counts=True); j = u[c.argmax()]; k[y, x] = j if ((P[j] - P[k[y, x]]) ** 2).sum() < .05 else k[y, x]
    out = np.zeros((H, W, 4)); R_ = rvb(P); out[plein, :3] = R_[k[plein]]; out[plein, 3] = 1
    if cont: # contour d'un pixel, teinté par la couleur voisine
        q = np.pad(plein, 1); bord = plein & ~(q[:-2, 1:-1] & q[2:, 1:-1] & q[1:-1, :-2] & q[1:-1, 2:]); l = C.copy(); l[..., 0] = np.minimum(l[..., 0] * .38, .26); l[..., 1:] *= .55; lum = C[..., 0] < .99; z = rvb((l[bord] * np.array([1, 1, 1])).reshape(-1, 3)); z = np.round(z * 9) / 9 * .9 + np.array([.03, .015, .05]); feu = (C[..., 0] > .82) & (np.hypot(C[..., 1], C[..., 2]) > .1); out[bord & ~feu, :3] = z[~feu[bord]]
    i = Image.fromarray((np.clip(out, 0, 1) * 255).round().astype(np.uint8)); return i, W, H
def go(f):
    d, n = f; im = Image.open(f'{O}/{d}/{n}').convert('RGBA'); i, W, H = pixel(im, 18 if d == 'd' else 16, 2 if d == 'd' else 1); i.resize((W * K, H * K), 0).save(f'{A}/{d}/{n}', lossless=True, method=6); return d, n[:-5], im.width, W * K, H * K
if __name__ == '__main__':
    ids = sys.argv[1].split(',') if len(sys.argv) > 1 else None; F = [(d, n) for d in 'cbd' for n in sorted(os.listdir(f'{O}/{d}')) if n.endswith('.webp') and (not ids or n[:-5] in ids)]
    with Pool(2) as P: R = P.map(go, F, 8)
    for d in 'cb':
        o, j = json.load(open(f'{O}/{d}.json')), json.load(open(f'{A}/{d}.json'))
        for q, n, w0, W, H in R:
            if q == d and n in o: j[n] = [W // 2, H // 2, *([round(o[n][2] + (W - w0) / 4)] if len(o[n]) > 2 else []), *o[n][3:]]
        json.dump(j, open(f'{A}/{d}.json', 'w'), separators=(',', ':'))
    print(len(R), [r for r in R if r[0] == 'd'][:3])
