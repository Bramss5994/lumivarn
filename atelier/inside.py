"""Intérieurs : meubles, château et atelier (vus de face, caméra plongeante), sols et murs."""
from decor import *
import decor
WD = M('#a8693c', '#7a4628', PLANK, 5); WD2 = M('#7a4a30', '#5a3424', PLANK, 5); GD = M('#ffc63a', gloss=1); ST = M('#b0a8c0', '#7e7698', BRICK, 3.4)
COL = ['#e0607a', '#4a8ad8', '#58b06a', '#ffb83a', '#9a6ad8', '#ee8a4a', '#48b8b0']
def comptoir(s):
    s.box((0, .34, 0), (1.44, .34, .2), WD, .03); s.group(); s.box((0, .71, .0), (1.5, .05, .28), M('#d99a5a', '#b5743c', PLANK, 4), .03); [s.group().box((x, .34, .21), (.4, .22, .02), WD2, .02) for x in (-.95, 0, .95)]; [s.group().ball((x, .34, .25), .05, GD) for x in (-.95, 0, .95)]
    s.group(); s.box((-1.05, .8, .02), (.16, .035, .13), M('#fff6e0', '#d8c8a8', STRIPE, 30), .01); s.group(); s.cone((1.05, .76, .02), (1.05, .9, .02), .11, .05, GD); s.group(); s.ball((1.05, .94, .02), .03, GD)
def etal(s):
    s.box((0, .75, -.12), (.92, .75, .05), WD2, .02); [s.group().box((.92 * z, .75, 0), (.05, .78, .18), WD, .02) for z in (1, -1)]; [s.group().box((0, y, 0), (.92, .035, .18), WD, .01) for y in (.06, .5, .94, 1.38)]; R = np.random.RandomState(4)
    for j, y in enumerate((.1, .54, .98)):
        for i in range(6):
            x = -.72 + i * .29; c = COL[(i * 3 + j * 2) % 7]; s.group(); k = (i + j) % 4
            if k == 0: s.ell((x, y + .11, .06), (.09, .11, .09), M(c, light(c), BELLY, gloss=.8)); s.cyl((x, y + .24, .06), .035, .04, '#f4e6d0')
            elif k == 1: s.box((x, y + .1, .04), (.1, .1, .09), M(c, '#fff4dc', STRIPE, 16), .02)
            elif k == 2: s.cyl((x, y + .1, .05), .09, .1, M('#e8d8c0', c, STRIPE, 12), .02); s.ball((x, y + .22, .05), .04, c)
            else: s.gem((x, y + .0, .05), (0, 1, 0), .28, .08, M(c, '#ffffff', TIP, gloss=1, emi=.3))
    s.group(); s.box((0, 1.5, .02), (1.0, .07, .22), WD, .03)
def biblio(s):
    s.box((0, .82, -.12), (.92, .82, .05), WD2, .02); [s.group().box((.92 * z, .82, 0), (.05, .84, .17), WD, .02) for z in (1, -1)]; [s.group().box((0, y, 0), (.92, .03, .17), WD, .01) for y in (.05, .44, .83, 1.22, 1.61)]; R = np.random.RandomState(7)
    for y in (.08, .47, .86, 1.25):
        x = -.82
        while x < .78:
            w = R.uniform(.03, .055); hh = R.uniform(.11, .16); c = COL[R.randint(7)]
            if R.rand() > .12: s.group(); s.box((x + w, y + hh, .05), (w * .92, hh, .1), M(c, '#ffe6a0', STRIPE, 9) if R.rand() > .6 else M(dark(c, .15)), .008)
            x += w * 2.05
    s.group(); s.box((0, 1.7, 0), (1.0, .06, .22), WD, .03)
