"""ผม 24 ทรงที่อยู่ในเกมแล้ว ถอดจาก src/shared/Wardrobe.lua เพื่อวาดภาพรวม"""
from hair import *
CLO, CLD = 0xA83A30, 0x7A241E; SC = (.63, .5, .63, 0, .125, .04, 3.6)
def Cx(k, x, y, z, h, d, r, t): R = rx(*r)@rx(0, 0, -90); k.E(x, y, z, d, h, d, R, t, 'c')
def top(k): shaved(k); k.S(TOP, 1)
def slick(k): cap(k); comb(k, CAP, 9, .86, 48, 205, 5, .1, .13, .03)
def part(k): cap(k); sweep(k, 1, -.4, 5); sweep(k, -1, -.44, 4); lay(k, CAP, lambda t: (mix(-.4, 1, t), mix(1, .5, t), -1), 4, .34, .16, 2, .03, .05); lay(k, CAP, lambda t: (mix(-.4, 1, t), mix(.86, .3, t), -1), 4, .26, .14, 1, .05, .06)
def curt(k):
    cap(k)
    for s in (-1, 1): sweep(k, s, .02*s, 4); [lay(k, CAP, lambda t: (s*mix(.04+i*.05, .98-i*.07, t**.8), mix(1-i*.06, -.3+i*.26, t*t), -1), 5, .24, .13, i % 2+1, .05, .08) for i in range(3)]
def crew(k):
    cap(k)
    for r in range(4):
        for i in range(5): x = (i-2)*.36+(r % 2)*.14-.07; lay(k, CAP, lambda t: (x, sin(rad(50+r*26+t*26)), -cos(rad(50+r*26+t*26))), 1, .24, .1, hi(i+r*2))
def mahat(k): top(k); fan(12, 0, 330, lambda a, i: lay(k, TOP, lambda t: (sin(a)*mix(.08, .95, t), 1, -cos(a)*mix(.08, .95, t)), 2, .26, .13, hi(i), .02, -.01))
def juk(k): shaved(k); fan(10, 0, 324, lambda a, i: lay(k, SC, lambda t: (sin(a)*mix(.7, .1, t), 1, -cos(a)*mix(.7, .1, t)), 1, .2, .07, hi(i))); Cx(k, 0, .68, .04, .12, .42, (0, 0, 90), GOLD); bun(k, 0, .92, .04, .27); k.E(0, .88, .02, .8, .06, .06, (0, 30, 8), GOLD, 'b')
def klae(k):
    shaved(k)
    for s in (-1, 1): [lay(k, SC, lambda t: (s*.78+sin(a)*.3*(1-t), .86+(.12 if s*sin(a) < 0 else -.3)*(1-t), cos(a)*.34*(1-t)), 1, .22, .12, hi(i)) for i in range(6) for a in (i*pi/3,)]; Cx(k, s*.6, .6, .04, .1, .24, (0, 0, s*40), RED); hang(k, [(s*.6, .62, .04), (s*.8, .58, .04), (s*.88, .32, .04), (s*.84, .02, .04)], .2, 4)
    [lay(k, SC, lambda t: (i*.24, 1-t*.12, mix(-.35, -.95, t)), 1, .2, .12, 2 if i == 0 else 1) for i in (-1, 0, 1)]
def knot(k): cap(k); gather(k, 14, 1, .02); Cx(k, 0, .75, .09, .14, .4, (0, 0, 90), RED); bun(k, 0, .98, .09, .3)
def lowbun(k): cap(k); comb(k, CAP, 9, .86, 48, 205, 5, .6, .12, .02); bun(k, 0, -.08, .86, .29, True); k.E(0, -.04, .88, 1.0, .07, .07, (0, 0, 14), GOLD, 'b')
def pony(k): cap(k); gather(k, 14, .66, 1); Cx(k, 0, .52, .78, .14, .32, (0, 90, 20), RED); hang(k, [(0, .52, .76), (0, .5, .98), (0, .18, 1.12), (0, -.26, 1.08), (0, -.74, .96)], .24, 5)
def long_(k): cap(k); [(sweep(k, s, .02*s, 5, -.3), lay(k, CAP, lambda t: (s*mix(.04, .99, t**.7), mix(1, -.55, t*t), -1), 5, .22, .13, 1, .04, .08)) for s in (-1, 1)]; curtain(k, 0)
def wavy(k):
    cap(k)
    for s in (-1, 1): [lay(k, CAP, lambda t: (s*mix(.02, 1, t), mix(1, -.3, t*t), -.86+i*.42+sin(t*8+i)*.12), 4, .34, .15, hi(i), .02) for i in range(5)]; lay(k, CAP, lambda t: (s*(mix(.04, .95, t**.7)+sin(t*9)*.06), mix(1, -.6, t*t), -1), 6, .24, .15, 2, .05, .1)
    curtain(k, .13)
def halfbun(k): cap(k); gather(k, 11, 1, .55, True); curtain(k, 0); Cx(k, 0, .68, .46, .12, .34, (0, 90, 60), GOLD); bun(k, 0, .82, .56, .24)
def braid_(k):
    cap(k); comb(k, CAP, 9, .86, 48, 200, 5, .75, .12, .02); [k.E((.06 if i % 2 == 0 else -.06)*(1-i*.04), .04-i*.135, .76+sin(i*.3)*.05, .34-i*.012, .25, .26-i*.009, (0, 0, 38 if i % 2 == 0 else -38), i % 2+1) for i in range(12)]; Cx(k, 0, -1.6, .74, .12, .2, (0, 0, 90), RED); k.E(0, -1.76, .74, .2, .34, .2)
