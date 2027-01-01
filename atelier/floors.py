"""Sols et murs d'intérieur, tabliers de pont. Usage : python3 floors.py dossier"""
import sys; A0 = sys.argv[1]; sys.argv = [sys.argv[0], '/tmp/ground_poubelle']
import numpy as np; from PIL import Image
from kit import hx, mix, dark, light
N = 512; yy, xx = np.mgrid[0:N, 0:N]; A = lambda c: np.array(hx(c), float)
def noise(sx, sy, sd, W=N, H=N):
    g = np.random.RandomState(sd).rand(sy, sx); X = np.arange(W) * sx / W; Y = np.arange(H) * sy / H; i = X.astype(int); j = Y.astype(int); f = X - i; k = Y - j; f = f * f * (3 - 2 * f); k = (k * k * (3 - 2 * k))[:, None]; a = g[j][:, i] * (1 - f) + g[j][:, (i + 1) % sx] * f; b = g[(j + 1) % sy][:, i] * (1 - f) + g[(j + 1) % sy][:, (i + 1) % sx] * f; return a * (1 - k) + b * k
def save(o, k): Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8)).save(f'{A0}/{k}.webp', quality=92, method=6)
def planks(c, pw=64, ln=256, sd=1, horiz=True, line=.5):
    a, b = (yy, xx) if horiz else (xx, yy); R = np.random.RandomState(sd); row = a // pw; off = R.randint(0, 4, 32)[row] * 64; col = ((b + off) % N) // ln; tone = R.uniform(-1, 1, (32, 8))[row, col]; o = np.zeros((N, N, 3)) + A(c); o = o * (1 + .07 * tone[..., None]); gr = noise(8, 64, sd + 3) if horiz else noise(64, 8, sd + 3); o *= (.93 + .14 * gr)[..., None]; fine = noise(12, 256, sd + 4) if horiz else noise(256, 12, sd + 4); o *= (1 - .1 * (fine > .74))[..., None]
    e = a % pw; d = (b + off) % ln; m = (e < 3) | (d < 3); o[m] = A(dark(c, line)); hi = ((e >= 3) & (e < 7)) & ~m; o[hi] = o[hi] * .8 + .2 * A(light(c, .6)); nail = ((d - 14) ** 2 + ((e - pw / 2)) ** 2 < 12) | ((d - ln + 11) ** 2 + (e - pw / 2) ** 2 < 12); o[nail] = A(dark(c, .45)); return o
def tiles(c1, c2, s=128, sd=2, bev=6): # damier de marbre
    i = (xx // s + yy // s) % 2; o = np.where(i[..., None] == 0, A(c1), A(c2)); v = noise(8, 8, sd) + .5 * noise(20, 20, sd + 1) + .3 * noise(50, 50, sd + 2); vein = np.abs(np.sin(v * 9 + (xx // s) * 2.1 + (yy // s) * 3.3)); o = o * (.95 + .08 * v[..., None]); o[vein < .05] = o[vein < .05] * .6 + .4 * A('#ffffff'); x, y = xx % s, yy % s; g = (x < 3) | (y < 3); o[g] = A(dark(c1, .32)); h = ((x < 3 + bev) | (y < 3 + bev)) & ~g; o[h] = o[h] * .75 + .25; l = ((x > s - bev) | (y > s - bev)) & ~g; o[l] *= .9; return o
def bricks(c, bw, bh, sd, W=N, H=N, bev=4):
    y, x = np.mgrid[0:H, 0:W]; r = y // bh; X = (x + (r % 2) * bw // 2) % W; cidx = X // bw; R = np.random.RandomState(sd); t = R.uniform(-1, 1, (64, 32))[r, cidx]; h = R.uniform(0, 1, (64, 32))[r, cidx]; o = np.zeros((H, W, 3)) + A(c); o *= (1 + .09 * t[..., None]); o = np.where((h > .8)[..., None], o * .7 + .3 * A(mix(c, '#8a9ad0', .5)), o); o *= (.93 + .14 * noise(24, 24, sd + 1, W, H))[..., None]; e, d = y % bh, X % bw; m = (e < 4) | (d < 4); o[m] = A(dark(c, .42)); hi = ((e < 4 + bev) | (d < 4 + bev)) & ~m; o[hi] = o[hi] * .78 + .22 * A(light(c, .7)); lo = ((e > bh - bev) | (d > bw - bev)) & ~m; o[lo] *= .86; return o
save(planks('#c98f58'), 'i_sol_bois'); save(tiles('#f2f6f0', '#bfe6dc'), 'i_sol_soin'); save(tiles('#e8ecf8', '#9ab2e0', sd=7), 'i_sol_march'); save(tiles('#e6d8f0', '#8a72b8', sd=9), 'i_sol_tour'); save(bricks('#a89cb8', 128, 128, 5), 'i_sol_pierre'); save(bricks('#b8907a', 128, 64, 6), 'i_sol_atelier')
def wall(o, base, trim): # 512 x 256 : corniche, mur, soubassement
    y = np.arange(256); o[:14] = A(trim); o[14:20] = A(dark(trim, .5)); k = np.clip((y - 20) / 50, 0, 1)[:, None, None]; o[:] = o * (.78 + .22 * k) if True else o; o[:14] = A(trim); o[10:14] = A(light(trim, .4)); o[196:204] = A(light(trim, .3)); o[204:250] = A(trim); o[204:208] = A(dark(trim, .4)); xs = np.arange(512) % 64; o[210:246, (xs < 3)] = A(dark(trim, .4)); o[250:] = A(dark(trim, .6)); return o
def paper(c, c2, kind, sd):
    y, x = np.mgrid[0:256, 0:512]; o = np.zeros((256, 512, 3)) + A(c)
    if kind == 'raies': o[(x % 64) < 24] = A(c2); o[((x % 64) == 24) | ((x % 64) == 0)] = A(light(c2, .4))
    if kind == 'losange': d = np.abs((x % 64) - 32) + np.abs((y % 64) - 32); o[(d > 29) & (d < 33)] = A(c2); o[d < 7] = A(c2)
    if kind == 'pois': o[((x + 32 * ((y // 32) % 2)) % 64 - 32) ** 2 + (y % 32 - 16) ** 2 < 30] = A(c2)
    return o * (.96 + .07 * noise(12, 8, sd, 512, 256))[..., None]
save(wall(paper('#f4e2c0', '#ecd0a0', 'raies', 1), 0, '#8a5a3a'), 'i_mur_bois'); save(wall(paper('#e2f4ec', '#b4e0d2', 'pois', 2), 0, '#4aa898'), 'i_mur_soin'); save(wall(paper('#4a62b0', '#6a84d0', 'losange', 3), 0, '#d8a84a'), 'i_mur_march'); save(wall(paper('#5a3a90', '#8a66c8', 'losange', 4), 0, '#d8a84a'), 'i_mur_tour'); save(wall(bricks('#b0a4c4', 64, 32, 8, 512, 256), 0, '#7a6a98'), 'i_mur_pierre'); save(wall(bricks('#b8705a', 64, 32, 9, 512, 256), 0, '#6a4a48'), 'i_mur_atelier')
save(planks('#b87f4c', 32, 512, 11, False, .6), 'pont_bh'); save(planks('#b87f4c', 32, 512, 11, True, .6), 'pont_bv'); save(bricks('#c8bcd4', 64, 64, 12), 'pont_s')
