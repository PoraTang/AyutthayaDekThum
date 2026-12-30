-- ชิ้นส่วนจาก FoeArt: สร้างก้อน และ "กระดูก" (จุดยึดที่ขยับทั้งกลุ่ม) ใช้ร่วมกันระหว่างกองโจรกับผี
local F = {}
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local TURN = CFrame.Angles(0, 0, 0)
function F.prim(r)
	local p = Instance.new("Part")
	p.Size, p.Color, p.Material, p.TopSurface, p.BottomSurface = V3(math.max(r[6], 0.05), math.max(r[7], 0.05), math.max(r[8], 0.05)), Color3.fromHex(r[12]), r[13] and Enum.Material.Neon or Enum.Material.SmoothPlastic, 0, 0
	if r[2] == "C" then p.Shape = Enum.PartType.Cylinder elseif r[2] == "W" then p.Shape = Enum.PartType.Wedge
	elseif r[2] == "E" then local m = Instance.new("SpecialMesh"); m.MeshType, m.Parent = Enum.MeshType.Sphere, p end
	p.CanCollide, p.CanTouch, p.CanQuery, p.Massless, p.CastShadow = false, false, false, true, not r[13]
	return p, CF(r[3], r[4], r[5]) * CFrame.Angles(rad(r[9]), rad(r[10]), rad(r[11])) * TURN
end
function F.bone(parent, name)
	local b = Instance.new("Part"); b.Name, b.Size, b.Transparency, b.Anchored, b.CanCollide, b.CanTouch, b.CanQuery, b.CastShadow = name, V3(0.1, 0.1, 0.1), 1, true, false, false, false, false
	b.CFrame = CF(0, -400, 0); b.Parent = parent; return b
end
function F.add(bone, r, s)
	local p, cf = F.prim(r); if s then p.Size = p.Size * s; cf = CF(cf.Position * s) * cf.Rotation end; p.CFrame = bone.CFrame * cf
	local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = bone, p, cf, p
	p.Parent = bone; return p
end
-- หน้าตาคนจาก FoeArt / FolkArt: ชุดพื้นว่าง ๆ แล้ววางทุกชิ้นตามแบบ (รวมทั้งหน้า ผม หนวด)
local W = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Wardrobe"))
local LOOSE = { HeldR = true, HeldL = true, CarryR = true, CarryL = true, Side = true }
function F.look(a, skip)
	local l = table.clone(W.default)
	for k, v in pairs({ skin = a.skin, w = a.w, h = a.h, hd = a.hd, d = math.min(a.w, 1), hair = "bald", beard = "none", shirt = "none", pant = "none", sash = "none", acc = {} }) do l[k] = v end
	return { look = l, art = a, extra = function(k)
		if a.top then
			local c, s2 = Color3.fromHex(a.top), Color3.fromHex(a.sc or a.top); k.shell("UpperTorso", { 1.04, 1.01, 1.07 }, c)
			for _, s in ipairs({ "Left", "Right" }) do if a.sl > 0 then k.shell(s .. "UpperArm", { 1.09, 1.02, 1.09 }, s2) end; if a.sl > 1 then k.shell(s .. "LowerArm", { 1.09, 0.96, 1.09 }, s2, { 0, 0.03, 0 }) end end
		end
		for _, r in ipairs(a.p) do if not LOOSE[r[1]] and not (skip and skip[r[1]]) then k.raw(r) end end
	end }
end
-- แขนเรียวตามแบบ (หุ่นปกติแขนหนาเท่าขา)  g = ตัวใหญ่กี่เท่า
function F.slim(m, g)
	g = g or 1
	for side, q in pairs({ Left = -1, Right = 1 }) do
		for _, n in ipairs({ "UpperArm", "LowerArm", "Hand" }) do local p = m:FindFirstChild(side .. n); if p then p.Size = V3(math.min(p.Size.X, 0.88 * g), p.Size.Y, math.min(p.Size.Z, 0.9 * g)) end end
		local up = m:FindFirstChild(side .. "UpperArm"); local j = up and up:FindFirstChild(side .. "Shoulder")
		if j and j:IsA("Motor6D") then j.C1 = CF(q * 0.07 * g, 0, 0) * j.C1 elseif j and j:IsA("AnimationConstraint") then j.Attachment1.CFrame = CF(q * 0.07 * g, 0, 0) * j.Attachment1.CFrame end -- เลื่อนเข้าชิดลำตัว ไม่ให้มีร่อง
	end
end
-- ซ่อนหน้ามาตรฐาน (แบบมีหน้าของตัวเอง) และใส่สีรองเท้า
function F.finish(m, a)
	local f = m.LookParts:FindFirstChild("Face"); if f and not a.keepFace then f:Destroy() end
	if a.gown then for _, s in ipairs({ "Left", "Right" }) do -- ผ้าซิ่นและครุยยาวปิดขา ขาข้างในจึงต้องไม่ทะลุออกมา
		local up, lo = m:FindFirstChild(s .. "UpperLeg"), m:FindFirstChild(s .. "LowerLeg"); if up then up.Transparency = 1 end; if lo then lo.Size = lo.Size * V3(0.62, 1, 0.62) end
	end end
	if a.pel then m.LowerTorso.Color = Color3.fromHex(a.pel) end
	if a.shoe then for _, s in ipairs({ "LeftFoot", "RightFoot" }) do local p = m:FindFirstChild(s); if p then p.Color = Color3.fromHex(a.shoe) end end end
end
function F.rows(a, name) local o = {}; for _, r in ipairs(a.p) do if r[1] == name then table.insert(o, r) end end; return #o > 0 and o or nil end
return F