def messy(k):
    cap(k); r = random.Random(4)
    for i in range(1, 35):
        a, q = i*2.39996, (i/34)**.5*1.25; x, z, y = sin(a)*q, -cos(a)*q, 1-q*.55; y = max(y, .72) if z < -.55 else y; tx, tz = r.uniform(-.35, .35), r.uniform(-.35, .35); lay(k, CAP, lambda t: (x*(1+t*.3)+tx*t, y-t*.25, z*(1+t*.3)+tz*t), 1, .24, .15, hi(i), .01, .1)
    [lay(k, CAP, lambda t: (i*.25+(.2 if i % 2 == 0 else -.14)*t, mix(.98, .3+(i % 2)*.16, t), -1), 2, .22, .13, hi(i+6), .03, .07) for i in range(-3, 4)]
def curly(k):
    cap(k)
    for i in range(1, 61):
        y = 1-i*.026; q = math.sqrt(max(0, 1-y*y)); a = i*2.39996; x, z = sin(a)*q, -cos(a)*q
        if not (z < -.4 and y < .5): p = surf(CAP[:6]+(2.6,), (x, y, z))[0]; d = .36+(i % 3)*.05; k.E(*p, d, d, d, t=2 if i % 4 == 0 else 1)
def spiky(k):
    cap(k)
    for r, n in enumerate((1, 7, 12)): [k.E(cos(a)*q, .8-q*q*.6, sin(a)*q+.06, .26, .66-r*.05, .26, (sin(a)*q*105+8, 0, -cos(a)*q*105), hi(i+r)) for q in (r*.25,) for i in range(n) for a in (i/n*2*pi+r,)]
def undercut(k): top(k); comb(k, TOP, 6, .8, 52, 150, 4, .1, .2, .09)
def mohawk(k): shaved(k); [k.E(0, .12+cos(a)*.62, sin(a)*.64+.04, .2, .7-abs(i-4)*.03, .3, (math.degrees(a), 0, 0), hi(i)) for i in range(12) for a in (rad(-52+i*15),)]
def bowl(k): k.S((.678, .396, .678, 0, .33, .02, 3.6), 1); fan(18, 0, 340, lambda a, i: lay(k, (.678, .396, .678, 0, .33, .02, 3.6), lambda t: (sin(a), mix(.95, -.7, t), -cos(a)), 2, .27, .09, hi(i)))
def wrap(k):
    cap(k); k.S((.7, .216, .7, 0, .36, .03, 3.6), CLO)
    for j in (0, 1): lay(k, (.7, .216, .7, 0, .36, .03, 3.6), lambda t: (sin(t*2*pi+1.5), (.35 if j == 0 else -.35)+sin(t*2*pi+1.5)*(.3 if j == 0 else -.3), -cos(t*2*pi+1.5)), 14, .17, .09, CLD)
    k.E(.72, .36, .14, .24, .3, .3, t=CLO); k.E(.78, .02, .1, .06, .62, .22, (0, 0, 10), CLO, 'b'); k.E(.76, .08, .28, .06, .5, .2, (14, 0, 8), CLD, 'b'); comb(k, CAP, 7, .7, 60, 130, 2, 0, .12)
def turban(k):
    k.S((.636, .36, .636, 0, .05, .08, 3.6), 1); k.E(0, .52, .02, 1.56, .96, 1.56, t=CLO)
    for j in range(4): E_ = lambda a: -.25+j*.36+sin(a+j*1.6)*.16; lay(k, (.78, .48, .78, 0, .52, .02, 2), lambda t: (sin(t*2*pi)*cos(E_(t*2*pi)), sin(E_(t*2*pi)), -cos(t*2*pi)*cos(E_(t*2*pi))), 14-j*2, .27, .13, CLD if j % 2 == 0 else CLO)
    k.E(0, .62, -.78, .2, .26, .12, t=GOLD); k.E(0, .62, -.84, .1, .14, .06, t=RED)
def old(k): k.S((.654, .264, .654, 0, 0, .1, 3.6), 1); fan(13, -258, -102, lambda a, i: lay(k, (.65, .264, .65, 0, 0, .1, 3.6), lambda t: (sin(a), mix(.85, -.85, t), -cos(a)), 1, .26, .1, hi(i)))
def bald(k): pass
OLD = list(zip('เสยหลัง แสกข้าง แสกกลาง รองทรงสั้น ทรงมหาดไทย ผมจุก ผมแกละ มวยผม มวยต่ำ หางม้า ยาวประบ่า ลอนยาว มัดครึ่งหัว เปียยาว ผมยุ่ง ผมหยิก ตั้งแหลม ไถข้าง หงอนไก่ ทรงกะลา โพกผ้า ผ้าโพกใหญ่ หัวล้านกลาง โกนหัว'.split(), (slick, part, curt, crew, mahat, juk, klae, knot, lowbun, pony, long_, wavy, halfbun, braid_, messy, curly, spiky, undercut, mohawk, bowl, wrap, turban, old, bald)))
