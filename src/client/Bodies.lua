-- ปั้นตัวละครแบบเดียวกับผู้เล่นให้ชาวเมืองและกองโจร (เฉพาะฝั่งเครื่องผู้เล่น ไม่หนักเซิร์ฟเวอร์)
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Look = require(RS:WaitForChild("Shared"):WaitForChild("Look"))
local Folk = require(script.Parent:WaitForChild("Folk"))
local P = require(script.Parent:WaitForChild("Poses"))
local Weapons = RS:WaitForChild("Assets"):WaitForChild("Weapons")
local V3, CF = Vector3.new, CFrame.new
local Parts = require(script.Parent:WaitForChild("FoeParts"))
local GRIP = CF(0, -0.15, 0)
local folder = Instance.new("Folder"); folder.Name = "People"; folder.Parent = workspace
local store = CF(0, -400, 0) -- ที่พักหุ่นระหว่างปรับขนาด

---------------- สร้างตัว ----------------
local blank
local function base()
	if not blank then
		local ok, m = pcall(Players.CreateHumanoidModelFromDescription, Players, Look.desc(Folk.list.market.look), Enum.HumanoidRigType.R15)
		if not ok then return end
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("LuaSourceContainer") or d:IsA("Sound") then d:Destroy()
			elseif d:IsA("BasePart") then d.CanCollide, d.CanTouch, d.CanQuery = false, false, false end
		end
		local h = m:FindFirstChildOfClass("Humanoid"); h.DisplayDistanceType, h.EvaluateStateMachine = Enum.HumanoidDisplayDistanceType.None, false
		m.HumanoidRootPart.Anchored = true
		blank = m
	end
	return blank:Clone()
end
local function put(hand, at, parent)
	return function(size, cf, color, o)
		local p = Instance.new("Part"); p.Size, p.Color, p.Material, p.TopSurface, p.BottomSurface = size, color, Enum.Material.SmoothPlastic, 0, 0
		for k, v in pairs(o or {}) do p[k] = v end
		p.CanCollide, p.CanTouch, p.CanQuery, p.Massless = false, false, false, true
		p.CFrame = hand.CFrame * at * cf
		local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = hand, p, at * cf, p
		p.Parent = parent
		return p
	end
end
local function give(m, side, name, parent)
	local hand = m:FindFirstChild(side .. "Hand"); local add = hand and put(hand, GRIP, parent)
	local fn = Folk.items[name]
	if not (add and fn) then return end
	local l = fn(add)
	if l then local p = add(V3(0.05, 0.05, 0.05), CF(0, l[5] or 0, l[4] or 0), l[1], { Transparency = 1 }); local q = Instance.new("PointLight"); q.Color, q.Range, q.Brightness, q.Parent = l[1], l[2], l[3], p end
end
local function arm(m, id, parent)
	local set, hand = Weapons:FindFirstChild(id), m:FindFirstChild("RightHand")
	if not (set and hand and set:FindFirstChild("Main")) then return end
	for _, s in ipairs(set.Main:GetDescendants()) do
		if s:IsA("BasePart") then
			local c = s:Clone(); c.Anchored, c.CanCollide, c.CanTouch, c.CanQuery, c.Massless = false, false, false, false, true
			c.CFrame = hand.CFrame * GRIP * s.CFrame
			local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = hand, c, GRIP * s.CFrame, c
			c.Parent = parent
		end
	end
