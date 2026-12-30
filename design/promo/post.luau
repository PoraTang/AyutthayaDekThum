local function fmt(c) return string.format("%.3f,%.3f,%.3f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f",unpack(c)) end
local TYPE={Cylinder="c",Wedge="w"}
local function kind(p) if p._p.IsHead then return "H" end; local s=M.FindFirstChildOfClass(p,"SpecialMesh"); if s then return s.MeshType.Name=="Head" and "h" or "e" end; if p._c=="CornerWedgePart" then return "k" end; return TYPE[p._p.Shape and p._p.Shape.Name or ""] or "b" end
local function hx(c) return string.format("%02X%02X%02X",math.clamp(c.R*255,0,255)//1,math.clamp(c.G*255,0,255)//1,math.clamp(c.B*255,0,255)//1) end
local G={} -- part -> group root
local function solve() local W={}; local st={}; for p in pairs(PARTS) do if p._p.Anchored then W[p]=p._p.CFrame; G[p]=p; table.insert(st,p) end end
 while #st>0 do local p=table.remove(st); local c=W[p]; for _,e in ipairs(p._j) do local q,j,d=e[1],e[2],e[3]; if not W[q] then local jp=j._p; local T=jp.Transform or cfnew(); W[q]=d==1 and mulcc(mulcc(mulcc(c,jp.C0),T),cm.Inverse(jp.C1)) or mulcc(mulcc(mulcc(c,jp.C1),cm.Inverse(T)),cm.Inverse(jp.C0)); G[q]=j._c=="Weld" and G[p] or q; table.insert(st,q) end end end; return W end
local S=SHOT[SID]; local X={}; local done,err
task.spawn(function() local ok,e=pcall(function() A.open(); S.set(X) end); err=e; done=true; if not ok then print("!!ERR",e) end end)
local n=0; while not done and n<9000 do CLOCK=CLOCK+.016; pump(); n=n+1 end
local BODY={"LowerTorso","UpperTorso","Head","LeftUpperArm","LeftLowerArm","LeftHand","RightUpperArm","RightLowerArm","RightHand","LeftUpperLeg","LeftLowerLeg","LeftFoot","RightUpperLeg","RightLowerLeg","RightFoot"}
local heroPart={}; local keep={}
for p in pairs(PARTS) do local q=p; while q and q~=X.h.m do q=q._p.Parent end; if q then heroPart[p]=true end end
for _,p in ipairs(X.h.m.Held:GetDescendants()) do keep[p]=true end
local inW={}; for _,p in ipairs(workspace:GetDescendants()) do inW[p]=true end
local gid,ng,np,seen={},0,0,{}
local SUB=2 -- เฟรมย่อยสำหรับคำนวณท่าให้ลื่น
local w,t=0,0; local function run(d) local r=S.rate and S.rate(t) or 1; w=w+d*r; t=t+d; S.go(X,S.rate and w or t,d*r) end
for i=1,(PRE or 20) do CLOCK=CLOCK+.016; pump() end; S.go(X,0,1/48)
local N=math.floor(S.dur*24+.5)
for f=0,N do local W=solve(); local o={}; local used={}
 for p,c in pairs(W) do local pr=p._p; if (pr.Transparency or 0)<.95 and (pr.LocalTransparencyModifier or 0)<.5 and c[1]<3000 and c[2]>-100 and c[2]<900 and (not heroPart[p] or keep[p]) and p~=X.f and inW[p] then
  local g=G[p]; if not gid[g] then ng=ng+1; gid[g]=ng end; if not used[g] then used[g]=true end
  if not seen[p] then seen[p]=true; print("P|"..gid[g].."|"..kind(p).."|"..string.format("%.3f,%.3f,%.3f",pr.Size.X,pr.Size.Y,pr.Size.Z).."|"..hx(pr.Color).."|"..((pr.Material and pr.Material.Name=="Neon") and 1 or 0).."|"..(keep[p] and 1 or 0).."|"..fmt(mulcc(cm.Inverse(W[g]),c))) end end end
 for g in pairs(used) do table.insert(o,gid[g]..":"..fmt(W[g])) end
 local v={}; for _,b in ipairs(BODY) do local p=X.h.m:FindFirstChild(b); v[#v+1]=fmt(W[p]) end
 print("F|"..f.."|"..table.concat(v,";").."|"..table.concat(o," ")); if f<N then run(1/48); run(1/48); CLOCK=CLOCK+1/24 end end
local z={}; for _,b in ipairs(BODY) do local p=X.h.m:FindFirstChild(b); z[#z+1]=string.format("%s=%.3f,%.3f,%.3f",b,p._p.Size.X,p._p.Size.Y,p._p.Size.Z) end; print("B|"..table.concat(z,";"))
print("!!OK",SID,N,ng)
