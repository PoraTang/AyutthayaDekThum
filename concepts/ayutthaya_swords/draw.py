"""ภาพแบบร่างดาบอยุธยา (ยังไม่ต่อกับเกม)  รัน: python draw.py  ได้ swords.html"""
import math
o=[]
def P(pts,fill,extra=''): o.append('<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+f'Z" fill="{fill}" {extra}/>')
def smooth(a,b,x):
    t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
def blade(L,curve,w0,w1,tip,steel='steel',grow=0,fuller=True,dx=0):
    """w0 โคน w1 ช่วงกว้างสุดใกล้ปลาย tip = ความยาวช่วงปลาย; สัน=บน คม=ล่าง"""
    N=120; top=[];bot=[];hon=[];ful=[]
    for i in range(N+1):
        x=L*i/N; c=-curve*(x/L)**2; w=w0+(w1-w0)*smooth(0,L-tip,x)
        t=max(0,(x-(L-tip))/tip)
        a=c-w/2+w*.62*t**1.7; b=c+w/2-w*.38*t**2.6
        top.append((x+dx,a-grow)); bot.append((x+dx,b+grow)); hon.append((x+dx,b-(b-a)*.3))
        if .04*L<x<L-tip*1.1: ful.append((x+dx,a+(b-a)*.24))
    if grow: return top,bot
    P(top+bot[::-1],f'url(#{steel})','stroke="#20242a" stroke-width="1.6" stroke-linejoin="round"')
    P(hon+bot[::-1],'#fff','opacity=".5"')
    if fuller: o.append('<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in ful)+'" fill="none" stroke="#3c444e" stroke-width="2.4" opacity=".65" stroke-linecap="round"/>')
def bar(x,w,h0,h1,fill,s='#2a1a0c'): P([(x,-h0/2),(x+w,-h1/2),(x+w,h1/2),(x,h0/2)],fill,f'stroke="{s}" stroke-width="1.4" stroke-linejoin="round"')
def ring(x,h,w=9,f='gold'): o.append(f'<rect x="{x-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="{w/2.2}" fill="url(#{f})" stroke="#3a2608" stroke-width="1.2"/>')
def pommel(x,h,f='gold'):
    o.append(f'<path d="M{x} {-h/2} C{x-14} {-h*.72} {x-34} {-h*.5} {x-46} 0 C{x-34} {h*.5} {x-14} {h*.72} {x} {h/2}Z" fill="url(#{f})" stroke="#3a2608" stroke-width="1.4"/>')
    o.append(f'<path d="M{x-6} {-h*.42} Q{x-26} 0 {x-6} {h*.42}" fill="none" stroke="#3a2608" stroke-width="1.6" opacity=".6"/>')
def wrap(x0,x1,h0,h1,c,step=9):
    x=x0
    while x<x1-3:
        h=h0+(h1-h0)*(x-x0)/(x1-x0); o.append(f'<path d="M{x} {h/2} Q{x+step*.2} 0 {x+step*.75} {-h/2}" stroke="{c}" stroke-width="{step*.62}" fill="none" stroke-linecap="round"/>'); x+=step
def leaf(x0,x1,h,c,step=26):
    """ลายกระจังเรียงต่อกัน"""
    x=x0+step/2
    while x<x1-step/3:
        r=h*.33; o.append(f'<path d="M{x-step*.4} 0 Q{x} {-r*1.5} {x+step*.4} 0 Q{x} {r*1.5} {x-step*.4} 0Z M{x-step*.2} 0 Q{x} {-r*.6} {x+step*.2} 0 Q{x} {r*.6} {x-step*.2} 0Z" fill="none" stroke="{c}" stroke-width="1.8"/>'); x+=step
def scab(L,curve,w0,w1,tip,fill,dx=0,bands=(),deco=None):
    t,b=blade(L,curve,w0,w1,tip,grow=7,dx=dx); t=t[:117];b=b[:117]
    P(t+b[::-1],fill,'stroke="#1c0f08" stroke-width="1.8" stroke-linejoin="round"')
    for u,wd in bands:
        i=int(u*116); j=min(116,i+max(1,int(wd*116))); P(t[i:j+1]+b[i:j+1][::-1],'url(#gold)','stroke="#3a2608" stroke-width="1.2"')
    if deco:
        for k in range(8,108,5):
            x=t[k][0]; y=(t[k][1]+b[k][1])/2; o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="none" stroke="{deco}" stroke-width="1.8"/><circle cx="{x+13:.1f}" cy="{y:.1f}" r="1.7" fill="{deco}"/>')
def at(x,y,r=0): o.append(f'<g transform="translate({x} {y}) rotate({r})">')
def end(): o.append('</g>')
def label(y,n,name,sub): o.append(f'<text x="70" y="{y}" class="n">{n}. {name}</text><text x="70" y="{y+32}" class="s">{sub}</text>')

label(150,1,'ดาบทหาร','ด้ามไม้พันเชือก กระบังเล็ก ใบโค้งนิดเดียว ปลายผายแล้วแหลม')
at(480,265); blade(900,62,34,50,130); bar(-300,300,34,28,'url(#wood)'); wrap(-215,-30,33,29,'#c9a873'); ring(-222,40,9,'iron'); ring(-22,38,9,'iron'); pommel(-300,34,'iron'); ring(0,62,10,'iron'); end()

label(375,2,'ดาบคู่','สองเล่มเหมือนกัน สั้นและเบากว่า ใช้ถือมือละเล่ม')
for y in (478,575):
    at(480,y); blade(740,44,30,43,110); bar(-250,250,31,26,'url(#wood)'); wrap(-180,-26,30,27,'#a8322a',8); ring(-186,36); ring(-18,34); pommel(-250,31); ring(0,52,9); end()

label(690,3,'ดาบขุนนาง','ด้ามและฝักลงรักแดง หุ้มทองเขียนลาย สำหรับผู้มียศ')
at(480,805); blade(900,70,34,50,140); bar(-330,330,38,30,'url(#gold)'); bar(-235,150,35,32,'#7d1a18'); leaf(-232,-90,34,'#f2cf6c'); leaf(-82,-12,31,'#7a4a08',22)
for x in (-322,-240,-85,-12): ring(x,44,8)
pommel(-330,40); ring(0,60,12); end()
at(480,905); scab(900,70,34,50,140,'#7d1a18',bands=((0,.05),(.315,.025),(.66,.025),(.9,.2)),deco='#e9bf55'); end()

label(1010,4,'ดาบด้ามยาว','ด้ามยาวเกือบเท่าใบ จับสองมือ ได้อิทธิพลดาบญี่ปุ่น')
at(720,1130); blade(660,58,34,38,75,fuller=False); bar(-540,540,34,30,'#1b1917'); 
for x in range(-500,-60,34): o.append(f'<path d="M{x} -15L{x+17} 0L{x} 15M{x+34} -15L{x+17} 0L{x+34} 15" stroke="#b98a3a" stroke-width="4.5" fill="none"/>')
ring(-508,42); ring(-24,38,16); pommel(-540,34); o.append('<ellipse cx="0" cy="0" rx="8" ry="37" fill="url(#gold)" stroke="#3a2608" stroke-width="1.4"/>'); end()

def lg(i,*c): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{k/(len(c)-1)}" stop-color="{v}"/>' for k,v in enumerate(c))+'</linearGradient>'
D=lg('steel','#77828d','#b9c2ca','#8f9aa5','#dfe5ea')+lg('wood','#4a2a15','#8a5730','#3c2110')+lg('gold','#8a5a12','#ffe08a','#d39a2c','#7a4b0c')+lg('iron','#33383e','#8b939b','#2b2f34')
if __name__=='__main__': open('swords.html','w',encoding='utf-8').write(f'''<meta charset="utf-8"><style>body{{margin:0}}text{{font-family:"Leelawadee UI",Tahoma,sans-serif}}.h{{font-size:42px;fill:#3a2415;font-weight:700}}.n{{font-size:29px;fill:#3a2415;font-weight:700}}.s{{font-size:21px;fill:#6b513a}}</style>
<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="1230" viewBox="0 0 1500 1230"><defs>{D}</defs><rect width="1500" height="1230" fill="#efe5cf"/><text x="70" y="84" class="h">แบบร่างดาบแนวอยุธยา</text>{''.join(o)}</svg>''')