end
-- ตัวที่เป็นแบบทั้งตัว: สร้างจากก้อนของแบบล้วน ๆ (spec.face = หน้า ผม หนวดของผู้เล่น)
local function exact(spec)
	local a, g, head = spec.art, spec.grow or 1, nil
	if spec.face then local b = base(); if not b then return end; head = b.Head; for _, d in ipairs(head:GetChildren()) do if not d:IsA("DataModelMesh") then d:Destroy() end end; head.Parent = nil; b:Destroy(); head.Anchored = false end
	local m, r = Parts.rig(a, g, head)
	if spec.face then head.Color = Color3.fromHex(spec.face.skin); Look.wear(m, spec.face) else local f = Instance.new("Folder"); f.Name = "LookParts"; f.Parent = m end
	m.Parent = folder
	local held, loose = Instance.new("Folder"), {}; held.Name = "Held"; held.Parent = m
	for _, q in ipairs(a.p) do
		local n = q[1]
		if n == "HeldR" or n == "HeldL" then Parts.weld(m[n == "HeldR" and "RightHand" or "LeftHand"], q, g, GRIP, nil, held)
		elseif n == "CarryR" or n == "CarryL" then
			local l = loose[n]; if not l then l = { b = Parts.bone(m, "Carry"), hand = m[n == "CarryR" and "RightHand" or "LeftHand"], at = GRIP }; loose[n] = l; table.insert(loose, l) end
			Parts.weld(l.b, q, g, nil, nil, l.b)
		else Parts.weld(m[n], q, g, spec.face and n == "Head" and CF(0, -0.6 * g, 0) or nil, spec.face and spec.face.skin, m.LookParts) end
	end
	local c = P.measure(r); c.skirt = a.gown; Parts.fit(c, a, g); r.hum = nil
	return { m = m, r = r, c = c, root = r.root, cur = {}, t = math.random() * 20, spec = spec, loose = loose, lookY = 0, lookX = 0, step = 0, late = 0 }
end
-- คืนตัวละครพร้อมใช้ (ใช้เวลาสองสามเฟรม)
local function build(spec, lantern)
	if spec.art and spec.art.exact then return exact(spec) end
	local m = base(); if not m then return end
	m.Name = "Person"; m:PivotTo(store); m.Parent = folder
	Look.scale(m, spec.look); task.wait(); task.wait()
	if not m.Parent then return end
	if spec.art then Parts.slim(m, spec.grow) end
	Look.apply(m, spec.look, true)
	if spec.tint then for _, p in ipairs(m.LookParts:GetChildren()) do local c = p:IsA("BasePart") and spec.tint[p:GetAttribute("Tone") or ""]; if c then p.Color = Color3.fromHex(c) end end end
	if spec.extra then Look.extra(m, spec.look, spec.extra) end
	local a = spec.art; if a then Parts.finish(m, a) end
	local r = P.rig(m); if not r then m:Destroy(); return end
	local c = P.measure(r); c.skirt = a and a.gown -- ผ้าซิ่นหรือครุย ก้าวกว้างไม่ได้
	local hold = Instance.new("Folder"); hold.Name = "Held"; hold.Parent = m
	local item = lantern and not spec.weapon and "lantern" or spec.item
	if spec.weapon then arm(m, spec.weapon, hold) elseif item then give(m, "Right", item, hold) end
	if spec.off then give(m, "Left", spec.off, hold) end
	-- ของตามแบบ: ถือแน่นในมือ (Held) / ห้อยตั้งตรงจากมือ (Carry) / วางข้างตัว (Side)
	local loose = {}
	if a and not spec.foe then
		for side, hand in pairs({ R = "RightHand", L = "LeftHand" }) do
			if not (item and side == "R") and not (spec.item and side == "L") then
				for _, q in ipairs(Parts.rows(a, "Held" .. side) or {}) do local p, cf = Parts.prim(q); local s = spec.look.h; p.Size = p.Size * s; cf = GRIP * (CF(cf.Position * s) * cf.Rotation); p.CFrame = m[hand].CFrame * cf; local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = m[hand], p, cf, p; p.Parent = hold end
				local up = Parts.rows(a, "Carry" .. side); if up then local b = Parts.bone(m, "Carry"); for _, q in ipairs(up) do Parts.add(b, q, spec.look.h) end; table.insert(loose, { b = b, hand = m[hand] }) end
			end
		end
		local by = spec.side and Parts.rows(a, "Side"); if by then local b = Parts.bone(m, "Side"); for _, q in ipairs(by) do Parts.add(b, q) end; table.insert(loose, { b = b }) end
	end
	r.hum:Destroy() -- ไม่ต้องใช้ระบบเดินของ Roblox แล้ว ประหยัดเครื่อง
	return { m = m, r = r, c = c, root = r.root, cur = {}, t = math.random() * 20, spec = spec, lantern = item == "lantern", loose = loose, lookY = 0, lookX = 0, step = 0, late = 0 }
end
return { build = build, folder = folder }
