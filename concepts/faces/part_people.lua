local GRIP=CFrame.new(0,-0.15,0)
local function arm(m,id)
	local set=game.ReplicatedStorage.Assets.Weapons:FindFirstChild(id) if not set then print("NO WEAPON",id) return end
	for name,h in {Main="RightHand",Off="LeftHand"} do local g=set:FindFirstChild(name) if g then for _,s in g:GetDescendants() do if s:IsA("BasePart") then local c=s:Clone() c.Anchored=false c.CanCollide=false c.CFrame=m[h].CFrame*GRIP*s.CFrame local w=Instance.new("Weld") w.Part0,w.Part1,w.C0,w.Parent=m[h],c,GRIP*s.CFrame,c c.Parent=m.LookParts end end end end
end
local function bend(m,n,x,z) for _,j in m:GetDescendants() do if j:IsA("Motor6D") and j.Name==n then j.C0=j.C0*CFrame.Angles(math.rad(x),0,math.rad(z or 0)) end end end
local L={
{"sharp",{skin="B07850",h=1.08,w=1.04,hair="slick",beard="thin",shirt="soldier",shirtC="7A1F1C",shirtC2="E0A43A",pant="royal",pantC="24405F",pantC2="E0A43A",sash="front",sashC="E0A43A",sashC2="7A1F1C",acc={"bracer"}},"iron_sword"},
{"scar",{skin="976040",h=1.12,w=1.16,hair="undercut",beard="stub",shirt="leather",shirtC="4A4A52",shirtC2="8A5A36",pant="long",pantC="25211F",pantC2="8A5A36",sash="leather",acc={"fang","bracer","cape"}},"twin"},
{"calm",{skin="E9BE98",h=1.08,hair="knot",beard="none",shirt="noble",shirtC="F1E6CE",shirtC2="E0A43A",pant="chonggold",pantC="2C7A6B",pantC2="E0A43A",sash="gold",sashC="B23428",acc={"chain","bangle"}},"gold_sword"},
{"cheer",{skin="C68E63",h=0.96,hair="messy",hairC="33211A",hairC2="573524",shirt="tank",shirtC="6E7F3A",shirtC2="F0D27A",pant="knee",pantC="5C2A20",pantC2="E0A43A",sash="rope",acc={"armband"}},"spear"},
{"sly",{skin="C68E63",h=1.04,w=0.94,hair="curtain",hairC="33211A",hairC2="573524",beard="chin",shirt="vestdrape",shirtC="6B3A63",shirtC2="E0A43A",pant="chong",pantC="25211F",sash="long",sashC="2C7A6B",sashC2="E0A43A",acc={"earring","beads"}},"twin_pistols"},
{"fierce",{skin="7C4C32",h=1.16,w=1.24,hair="mohawk",shirt="none",pant="wrap",pantC="7A1F1C",pantC2="E0A43A",sash="two",sashC="25211F",sashC2="E0A43A",acc={"takrut","armband","bangle"}},"glaive"},
}
local LIMB={RightShoulder={"RightUpperArm","RightLowerArm","RightHand"},RightElbow={"RightLowerArm","RightHand"},RightWrist={"RightHand"},LeftShoulder={"LeftUpperArm","LeftLowerArm","LeftHand"},LeftElbow={"LeftLowerArm","LeftHand"},LeftWrist={"LeftHand"},RightHip={"RightUpperLeg","RightLowerLeg","RightFoot"},LeftHip={"LeftUpperLeg","LeftLowerLeg","LeftFoot"},Neck={"Head"}}
local function freeze(m)
	local up,own={},{} for _,w in m:GetDescendants() do if (w:IsA("Weld") or w:IsA("WeldConstraint")) and w.Part1 and w.Part0 then up[w.Part1]=w.Part0 end end
	for _,p in m:GetDescendants() do if p:IsA("BasePart") then local h,n=p,0 while h.Parent~=m and up[h] and n<8 do h=up[h] n+=1 end own[p]=h.Name end end
	for p in own do p.Anchored=true end
	for _,w in m:GetDescendants() do if w:IsA("JointInstance") or w:IsA("WeldConstraint") or w:IsA("Constraint") then w:Destroy() end end
	return own
end
local function turn(m,own,j,x,y,z)
	local set={} for _,n in LIMB[j] do set[n]=true end local first=m[LIMB[j][1]] local at=first:FindFirstChild(j.."RigAttachment")
	local pv=CFrame.new(at.WorldPosition)*first.CFrame.Rotation local d=pv*CFrame.Angles(0,math.rad(y),0)*CFrame.Angles(math.rad(x),0,math.rad(z))*pv:Inverse()
	for p,n in own do if set[n] then p.CFrame=d*p.CFrame end end
end
local POSE={ -- ไหล่ขวา x,z ศอกขวา | ไหล่ซ้าย x,z ศอกซ้าย | ขาขวา ขาซ้าย | ข้อมือ
	iron_sword={24,14,72,-10,-12,24,-10,10,0}, twin={26,18,58,40,-20,62,-14,14,0}, gold_sword={8,8,84,4,-8,20,-4,6,8},
	spear={22,16,66,-6,-14,24,-6,10,2}, twin_pistols={28,14,96,20,-14,62,-8,10,-8}, glaive={30,18,60,-4,-18,34,-14,12,0} }
local cols={Color3.fromRGB(120,150,160),Color3.fromRGB(172,140,104),Color3.fromRGB(110,132,104)}
for i,v in L do local ok,e=pcall(function()
	local m=person(i,v[2],v[1],i*60,0,-28) arm(m,v[3]) task.wait() local q,o=POSE[v[3]],freeze(m)
	turn(m,o,"RightShoulder",q[1],0,q[2]) turn(m,o,"RightElbow",q[3],0,0) turn(m,o,"LeftShoulder",q[4],0,q[5]) turn(m,o,"LeftElbow",q[6],0,0) turn(m,o,"RightHip",q[7],0,3) turn(m,o,"LeftHip",q[8],0,-3) turn(m,o,"RightWrist",q[9],0,0) turn(m,o,"Neck",0,10,0)
	if v[3]=="twin_pistols" then turn(m,o,"LeftWrist",-50,0,0) end
	H[i]=m.HumanoidRootPart.Position
end) if not ok then print("BAD",v[1],e) end wall(i*60,60,cols[i%3+1]) end
local c=workspace.CurrentCamera game.Lighting.ClockTime=9.2
local function look(i) local h=H[i] c.FieldOfView=25 c.CFrame=CFrame.lookAt(V(h.X+1.2,5.4,-24),V(h.X-.5,5,0)) c.Focus=CFrame.new(h) end
look(1) task.wait(5)
for i,v in L do if H[i] then look(i) task.wait(1.4) print("SHOT p_"..v[1].." "..DateTime.now().UnixTimestampMillis) task.wait(2) end end
