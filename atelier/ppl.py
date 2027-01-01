# Recalcule seulement les planches de marche des personnages.
import sys; from export import *
P_ = [(n, L) for n, L in people.BOSS.items()] + [(f'style{i}', people.PAL(i)) for i in range(4)]; slug = {n: f'boss{i}' if i < 20 else ['grey', 'maelle', 'shop', 'nurse'][i - 20] if i < 24 else n for i, (n, _) in enumerate(P_)}
if __name__ == '__main__':
    with get_context('fork').Pool(4) as P: R = P.map(row, [(slug[n], L, y, k) for n, L in P_ for k, y in enumerate((90, 0, -90))], 1)
    for nm in slug.values():
        a = Image.new('RGBA', (CW * 10, CH * 3)); m = Image.new('L', (CW * 10, CH * 3)); cu = 0
        for n, k, f, g in R:
            if n == nm: [a.paste(q, (i * CW, k * CH)) for i, q in enumerate(f)]; [m.paste(q, (i * CW, k * CH)) for i, q in enumerate(g)]; cu = len(g)
        a.save(f'{OUT}/p/{nm}.webp', quality=93, method=6); cu and m.save(f'{OUT}/p/{nm}m.png', optimize=True)
    print('FINI')
