import sys, os, numpy as np
from PIL import Image, ImageFilter
from decor import BIO
from kit import hx, mix, dark, light
O = sys.argv[1]; os.makedirs(O, exist_ok=True); N = 256
def noise(sc, sd):
    g = np.random.RandomState(sd).rand(sc, sc); x = np.arange(N) * sc / N; i = x.astype(int); f = x - i; f = f * f * (3 - 2 * f); j = (i + 1) % sc; a = g[i][:, i] * (1 - f) + g[i][:, j] * f; b = g[j][:, i] * (1 - f) + g[j][:, j] * f; return a * (1 - f[:, None]) + b * f[:, None]
def fb(s, sd): return sum(noise(s * 2 ** k, sd + k) / 2 ** k for k in range(4)) / 1.875
A = lambda c: np.array(hx(c), float)
def lay(n, cols, th): o = np.zeros((N, N, 3)) + A(cols[0]); [o.__setitem__(n > t, A(c)) for c, t in zip(cols[1:], th)]; return o
def save(o, k): Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8)).save(f'{O}/{k}.webp', quality=90, method=6)
def stamp(o, y, x, h, w, fn): # petit motif bouclant
    for j in range(-h, h + 1):
        for i in range(-w, w + 1):
            c = fn(i, j)
            if c is not None: o[(y + j) % N, (x + i) % N] = o[(y + j) % N, (x + i) % N] * (1 - c[1]) + c[0] * c[1]
