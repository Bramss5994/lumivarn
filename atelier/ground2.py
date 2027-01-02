"""Textures des zones du sud et des sols de grotte, avec la recette de ground.py."""
import sys; import decor2, decor; from decor2 import NB
CV = {'gr_roche': ('#6e6482', '#5a5070', '#4a8a80', '#2f6a9a', '#857a98', '#b46cff', '#4a4058'), 'gr_glace': ('#a9cfe6', '#8ab8d8', '#8ad0f0', '#3a86c8', '#c4e0f0', '#dff6ff', '#5a7a98'), 'gr_lave': ('#6a4a4c', '#5a3a3a', '#8a4a3a', '#ff7a30', '#86605a', '#ffb04a', '#3a2a30'), 'gr_tombe': ('#c99a60', '#a87c48', '#8a8a4a', '#2a9cae', '#dcb47a', '#3a7ae0', '#8a5a34')}
decor.BIO.clear(); decor.BIO.update(NB); decor.BIO.update(CV)
if len(sys.argv) > 2: import decor5; decor.BIO.clear(); decor.BIO.update(decor5.B5)
s = open('ground.py').read().replace("dry = b in ('cloud',", "dry = b.startswith('gr_') or b in ('desert', 'pharaon', 'mer', 'banquise', 'large', 'cloud',").replace("if b in ('beach', 'canyon',", "if b in ('desert', 'pharaon', 'mer', 'beach', 'canyon',").replace("for key in 'ef':", "for key in ('ef' if len(sys.argv) > 2 else ''):")
exec(compile(s, 'ground.py', 'exec'))
