-- ชิ้นส่วนจาก FoeArt: สร้างก้อน และ "กระดูก" (จุดยึดที่ขยับทั้งกลุ่ม) ใช้ร่วมกันระหว่างกองโจรกับผี
local F = {}
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local TURN = CFrame.Angles(0, 0, 0)
function F.prim(r)
	local p = Instance.new("Part")
	p.Size, p.Color, p.Material, p.TopSurface, p.BottomSurface = V3(math.max(r[6], 0.01), math.max(r[7], 0.01), math.max(r[8], 0.01)), Color3.fromHex(r[12]), r[13] and Enum.Material.Neon or Enum.Material.SmoothPlastic, 0, 0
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
	if a.exact then return { art = a, look = { h = 1, w = a.w, hd = a.hd, skin = a.skin } } end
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
-- หุ่นที่เป็นแบบทั้งตัว (a.exact จาก tools/exact.py): กระดูกมองไม่เห็นวางตามข้อต่อของแบบ แล้วเกาะก้อนของแบบทุกก้อน ไม่มีเนื้อหุ่น Roblox เลย
-- g = ตัวใหญ่กี่เท่า, head = ใช้หัวของผู้เล่น (MeshPart) แทนกระดูกหัว
function F.rig(a, g, head)
	g = g or 1
	local m = Instance.new("Model"); m.Name = "Person"
	local function part(name, x, y, z)
		local p = Instance.new("Part"); p.Name, p.Size, p.Transparency, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow, p.Massless = name, V3(x, y, z) * g, 1, false, false, false, false, true
		p.CFrame = CF(0, -400, 0); p.Parent = m; return p
	end
	local root = part("HumanoidRootPart", 2, 2, 1); root.Anchored = true; m.PrimaryPart = root
	if head then head.Name, head.Size, head.Parent = "Head", V3(1.2, 1.2, 1.2) * g, m else part("Head", 1.2 * a.hd, 1.2 * a.hd, 1.2 * a.hd) end
	part("UpperTorso", 2 * a.w, 1.6, 1); part("LowerTorso", 2 * a.w, 0.4, 1)
	local r = { j = {}, char = m, root = root, hum = { HipHeight = 2 * g } } -- พื้นอยู่ต่ำกว่ากลางตัว 3
	local function join(name, from, to, c0, c1)
		local j = Instance.new("Motor6D"); j.Name, j.Part0, j.Part1, j.C0, j.C1 = name, m[from], m[to], CF(c0 * g), CF(c1 or Vector3.zero); j.Parent = m[to]; r.j[name] = j
	end
	join("Root", "HumanoidRootPart", "LowerTorso", V3(0, -1, 0), V3(0, -0.2, 0) * g); join("Waist", "LowerTorso", "UpperTorso", V3(0, 0.2, 0), V3(0, -0.8, 0) * g); join("Neck", "UpperTorso", "Head", V3(0, 0.8, 0), head and V3(0, -0.6, 0) * g or nil)
	for side, q in pairs({ Right = 1, Left = -1 }) do
		part(side .. "UpperArm", 0.8, 0.85, 0.8); part(side .. "LowerArm", 0.8, 0.85, 0.8); part(side .. "Hand", 0.7, 0.3, 0.7); part(side .. "UpperLeg", 1, 0.95, 1); part(side .. "LowerLeg", 1, 0.95, 1); part(side .. "Foot", 0.9, 0.3, 1.2)
		join(side .. "Shoulder", "UpperTorso", side .. "UpperArm", V3(q * (a.w + 0.42), 0.35, 0)); join(side .. "Elbow", side .. "UpperArm", side .. "LowerArm", V3(0, -0.85, 0)); join(side .. "Wrist", side .. "LowerArm", side .. "Hand", V3(0, -1.05, 0), V3(0, -0.15, 0)) -- ข้อมือหมุนที่จุดจับของพอดี
		join(side .. "Hip", "LowerTorso", side .. "UpperLeg", V3(q * 0.5, -0.15, 0)); join(side .. "Knee", side .. "UpperLeg", side .. "LowerLeg", V3(0, -0.95, 0)); join(side .. "Ankle", side .. "LowerLeg", side .. "Foot", V3(0, -0.95, 0), V3(0, 0.07, 0) * g)
	end
	return m, r
end
function F.weld(host, r, g, at, skin, parent)
	local col = r[12]
	if col:sub(1, 1) == "S" then r = table.clone(r); r[12] = "FFFFFF" end
	local p, cf = F.prim(r); p.Size = p.Size * g; cf = (at or CFrame.identity) * CF(cf.Position * g) * cf.Rotation
	if col:sub(1, 1) == "S" then local c, k = Color3.fromHex(skin), tonumber(col:sub(2)); p.Color = Color3.new(math.min(1, c.R * k), math.min(1, c.G * k), math.min(1, c.B * k)) end -- ผิวของผู้เล่น คูณความเข้มตามแบบ
	p.CFrame = host.CFrame * cf; local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = host, p, cf, p; p.Parent = parent; return p
end
-- ค่าวัดของหุ่นแบบ ให้ Poses.lua คำนวณแขนขาตามสูตรเดียวกับแบบ
function F.fit(c, a, g) c.exact, c.arm, c.out, c.reach, c.slip = { Right = a.pose.R.pole, Left = a.pose.L.pole }, g, a.w - 1, 0.998, 0.12 * g end
-- ท่ายืนของแบบ (หายใจเบา ๆ)
function F.stand(a, t)
	local s, p = math.sin(t * 1.7), a.pose; local R, L = p.R, p.L
	local k = { raw = true, body = { 0, 0.6 * s, 0 }, hip = { 0, 0, 0, 0 }, feet = { l = { p.l[1], p.l[2] }, r = { p.r[1], p.r[2] } } }
	if R.aim then k.r, k.b = { R.at[1], R.at[2], R.at[3] }, { R.aim[1], R.aim[2], R.aim[3] } else k.right = { R.at[1], R.at[2], R.at[3] } end
	if L.aim then k.off = { { L.at[1], L.at[2], L.at[3] }, { L.aim[1], L.aim[2], L.aim[3] } } else k.left = { L.at[1], L.at[2], L.at[3] } end
	return k
end
function F.rows(a, name) local o = {}; for _, r in ipairs(a.p) do if r[1] == name then table.insert(o, r) end end; return #o > 0 and o or nil end
return F
