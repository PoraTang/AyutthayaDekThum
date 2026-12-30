local _pc=pcall; pcall=function(f,...) return xpcall(f,function(e) return tostring(e).." "..debug.traceback() end,...) end
-- ===== mock Roblox =====
local rawtypeof = typeof
local V3m, CFm, C3m, V2m = {}, {}, {}, {}
local sqrt, sin, cos = math.sqrt, math.sin, math.cos
local function v3(x,y,z) return setmetatable({X=x or 0,Y=y or 0,Z=z or 0}, V3m) end
Vector3 = { new=v3 }
V3m.__type="Vector3"
V3m.__add=function(a,b) return v3(a.X+b.X,a.Y+b.Y,a.Z+b.Z) end
V3m.__sub=function(a,b) return v3(a.X-b.X,a.Y-b.Y,a.Z-b.Z) end
V3m.__unm=function(a) return v3(-a.X,-a.Y,-a.Z) end
V3m.__mul=function(a,b) if type(a)=="number" then return v3(a*b.X,a*b.Y,a*b.Z) elseif type(b)=="number" then return v3(a.X*b,a.Y*b,a.Z*b) end return v3(a.X*b.X,a.Y*b.Y,a.Z*b.Z) end
V3m.__div=function(a,b) if type(b)=="number" then return v3(a.X/b,a.Y/b,a.Z/b) elseif type(a)=="number" then return v3(a/b.X,a/b.Y,a/b.Z) end return v3(a.X/b.X,a.Y/b.Y,a.Z/b.Z) end
local vm={}
function vm.Dot(a,b) return a.X*b.X+a.Y*b.Y+a.Z*b.Z end
function vm.Cross(a,b) return v3(a.Y*b.Z-a.Z*b.Y,a.Z*b.X-a.X*b.Z,a.X*b.Y-a.Y*b.X) end
function vm.Lerp(a,b,t) return v3(a.X+(b.X-a.X)*t,a.Y+(b.Y-a.Y)*t,a.Z+(b.Z-a.Z)*t) end
function vm.Min(a,b) return v3(math.min(a.X,b.X),math.min(a.Y,b.Y),math.min(a.Z,b.Z)) end
function vm.Max(a,b) return v3(math.max(a.X,b.X),math.max(a.Y,b.Y),math.max(a.Z,b.Z)) end
V3m.__index=function(a,k) if k=="Magnitude" then return sqrt(a.X^2+a.Y^2+a.Z^2) elseif k=="Unit" then local m=sqrt(a.X^2+a.Y^2+a.Z^2); return v3(a.X/m,a.Y/m,a.Z/m) end return vm[k] end
Vector3.zero,Vector3.one,Vector3.xAxis,Vector3.yAxis,Vector3.zAxis=v3(),v3(1,1,1),v3(1),v3(0,1),v3(0,0,1)
local function v2(x,y) return setmetatable({X=x or 0,Y=y or 0},V2m) end
Vector2={new=v2,zero=v2()}; V2m.__type="Vector2"; V2m.__index=function(a,k) if k=="Magnitude" then return sqrt(a.X^2+a.Y^2) end end; V2m.__add=function(a,b) return v2(a.X+b.X,a.Y+b.Y) end; V2m.__sub=function(a,b) return v2(a.X-b.X,a.Y-b.Y) end
-- CFrame: {x,y,z, r00..r22}
local function cfn(...) return setmetatable({...},CFm) end
CFm.__type="CFrame"
local function cfnew(a,b,c,...) if type(a)=="table" then return cfn(a.X,a.Y,a.Z,1,0,0,0,1,0,0,0,1) end if select("#",...)>0 then return cfn(a,b,c,...) end return cfn(a or 0,b or 0,c or 0,1,0,0,0,1,0,0,0,1) end
CFrame={new=cfnew,identity=cfnew()}
local function mulcc(a,b) return cfn(
 a[1]+a[4]*b[1]+a[5]*b[2]+a[6]*b[3], a[2]+a[7]*b[1]+a[8]*b[2]+a[9]*b[3], a[3]+a[10]*b[1]+a[11]*b[2]+a[12]*b[3],
 a[4]*b[4]+a[5]*b[7]+a[6]*b[10],a[4]*b[5]+a[5]*b[8]+a[6]*b[11],a[4]*b[6]+a[5]*b[9]+a[6]*b[12],
 a[7]*b[4]+a[8]*b[7]+a[9]*b[10],a[7]*b[5]+a[8]*b[8]+a[9]*b[11],a[7]*b[6]+a[8]*b[9]+a[9]*b[12],
 a[10]*b[4]+a[11]*b[7]+a[12]*b[10],a[10]*b[5]+a[11]*b[8]+a[12]*b[11],a[10]*b[6]+a[11]*b[9]+a[12]*b[12]) end
