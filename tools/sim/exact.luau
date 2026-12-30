local Shared=shared; local B=require(client.Bodies); local PT=require(client.FoeParts); local PO=require(client.Poses)
local A={}; for _,n in ipairs{"IntroArt","SitaArt","MonkeyArt"} do for k,v in pairs(require(shared[n])) do A[k]=v end end
local J={"Waist","Neck","RightShoulder","RightElbow","RightWrist","LeftShoulder","LeftElbow","LeftWrist","Root","RightHip","RightKnee","RightAnkle","LeftHip","LeftKnee","LeftAnkle"}
local hx=function(c) return string.format("%02X%02X%02X",math.round(c.R*255),math.round(c.G*255),math.round(c.B*255)) end
for _,q in ipairs(JOBS) do local id,g,key,face=unpack(q)
 local a=A[id]; local spec=PT.look(a); spec.grow=g
 if face then spec.face=table.clone(LOOKME); spec.face.skin=face end
 local u; task.spawn(function() u=B.build(spec) end)
 local k=PT.stand(a,0); if key then k=key end
 u.root.CFrame=CFrame.new(0,-u.c.floor,0)
 local out,w=PO.solve(u.c,k,{grip=.5,legs=true}); for _,n in ipairs(J) do if out[n] then u.r.j[n].Transform=out[n] end end
 -- โลก
 local W={}; local st={u.root}; W[u.root]=u.root.CFrame
 local function run() while #st>0 do local p=table.remove(st); for _,e in ipairs(p._j) do local o,j,d=e[1],e[2],e[3]; if not W[o] then local T=j.Transform or CFrame.new(); W[o]=d==1 and W[p]*j.C0*T*j.C1:Inverse() or W[p]*j.C1*T:Inverse()*j.C0:Inverse(); table.insert(st,o) end end end end
 run(); for _,l in ipairs(u.loose) do W[l.b]=CFrame.new((W[l.hand]*l.at).Position); table.insert(st,l.b) end; run()
 print("@"..id.."|"..tostring(g).."|"..(q[5] or "stand"))
 local GR=CFrame.new(0,-.15,0); print("H|"..table.concat({unpack(W[u.m.RightHand]*GR)},","))
 for p,cf in pairs(W) do if (p.Transparency or 0)<.5 and p.Parent~=nil then local s=p:FindFirstChildOfClass("SpecialMesh"); print((s and (s.MeshType.Name=="Head" and "h" or "e")) or (p.Shape and ({Cylinder="c",Wedge="w"})[p.Shape.Name]) or "b", table.concat({p.Size.X,p.Size.Y,p.Size.Z},","), table.concat({unpack(cf)},","), hx(p.Color), p.Name, p.Material and p.Material.Name=="Neon" and 1 or 0) end end
 u.m:Destroy()
end
