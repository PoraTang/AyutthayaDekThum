-- 1 โผล่กลางสนามรบ: ทัพศัตรูพุ่งเข้าหา (ศัตรูมาจาก -Z)
SHOT.s1={dur=3.0,set=function(X) X.h=A.man("hero",LOOKME); X.f=mobs(70,ENEMY); X.t=A.beast("ElephantFoe"); X.t2=A.beast("ElephantFoe"); X.hs={}; for i=1,6 do X.hs[i]=A.beast(HORSES[i]) end; X.r=mobs(6,ENEMY); X.b=A.man("black") end,
 go=function(X,t,dt) local k=K.stand(t); local s=ease(part(t,1.0,1.4)); k.turn=lerp(35*sin(t*2.2),0,s); k.body={0,lerp(2,-9,s),0}; k.right={lerp(1.35,1.2,s),lerp(-.92,-.1,s),lerp(-.22,-.9,s)}; k.left={lerp(-1.35,-1.2,s),lerp(-.92,-.2,s),lerp(-.22,-.9,s)}; X.h:pose(CF(0,0,lerp(0,1.2,ease(part(t,1.3,2.6)))),k)
 local z=-92+24*t; X.t:go(CF(-3,0,z)*HALF,27,dt); X.t:carry(X.b,RAISE); X.t2:go(CF(24,0,z-16)*HALF,27,dt)
 for i,h in ipairs(X.hs) do local x=({-13,12,-24,20,-34,34})[i]; h:go(CF(x,0,z+({8,10,2,4,-4,-6})[i])*HALF,27,dt); X.r[i]:go(h.frame*CF(0,4.85,0.2),0,0,0,true) end
 crowd(X.f,CF(0,0,z-6)*HALF,t,{cols=9,x0=5,gx=5,gz=7,step=3.4,k=.85,lean=14,vee=.8}) end}
-- 2 หันกลับมา: ทัพไทยก็พุ่งมาข้างหลัง (หน้าตกใจ)
SHOT.s2={dur=2.2,set=function(X) X.h=A.man("hero",LOOKME); X.f=mobs(50,ALLY); X.t=A.beast("Elephant2"); X.l=A.man("lord"); X.hs={}; for i=1,6 do X.hs[i]=A.beast(HORSES[i]) end; X.r=mobs(6,ALLY) end,
 go=function(X,t,dt) local k=K.stand(t*3); local s=ease(part(t,.75,1.05)); k.turn=lerp(0,-62,s)*(1-ease(part(t,1.35,1.6))); k.body={lerp(0,-18,s)*(1-ease(part(t,1.35,1.6))),-4,0}; k.right={1.1,-.05+.04*sin(t*30),-.9}; k.left={-1.1,-.05+.04*sin(t*28),-.9}; X.h:pose(CF(0,0,0),k)
 local z=50-13*t; X.t:go(CF(-11,0,z+6),22,dt); X.t:carry(X.l,RAISE)
 for i,h in ipairs(X.hs) do local x=({13,-20,22,-30,32,6})[i]; h:go(CF(x,0,z+({0,6,9,3,12,16})[i]),22,dt); X.r[i]:go(h.frame*CF(0,4.85,0.2),0,0,0,true) end
 crowd(X.f,CF(0,0,z+14),t,{cols=8,x0=3,gx=5,gz=7,step=3.2,k=.85,lean=14}) end}