CFm.__mul=function(a,b) if getmetatable(b)==V3m then return v3(a[1]+a[4]*b.X+a[5]*b.Y+a[6]*b.Z,a[2]+a[7]*b.X+a[8]*b.Y+a[9]*b.Z,a[3]+a[10]*b.X+a[11]*b.Y+a[12]*b.Z) end return mulcc(a,b) end
CFm.__add=function(a,b) return cfn(a[1]+b.X,a[2]+b.Y,a[3]+b.Z,unpack(a,4)) end
CFm.__sub=function(a,b) return cfn(a[1]-b.X,a[2]-b.Y,a[3]-b.Z,unpack(a,4)) end
local cm={}
function cm.Inverse(a) local x,y,z=a[1],a[2],a[3]; return cfn(-(a[4]*x+a[7]*y+a[10]*z),-(a[5]*x+a[8]*y+a[11]*z),-(a[6]*x+a[9]*y+a[12]*z),a[4],a[7],a[10],a[5],a[8],a[11],a[6],a[9],a[12]) end
function cm.ToObjectSpace(a,b) return mulcc(cm.Inverse(a),b) end
function cm.ToWorldSpace(a,b) return mulcc(a,b) end
function cm.PointToObjectSpace(a,p) return cm.Inverse(a)*p end
function cm.PointToWorldSpace(a,p) return a*p end
function cm.VectorToWorldSpace(a,p) return v3(a[4]*p.X+a[5]*p.Y+a[6]*p.Z,a[7]*p.X+a[8]*p.Y+a[9]*p.Z,a[10]*p.X+a[11]*p.Y+a[12]*p.Z) end
function cm.ToEulerAnglesXYZ(a) return math.atan2(-a[9],a[12]),math.asin(math.clamp(a[6],-1,1)),math.atan2(-a[5],a[4]) end
local function quat(m) local t=m[4]+m[8]+m[12]; local w,x,y,z
 if t>0 then local s=sqrt(t+1)*2; w=.25*s;x=(m[11]-m[9])/s;y=(m[6]-m[10])/s;z=(m[7]-m[5])/s
 elseif m[4]>m[8] and m[4]>m[12] then local s=sqrt(1+m[4]-m[8]-m[12])*2; w=(m[11]-m[9])/s;x=.25*s;y=(m[5]+m[7])/s;z=(m[6]+m[10])/s
 elseif m[8]>m[12] then local s=sqrt(1+m[8]-m[4]-m[12])*2; w=(m[6]-m[10])/s;x=(m[5]+m[7])/s;y=.25*s;z=(m[9]+m[11])/s
 else local s=sqrt(1+m[12]-m[4]-m[8])*2; w=(m[7]-m[5])/s;x=(m[6]+m[10])/s;y=(m[9]+m[11])/s;z=.25*s end return w,x,y,z end
function cm.Lerp(a,b,t) local w,x,y,z=quat(a); local W,X,Y,Z=quat(b); local d=w*W+x*X+y*Y+z*Z; if d<0 then W,X,Y,Z,d=-W,-X,-Y,-Z,-d end; local p,q=1-t,t; if d<.9995 then local h=math.acos(d); p,q=sin((1-t)*h)/sin(h),sin(t*h)/sin(h) end
 w,x,y,z=w*p+W*q,x*p+X*q,y*p+Y*q,z*p+Z*q; local n=sqrt(w*w+x*x+y*y+z*z); w,x,y,z=w/n,x/n,y/n,z/n
 return cfn(a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t,a[3]+(b[3]-a[3])*t,1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)) end
