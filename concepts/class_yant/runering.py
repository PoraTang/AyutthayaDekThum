"""วงอักขระล้อมยันต์ตอนร่าย: 0 = สายขาว กลีบบัวกับอิติปิโส   1 = สายดำ กระหนกเปลวกับพยัญชนะ"""
from saklib import *
import yantart as A
def make(k):
    y = Y(); text(ABC if k else ITI)
    for r, w in (((171, 3.2), (166, 1.4), (150, 2.4)) if k else ((172, 3.2), (167, 1.4), (151, 2.4))): y.o(0, 0, r, w)
    ringtext(y, None, 0, 0, 158.5, -90, 270, 7.6, 0, 0, 1, 1)
    n = 32 if k else 36
    for i in range(n):
        a = i*360/n; big = i % (n//8) == 0; t = Y()
        if k: flame(t, 0, -172, 0, 1.0 if big else .66, 2.6)
        else:
            h, w = (33, 13) if big else (22, 13); sh(t, [(-w, -172), (-w*.8, -172-h*.5), (0, -172-h), (w*.8, -172-h*.5), (w, -172)], 2.6); sh(t, [(-w*.5, -174), (-w*.4, -172-h*.42), (0, -172-h*.7), (w*.4, -172-h*.42), (w*.5, -174)], 1.6)
        tr(y, t, 0, 0, 1, a, 1, 1)
        if not k: a += 5
        b = R_(a+180/n); y.o(146*C(b), 146*S_(b), 1.7, 1, 1)
    return y
def ring(k, size): return A.draw([([(x*1.0, z*1.0) for x, z in q], w, f) for q, w, f in make(k)], size, (255, 255, 255, 255), 1, ss=3).getchannel('A')
if __name__ == '__main__':
    I = Image.new('RGB', (1400, 700), (26, 18, 28))
    for k in (0, 1): I.paste((255, 206, 110) if not k else (255, 84, 70), (k*700, 0), ring(k, 700))
    import sys; I.save(sys.argv[1])
