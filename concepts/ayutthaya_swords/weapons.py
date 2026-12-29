"""ภาพแบบร่างขวานคู่ หอก ง้าว ปืน (ยังไม่ต่อกับเกม)  รัน: python weapons.py  ได้ weapons.html"""
import draw as d
from draw import o,P,bar,ring,pommel,wrap,leaf,at,end,label,lg
o.clear()
K='#241a12'
def path(D,fill='none',s=K,w=1.6,x=''): o.append(f'<path d="{D}" fill="{fill}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>')
def tube(x0,x1,y0,y1,f): o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="2" fill="url(#{f})" stroke="{K}" stroke-width="1.4"/>')
def band(x,y0,y1,w=9,f='gold'): o.append(f'<rect x="{x-w/2}" y="{y0}" width="{w}" height="{y1-y0}" rx="3" fill="url(#{f})" stroke="#3a2608" stroke-width="1.2"/>')
def dot(x,y,r,f='url(#gold)'): o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{K}" stroke-width="1.2"/>')

# 1 ขวานคู่
label(150,1,'ขวานคู่','ถือมือละเล่ม ใบใหญ่ด้านหน้า ใบเล็กด้านหลัง ปลายมีเดือยแทง ปลอกทองลายไทย')
def axe():
    path('M478 -11 C510 -17 545 -13 596 0 C545 13 510 17 478 11Z','url(#steel)'); path('M482 0L590 0',s='#4a535d',w=1.4)
    path('M398 12 C394 62 376 96 306 122 Q432 206 568 112 C500 92 466 62 462 12Z','url(#steel)')
    path('M306 122 Q432 206 568 112 Q434 166 306 122Z','#eef2f5',w=1)
    path('M412 28 C408 72 400 92 372 116 Q434 138 498 110 C468 90 454 66 450 28Z','#7d1a18',s='#c8932f',w=3)
    path('M431 120 C408 104 414 82 431 60 C448 82 454 104 431 120Z M431 104 C421 96 424 86 431 76 C438 86 441 96 431 104Z',s='#f2cf6c',w=2)
    path('M404 -12 C402 -40 388 -62 344 -74 Q432 -124 520 -72 C474 -62 460 -40 456 -12Z','url(#steel)')
    path('M344 -74 Q432 -124 520 -72 Q432 -100 344 -74Z','#eef2f5',w=1)
    bar(0,400,27,25,'url(#wood)'); wrap(40,215,27,26,'#a8322a',9)
    ring(34,36); ring(222,34); ring(330,32); pommel(0,30)
    tube(384,476,-20,20,'gold'); leaf(390,472,30,'#7a4a08',27); ring(384,48,10); ring(478,46,10)
for x in (100,810): at(x,345); axe(); end()

def bamboo(x0,x1,h,step=88):
    bar(x0,x1-x0,h-3,h,'url(#bamboo)'); x=x0+40
    while x<x1-20: path(f'M{x} {-h/2-1.5} Q{x+5} 0 {x} {h/2+1.5}',s='#6d4312',w=3.4); path(f'M{x+4} {-h/2} Q{x+9} 0 {x+4} {h/2}',s='#ffe2a0',w=1.4); x+=step
# 2 หอก
label(610,2,'หอก','ใบสองคมมีสันกลาง ปลอกเงินสลักลายเป็นปล้อง ด้ามไม้ไผ่')
at(100,715); bamboo(0,800,24)
tube(800,985,-15,15,'silver'); leaf(806,858,24,'#4d555d',26); leaf(872,925,24,'#4d555d',26); leaf(936,980,24,'#4d555d',22)
wrap(772,802,26,28,'#33241a',7)
for x in (804,865,930,985): ring(x,38,9,'silver')
path('M986 -30L996 -24L996 24L986 30Z','url(#silver)')
path('M996 -11 C1060 -13 1130 -27 1200 -25 C1250 -22 1285 -10 1310 0 C1285 10 1250 22 1200 25 C1130 27 1060 13 996 11Z','url(#steel)')
path('M996 0 L1310 0 C1285 10 1250 22 1200 25 C1130 27 1060 13 996 11Z','#fff',w=0,x='opacity=".35"'); path('M996 0L1308 0',s='#3c444e',w=2); end()