def lit(s):
    s.box((0, .2, -.5), (.44, .18, .92), WD, .04); s.group(); s.box((0, .5, -1.4), (.48, .5, .06), WD2, .05); s.group(); s.box((0, .42, -.5), (.41, .1, .88), M('#fff6ea'), .08); s.group(); s.ell((0, .56, -1.1), (.3, .1, .2), M('#ffffff', '#d8e4f4', BELLY)); s.group(); s.box((0, .46, -.25), (.44, .11, .62), M('#5a9ad8', '#fff2d8', STRIPE, 7), .09); s.group(); s.box((0, .52, -.82), (.44, .07, .1), M('#fff2d8'), .06)
def table(s):
    [s.group().cyl((x, .25, z), .05, .25, WD2) for x in (-.72, .72) for z in (-.2, .2)]; s.group(); s.box((0, .53, 0), (.9, .05, .34), M('#d99a5a', '#b5743c', PLANK, 4), .03); s.group(); s.box((0, .585, 0), (.4, .012, .35), M('#e0607a', '#fff2d8', STRIPE, 12), .01)
    [s.group().cyl((x, .62, .06), .13, .02, '#fff8ec', .01) for x in (-.5, .5)]; s.group(); s.ell((-.5, .67, .06), (.09, .06, .07), M('#e8a04a', '#ffdf9a', PATCH, 9)); s.group(); [s.ball((.5 + .06 * i, .67, .06), .045, '#e0506a') for i in (-1, 0, 1)]; s.group(); s.cone((0, .6, -.05), (0, .8, -.05), .09, .05, M('#4a8ad8', gloss=.9)); [flower(s, (.07 * i, .96 + .03 * (i == 0), -.03), .07, 6, M(COL[i], '#ffffff', TIP), '#ffd04a', (.3 * i, 1, .7)) for i in (-1, 0, 1)]
def plante(s):
    s.cone((0, 0, 0), (0, .3, 0), .17, .23, M('#d8804a', '#b5603a', STRIPE, 14)); s.group(); s.cyl((0, .3, 0), .24, .035, '#e8955a', .02)
    for i in range(15): a = i * 2.4; d = V(math.cos(a), 1.1 + .5 * (i % 3), math.sin(a)); s.group(); s.leaf((0, .3, 0), nrm(d), .62 + .1 * (i % 3), .1, M(('#4fa850', '#3a8f4a', '#6abf5a')[i % 3], '#b0e88a', VEIN), .014, -.2, .5)
def machine(s):
    s.box((0, .32, 0), (.9, .32, .3), M('#f4f8fa', '#c8dce4', PLATE, 3, gloss=.5), .07); s.group(); s.box((0, .7, .0), (.94, .06, .34), M('#3fb8a4', gloss=.6), .04)
    for i, c in enumerate(('#ff8aa0', '#7af0d0', '#ffd86a')): x = -.55 + i * .55; s.group(); s.ell((x, .9, .0), (.19, .2, .19), M(c, '#ffffff', TIP, gloss=1, emi=.6)); s.group(); s.ring((x, .77, 0), .2, .035, GD)
    s.group(); s.box((0, .35, .31), (.34, .16, .02), LED('#8affe0'), .03); [s.group().ball((.55 + .14 * i, .35, .31), .045, LED(c)) for i, c in enumerate(('#ff6a7a', '#ffd45a'))]; [s.group().tube([(x, .75, -.25), (x, 1.35, -.28), (x * .2, 1.5, -.25)], [.05, .05, .05], M('#c8dce4', gloss=.7), 8) for x in (-.85, .85)]; s.group(); s.ball((0, 1.5, -.2), .16, M('#ff6b80', '#ffd0d8', TIP, emi=.5, gloss=1))
def caisse(s):
    s.box((-.12, .24, -.02), (.25, .24, .22), M('#c08448', '#94602f', PLANK, 7), .02); [s.group().box((-.12, y, .2), (.26, .035, .02), WD2, .01) for y in (.06, .42)]; s.group(); s.cyl((.26, .22, .12), .15, .22, M('#a8693c', '#7a4628', PLANK, 9), .04); [s.group().cyl((.26, y, .12), .165, .022, M('#6a6078', gloss=.6), .01) for y in (.1, .34)]; s.group(); s.ell((-.12, .54, 0), (.18, .09, .15), M('#d8b070', '#fff0c8', PATCH, 9))