-- 3 เมืองกรุงศรี: ทัพเดินออกจากประตู ตัวเอกยืนเงยหน้ามอง
SHOT.s3={dur=3.2,set=function(X) X.set=A.set("city",CF(),false); X.h=A.man("hero",LOOKME); X.f=mobs(40,ALLY); X.t=A.beast("Elephant2"); X.l=A.man("lord"); X.hs={}; for i=1,4 do X.hs[i]=A.beast(HORSES[i]) end; X.r=mobs(4,ALLY) end,
 go=function(X,t,dt) local k=K.stand(t); k.nod=14; k.body={0,-5,0}; X.h:pose(CF(-3,0,-34)*HALF,k)
 local z=20-7*t; X.t:go(CF(4,0,z+12),7,dt); X.t:carry(X.l,{r={1.15,-.1,-.75},b={-10,74,0}})
 for i,h in ipairs(X.hs) do h:go(CF(({-7,14,-12,19})[i],0,z+({2,4,14,16})[i]),7,dt); X.r[i]:go(h.frame*CF(0,4.85,0.2),0,0,0,true) end
 crowd(X.f,CF(4,0,z+22),t,{cols=4,x0=7,gx=4.6,gz=7,step=1.6,k=.45,lean=3}) end}
-- 4 หมู่บ้านบ้านสีทา: เดินผ่านยายบัว ลุงเส็งตีเหล็ก (พิกัดหมู่บ้าน: ตั้งในฉาก python)
SHOT.s4={dur=3.4,set=function(X) X.h=A.man("hero",LOOKME); X.b=A.man(Folk.list.bua); X.s=A.man(Folk.list.seng) end,
 go=function(X,t,dt) local k=Folk.walk(K.stand(t),t*1.25,X.h.c); k.turn=30*sin(t*1.5+.4); k.nod=4; X.h:pose(CF(0,0,6-5.5*t),k)
 X.b:pose(CF(-4.6,0,-1.5)*ANG(0,rad(-70),0),Folk.poses[Folk.list.bua.pose](t)); X.s:pose(CF(5.4,0,1.5)*ANG(0,rad(65),0),Folk.poses.hammer(t)) end}
-- 5 ชักดาบ
SHOT.s5={dur=1.5,set=function(X) X.h=A.man("hero",LOOKME) end,go=function(X,t,dt) local k=K.mix(CARRY,RAISE,ease(part(t,.2,.7))); k.feet=GUARD.feet; k.hip={0,-.2,0,0}; k.left={-1.1,-.7,-.3}; X.h:pose(CF(),k) end}
-- 6 สู้โจร: ฟันสองจังหวะ
SHOT.s6={dur=3.6,set=function(X) X.h=A.man("hero",LOOKME); X.e={}; for i=1,5 do X.e[i]=A.man(Parts.look(Sita[i%2==0 and "sb2" or "sb1"])) end end,
 go=function(X,t,dt) local z=0; local k,yaw=nil,0
  if t<.55 then k=K.run(t*2.6,18,{r={.95,-.3,-.5},b={-10,50,0}}); z=12-22*t elseif t<1.35 then local u=(t-.55)/.8; k=cut(1,u); z=-.1-3*ease(u) elseif t<2.15 then local u=(t-1.35)/.8; k=cut(2,u); z=-3.1-3*ease(u); yaw=-40*ease(u*2) else local u=(t-2.15)/1.0; k=cut(3,u); z=-6.1-4*ease(u); yaw=-40+40*ease(u*2) end
  if not k.feet then k.feet=GUARD.feet end; X.h:pose(CF(0,0,z)*ANG(0,rad(yaw),0),k)
  local P0={ {1.0,-5,.92}, {5,-7,1.72}, {-.6,-13.5,2.62}, {-9,-15,9}, {10,-18,9} }
  for i,u in ipairs(X.e) do local x,zz,h=P0[i][1],P0[i][2],P0[i][3]; local face=CF(x,0,zz)*ANG(0,pi+(i==2 and .5 or 0),0)
   if t<h then local w=part(t,h-1,h); local q=K.stand(t+i); q.right=nil; q.r={.95,lerp(-.4,1.0,ease(w)),-.6}; q.b={-6,lerp(40,95,ease(w)),0}; q.feet=GUARD.feet; if i>3 then q=K.run(t*2+i*.3,16,{r={.9,.8,-.6},b={-8,62,0}}); face=CF(x*(1-.12*t),0,zz+3.2*t)*HALF end; u:pose(face,q) else u:put(fell(face,(t-h)/.6,8),K.fly(t-h)) end end end}