# 3 ง้าว
label(810,3,'ง้าวขอ','ใบดาบบนด้ามยาว มีขอเกี่ยวใต้ใบ เหมาะกับสู้บนหลังช้าง')
at(100,935); bar(0,900,22,24,'url(#lac)'); pommel(0,26,'iron')
for x in (6,300,600): ring(x,32)
path('M868 8 C872 50 872 78 860 100 C850 120 830 126 812 120 C836 112 846 98 847 80 C848 55 846 30 846 8Z','url(#iron)')
tube(830,960,-15,15,'gold'); leaf(842,952,26,'#7a4a08',27); ring(830,40); ring(960,42)
path('M1010 -12 C1004 -28 990 -38 972 -42 C984 -30 986 -20 984 -8Z','url(#steel)')
at(964,0); d.blade(350,46,26,46,110); end(); end()

def guard(x,y,w=78,h=34): path(f'M{x} {y} C{x+4} {y+h} {x+w-8} {y+h+4} {x+w} {y}',s='#3a2608',w=8); path(f'M{x} {y} C{x+4} {y+h} {x+w-8} {y+h+4} {x+w} {y}',s='#d9a53a',w=5); path(f'M{x+w*.5} {y} Q{x+w*.58} {y+h*.4} {x+w*.4} {y+h*.62}',s='#2b2f34',w=5)
# 4 คาบชุด
label(1110,4,'ปืนคาบชุด','พานท้ายสั้น จุดยิงด้วยสายชนวนที่ติดไฟ ลำกล้องยาว')
at(330,1260); guard(-52,26)
path('M930 2 L930 15 L60 30 L-40 32 C-90 34 -120 50 -150 84 L-228 66 L-214 14 C-170 6 -110 -14 -50 -16 L0 -16 L0 2Z','url(#wood)')
tube(-30,1000,-17,6,'iron'); path('M-20 -11L990 -11',s='#c3cad0',w=2,x='opacity=".6"')
band(1000,-23,12,18,'iron'); band(925,-19,17); band(640,-19,22); band(330,-19,27); band(150,-22,-12,14)
path('M-70 0 L92 -2 L92 20 L-60 24Z','url(#gold)'); dot(-46,12,4); dot(74,9,4); dot(-160,38,14,'url(#silver)'); path('M-160 28 L-157 35 L-150 38 L-157 41 L-160 48 L-163 41 L-170 38 L-163 35Z','#8a5a12',w=.8)
tube(72,104,-25,-8,'gold')
path('M0 12 C-26 -20 -10 -62 34 -64 C62 -65 76 -52 80 -36',s='#3a2608',w=11); path('M0 12 C-26 -20 -10 -62 34 -64 C62 -65 76 -52 80 -36',s='#e0ad42',w=7); dot(0,12,8)
path('M82 -32 C90 -62 60 -84 34 -92 C4 -100 -16 -84 -46 -96',s='#8a7350',w=6); dot(82,-32,5,'#ff7a24'); end()

def flint(sc=1):
    o.append(f'<g transform="scale({sc})">')
    path('M-62 8 C-50 -6 -20 -10 20 -10 L96 -8 C104 0 100 12 88 15 L10 24 C-20 28 -50 24 -62 8Z','url(#silver)'); path('M-44 9 Q-20 -2 14 2',s='#4d555d',w=1.4)
    tube(50,80,-17,-5,'gold')
    path('M82 -8 C92 -26 86 -46 74 -62 L64 -58 C72 -40 70 -26 62 -14Z','url(#silver)')
    path('M-2 14 C-30 -4 -26 -34 2 -42 L18 -44 L16 -34 C0 -30 -6 -16 14 2Z','url(#silver)'); path('M4 -38 C-10 -52 -14 -62 -28 -66',s=K,w=8); path('M4 -38 C-10 -52 -14 -62 -28 -66',s='#aeb6be',w=5)
    path('M12 -58 L34 -54 L32 -46 L10 -48Z','url(#silver)'); path('M10 -40 L32 -38 L34 -46 L12 -48Z','url(#silver)'); path('M28 -52 L50 -47 L30 -41Z','#5b4a3a'); dot(4,10,7,'url(#silver)'); o.append('</g>')
