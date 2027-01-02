"""Installe des dessins détourés dans le jeu à la taille des anciens. Usage : pose_design.py dossier"""
import sys, os, json; from PIL import Image
A = '/home/claude/lumivarn/assets'; c, b, r = (json.load(open(f'{A}/{k}.json')) for k in ('c', 'b', 'rig')); n_ = 0
for f in sorted(os.listdir(sys.argv[1])):
    n = f[:-4]; i = Image.open(f'{sys.argv[1]}/{f}').convert('RGBA'); w, h, ax = c[n]; k = (w * 2 * h * 2 / (i.width * i.height)) ** .5; W, H = round(i.width * k), round(i.height * k); W += W % 2; H += H % 2
    i.resize((W, H), Image.LANCZOS).save(f'{A}/c/{n}.webp', quality=93, method=6, exact=False); c[n] = [W // 2, H // 2, round(ax / w * W / 2)]
    if n in b: del b[n]; os.path.exists(f'{A}/b/{n}.webp') and os.remove(f'{A}/b/{n}.webp')
    if n in r and r[n]: r[n] = [{q: v for q, v in r[n][0].items() if q not in ('y', 'l')}]
    n_ += 1
for k, v in (('c', c), ('b', b), ('rig', r)): json.dump(v, open(f'{A}/{k}.json', 'w'), separators=(',', ':'))
print(n_)
