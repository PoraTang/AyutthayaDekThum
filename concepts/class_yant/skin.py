"""ลายสักหมึกดำบนแผ่นหลัง จัดวางแบบที่สักกันจริง"""
from yantreal import *
W, H = 1300, 1500
def art(a): i, x, s = a; return draw((BLACK_ if x else WHITE_)[i](), s, (24, 30, 34, 255), 1.0, 1., 3)
if __name__ == '__main__':
    from multiprocessing import Pool
    yy, xx = np.mgrid[0:H, 0:W].astype(float); S = 3
    M = Image.new('L', (W, H), 0); half = [(0, -40), (120, -40), (128, 40), (190, 92), (380, 136), (500, 200), (560, 330), (600, 620), (640, 1000), (680, 1560)]; inner = [(560, 1560), (520, 1000), (468, 600), (452, 520), (440, 760), (408, 960), (392, 1130), (420, 1320), (440, 1540), (0, 1540)]
    Q = curve(half, 10)+curve(inner, 10); d = ImageDraw.Draw(M); [d.polygon([(W/2+q*x, y) for x, y in Q], fill=255) for q in (1, -1)]
    m = np.asarray(M.filter(ImageFilter.GaussianBlur(2))).astype(float)/255; soft = np.asarray(M.filter(ImageFilter.GaussianBlur(46))).astype(float)/255; X = (xx-W/2)
    L = .60+.46*np.clip(soft*1.7-.75, 0, 1); L -= .08*np.exp(-(X/16)**2)*(yy > 90)*np.clip((yy-90)/200, 0, 1); L += .05*np.exp(-((abs(X)-46)/30)**2)*(yy > 200)
    for q in (-1, 1): u = (X-q*250); L -= .09*np.exp(-(((u*q-.45*(yy-480))/26)**2))*np.exp(-((yy-470)/130)**2); L += .06*np.exp(-((u/110)**2+((yy-360)/120)**2))
    r = np.random.default_rng(3); N = np.asarray(Image.fromarray((r.random((H//3, W//3))*255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(float)/255-.5
    sk = np.array((196, 142, 106.)); A = sk*(L*(1+N*.05))[..., None]*np.array((1, .98, .95)); bg = np.array((38, 30, 28.))*(1-.35*((X/W)**2*4))[..., None]; I = Image.fromarray(np.clip(A*m[..., None]+bg*(1-m[..., None]), 0, 255).astype(np.uint8)).convert('RGBA')
    P = [(0, 0, 330, 650, 238), (1, 0, 300, 392, 470), (7, 0, 300, 908, 470), (3, 0, 290, 650, 520), (5, 1, 350, 462, 800), (10, 0, 350, 838, 800), (14, 1, 300, 650, 1045), (12, 1, 224, 398, 1090), (9, 1, 236, 906, 1090), (8, 0, 250, 650, 1322)]
    with Pool(8) as p: arts = p.map(art, [(i, x, s) for i, x, s, _, _ in P], 1)
    ink = Image.new('RGBA', (W, H), (24, 30, 34, 0)); [ink.alpha_composite(a, (cx-s//2, cy-s//2)) for a, (_, _, s, cx, cy) in zip(arts, P)]
    al = ink.getchannel('A'); mix = np.maximum(np.asarray(al.filter(ImageFilter.GaussianBlur(.7))).astype(float)*.86, np.asarray(al.filter(ImageFilter.GaussianBlur(3))).astype(float)*.22)/255*m
    B = np.asarray(I.convert('RGB')).astype(float); out = B*(1-mix[..., None])+(np.array((30, 38, 44.))*(.7+.4*L[..., None]))*mix[..., None]; Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save('yant_on_back.png')