# 5 คาบศิลา
label(1410,5,'ปืนคาบศิลา','พานท้ายยาวประทับบ่า หินเหล็กไฟจุดชนวน โลหะประดับทองเหลือง')
at(420,1530); guard(-62,28)
path('M880 4 L880 17 L120 32 L-40 34 C-90 36 -120 50 -160 66 L-322 116 L-338 24 C-250 12 -140 -14 -40 -14 L0 -14 L0 4Z','url(#wood)')
path('M-322 116 L-338 24 L-322 22 L-304 110Z','url(#gold)'); path('M-280 36 L-200 24 C-184 34 -186 48 -198 56 L-272 76Z','url(#gold)'); path('M-262 50 q14 -14 26 0 q12 12 26 -4',s='#7a4a08',w=2)
tube(100,860,20,25,'silver'); tube(-24,930,-16,7,'iron'); path('M-14 -10L920 -10',s='#c3cad0',w=2,x='opacity=".6"')
for x in (850,560,280): band(x,-18,28,12)
band(914,-23,-15,10); flint(); end()

# 6 ปืนพกคู่
label(1700,6,'ปืนพกคู่','คาบศิลาขนาดเล็ก ด้ามงอหุ้มทองเหลือง ยิงได้มือละนัด')
def pistol():
    guard(-54,28,76,32)
    path('M350 4 L350 17 L110 32 L-30 34 C-80 40 -110 72 -128 122 L-188 112 C-184 50 -130 -14 -50 -16 L0 -16 L0 4Z','url(#wood)')
    path('M-122 106 C-112 130 -124 152 -152 154 C-186 154 -202 132 -190 96 C-170 110 -146 114 -122 106Z','url(#gold)'); path('M-174 128 q12 -14 22 0 q10 10 20 -4',s='#7a4a08',w=2)
    path('M-92 36 C-112 50 -126 70 -134 92',s='#d9a53a',w=3)
    tube(120,350,20,25,'silver'); tube(-24,390,-17,7,'iron'); path('M-14 -11L380 -11',s='#c3cad0',w=2,x='opacity=".6"')
    for x in (330,200): band(x,-19,27,11)
    band(384,-20,10,10); leaf(110,185,20,'#d9a53a',26); flint(.95)
for x in (300,980): at(x,1835); pistol(); end()

D=d.D+lg('bamboo','#a8691c','#f0bd58','#c98a2c','#8a5414')+lg('silver','#69727b','#eef1f4','#a9b1b9','#59616a')+lg('lac','#2a0d0c','#7a2420','#240a09')
css='body{margin:0}text{font-family:"Leelawadee UI",Tahoma,sans-serif}.h{font-size:42px;fill:#3a2415;font-weight:700}.n{font-size:29px;fill:#3a2415;font-weight:700}.s{font-size:21px;fill:#6b513a}'
H=2040
if __name__=='__main__': open('weapons.html','w',encoding='utf-8').write(f'<meta charset="utf-8"><style>{css}</style><svg xmlns="http://www.w3.org/2000/svg" width="1500" height="{H}" viewBox="0 0 1500 {H}"><defs>{D}</defs><rect width="1500" height="{H}" fill="#efe5cf"/><text x="70" y="84" class="h">แบบร่างอาวุธแนวอยุธยา ชุดที่ 2</text>{"".join(o)}</svg>')
