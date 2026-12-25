import sys; sys.path.insert(0, 'tools')
import world as w, numpy as np
from PIL import Image
pal = {2:(110,150,80),3:(120,115,110),5:(170,95,70),6:(220,200,140),8:(130,120,105),11:(205,185,150),12:(80,130,160),14:(165,135,95),17:(150,140,130),19:(135,180,80),22:(200,190,175)}
im = np.zeros(w.S.shape + (3,), np.uint8)
for k, c in pal.items(): im[w.S == k] = c
im = (im * np.clip(.8 + (w.H - np.roll(w.H, 2, 1))[..., None] * .04, .4, 1.3)).clip(0, 255).astype(np.uint8)
im[w.WATER] = (90, 150, 180); Image.fromarray(im).save('build/terrain.png')