CFm.__index=function(a,k) if k=="Position" or k=="p" then return v3(a[1],a[2],a[3]) elseif k=="X" then return a[1] elseif k=="Y" then return a[2] elseif k=="Z" then return a[3] elseif k=="Rotation" then return cfn(0,0,0,unpack(a,4)) elseif k=="LookVector" then return v3(-a[6],-a[9],-a[12]) elseif k=="RightVector" or k=="XVector" then return v3(a[4],a[7],a[10]) elseif k=="UpVector" or k=="YVector" then return v3(a[5],a[8],a[11]) elseif k=="ZVector" then return v3(a[6],a[9],a[12]) end return cm[k] end
local function rx(t) local c,s=cos(t),sin(t); return cfn(0,0,0,1,0,0,0,c,-s,0,s,c) end
local function ry(t) local c,s=cos(t),sin(t); return cfn(0,0,0,c,0,s,0,1,0,-s,0,c) end
local function rz(t) local c,s=cos(t),sin(t); return cfn(0,0,0,c,-s,0,s,c,0,0,0,1) end
function CFrame.Angles(x,y,z) return mulcc(mulcc(rx(x),ry(y)),rz(z)) end
function CFrame.fromEulerAnglesYXZ(x,y,z) return mulcc(mulcc(ry(y),rx(x)),rz(z)) end
function CFrame.fromMatrix(p,x,y,z) z=z or vm.Cross(x,y); return cfn(p.X,p.Y,p.Z,x.X,y.X,z.X,x.Y,y.Y,z.Y,x.Z,y.Z,z.Z) end
function CFrame.lookAt(p,q,u) local z=(p-q).Unit; local x=vm.Cross(u or v3(0,1,0),z); if x.Magnitude<1e-5 then x=v3(1,0,0) end x=x.Unit; return CFrame.fromMatrix(p,x,vm.Cross(z,x),z) end
-- Color3
local function c3(r,g,b) return setmetatable({R=r or 0,G=g or 0,B=b or 0},C3m) end
Color3={new=c3,fromRGB=function(r,g,b) return c3(r/255,g/255,b/255) end,fromHex=function(h) h=h:gsub("#",""); return c3(tonumber(h:sub(1,2),16)/255,tonumber(h:sub(3,4),16)/255,tonumber(h:sub(5,6),16)/255) end}
function Color3.fromHSV(h,s,v) local i=math.floor(h*6); local f=h*6-i; local p,q,t=v*(1-s),v*(1-f*s),v*(1-(1-f)*s); i=i%6; if i==0 then return c3(v,t,p) elseif i==1 then return c3(q,v,p) elseif i==2 then return c3(p,v,t) elseif i==3 then return c3(p,q,v) elseif i==4 then return c3(t,p,v) end return c3(v,p,q) end
C3m.__type="Color3"
C3m.__index={Lerp=function(a,b,t) return c3(a.R+(b.R-a.R)*t,a.G+(b.G-a.G)*t,a.B+(b.B-a.B)*t) end,ToHSV=function(a) local r,g,b=a.R,a.G,a.B; local mx,mn=math.max(r,g,b),math.min(r,g,b); local d=mx-mn; local h=0; if d>0 then if mx==r then h=((g-b)/d)%6 elseif mx==g then h=(b-r)/d+2 else h=(r-g)/d+4 end h=h/6 end return h,mx>0 and d/mx or 0,mx end,ToHex=function(a) return string.format("%02x%02x%02x",a.R*255,a.G*255,a.B*255) end}
typeof=function(x) local m=type(x)=="table" and getmetatable(x); if m and m.__type then return m.__type end return type(x) end
local function plain(n) return setmetatable({},{__index=function(_,k) return function(...) return {n,...} end end}) end
UDim,NumberRange,NumberSequence,ColorSequence,NumberSequenceKeypoint,Font,TweenInfo,Rect,Content,OverlapParams=plain"UDim",plain"NR",plain"NS",plain"CS",plain"NK",plain"Font",plain"TI",plain"Rect",plain"Content",plain"OP"
UDim2={new=function(a,b,c,d) return {sx=a,ox=b,sy=c,oy=d} end,fromScale=function(a,b) return {sx=a,ox=0,sy=b,oy=0} end,fromOffset=function(a,b) return {sx=0,ox=a,sy=0,oy=b} end}
RaycastParams={new=function() return {} end}
Random={new=function(s) s=(s or 1)%2147483647; if s==0 then s=1 end; local function n() s=(s*16807)%2147483647; return s/2147483647 end; return {NextNumber=function(_,a,b) a=a or 0;b=b or 1;return a+(b-a)*n() end,NextInteger=function(_,a,b) return math.floor(a+(b-a+1)*n()) end} end}
Enum=setmetatable({},{__index=function(t,k) local e=setmetatable({},{__index=function(q,n) local v=setmetatable({Name=n,Value=200,E=k},{__type="EnumItem"}); rawset(q,n,v); return v end}); rawset(t,k,e); return e end})
local CLOCK=0; os={clock=function() return CLOCK end,time=function() return CLOCK end}
warn=function(...) print("!!WARN",...) end
-- tasks
local Q={}
local function resume(co,...) local ok,e=coroutine.resume(co,...); if not ok then print("!!ERROR",e,debug.traceback(co)) end end
task={}
function task.wait(t) local co=coroutine.running(); table.insert(Q,{at=CLOCK+math.max(t or 0,.016),co=co}); return coroutine.yield() end
function task.spawn(f,...) local co=type(f)=="thread" and f or coroutine.create(f); resume(co,...); return co end
task.defer=task.spawn
function task.delay(t,f,...) local a,n={...},select("#",...); table.insert(Q,{at=CLOCK+t,co=coroutine.create(function() f(unpack(a,1,n)) end)}) end
local function pump() local i=1; local now={}; for k=#Q,1,-1 do if Q[k].at<=CLOCK then table.insert(now,1,Q[k]); table.remove(Q,k) end end; for _,q in ipairs(now) do resume(q.co,.016) end end
local function signal() local L={}; return {Connect=function(_,f) table.insert(L,f); return {Disconnect=function() for i,g in ipairs(L) do if g==f then table.remove(L,i) break end end end} end,Once=function(_,f) table.insert(L,f) end,Wait=function() return task.wait() end,Fire=function(_,...) for _,f in ipairs(table.clone(L)) do task.spawn(f,...) end end} end
-- Instances
local IS={Part={"BasePart","PVInstance"},CornerWedgePart={"BasePart"},MeshPart={"BasePart"},SpecialMesh={"DataModelMesh"},Motor6D={"JointInstance"},Weld={"JointInstance"},Frame={"GuiObject"},TextLabel={"GuiObject"},TextButton={"GuiObject"},ScreenGui={"LayerCollector"},Folder={},Model={"PVInstance"}}
local SIG={Triggered=1,Activated=1,OnClientEvent=1,Heartbeat=1,RenderStepped=1,PreRender=1,CharacterAdded=1,InputBegan=1,InputEnded=1,Destroying=1,ChildAdded=1,PlayerRemoving=1,PlayerAdded=1,MouseEnter=1,MouseLeave=1,MouseButton1Down=1,MouseButton1Up=1,Changed=1,DescendantAdded=1}
local IM={}; local M={}; IM.__type="Instance"
PARTS={}; local uid=0
local DEF={Part={Size=v3(4,1,2)}}
local function mk(cls) uid=uid+1; local self=setmetatable({_c=cls,_k={},_a={},_p={Name=cls},_id=uid},IM); local p=self._p
 if IS[cls] and IS[cls][1]=="BasePart" then p.Size=v3(1,1,1); p.CFrame=cfnew(); p.Transparency=0; p.LocalTransparencyModifier=0; p.Color=c3(.6,.6,.6); p.Anchored=false; rawset(self,"_j",{}); PARTS[self]=true elseif cls=="Weld" or cls=="Motor6D" then p.C0,p.C1,p.Transform=cfnew(),cfnew(),cfnew() elseif cls=="PointLight" then p.Enabled=true elseif cls=="ParticleEmitter" then p.Enabled=true end
 return self end
