local Shared=game.ReplicatedStorage.Shared local Look,W,F=require(Shared.Look),require(Shared.Wardrobe),require(Shared.Faces)
local V=Vector3.new
H={}
local function person(i,look,face,x,z,turn)
	look=W.clean(look) local d=Look.desc(look) d.HeightScale,d.WidthScale,d.DepthScale,d.HeadScale=look.h,look.w,1+(look.w-1)*(look.w>1 and 1.4 or 1),look.hd
	local m=game.Players:CreateHumanoidModelFromDescription(d,Enum.HumanoidRigType.R15) m.Name="P"..i m.HumanoidRootPart.Anchored=true
	for _,s in m:GetDescendants() do if s:IsA("LuaSourceContainer") then s:Destroy() end end
	m.Parent=workspace m:PivotTo(CFrame.new(x,20,z)*CFrame.Angles(0,math.rad(turn or 0),0)) task.wait()
	Look.apply(m,look,true) F.wear(m,look,face,Look)
	local cf,sz=m:GetBoundingBox() local low=1e9 for _,p in m:GetChildren() do if p:IsA("BasePart") and p.Name:find("Foot") then low=math.min(low,p.Position.Y-p.Size.Y/2) end end
	m:PivotTo(m:GetPivot()-V(0,low,0)) m.Humanoid.DisplayDistanceType=Enum.HumanoidDisplayDistanceType.None H[i]=m.Head.Position
	return m
end
local function wall(x,w,c) local p=Instance.new("Part") p.Anchored=true p.Size=V(w,60,1) p.Position=V(x,20,7) p.Color=c p.Material=Enum.Material.SmoothPlastic p.CastShadow=false p.Parent=workspace local f=p:Clone() f.Size=V(w,1,60) f.Position=V(x,-0.5,-10) f.Parent=workspace end
