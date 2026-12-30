local ch=rig(); ch.Name="Me"; ch.Parent=workspace; me._p.Character=ch; ch.HumanoidRootPart.Anchored=true; ch.HumanoidRootPart.CFrame=cfnew(0,-3000,0)
math.randomseed(7)
local CF,ANG,V3,rad,sin,cos,pi,clamp=CFrame.new,CFrame.Angles,Vector3.new,math.rad,math.sin,math.cos,math.pi,math.clamp
local HALF=ANG(0,pi,0)
local A,Folk,PZ,Parts,Moves=require(client.IntroCast),require(client.Folk),require(client.Poses),require(client.FoeParts),require(shared.Moves)
local K=A.keys; local Sita=require(shared.SitaArt)
local function ease(u) u=clamp(u,0,1) return u*u*(3-2*u) end
local function out(u) u=clamp(u,0,1) return 1-(1-u)^3 end
local function part(t,a,b) return clamp((t-a)/(b-a),0,1) end
local function lerp(a,b,u) return a+(b-a)*u end
local CARRY={ r={0.95,-0.68,-0.5}, b={-10,62,0} }
local RAISE={ r={1.0,1.2,-0.5}, b={0,72,0}, body={0,-4,0} }
local POINT={ r={0.72,0.6,-1.55}, b={0,10,0}, body={-16,6,0} }
local BL=Moves.styles.blade; local GUARD=BL.guard
local function cut(i,u) return PZ.sample(BL.steps[i].keys,clamp(u,0,1),{dur=0.5}) end
local function hands(k) return { r=k.r,b=k.b,body={k.body[1]*0.7,k.body[2]*0.5,(k.body[3] or 0)*0.6},left=nil } end
local function fell(g,u,push) u=clamp(u,0,1); local e=u^1.5; return g*CF(0,3-2.3*e+1.6*sin(u*pi),(push or 5)*out(u))*ANG(rad(86*e),0,0) end
local HORSES={ "Horse4","Horse6","Horse5","Horse7","Horse3","Horse4" }
local function mobs(n,ids) local o={}; for i=1,n do o[i]=A.mob(ids[i%#ids+1]) end; return o end
local ALLY,ENEMY={"a1","a3","a2"},{"f1","f2","f3"}
local SHOT={}
-- แถววิ่งหรือเดิน
local function crowd(list,base,w,o) for i,m in ipairs(list) do local n=i-1; local s=n%2==0 and -1 or 1; local c=(n//2)%o.cols; local r=n//(2*o.cols)
 m:go(base*CF(s*(o.x0+c*o.gx)+sin(i*7.3)*0.9,0,r*o.gz+cos(i*5.1)*1.6+c*(o.vee or 0)),w*o.step+i*0.37,o.k,o.lean) end end