Instance={new=function(c,par) local i=mk(c); if par then i.Parent=par end; return i end}
local function link(j) local a,b=j._p.Part0,j._p.Part1; if a and b and not rawget(j,"_l") then rawset(j,"_l",true); if j._c=="WeldConstraint" then j._p.C0=cm.Inverse(a._p.CFrame)*b._p.CFrame; j._p.C1=cfnew() end; table.insert(a._j,{b,j,1}); table.insert(b._j,{a,j,-1}) end end
IM.__index=function(s,k) local p=rawget(s,"_p"); local v=p[k]; if v~=nil then return v end
 if M[k] then return M[k] end
 if SIG[k] then v=signal(); p[k]=v; return v end
 if k=="Position" then return p.CFrame and p.CFrame.Position end
 if k=="ClassName" then return s._c end
 for _,c in ipairs(s._k) do if c._p.Name==k then return c end end
 if k=="RootPart" then return s._p.Parent.HumanoidRootPart end
 return nil end
IM.__newindex=function(s,k,v) local p=s._p
 if k=="Parent" then local o=p.Parent; if o then for i,c in ipairs(o._k) do if c==s then table.remove(o._k,i) break end end end; p.Parent=v; if v then table.insert(v._k,s) end; return end
 if k=="Position" and p.CFrame then p.CFrame=cfn(v.X,v.Y,v.Z,unpack(p.CFrame,4)); return end
 p[k]=v
 if k=="Part0" or k=="Part1" then link(s) end
 if rawget(s,"_on") then s._on(k,v) end end