def four(s):
    br = M('#b0604a', '#7a4034', BRICK, 4.5); s.box((0, .6, -.05), (.9, .6, .32), br, .05); s.group(); s.box((0, 1.24, -.05), (.98, .06, .38), ST, .03); s.group(); s.cone((0, 1.28, -.1), (0, 1.9, -.14), .52, .24, br); s.group(); s.ell((0, .5, .24), (.42, .42, .1), M('#2a1420')); s.group(); s.ell((0, .32, .27), (.34, .17, .08), LED('#ff8a2a')); flame(s, (-.12, .26, .32), .44, .12); flame(s, (.13, .26, .33), .36, .1); s.group(); s.box((0, .06, .36), (.55, .06, .14), ST, .03)
def etabli(s):
    [s.group().box((x, .26, 0), (.07, .26, .24), WD2, .02) for x in (-.78, .78)]; s.group(); s.box((0, .55, 0), (.94, .06, .32), M('#c88a50', '#9a6236', PLANK, 4), .02); s.group(); s.cyl((-.5, .66, 0), .1, .05, M('#6a6078', gloss=.8)); s.box((-.5, .78, 0), (.24, .07, .11), M('#8a8098', gloss=.9), .03); gear(s, (.05, .67, .05), .14, M('#d8a04a', gloss=.8), (0, 1, .35)); gear(s, (.3, .67, .16), .09, M('#b8763a', gloss=.8), (0, 1, .35)); s.group(); s.gem((.62, .6, 0), (.1, 1, 0), .36, .09, M('#7ae8ff', '#ffffff', TIP, gloss=1, emi=.5)); s.group(); s.box((0, 1.15, -.3), (.92, .34, .03), WD2, .02); [(s.group(), s.cone((x, 1.0, -.24), (x, 1.24, -.24), .022, .022, WD), s.box((x, 1.3, -.24), (.09, .05, .04), M('#a098b0', gloss=.8), .01)) for x in (-.65, -.3, .05)]; s.group(); s.ring((.5, 1.16, -.24), .14, .03, M('#d8a04a', gloss=.8), (0, 0, 1))
def colonne(s):
    s.box((0, .08, 0), (.3, .08, .3), ST, .03); s.group(); s.cyl((0, .9, 0), .2, .78, M('#f0ecfa', '#b8b0d8', RIB, 9), .02); s.group(); s.box((0, 1.74, 0), (.3, .09, .3), ST, .04); s.group(); s.ring((0, 1.58, 0), .2, .035, GD)
def trone(s):
    s.box((0, .1, .05), (.46, .1, .36), ST, .03); s.group(); s.box((0, .38, 0), (.34, .2, .26), M('#8a3a5a', '#5a2440', PLANK, 4), .04); s.group(); s.box((0, .62, .02), (.27, .07, .24), M('#e0405a', '#ffb0a0', BELLY), .06); s.group(); s.box((0, 1.05, -.24), (.36, .62, .07), GD, .06); s.group(); s.box((0, 1.0, -.16), (.26, .48, .04), M('#e0405a', '#a82848', SCALE, 9), .05); [(s.group().cyl((.34 * z, .74, .02), .06, .24, GD, .03, d=(1, 0, 0), up=(0, 0, 1)), s.group().ball((.34 * z, 1.68, -.24), .09, GD)) for z in (1, -1)]; flame(s, (0, 1.62, -.22), .42, .11); s.group(); s.gem((0, 1.5, -.12), (0, 1, 0), .18, .07, M('#7ae8ff', '#ffffff', TIP, emi=.6))
