"""รวมทรงผมทั้งหมด 66 ทรง -> hair_all.png   python all.py"""
from modern import *; from old import OLD; import hair
def one(a):
    kind, f, c, h, kw = a
    return (render if kind == 'b' else shot)(f, c, **(dict(hc=h) if kind == 'b' else dict(hc=h)), **kw)[0]
def jobs(**kw):
    o = [('b', f, 'v' if i % 2 else 'dark', (0x2C1D18, 0x6A4634), kw) for i, (n, f) in enumerate(OLD)]; b = [('b', f, c, (0x2C1D18, 0x6A4634), kw) for _, _, f, c, _ in hair.L]; m = [('m', f, c, h, kw) for _, f, c, h in LM]; return o, b, m
SEC = lambda: [('ผมเก่า (อยู่ในเกมแล้ว) 24 ทรง', [(43+i, n) for i, (n, _) in enumerate(OLD)]), ('โบราณชุดใหม่ 12 ทรง', [(1+i, q[0]) for i, q in enumerate(hair.L)]), ('ทันสมัย 12 ทรง', [(13+i, LM[i][0]) for i in range(12)]), ('ทันสมัยผสมไทย 6 ทรง', [(25+i, LM[12+i][0]) for i in range(6)]), ('ทรงผู้ชาย 12 ทรง', [(31+i, LM[18+i][0]) for i in range(12)])]
if __name__ == '__main__':
    from multiprocessing import Pool
    w, h = 236, 250; o, b, m = jobs(W=w, H=h, ss=2, fov=3.5, aim=(0, .2, 0), yaw=-26)
    with Pool(8) as p: R = p.map(one, o+b+m, 1)
    im = {43+i: R[i] for i in range(24)} | {1+i: R[24+i] for i in range(42)}; C = 12; S = Image.new('RGB', (C*(w+10)+30, 120+5*66+6*(h+52)), '#16191c'); d = ImageDraw.Draw(S); label(d, 20, 22, 'รวมทรงผม 66 ทรง', F(54), '#ffcf5a'); y = 118
    for t, L_ in SEC():
        label(d, 20, y+6, t, F(34), '#f3f6f7'); y += 62
        for i, (n, nm) in enumerate(L_):
            x, yy = 20+i % C*(w+10), y+i//C*(h+52); g = Image.linear_gradient('L').resize((w, h)); bg = Image.composite(Image.new('RGB', (w, h), '#4c4a48'), Image.new('RGB', (w, h), '#8d8478'), g); bg.paste(im[n], (0, 0), im[n]); mk = Image.new('L', (w, h)); ImageDraw.Draw(mk).rounded_rectangle((0, 0, w-1, h-1), 16, fill=255); S.paste(bg, (x, yy), mk); s = 24
            while F(s).getlength(f'{n}. {nm}') > w: s -= 1
            label(d, x+4, yy+h+5, f'{n}. {nm}', F(s), '#ffffff')
        y += -(-len(L_)//C)*(h+52)
    S.crop((0, 0, S.width, y+8)).save(D+'/hair_all.png')