for bi, (b, (g, hg, lf, wa, pa, fl, tk)) in enumerate(BIO.items()):
    R = np.random.RandomState(bi + 5); dry = b in ('beach', 'canyon', 'glass', 'snow', 'ice', 'ash', 'abyss', 'mecha'); n = fb(4, bi * 9); o = lay(n, (dark(g, .1), g, light(g, .1)), (.42, .6)) * .5 + (A(g) * (.94 + .12 * n[..., None])) * .5
    for _ in range(230): # brins ou grains
        y, x = R.randint(N, size=2); c = A(dark(g, .2 if R.rand() > .4 else .1)) if R.rand() > .35 else A(light(g, .3)); 
        if dry: w = R.randint(1, 4); stamp(o, y, x, 2, 4, lambda i, j: (c, .7) if (i / (w + .5)) ** 2 + (j / 1.3) ** 2 < 1 else None)
        else: L = R.randint(4, 9); s_ = R.uniform(-.5, .5); stamp(o, y, x, 9, 7, lambda i, j: (c, .8) if -L < j <= 0 and (abs(i - s_ * -j) < .9 * (1 + j / L) + .35 or abs(i + 3 - s_ * -j * .6 - .35 * j * .5) < .8 * (1 + j / (L * .8)) + .1) else None)
    if b in ('beach', 'canyon', 'glass'): yy = np.arange(N)[:, None]; w = np.sin(yy * 2 * np.pi * 9 / N + 3 * np.sin(np.arange(N)[None] * 2 * np.pi * 2 / N) + n * 5); o += (w > .86)[..., None] * (A(dark(g, .14)) - A(g)) * .6
    if b in ('star', 'abyss'): [stamp(o, *R.randint(N, size=2), 3, 3, lambda i, j: (np.array([1, .95, .75]), .9 * max(0, 1 - (abs(i) + abs(j)) / 2.6))) for _ in range(26)]
    save(o, f'{b}_g'); n = fb(5, bi * 9 + 50); o = lay(n, (dark(pa, .12), pa, light(pa, .12)), (.4, .62)) * .55 + A(pa) * (.93 + .14 * n[..., None]) * .45
    for _ in range(46):
        y, x = R.randint(N, size=2); rx, ry = R.uniform(3, 8), R.uniform(2, 5); c = A(mix(pa, '#8a8090', R.uniform(.25, .5))); stamp(o, y, x, 9, 11, lambda i, j: (A(dark(pa, .4)), .55) if 1 <= (i / rx) ** 2 + (j / ry) ** 2 < 1.5 or (((i) / rx) ** 2 + ((j - 2) / ry) ** 2 < 1 and (i / rx) ** 2 + (j / ry) ** 2 >= 1) else ((c * (1.12 if j < -ry * .2 else 1), .95) if (i / rx) ** 2 + (j / ry) ** 2 < 1 else None))
    save(o, f'{b}_p'); st = mix(pa, '#d8d0e4', .55); o = np.zeros((N, N, 3)) + A(dark(st, .38)) # dalles irrégulières
    pts = [((i + .5 * (j % 2) + R.uniform(-.22, .22)) * 32 % N, (j + .5 + R.uniform(-.2, .2)) * 32) for j in range(8) for i in range(8)]; yy, xx = np.mgrid[0:N, 0:N]; d = np.array([np.hypot((xx - x + N / 2) % N - N / 2, (yy - y + N / 2) % N - N / 2) for x, y in pts]); s_ = np.sort(d, 0); k = d.argmin(0); e = s_[1] - s_[0]; n2 = fb(8, bi + 200); cols = np.array([A(mix(st, ('#ffffff', '#a89ac0', pa)[i % 3], .1 + .14 * R.rand())) for i in range(64)]); m = e > 3.2; o[m] = (cols[k] * (.95 + .12 * n2[..., None]))[m]; up = np.array([(yy - y + N / 2) % N - N / 2 for x, y in pts]); py = np.take_along_axis(up, k[None], 0)[0]; o[m & (e < 6.5) & (py < 0)] *= 1.1; o[m & (e < 6.5) & (py > 3)] *= .86; save(o, f'{b}_s')
    W = []; x, y = np.meshgrid(np.arange(N), np.arange(N)); tw = 2 * np.pi / N
    for f in range(4): # eau animée, 4 images côte à côte
        t = f * np.pi / 2; q = np.sin(3 * x * tw + 2 * np.sin(2 * y * tw + t)) + np.sin(5 * y * tw + 1.8 * np.sin(3 * x * tw) + t) + np.sin(4 * (x + y) * tw - t); q2 = np.abs(q); c = np.zeros((N, N, 3)) + A(wa); c = c * (.92 + .05 * q[..., None]); c[q2 < .13] = A(light(wa, .45)); c[(q2 >= .13) & (q2 < .2)] = A(light(wa, .2)); c[q > 2.1] = A(light(wa, .62)); W.append(c)
    save(np.concatenate(W, 1), f'{b}_w')
    # franges : 4 côtés (haut, droite, bas, gauche) de 64x64, avec transparence ; puis rives
    for key, col in (('e', g), ('f', g)):
        sh = np.zeros((64 if key == 'e' else 64, 256, 4)); R2 = np.random.RandomState(bi + 77)
        for s in range(4):
            prof = 9 + 3.5 * np.sin(np.arange(64) * 2 * np.pi / 64 * 2 + s) + 2 * np.sin(np.arange(64) * 2 * np.pi / 64 * 5 + s * 2)
            if not dry: prof += np.array([4 * (i % 7 == (s * 2) % 7) + 2 * (i % 5 == 1) for i in range(64)])
            for i in range(64):
                for j in range(26):
                    yy_, xx_ = ((j, i), (i, 63 - j), (63 - j, i), (i, j))[s]; p = prof[i]
                    if key == 'f' : p = p * .6 + 1
                    if j < p: c = A(dark(g, .3)) if j > p - 2 else A(g) * (.97 + .06 * R2.rand()); sh[yy_, s * 64 + xx_] = [*c, 1]
                    elif key == 'e' and j < p + 5 and s in (0, 3): sh[yy_, s * 64 + xx_] = [.13, .07, .27, .30 * (1 - (j - p) / 5)]
                    elif key == 'f' and j < p + 4: sh[yy_, s * 64 + xx_] = [1, 1, 1, .85]
                    elif key == 'f' and j < p + 9: sh[yy_, s * 64 + xx_] = [*A(light(wa, .5)), .45]
        if key == 'f': # rive haute : petite falaise
            sh[:, :64] = 0; cl = A(mix(g, '#7a543c' if b not in ('snow', 'ice', 'glass', 'beach') else pa, .62))
            for i in range(64):
                h1 = 7 + 2 * np.sin(i * .2 * 1.9635); h2 = 27 + 3 * np.sin(i * 2 * np.pi / 64 * 2 + 1)
                for j in range(44):
                    if j < h1: sh[j, i] = [*(A(dark(g, .3)) if j > h1 - 2 else A(g)), 1]
                    elif j < h2: sh[j, i] = [*(cl * (1.05 - (j - h1) * .018 - (.14 if R2.rand() > .9 or (i // 9 + int(j // 7)) % 3 == 0 else 0))), 1]
                    elif j < h2 + 4: sh[j, i] = [1, 1, 1, .9]
                    elif j < h2 + 10: sh[j, i] = [*A(light(wa, .5)), .5]
        Image.fromarray((np.clip(sh, 0, 1) * 255).astype(np.uint8), 'RGBA').save(f'{O}/{b}_{key}.webp', lossless=True)
