"""Découpe une planche redessinée (fond vert, disque au sol) en créatures détourées.
Usage : planche.py image sortie_dir colonnes lignes id,id,...  Le contour de l'ancien dessin guide la découpe."""
import sys, os, json, numpy as np, cv2
from PIL import Image
AS = '/home/claude/lumivarn/assets'
def decoupe(src, out, nc, nl, ids, K=2):
    im = np.array(Image.open(src).convert('RGB')); H, W = im.shape[:2]; cw, ch = W / nc, H / nl; S = int(round(max(cw, ch) * K)); cells = []
    for k, n in enumerate(ids): x, y = (k % nc) * cw, (k // nc) * ch; M = np.float32([[K, 0, -x * K], [0, K, -y * K]]); cells.append(cv2.warpAffine(im, M, (S, S), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE))
    C = np.stack(cells).astype(np.float32); vert = (C[..., 1] > C[..., 0] + 22) & (C[..., 1] > C[..., 2] + 22) & (C[..., 1] > 105); D = C.copy(); D[~vert] = np.nan
    with np.errstate(all='ignore'): bg = np.nanmedian(D, 0)
    nan = np.isnan(bg[..., 0]); bg = cv2.inpaint(np.nan_to_num(bg).astype(np.uint8), nan.astype(np.uint8), 9, cv2.INPAINT_TELEA).astype(np.float32); bg = cv2.GaussianBlur(bg, (0, 0), 2.5); os.makedirs(out, exist_ok=True); res = {}
    for k, n in enumerate(ids):
        I = C[k]; d = np.linalg.norm(cv2.GaussianBlur(I, (0, 0), .8) - bg, axis=2); sh = I.sum(2) / np.maximum(bg.sum(2), 1); ch_ = np.linalg.norm(I / np.maximum(I.sum(2, keepdims=True), 1) - bg / bg.sum(2, keepdims=True), axis=2)
        dur = (d > 34) & ~((sh > .45) & (sh < 1.08) & (ch_ < .05)) # l'ombre au sol garde la teinte du fond
        o = Image.open(f'{AS}/c/{n}.webp').convert('RGBA'); oa = np.array(o)[..., 3] > 90; ys, xs = np.where(oa); oa = oa[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        cc, lab, st, _ = cv2.connectedComponentsWithStats(dur.astype(np.uint8)); big = np.isin(lab, [i for i in range(1, cc) if st[i][4] > 60 * K * K]); ys, xs = np.where(big); best = (-1,)
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; q = 4; bs = cv2.resize(big.astype(np.float32), (S // q, S // q), interpolation=cv2.INTER_AREA)
        for s in np.linspace(.86, 1.14, 15):
            w, h = int((x1 - x0) / q * s), int(oa.shape[0] * (x1 - x0) / oa.shape[1] / q * s); 
            if w < 4 or h < 4 or w >= S // q or h >= S // q: continue
            t = cv2.resize(oa.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA); r = cv2.matchTemplate(bs, t - t.mean() * .0, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r)
            if v > best[0]: best = (v, p[0] * q, p[1] * q, w * q, h * q)
        pri = np.zeros((S, S), np.uint8)
        if best[0] > .3: _, px, py, pw, ph = best; pri[py:py + ph, px:px + pw] = cv2.resize(oa.astype(np.uint8), (pw, ph))[:S - py, :S - px]
        e = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)); dans, loin = cv2.erode(pri, e(7 * K)), cv2.dilate(pri, e(13 * K)) == 0
        m = np.full((S, S), cv2.GC_PR_BGD, np.uint8); m[dur] = cv2.GC_PR_FGD; m[(d > 95) & ~loin] = cv2.GC_FGD; m[dans > 0] = cv2.GC_FGD; m[(d < 11) & (dans == 0)] = cv2.GC_BGD; m[loin & ~big] = cv2.GC_BGD
        cv2.grabCut(I.astype(np.uint8)[..., ::-1].copy(), m, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); a = np.isin(m, (1, 3)).astype(np.uint8)
        cc, lab, st, _ = cv2.connectedComponentsWithStats(a, connectivity=4); a = np.isin(lab, [i for i in range(1, cc) if st[i][4] > 45 * K * K]).astype(np.uint8); inv = 1 - a; cc, lab, st, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)
        for i in range(1, cc): # trous : on ne garde ouverts que ceux où l'on voit vraiment le fond
            if st[i][4] < 14 * K * K or (np.median(d[lab == i]) > 26): a[lab == i] = 1
        f = np.clip((cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.25) - .42) / .46, 0, 1); rgb = (I - bg * (1 - f[..., None])) / np.maximum(f[..., None], .25); rgb = np.clip(np.where(f[..., None] > .97, I, rgb), 0, 255)
        ed = (f > 0) & (cv2.erode(a, e(2)) == 0); g = rgb[..., 1]; mx = np.maximum(rgb[..., 0], rgb[..., 2]); verte = (np.median(I[(a > 0)][:, 1] - np.maximum(I[(a > 0)][:, 0], I[(a > 0)][:, 2])) > 8); rgb[..., 1] = np.where(ed & ~verte, np.minimum(g, mx * 1.05 + 6), g) # liseré vert retiré
        o = np.dstack([rgb, f * 255]).astype(np.uint8); ys, xs = np.where(f > .1); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; Image.fromarray(o[y0:y1, x0:x1]).save(f'{out}/{n}.png'); res[n] = (round(float(best[0]), 2), x1 - x0, y1 - y0)
    return res, bg
if __name__ == '__main__':
    r, bg = decoupe(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), [int(x) for x in sys.argv[5].split(',')]); Image.fromarray(bg.astype(np.uint8)).save('/tmp/bg.png'); print(sorted(r.items(), key=lambda x: x[1][0])[:14])
    from PIL import ImageDraw; ids = list(r); q = 200; o = Image.new('RGB', (q * 12, q * ((len(ids) + 11) // 12)), (200, 80, 160))
    for k, n in enumerate(ids): i = Image.open(f'{sys.argv[2]}/{n}.png'); i.thumbnail((q - 8, q - 8)); o.paste(i, ((k % 12) * q + 4, (k // 12) * q + 4), i)
    o.save('/tmp/planche.png')
