f='scary.py.txt'; s=open(f,encoding='utf8').read()
def R(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
R("m.b(q*.27, .4, -.565, .46, .5, .1, bruise); m.b(q*.27, .48, -.6, .34, .34, .1, PIT);",
  "m.bc(q*.27, .52, -.56, .4, .3, .1, bruise, (0, 0, q*16)); m.bc(q*.25, .4, -.565, .26, .22, .1, bruise, (0, 0, q*45), .9); m.bc(q*.27, .62, -.6, .34, .2, .1, PIT, (0, 0, q*16)); m.bc(q*.24, .53, -.6, .22, .2, .1, PIT, (0, 0, q*45));")
R("m.bc(q*.27, .95, -.6, .42, .09, .12, sk, (0, 0, q*14), .72)","m.bc(q*.27, .82, -.6, .42, .1, .14, sk, (0, 0, q*16), .7)")
R("m.b(q*.25, .58, -.645, .11, .12, .06, e, f=1.1)","m.bc(q*.25, .59, -.65, .11, .1, .06, e, (0, 0, q*16), 1.1)")
R("m.b(0, .1, .4, 1.16, 1.0, .46, hc)\n","m.b(0, .1, .4, 1.16, 1.0, .46, hc); [m.bc(.42*math.sin(a), 1.24, .05-.42*math.cos(a), .24, .13, .62, hc, (r.uniform(14, 26), -math.degrees(a), r.uniform(-8, 8)), r.choice((1, 1.25, 1.4))) for a in np.arange(0, 6.2, .62)]; [m.bc(r.uniform(-.4, .4), 1.36, r.uniform(-.3, .4), .07, .34, .07, hc, (r.uniform(-40, 40), 0, r.uniform(-50, 50)), 1.3) for _ in range(5)]\n")
R("0x857B69, 0xA6A096","0x857B69, 0x7F7A70")
open(f,'w',encoding='utf8').write(s)
import re
f='src/shared/GameData.lua'; s=open(f,encoding='utf8').read()
for k,v in (('x1',1.3),('x2',1.4),('x3',1.4),('x4',1.45),('x6',1.6)): R('{ art = "%s",'%k,'{ art = "%s", scale = %s,'%(k,v))
R('scale = 1.12','scale = 1.75'); open(f,'w',encoding='utf8').write(s)
f='src/client/Ghosts.client.lua'; s=open(f,encoding='utf8').read()
R('krasue = 5, krahang = 6.5, tani = 5, takian = 5','krasue = 6.5, krahang = 9, tani = 7.5, takian = 7.5')
R("	local base, turn = at, {}\n","""	local base, turn = at, {}
	-- คอเอียงค้าง แล้วกระตุกเป็นพัก ๆ
	local q = (t + (u.p or 0) * 5) % 5.5; local tilt = (0.24 * sin(t * 0.35) + (q < 0.5 and 0.22 * sin(q * 38) * (1 - q * 2) or 0)) * (1 - up) * (1 - hit)
""")
R("0.08 * sin(t * 1.3) + 0.4 * dizzy)","0.08 * sin(t * 1.3) + tilt + 0.4 * dizzy)")
R("0.1 * sin(t * 0.8) + 0.3 * dizzy)","tilt + 0.3 * dizzy)")
open(f,'w',encoding='utf8').write(s)
f='src/server/Enemies.lua'; s=open(f,encoding='utf8').read()
R("Color3.fromRGB(120, 255, 170), 14, 0.7;","Color3.fromRGB(150, 190, 165), 14, 0.55;"); R("Color3.fromRGB(255, 110, 60) or","Color3.fromRGB(255, 60, 40) or"); open(f,'w',encoding='utf8').write(s)