function M.IsA(s,c) if s._c==c or c=="Instance" then return true end for _,x in ipairs(IS[s._c] or {}) do if x==c then return true end end return false end
function M.GetChildren(s) return table.clone(s._k) end
function M.GetDescendants(s) local o={}; local function g(x) for _,c in ipairs(x._k) do table.insert(o,c); g(c) end end; g(s); return o end
function M.FindFirstChild(s,n) for _,c in ipairs(s._k) do if c._p.Name==n then return c end end end
function M.WaitForChild(s,n) local c=M.FindFirstChild(s,n); if not c then error("no child "..n.." in "..tostring(s._p.Name)) end return c end
function M.FindFirstChildOfClass(s,n) for _,c in ipairs(s._k) do if c._c==n then return c end end end
M.FindFirstChildWhichIsA=function(s,n) for _,c in ipairs(s._k) do if M.IsA(c,n) then return c end end end
function M.GetAttribute(s,k) return s._a[k] end
function M.SetAttribute(s,k,v) s._a[k]=v end
function M.GetAttributes(s) return s._a end
function M.GetAttributeChangedSignal() return signal() end
function M.GetPropertyChangedSignal() return signal() end
function M.Destroy(s) for _,c in ipairs(table.clone(s._k)) do M.Destroy(c) end; if s._c=="Weld" or s._c=="Motor6D" or s._c=="WeldConstraint" then for _,q in ipairs({s._p.Part0,s._p.Part1}) do if q and q._j then for i=#q._j,1,-1 do if q._j[i][2]==s then table.remove(q._j,i) end end end end end; PARTS[s]=nil; s.Parent=nil; rawset(s,"_dead",true) end
function M.ClearAllChildren(s) for _,c in ipairs(table.clone(s._k)) do M.Destroy(c) end end
function M.Clone(s) local map={}; local function cp(x) local i=mk(x._c); for k,v in pairs(x._p) do if k~="Parent" and not (type(v)=="table" and v.Connect) then i._p[k]=v end end; for k,v in pairs(x._a) do i._a[k]=v end; rawset(i,"_hs",rawget(x,"_hs")); map[x]=i; for _,c in ipairs(x._k) do cp(c).Parent=i end; return i end
 local r=cp(s); for o,i in pairs(map) do for _,k in ipairs({"Part0","Part1","PrimaryPart"}) do if i._p[k] and map[i._p[k]] then i._p[k]=map[i._p[k]] end end end
 for o,i in pairs(map) do if (i._c=="Weld" or i._c=="Motor6D") and i._p.Part0 then link(i) end end; if rawget(r,"_hs") then rawget(r,"_hs")(r) end; return r end