-- 7 โจรเขาควาย: ทุบ ตัวเอกกระโดดหลบแล้วฟันสวน
SHOT.s7={dur=3.6,set=function(X) X.h=A.man("hero",LOOKME); X.b=A.man(Parts.look(Sita.buffalo)); X.f=A.block(V3(.1,.1,.1),Color3.new()) end,
 go=function(X,t,dt) local B=X.b
  local up=ease(part(t,.15,.85)); local dn=part(t,.95,1.12)^2; local re=ease(part(t,1.6,2.1)); local a=(up-dn)
  local k={ r={.95,lerp(-.45,1.25,up)-1.75*dn+.1*re,-.55-.75*dn+.6*re}, b={-4,lerp(40,112,up)-140*dn+30*re,0}, body={0,lerp(4,-12,up)+40*dn-34*re,0}, hip={0,-.15-.25*dn,.05,0}, feet=GUARD.feet, left={-1.15,lerp(-.7,.3,up)-.5*dn,-.6} }
  local bz=-7; local hit=part(t,2.72,3.4); if t<2.72 then B:pose(CF(0,0,bz)*HALF*CF()*CF(0,0,-1.2*dn),k) else k.body={20*hit,-24*out(hit),0}; k.r={1.4,.4,-.4}; B:pose(CF(0,0,bz-3.2*out(hit))*HALF,k) end
  local h=X.h
  if t<.85 then local g=PZ.sample({GUARD,GUARD},0,{dur=1}); g=GUARD; h:pose(CF(0,0,1.6),g) elseif t<1.75 then local u=(t-.85)/.9; local q=K.fly(t*.5,.6); q.r={1.0,.4,-.6}; q.b={0,60,0}; q.right=nil; h:pose(CF(4.6*ease(u),3.2*sin(pi*u),1.6+2.2*ease(u))*ANG(0,0,rad(-360*ease(u)))*CF(),q)
  elseif t<2.35 then local u=(t-1.75)/.6; local q=K.run(t*2.4,22,{r={.95,-.3,-.5},b={-10,60,0}}); h:pose(CF(lerp(4.6,1,u),0,lerp(3.8,.5,u))*ANG(0,rad(25),0),q)
  else local u=(t-2.35)/.9; local q=cut(3,clamp(.08+u*.9,0,1)); if not q.feet then q.feet=GUARD.feet end; h:pose(CF(lerp(1,.4,u),3.6*sin(pi*clamp(u*2.0,0,1)),lerp(.5,-2.6,ease(u*1.6))),q) end end}
-- 8 พิธีลงยันต์
SHOT.s8={dur=4.6,set=function(X) X.h=A.man("hero",LOOKME); X.m=A.man(Folk.list.monk) end,
 go=function(X,t,dt) local k=K.sit(t,X.h.c,X.h.m); k.right={.09,.0,-.72,fingers={0,1,-.25}}; k.left={-.09,.0,-.72,fingers={0,1,-.25}}; k.nod=lerp(10,-14,ease(part(t,2.4,3.3))); X.h:pose(CF(0,lerp(0,2.4,ease(part(t,2.4,4.2))),0),k); local q=K.sit(t+1,X.m.c,X.m.m); q.right={.4,.1,-1.15}; X.m:pose(CF(0,0,4.6),q) end}