def armure(s):
    mt_ = M('#a8b0c4', '#6a7088', PLATE, 4, gloss=.9); s.box((0, .07, 0), (.26, .07, .22), ST, .03); [s.group().cone((.1 * z, .14, 0), (.1 * z, .55, 0), .075, .09, mt_) for z in (1, -1)]; s.group(); s.ell((0, .8, 0), (.22, .28, .16), mt_); [s.group().ball((.26 * z, .98, 0), .11, mt_) for z in (1, -1)]; [s.group().cone((.28 * z, .92, .02), (.25 * z, .58, .1), .06, .05, mt_) for z in (1, -1)]; s.group(); s.ell((0, 1.24, 0), (.15, .17, .15), mt_); s.group(); s.box((0, 1.24, .14), (.1, .02, .02), M('#1d1430'), .01); tuft(s, (0, 1.4, -.02), (0, 1, -.5), .3, .07, M('#e0405a', '#ff9a8a', TIP), 5); s.group(); s.cone((.34, .1, .14), (.34, 1.5, .14), .022, .022, WD2); s.group(); s.gem((.34, 1.48, .14), (0, 1, 0), .3, .07, M('#d8e0f0', gloss=1))
def gradin(s):
    for i in range(2): s.group(); s.box((0, .16 + .2 * i, .18 - .3 * i), (.98, .16 + .2 * i, .17), M('#b9b0d0', '#8a80a8', BRICK, 3), .02); s.group(); s.box((0, .35 + .4 * i, .18 - .3 * i), (.94, .035, .15), M(('#7a5ad0', '#e0607a')[i], '#ffd98a', STRIPE, 10), .03)
def cheminee(s):
    s.box((0, .62, -.08), (.86, .62, .24), ST, .04); s.group(); s.box((0, 1.28, -.04), (1., .07, .32), WD, .03); s.group(); s.box((0, 1.8, -.14), (.56, .5, .18), ST, .04); s.group(); s.ell((0, .42, .13), (.46, .46, .08), M('#241220')); [s.group().cyl((x, .1, .2), .055, .24, WD2, .02, d=(0, 1, 0), up=(1, .2 * z, 0)) for x, z in ((-.1, 1), (.12, -1))]; flame(s, (-.1, .12, .22), .5, .13); flame(s, (.13, .12, .23), .4, .11); s.group(); s.ball((-.55, 1.43, .04), .09, M('#4a8ad8', gloss=.9)); s.group(); s.box((.5, 1.47, .04), (.1, .13, .03), GD, .02); s.group(); s.box((.5, 1.47, .075), (.07, .1, .01), M('#8fd0f0', '#ffe9a8', GRADY), .01)
def brasero(s):
    [s.group().cone((.22 * math.cos(a), 0, .22 * math.sin(a)), (.1 * math.cos(a), .5, .1 * math.sin(a)), .035, .03, M('#4a4058', gloss=.6)) for a in (.5, 2.6, 4.7)]; s.group(); s.cone((0, .42, 0), (0, .62, 0), .12, .27, M('#5a5068', gloss=.7)); s.group(); s.ring((0, .63, 0), .26, .03, GD); s.group(); s.ell((0, .63, 0), (.23, .06, .23), LED('#ffb04a')); flame(s, (0, .62, .03), .6, .16); flame(s, (-.1, .62, .08), .35, .09)