function M.PivotTo(s,cf) end
function M.GetPivot(s) return s._p.PrimaryPart and s._p.PrimaryPart.CFrame or cfnew() end
function M.BulkMoveTo(s,ps,cs) for i,p in ipairs(ps) do p._p.CFrame=cs[i] end end
function M.Raycast() end
function M.Play() end
function M.AddTag() end
M.RemoveTag=M.AddTag
local function sdir(sg) local L=SV_L(); local a=L.ClockTime/12*math.pi; local q=math.rad(23.5-L.GeographicLatitude); return v3(sg*sin(a)*cos(q),-sg*cos(a)*cos(q),-sg*sin(q)) end
function M.GetSunDirection() return sdir(1) end
function M.GetMoonDirection() return sdir(-1) end
M.Stop=M.Play; M.Connect=nil
EMITS={}
function M.Emit(s,n) table.insert(EMITS,{s,n}) end
function M.FireServer(s,k) print("!!SERVER",k) end
IM.__tostring=function(s) return s._p.Name end
-- services
game=mk"DataModel"; workspace=mk"Workspace"
local SV={}; for _,n in ipairs{"ReplicatedStorage","Players","RunService","Lighting","Debris","TweenService","UserInputService","CollectionService","AssetService","StarterGui"} do SV[n]=mk(n) end
M.GetService=function(_,n) return SV[n] end; SV_L=function() return SV.Lighting end; SV.Lighting._p.GeographicLatitude=14.3; SV.Lighting._p.ClockTime=8.5
local Run=SV.RunService; Run._p.Heartbeat={Wait=function() return task.wait() end,Connect=function() end}; Run._p.IsClient=function() return false end; Run._p.IsStudio=function() return true end
BOUND={}; Run._p.BindToRenderStep=function(_,n,_,f) BOUND[n]=f end; Run._p.UnbindFromRenderStep=function(_,n) BOUND[n]=nil end
SV.Debris._p.AddItem=function(_,i,t) task.delay(t,function() if not i._dead then i:Destroy() end end) end
SV.TweenService._p.Create=function(_,i,ti,g) return {Play=function() local d=ti[2] or 1; task.spawn(function() local a={}; for k in pairs(g) do a[k]=i._p[k] end; local t0=CLOCK; while CLOCK-t0<d and not i._dead do task.wait(); local u=math.min(1,(CLOCK-t0)/d); for k,v in pairs(g) do local o=a[k]; if type(o)=="number" then i._p[k]=o+(v-o)*u elseif typeof(o)=="Vector3" then i._p[k]=o:Lerp(v,u) end end end end) end} end
SV.UserInputService._p.TouchEnabled=TOUCH; SV.UserInputService._p.MouseEnabled=not TOUCH
SV.CollectionService._p.GetTagged=function() return {} end; SV.CollectionService._p.GetInstanceAddedSignal=function() return signal() end; SV.CollectionService._p.GetInstanceRemovedSignal=function() return signal() end
workspace._p.CurrentCamera=mk"Camera"; local cam=workspace._p.CurrentCamera; cam._p.CFrame,cam._p.ViewportSize,cam._p.FieldOfView=cfnew(0,10,0),v2(VW,VH),70
workspace._p.Terrain=mk"Terrain"; mk"Clouds".Parent=workspace._p.Terrain
for _,n in ipairs{"Atmosphere","Warm","Rays","Bloom"} do local i=mk(n); i.Parent=SV.Lighting end
local me=mk"Player"; SV.Players._p.LocalPlayer=me; local pg=mk"PlayerGui"; pg.Parent=me
for _,n in ipairs{"Event","Request"} do mk"RemoteEvent".Parent=SV.ReplicatedStorage; SV.ReplicatedStorage._k[#SV.ReplicatedStorage._k].Name=n end
local shared,assets=mk"Folder",mk"Folder"; shared.Name,assets.Name="Shared","Assets"; shared.Parent,assets.Parent=SV.ReplicatedStorage,SV.ReplicatedStorage; local client=mk"Folder"; client.Name="Client"
for _,n in ipairs{"Weapons","Hair"} do local f=mk"Folder"; f.Name=n; f.Parent=assets end
MODS={}; local loaded={}
function addmod(n,where,f) local i=mk"ModuleScript"; i.Name=n; i.Parent=where=="shared" and shared or client; MODS[i]=f end
require=function(i) if loaded[i]==nil then if not MODS[i] then error("require "..tostring(i)) end; loaded[i]=MODS[i](i) end return loaded[i] end
-- R15 rig
local RS15={HumanoidRootPart={2,2,1},LowerTorso={2,.4,1},UpperTorso={2,1.6,1},Head={1.2,1.2,1.2}}
for _,s in ipairs{"Left","Right"} do RS15[s.."UpperArm"]={1,1.169,1};RS15[s.."LowerArm"]={1,1.052,1};RS15[s.."Hand"]={1,.3,1};RS15[s.."UpperLeg"]={1,1.217,1};RS15[s.."LowerLeg"]={1,1.193,1};RS15[s.."Foot"]={1,.3,1} end
local JO={{"Root","HumanoidRootPart","LowerTorso",{0,-1,0},{0,-.2,0}},{"Waist","LowerTorso","UpperTorso",{0,.2,0},{0,-.8,0}},{"Neck","UpperTorso","Head",{0,.8,0},{0,-.6,0}}}
for _,q in ipairs{{"Left",-1},{"Right",1}} do local s,x=q[1],q[2]
 for _,j in ipairs{{"Shoulder","UpperTorso",s.."UpperArm",{x,.563,0},{-.5*x,.394,0}},{"Elbow",s.."UpperArm",s.."LowerArm",{0,-.334,0},{0,.259,0}},{"Wrist",s.."LowerArm",s.."Hand",{0,-.501,0},{0,.125,0}},{"Hip","LowerTorso",s.."UpperLeg",{.5*x,-.2,0},{0,.421,0}},{"Knee",s.."UpperLeg",s.."LowerLeg",{0,-.401,0},{0,.379,0}},{"Ankle",s.."LowerLeg",s.."Foot",{0,-.547,0},{0,.1,0}}} do table.insert(JO,{s..j[1],j[2],j[3],j[4],j[5]}) end end
local function rig()
 local m=mk"Model"; for n,s in pairs(RS15) do local p=mk(n=="HumanoidRootPart" and "Part" or "MeshPart"); p.Name=n; p.Size=v3(unpack(s)); p.Color=c3(.77,.55,.39); p.Parent=m; if n=='Head' then p.IsHead=true end; if n=="HumanoidRootPart" then p.Transparency=1 end end
 m.PrimaryPart=m.HumanoidRootPart
 for _,j in ipairs(JO) do local q=mk"Motor6D"; q.Name=j[1]; q.C0,q.C1=cfnew(unpack(j[4])),cfnew(unpack(j[5])); q.Part0,q.Part1=m[j[2]],m[j[3]]; q.Parent=m[j[3]] end
 local h=mk"Humanoid"; h.HipHeight=2; h.Health=100; h.Parent=m
 for _,n in ipairs{"BodyHeightScale","BodyWidthScale","BodyDepthScale","HeadScale"} do local v=mk"NumberValue"; v.Name=n; v.Value=1; v.Parent=h end
 local function hook(m) local h=M.FindFirstChildOfClass(m,"Humanoid"); local function fit() local H,Wd,D,Hd=h.BodyHeightScale.Value,h.BodyWidthScale.Value,h.BodyDepthScale.Value,h.HeadScale.Value
   for n,s in pairs(RS15) do local p=m[n]; p.Size=n=="Head" and v3(s[1]*Hd,s[2]*Hd,s[3]*Hd) or v3(s[1]*Wd,s[2]*H,s[3]*D) end
   for _,j in ipairs(JO) do local q=m[j[3]][j[1]]; q.C0=cfnew(j[4][1]*Wd,j[4][2]*H,j[4][3]); q.C1=j[1]=="Neck" and cfnew(0,-.6*Hd,0) or cfnew(j[5][1]*Wd,j[5][2]*H,j[5][3]) end
   h.HipHeight=3*H-m.HumanoidRootPart.Size.Y/2 end
  for _,v in ipairs(h._k) do rawset(v,"_on",function(k) if k=="Value" then fit() end end) end end
 rawset(m,"_hs",hook); hook(m); return m end
SV.Players._p.CreateHumanoidModelFromDescription=function() return rig() end
SV.Players._p.GetPlayers=function() return {me} end
function asset(name,rigname,rows,joints) local m=mk"Model"; m.Name=name; m:SetAttribute("Rig",rigname); for _,r in ipairs(rows) do local p=mk"Part"; p.Name=r[1]; if r[2]=="c" then p.Shape=Enum.PartType.Cylinder elseif r[2]=="e" then local s=mk"SpecialMesh"; s.MeshType=Enum.MeshType.Sphere; s.Parent=p elseif r[2]=="w" then p.Shape=Enum.PartType.Wedge end
  p.Size=v3(r[3],r[4],r[5]); p.CFrame=cfnew(unpack(r[6])); p.Color=Color3.fromHex(r[7]); if r[8] then p:SetAttribute("J",r[8]) end; p.Parent=m; if r[1]=="Body" and not m.PrimaryPart then m.PrimaryPart=p end end; m.Parent=assets end
