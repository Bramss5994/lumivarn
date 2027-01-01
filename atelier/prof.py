import sys; from export import *; import portrait
L = people.BOSS['Professeur']
if __name__ == '__main__':
    with get_context('fork').Pool(3) as P: R = P.map(row, [('prof', L, y, k) for k, y in enumerate((90, 0, -90))], 1)
    a = Image.new('RGBA', (CW * 10, CH * 3)); [a.paste(q, (i * CW, k * CH)) for n, k, f, g in R for i, q in enumerate(f)]; a.save(f'{OUT}/p/prof.webp', quality=93, method=6); portrait.one(('prof', L))