def vitrine(s):
    s.box((0, .26, 0), (.9, .26, .28), M('#8a3a5a', '#5a2440', PLANK, 4), .04); s.group(); s.box((0, .54, 0), (.94, .04, .32), GD, .02); s.group(); s.box((0, .6, .0), (.84, .03, .24), M('#3a4a9a', '#6a7ad0', BELLY), .03)
    s.group(); s.gem((-.55, .6, .05), (0, 1, 0), .4, .11, M('#ff8af0', '#ffffff', TIP, gloss=1, emi=.5)); s.group(); s.ell((0, .78, .04), (.13, .16, .13), M('#fff0d8', '#ffb04a', SPOT, 8)); s.group(); s.ring((.52, .78, .04), .12, .03, GD, (0, .3, 1)); s.group(); s.gem((.52, .88, .07), (0, 1, 0), .13, .05, M('#7affd8', '#ffffff', TIP, emi=.6)); [s.group().box((x, .95, z), (.02, .36, .02), GD, .01) for x in (-.9, .9) for z in (-.26, .28)]; [s.group().box((0, 1.3, z), (.92, .02, .02), GD, .01) for z in (-.26, .28)]
def banniere(s, c): s.cyl((0, 1.5, 0), .03, .36, GD, .01, d=(0, 1, 0), up=(1, 0, 0)); s.group(); s.box((0, .92, .03), (.28, .56, .015), M(c, dark(c, .3), SCALE, 7), .01); s.group(); s.box((0, .38, .05), (.28, .05, .02), GD, .01); flame(s, (0, .78, .06), .46, .12)
def chateau(s, c='#4a62c8', cold=0):
    """10 x 7 cases"""
    wl = M('#e6def0', '#b6acd0', BRICK, 2.6, emi=.25); dk = M('#a79cc4', '#7c719e', BRICK, 2.6); rf = M(c, dark(c, .4), TILE, 3); gl = LED('#ffd98a')
    def cren(x0, x1, y, z): [s.group().box((x, y, z), (.16, .17, .12), wl, .02) for x in np.arange(x0 + .2, x1 - .1, .47)]
    def tour(x, z, r, h, top=1.9): s.group(); s.cyl((x, h / 2, z), r, h / 2, wl, .02); s.group(); s.cyl((x, .25, z), r + .07, .25, dk, .03); s.group(); s.cyl((x, h, z), r + .14, .14, dk, .03); s.group(); s.cone((x, h + .12, z), (x, h + top, z), r + .24, .02, rf); s.group(); s.ball((x, h + top + .05, z), .08, GD); s.group(); s.cone((x, h + top, z), (x, h + top + .6, z), .02, .015, WD2); s.group(); s.leaf((x, h + top + .5, z), (1, .05, .1), .5, .12, M('#ff6b5a', '#ffd06a', TIP), .012, .03); [(s.group(), s.box((x, yy, z + r), (.11, .2, .05), gl, .04)) for yy in np.arange(1.15, h - .3, 1.15)]
    s.box((0, 2.1, -2.6), (2.3, 2.1, 1.1), wl, .02); cren(-2.3, 2.3, 4.35, -1.55); [s.group().box((x, 3.1, -1.5), (.17, .34, .05), gl, .1) for x in (-1.5, -.5, .5, 1.5)]; s.group(); s.cone((0, 4.2, -2.8), (0, 6.4, -2.8), 1.25, .03, rf); s.group(); s.ball((0, 6.45, -2.8), .12, GD); flame(s, (0, 6.5, -2.8), .6, .15)
    [tour(x, -2.6, .72, 4.6, 2.2) for x in (-2.9, 2.9)]; s.group(); s.box((0, 1.1, -.35), (4.2, 1.1, .3), wl, .02); s.group(); s.box((0, .2, -.35), (4.28, .2, .36), dk, .03); cren(-4.2, 4.2, 2.35, -.12); [tour(x, -.35, .68, 2.9, 1.7) for x in (-4.2, 4.2)]; dx = .5
    s.group(); s.box((dx, 1.45, -.1), (1.15, 1.45, .36), wl, .03); cren(dx - 1.15, dx + 1.15, 3.07, .2); s.group(); s.box((dx, 2.86, -.1), (1.22, .07, .42), dk, .02); s.group(); s.ell((dx, .9, .26), (.68, 1.1, .06), dk); s.group(); s.ell((dx, .86, .3), (.55, 1., .06), M('#8a5a3a', '#5a3424', PLANK, 4.4)); [s.group().box((dx, y, .36), (.5, .035, .02), M('#5a5068', gloss=.7), .01) for y in (.45, 1.05)]; s.group(); s.box((dx, .04, .5), (.72, .04, .28), dk, .03)
    for z in (-1, 1): s.group(); s.box((dx + 1.55 * z * 1.0, 1.35, .02), (.24, .6, .02), M('#c8405a', '#8a2440', SCALE, 7), .01); flame(s, (dx + 1.55 * z, 1.15, .06), .42, .1); flame(s, (dx + .92 * z, 1.25, .36), .4, .1)
    s.group(); s.cyl((dx, 2.35, .28), .28, .05, GD, .02, d=(1, 0, 0), up=(0, .1, 1)); flame(s, (dx, 2.2, .36), .36, .09, '#3ac0d0', '#e0fff8'); [fluff(s, (x, .14, .16), .22, .1, 12, M('#4fa850' if not cold else '#a8c8d8', '#8fd870' if not cold else '#ffffff', PATCH, 9), 3, .04, (1.5, .8, .7)) for x in (-3.2, -2.1, 2.9, 3.4)]
    if cold: [s.group().ell((x, 2.55, -.15), (.5, .12, .24), M('#ffffff', '#cfe2f6', BELLY)) for x in np.arange(-3.8, 4, .8)]
