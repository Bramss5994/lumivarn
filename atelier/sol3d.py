"""Matière des sols HD-2D (512, raccord parfait) : R hauteur des pavés, V ton de chaque pavé, B grain de terre et d'herbe."""
import numpy as np; from PIL import Image
N = 512; R = np.random.RandomState(4); y, x = np.mgrid[0:N, 0:N] / N
def bruit(f, s):
    r = np.random.RandomState(s).rand(f, f); u, v = x * f, y * f; i, j = u.astype(int), v.astype(int); a, b = u - i, v - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); g = lambda p, q: r[q % f, p % f]; return (g(i, j) * (1 - a) + g(i + 1, j) * a) * (1 - b) + (g(i, j + 1) * (1 - a) + g(i + 1, j + 1) * a) * b
fb = lambda f, s, n=4: sum(bruit(f * 2 ** k, s + k) * .5 ** k for k in range(n)) / sum(.5 ** k for k in range(n))
# pavés : rangées décalées, bords arrondis et irréguliers. 16 rangs pour 4 cases.
L = 16; C = 14; wx, wy = (fb(8, 1) - .5) * .018, (fb(8, 9) - .5) * .018; v = ((y + wy) % 1) * L; r = v.astype(int) % L; u = ((x + wx) % 1 + (r % 2) * .5 / C + np.take(R.rand(L), r) * .3 / C) % 1 * C; c = u.astype(int) % C; fu, fv = u - u.astype(int), v - np.floor(v); w = .44 + .04 * R.rand(L, C)[r, c]; dx, dy = np.abs(fu - .5) / w, np.abs(fv - .5) / .44; d = (dx ** 5 + dy ** 5) ** .2; h = np.clip((1 - d) * 4.2, 0, 1) ** .6 * (.82 + .18 * fb(32, 20)); ton = R.rand(L, C)[r, c]
g = fb(16, 30, 5) * .6 + .4 * bruit(128, 50)
Image.fromarray((np.dstack([h, ton, (g - g.min()) / (g.max() - g.min())]) * 255).astype(np.uint8)).save('/home/claude/lumivarn/assets/m/sol.webp', quality=92, method=6)