-- 9 ปล่อยเสือยันต์: ตัวเอกชี้ดาบ
SHOT.s9={dur=4.4,set=function(X) X.h=A.man("hero",LOOKME); X.f=mobs(16,ENEMY) end,
 go=function(X,t,dt) local k=K.mix(RAISE,POINT,ease(part(t,.35,.6))); k.feet=GUARD.feet; k.hip={0,-.3,0,0}; k.left={-1.2,-.4,-.4}; X.h:pose(CF(0,0,0),k)
 for i,m in ipairs(X.f) do local s=i%2==0 and 1 or -1; local x,z=s*(1.5+(i//2)%4*3.6),-30-(i//8)*6; local hit=.95+(-z-20)/40+(i%5)*.05; if t<hit then m:go(CF(x,0,z+5*t)*HALF,t*3+i*.37,.85,14) else local u=clamp((t-hit)/.9,0,1); m:go(CF(x+s*7*u,7*sin(pi*u)+.1,z+5*hit-12*u)*ANG(rad(-200*u),i,rad(80*u*s)),0,.5,0) end end end}
-- 10 หน้าบอส: ยืนเล็ก ๆ ชักดาบ (ใช้กับบอสทุกตัว)
SHOT.s10={dur=2.4,set=function(X) X.h=A.man("hero",LOOKME) end,go=function(X,t,dt) local k=table.clone(GUARD); k.body={GUARD.body[1],GUARD.body[2]+1.5*sin(t*4),0}; k.nod=16; X.h:pose(CF(0,0,.8*ease(part(t,1.2,2))),k) end}
-- 10b หลบแล้ววิ่งเข้าใส่
SHOT.s11={dur=2.4,set=function(X) X.h=A.man("hero",LOOKME) end,go=function(X,t,dt) if t<1.3 then X.h:pose(CF(5-3.8*t,0,4-10*t),K.run(t*2.7,24,{r={1,-.2,.4},b={150,20,0}})) else local u=(t-1.3)/1.1; local q=cut(3,clamp(u*.95,0,1)); if not q.feet then q.feet=GUARD.feet end; X.h:pose(CF(.1-1.5*u,8.5*sin(pi*clamp(u*.85,0,1)),-9-7*u),q) end end}
-- 12 ขี่ม้าผ่านทุ่ง
SHOT.s12={dur=3.8,set=function(X) X.h=A.man("hero",LOOKME); X.w=A.beast("HorseHero"); X.hs={A.beast("Horse4"),A.beast("Horse6")}; X.g={A.man(Folk.list.g13),A.man(Folk.list.g16)} end,
 go=function(X,t,dt) local z=-34*t; X.w:go(CF(0,0,z),34,dt); local k={r={.95,-.55,-.5},b={-10,52,0}}; if t>2.0 then k=K.mix(k,RAISE,ease(part(t,2.0,2.5))) end; k.turn=-20*sin(t); X.w:carry(X.h,k)
 X.hs[1]:go(CF(-7,0,z+9),34,dt); X.hs[1]:carry(X.g[1],{r={1,-.35,-.6},b={-6,78,0}}); X.hs[2]:go(CF(7.5,0,z+12),34,dt); X.hs[2]:carry(X.g[2],{r={1,-.35,-.6},b={-6,78,0}}) end}
-- 13 ยกทัพบุก: ตัวเอกบนช้าง เพื่อนขี่ม้าข้าง ๆ
SHOT.s13={dur=3.4,set=function(X) X.h=A.man("hero",LOOKME); X.t=A.beast("Elephant2"); X.hs={}; for i=1,6 do X.hs[i]=A.beast(HORSES[i]) end; X.r=mobs(4,ALLY); X.g={A.man(Folk.list.g13),A.man(Folk.list.g16)}; X.f=mobs(64,ALLY) end,
 go=function(X,t,dt) local z=-20*t; X.t:go(CF(0,0,z),20,dt); X.t:carry(X.h,K.mix(RAISE,POINT,ease(part(t,1.0,1.4))))
 for i,h in ipairs(X.hs) do h:go(CF(({-12,12,-20,21,-29,30})[i],0,z+({-3,1,4,8,2,6})[i]),20,dt); if i<=2 then h:carry(X.g[i],{r={1,.4,-.6},b={-6,70,0}}) else X.r[i-2]:go(h.frame*CF(0,4.85,.2),0,0,0,true) end end
 crowd(X.f,CF(0,0,z+12),t,{cols=9,x0=4,gx=5,gz=7,step=3,k=.85,lean=14}) end}
-- 14 ยุทธหัตถี: ช้างชนช้าง ง้าวปะทะดาบ (ช้าลงตอนปะทะ)
SHOT.s14={dur=5.0,rate=function(t) return (t>1.05 and t<2.15) and .28 or 1 end,set=function(X) X.h=A.man("hero",LOOKME); X.t=A.beast("Elephant2"); X.u=A.beast("ElephantFoe"); X.b=A.man("black"); X.a=mobs(26,ALLY); X.e=mobs(26,ENEMY) end,
 go=function(X,w,dt) local d=lerp(27,11.4,part(w,0,1.12)^1.15); local v=w<1.12 and 15 or 1.5; local hit=ease(part(w,1.0,1.2)); local rear=sin(pi*part(w,.75,1.7)); local tl=ANG(rad(15*rear),0,0); local bk=2.6*out(part(w,1.15,2.0)); local lose=ease(part(w,1.5,2.4))
 local s=cut(1,part(w,.72,1.6)); if w>1.75 then s=cut(2,part(w,1.75,2.6)) end
 X.t:go(CF(0,0,d-1.2*lose),v,dt,tl); X.t:carry(X.h,{r={s.r[1],s.r[2]+.25,s.r[3]},b=s.b,body={s.body[1]*.6,s.body[2]*.5,0}})
 X.u:go(CF(0,0,-d-bk-3*lose)*HALF,v,dt,ANG(rad(13*rear+9*lose),0,rad(7*lose))); X.u:carry(X.b,{r={1.2,lerp(1.0,.2,hit),-.9},b={10,lerp(70,20,hit),0},body={0,-26*lose,20*lose}})
 for i=1,26 do local an=i*2.4; local rr=22+(i*13%34); local x,z=cos(an)*rr,sin(an)*rr*.9; x=x+(x<0 and -8 or 8); local kk=sin(w*5+i*1.7); local at=CF(x,0,z)*ANG(0,i*2.4,0); X.a[i]:go(at*CF(0,0,2.6-.8*kk),w*.8+i,.4,10*kk+4); X.e[i]:go(at*CF(0,0,-2.6+.6*sin(w*4+i))*HALF,w*.9+i*.6,.4,8*sin(w*4+i)+2) end end}
-- 15 ยืนชูดาบ ปีกครุฑกางข้างหลัง
SHOT.s15={dur=4.4,set=function(X) X.h=A.man("hero",LOOKME); X.f=mobs(60,ALLY); X.t=A.beast("Elephant2"); X.t2=A.beast("Elephant2"); X.l=A.man("lord") end,
 go=function(X,t,dt) local k=K.mix({r={.95,-.6,-.6},b={-6,-30,0}},RAISE,ease(part(t,.7,1.3))); k.feet={l={-.75,.1,14},r={.75,-.1,-14}}; k.hip={0,-.06,0,0}; k.left={-1.25,-.85,-.1}; k.nod=lerp(-10,8,ease(part(t,.5,1.2))); X.h:pose(CF(0,3.2,0),k)
 X.t:go(CF(-17,0,20),0,dt); X.t:carry(X.l,RAISE); X.t2:go(CF(17,0,22),0,dt); for i,m in ipairs(X.f) do local s=i%2==0 and -1 or 1; local c=((i-1)//2)%8; local r=(i-1)//16; m:go(CF(s*(6+c*4.4)+sin(i*7.3)*.5,.25*math.max(0,sin(t*7+i)),16+r*6+c*.5),0,0,0) end end}
-- 16 ท้ายเรื่อง: ยืนหันหลังมองกรุงศรีตอนค่ำ
SHOT.s16={dur=.1,set=function(X) X.set=A.set("city",CF(),false); X.h=A.man("hero",LOOKME); X.w=A.beast("HorseHero") end,go=function(X,t,dt) X.w:go(CF(6,0,-52)*HALF*ANG(0,.25,0),0,.01); local k=K.stand(t); k.nod=10; k.right=nil; k.r={1.15,-.75,-.3}; k.b={0,-34,0}; X.h:pose(CF(-1.5,0,-52)*HALF,k) end}