decor.ROOF.update(atelier='#7a8a9a'); I = {'i_comptoir': (comptoir, (), 212, 110, 66), 'i_etal': (etal, (), 144, 150, 66), 'i_biblio': (biblio, (), 144, 160, 66), 'i_lit': (lit, (), 76, 150, 66), 'i_table': (table, (), 140, 110, 66), 'i_plante': (plante, (), 96, 112, 66), 'i_machine': (machine, (), 144, 150, 66), 'i_caisse': (caisse, (), 72, 72, 66), 'i_four': (four, (), 144, 170, 66), 'i_etabli': (etabli, (), 144, 140, 66), 'i_colonne': (colonne, (), 56, 150, 66), 'i_trone': (trone, (), 84, 170, 66), 'i_armure': (armure, (), 76, 150, 66), 'i_gradin': (gradin, (), 140, 90, 66), 'i_cheminee': (cheminee, (), 144, 190, 66), 'i_brasero': (brasero, (), 64, 110, 66), 'i_vitrine': (vitrine, (), 140, 130, 66), **{f'i_ban{i}': (banniere, (c,), 64, 124, 66) for i, c in enumerate(('#c8405a', '#4a62c8', '#3f9a6a'))}, 'b_castle_0': (chateau, ('#4a62c8', 0), 704, 620, 64, None, 20), 'b_castle_1': (chateau, ('#3f9ab8', 1), 704, 620, 64, None, 20), 'b_atelier_0': (house, ('atelier', 5, 4, 0), 384, 270, 64, None, 20), 'b_atelier_1': (house, ('atelier', 5, 4, 1), 384, 270, 64, None, 20)}
if __name__ == '__main__':
    import sys, os; from multiprocessing import get_context
    def run(k): f, a, W, H, *p = I[k]; return k, shot(f, a, W, H, *p)
    ks = [k for k in I if len(sys.argv) < 3 or any(k.startswith(q) for q in sys.argv[2].split(','))]
    with get_context('fork').Pool(4) as P: res = P.map(run, ks, 1)
    if sys.argv[1] == 'view':
        W = 1700; o = Image.new('RGB', (W, 3000), (190, 160, 130)); x = y = r = 0
        for k, m in res:
            if x + m.width > W: x = 0; y += r; r = 0
            o.paste(m, (x, y), m); x += m.width; r = max(r, m.height)
        o.crop((0, 0, W, min(3000, y + r))).save('/tmp/dv.png')
    else: [m.save(f'{sys.argv[1]}/{k}.webp', quality=92, method=6) for k, m in res]
