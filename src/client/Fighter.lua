-- ภาพการต่อสู้ของทุกตัวละคร: อาวุธในมือ ท่าทาง รอยฟัน ฝักดาบ และท่าของศัตรู (ไม่ตัดสินผล แค่แสดงให้เห็น)
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local Tween = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local CS = game:GetService("CollectionService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local M = require(RS.Shared:WaitForChild("Moves"))
local Faces = require(RS.Shared:WaitForChild("Faces"))
local P = require(script.Parent:WaitForChild("Poses"))
local Ride = require(script.Parent:WaitForChild("Ride"))
local Glow = require(script.Parent:WaitForChild("Glow"))
local N = require(RS.Shared:WaitForChild("Upgrade"))
local Assets = RS:WaitForChild("Assets"):WaitForChild("Weapons")
local F = { list = {}, foes = {} }
local V3, CF, ANG, rad = Vector3.new, CFrame.new, CFrame.Angles, math.rad
local GRIP = CF(0, -0.15, 0)
local WHITE = Color3.fromRGB(255, 244, 220)
local cam = workspace.CurrentCamera

---------------- ติดอาวุธเข้ากับมือ ----------------
local function attach(src, hand, at, folder, scale, list)
	for _, p in ipairs(src:GetDescendants()) do
		if p:IsA("BasePart") then
			local c = p:Clone()
			c.Anchored, c.CanCollide, c.CanTouch, c.CanQuery, c.Massless = false, false, false, false, true
			local cf = p.CFrame
			if scale ~= 1 then c.Size = p.Size * scale; cf = CF(cf.Position * scale) * cf.Rotation; local m = c:FindFirstChildOfClass("SpecialMesh"); if m and m.MeshType == Enum.MeshType.FileMesh then m.Scale = m.Scale * scale end end
			c.CFrame = hand.CFrame * at * cf
			local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = hand, c, at * cf, c
			c.Parent = folder
			if list then table.insert(list, { w = w, cf = cf, p = c }) end
		end
	end
end
local function blade(src, hand, at, folder, color, scale, wide)
	local base, tip, y = src:GetAttribute("Base") or -0.6, src:GetAttribute("Tip") or -3.5, src:GetAttribute("TipY") or 0
	local from = base + (tip - base) * (wide or 0.55)
	local a, b = Instance.new("Attachment"), Instance.new("Attachment")
	a.CFrame, b.CFrame = at * CF(0, y * 0.4 * scale, from * scale), at * CF(0, y * scale, tip * scale); a.Name, b.Name = "SlashA", "SlashB"
	local t = Instance.new("Trail")
	t.Attachment0, t.Attachment1, t.Enabled, t.Lifetime, t.MinLength, t.LightEmission, t.LightInfluence, t.FaceCamera = a, b, false, 0.15, 0.02, 0.55, 0.15, false
	t.Color = ColorSequence.new(color:Lerp(Color3.new(1, 1, 1), 0.25), color)
	t.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.5), NumberSequenceKeypoint.new(0.5, 0.8), NumberSequenceKeypoint.new(1, 1) })
	t.WidthScale = NumberSequence.new(1, 0.35)
	a.Parent, b.Parent, t.Parent = hand, hand, folder
	return { trail = t, a = a, b = b, p0 = V3(0, y * 0.25 * scale, (base + (tip - base) * (wide and 0.4 or 0.2)) * scale), p1 = V3(0, y * scale, tip * scale), tip = at * CF(0, y * scale, tip * scale), hand = hand }
end
---------------- รอยฟันรูปพระจันทร์เสี้ยว ----------------
-- คำนวณทางเดินของคมดาบล่วงหน้าทั้งท่า แล้ววาดเป็นแถบโค้งที่วิ่งตามดาบและจางจากหาง
local SEG, LIFE = 16, 0.17
local AXIS = ANG(0, 0, 0)
local function ribbon(f)
	for _, s in ipairs(f.ribbons) do if not s.on then return s end end
	local s = { a = {}, w = {}, e = {} }
	local host = f.rig.root
	for i = 0, SEG do s.a[i] = { Instance.new("Attachment"), Instance.new("Attachment") }; for _, x in ipairs(s.a[i]) do x.Name = "Arc"; x.Parent = host end end
	for i = 1, SEG do
		for n, list in ipairs({ s.w, s.e }) do
			local b = Instance.new("Beam")
			b.Attachment0, b.Attachment1, b.Segments, b.CurveSize0, b.CurveSize1, b.FaceCamera, b.LightInfluence, b.Enabled = s.a[i - 1][n], s.a[i][n], 1, 0, 0, false, 0, false
			b.LightEmission, b.Brightness, b.ZOffset, b.Parent = n == 1 and 0.55 or 0.9, n == 1 and 1.5 or 3, n == 1 and 0 or 0.05, host
			list[i] = b
		end
	end
	table.insert(f.ribbons, s)
	return s
end
local function arcOf(f, st, step, off) -- ตำแหน่งคมทั้งวง เทียบกับ HumanoidRootPart
	f.arcs[step] = f.arcs[step] or {}
	local key = off and 2 or 1
	if f.arcs[step][key] then return f.arcs[step][key] end
	local bl, o, pts = off and f.off or f.main, { dur = step.dur, center = st.center }, {}
	if not bl then return end -- มือเปล่า ไม่มีรอยคม
	for i = 0, SEG do
		local t = step.trail[1] + (step.trail[2] - step.trail[1]) * i / SEG
		local u = t / step.dur
		local k = P.sample(step.keys, u, o)
		local out, w = P.solve(f.c, k, { grip = st.grip or 0.5 })
		if off then w = out.offhand end
		if not w then return end
		local _, D = P.spun(f.c, out.Root, M.extra(step, u))
		w = D * w
		pts[i] = { t = t, a = w * bl.p0, b = w * bl.p1 }
	end
	f.arcs[step][key] = pts
	return pts
end
local function cut(f, step, off)
	local pts = arcOf(f, f.st, step, off)
	if not pts then return end
	local s = ribbon(f); s.on, s.t, s.pts, s.life = true, step.trail[1], pts, step.slam and LIFE * 1.5 or LIFE
	local col = f.tint or f.up or f.w.fx or Color3.fromRGB(214, 232, 255)
	for i = 0, SEG do
		local p, q, r = pts[i], pts[math.max(0, i - 1)], pts[math.min(SEG, i + 1)]
		local dir = p.b - p.a; local far = dir.Magnitude; dir = dir.Unit
		local tan = r.b - q.b; tan = tan - dir * tan:Dot(dir); tan = tan.Magnitude > 1e-3 and tan.Unit or dir:Cross(V3(0.3, 1, 0.2)).Unit
		local rot = CFrame.fromMatrix(Vector3.zero, tan, dir)
		-- เสี้ยวพระจันทร์: ปลายทั้งสองเรียวแหลม กลางกว้าง
		local fat = math.sin(math.pi * (i + 0.4) / (SEG + 0.8)) ^ 0.7
		p.wide, p.edge = far * 0.95 * fat, math.max(0.05, far * 0.13 * fat)
		s.a[i][1].CFrame = (CF(p.b + dir * (far * 0.06 - p.wide / 2)) * rot) * AXIS
		s.a[i][2].CFrame = (CF(p.b + dir * (far * 0.06 - p.edge / 2)) * rot) * AXIS
	end
	for i = 1, SEG do s.w[i].Color, s.e[i].Color = ColorSequence.new(col), ColorSequence.new(col:Lerp(Color3.new(1, 1, 1), 0.75)) end
end
local function ribbons(f, d)
	for _, s in ipairs(f.ribbons) do
		if s.on then
			s.t = s.t + d
			local live = false
			for i = 1, SEG do
				local q = (s.t - s.pts[i].t) / s.life
				local on = q >= 0 and q < 1
				s.w[i].Enabled, s.e[i].Enabled = on, on
				if q < 1 then live = true end
				if on then
					local k = (1 - q) ^ 0.7
					s.w[i].Width0, s.w[i].Width1, s.e[i].Width0, s.e[i].Width1 = s.pts[i - 1].wide * k, s.pts[i].wide * k, s.pts[i - 1].edge * k, s.pts[i].edge * k
					s.w[i].Transparency, s.e[i].Transparency = NumberSequence.new(0.5 + 0.5 * q), NumberSequence.new(0.05 + 0.95 * q * q)
				end
			end
			if not live then s.on = false end
		end
	end
end
-- ประกายแทง: ลำแสงเรียวพุ่งตามปลายหอก
local function lance(f)
	local b = f.main; local at = b.hand.CFrame * b.tip
	local look = f.rig.root.CFrame.LookVector
	for n = 1, 2 do
		local p = Instance.new("Part"); p.Size, p.Color, p.Material, p.Transparency = V3(n == 1 and 1.5 or 0.5, n == 1 and 1.5 or 0.5, 5), n == 1 and (f.tint or f.up or f.w.fx or Color3.fromRGB(190, 220, 255)) or Color3.new(1, 1, 1), Enum.Material.Neon, n == 1 and 0.6 or 0.1
		p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false, false
		local m = Instance.new("SpecialMesh"); m.MeshType, m.Parent = Enum.MeshType.Sphere, p
		p.CFrame = CFrame.lookAt(at.Position, at.Position + look); p.Parent = workspace.Terrain
		Tween:Create(p, TweenInfo.new(0.2, Enum.EasingStyle.Quint, Enum.EasingDirection.Out), { Size = V3(0.05, 0.05, 15), CFrame = p.CFrame * CF(0, 0, -4), Transparency = 0.8 }):Play(); Debris:AddItem(p, 0.2)
	end
end
-- เงาติดตาม: ทิ้งร่างโปร่งไว้ชั่วครู่
local ghosts = Instance.new("Folder"); ghosts.Name = "Ghosts"; ghosts.Parent = workspace
local BODY = { "Head", "UpperTorso", "LowerTorso", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm", "LeftHand", "RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot" }
local function ghost(f, color)
	for _, n in ipairs(BODY) do
		local p = f.char:FindFirstChild(n)
		if p then
			local g = Instance.new("Part")
			g.Size, g.CFrame, g.Color, g.Material, g.Transparency = p.Size * 0.96, p.CFrame, color, Enum.Material.Neon, 0.72
			g.Anchored, g.CanCollide, g.CanTouch, g.CanQuery, g.CastShadow, g.Parent = true, false, false, false, false, ghosts
			Tween:Create(g, TweenInfo.new(0.26), { Transparency = 1 }):Play(); Debris:AddItem(g, 0.28)
		end
	end
end
---------------- สีหน้า ----------------
-- ซ่อนหน้ายิ้มชั่วคราวแล้ววาดหน้าเอง: สู้ = คิ้วขมวด ตาเรียว ปากตรง, เจ็บ = หลับตา ปากอ้า
local MOODS = {
	fight = { brow = { 0.2, 0.235, 20, 0.3, 0.075 }, eye = { 0.185, 0.095, 0.105, 0.15 }, mouth = { -0.25, 0.26, 0.045 } },
	yell = { brow = { 0.2, 0.255, 27, 0.32, 0.085 }, eye = { 0.185, 0.1, 0.105, 0.12 }, mouth = { -0.27, 0.26, 0.19 } },
	hurt = { brow = { 0.2, 0.26, -20, 0.28, 0.07 }, eye = { 0.185, 0.08, 0.2, 0.045 }, mouth = { -0.25, 0.17, 0.13 } },
}
local function mood(f, name)
	if f.mood == name then return end
	local head, looks = f.char:FindFirstChild("Head"), f.char:FindFirstChild("LookParts")
	local face = looks and looks:FindFirstChild("Face")
	if face and Faces.custom(face) then f.mood = name; Faces.express(face, name); return end -- หน้าที่เลือกเอง: เปลี่ยนคิ้ว ตา ปาก
	local decal = face and face:FindFirstChild("Smile")
	if not (head and decal) then return end
	if f.face and f.face.Parent ~= looks then f.face = nil end
	f.mood = name
	local m = MOODS[name or ""]
	decal.Transparency = m and 1 or 0
	if not f.face then
		if not m then return end
		f.face = Instance.new("Folder"); f.face.Name = "Mood"; f.face.Parent = looks
	end
	f.face:ClearAllChildren()
	if not m then return end
	local k = head.Size.Y / 1.2
	local function put(x, y, w, h, rot, color)
		local p = Instance.new("Part")
		p.Size, p.Color, p.Material = V3(w * k, h * k, 0.05), color, Enum.Material.SmoothPlastic
		p.CanCollide, p.CanTouch, p.CanQuery, p.Massless, p.CastShadow = false, false, false, true, false
		local at = CF(x * k, y * k, -0.615 * k) * ANG(0, 0, rad(rot or 0))
		p.CFrame = head.CFrame * at
		local w0 = Instance.new("Weld"); w0.Part0, w0.Part1, w0.C0, w0.Parent = head, p, at, p
		p.Parent = f.face
	end
	local ink = Color3.fromRGB(24, 18, 16)
	for _, s in ipairs({ -1, 1 }) do put(s * m.brow[1], m.brow[2], m.brow[4], m.brow[5], s * m.brow[3], ink); put(s * m.eye[1], m.eye[2], m.eye[3], m.eye[4], 0, ink) end
	put(0, m.mouth[1], m.mouth[2], m.mouth[3], 0, name == "fight" and ink or Color3.fromRGB(92, 26, 24))
	if name == "yell" then put(0, m.mouth[1] + 0.06, 0.2, 0.05, 0, Color3.fromRGB(250, 246, 236)) end
end
-- ละอองของอาวุธระดับตำนาน
local FX = { slow = "smoke_main", burn = "fire_main", chain = "sparkles_main", drain = "smoke_main", veil = "smoke_main" }
local function aura(w, b, folder)
	if not w.effect then return end
	local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Parent = w.fx, 9, 1.1, b.b; b.light = l
	local e = Instance.new("ParticleEmitter")
	e.Texture = "rbxasset://textures/particles/" .. FX[w.effect] .. ".dds"
	e.Rate, e.Lifetime, e.Speed, e.SpreadAngle = w.effect == "chain" and 9 or 12, NumberRange.new(0.35, 0.8), NumberRange.new(0.2, 1), Vector2.new(180, 180)
	e.Size, e.Transparency = NumberSequence.new(w.effect == "chain" and 0.35 or 0.7, 0.1), NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.25, 0.72), NumberSequenceKeypoint.new(1, 1) })
	e.Color, e.LightEmission, e.Parent = ColorSequence.new(w.fx), 0.9, b.b
	local e2 = e:Clone(); e2.Parent = b.a
end
-- แสงของอาวุธตีบวก
local function shine(lv, src, hand, b, folder, list)
	local g, color = Glow.of(src, lv)
	if not g then return end
	attach(g, hand, GRIP, folder, 1, list)
	if lv < 5 then return end
	if not b.light then local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = color, lv >= 10 and 12 or 8, lv >= 10 and 1.1 or 0.6, false, b.b; b.light = l end
	for i, a in ipairs({ b.a, b.b }) do
		local e = Instance.new("ParticleEmitter")
		e.Texture, e.Rate, e.Lifetime, e.Speed, e.SpreadAngle = "rbxasset://textures/particles/sparkles_main.dds", lv >= 10 and 14 or lv >= 7 and 9 or 5, NumberRange.new(0.5, 1), NumberRange.new(0.3, 1.2), Vector2.new(180, 180)
		e.Size, e.Transparency = NumberSequence.new(0.28, 0.05), NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.2, 0.25), NumberSequenceKeypoint.new(1, 1) })
		e.Color, e.LightEmission, e.Parent = ColorSequence.new(color), 0.9, a
	end
end
-- ที่เก็บอาวุธตอนไม่ได้สู้: คืน ชิ้นที่เกาะ, ตำแหน่งอาวุธ, ตำแหน่งฝัก (nil = ไม่มีฝัก)
local WHERE = { blade = "hip", great = "back", twin = "cross", axe = "cross", pole = "long", rifle = "sling", pistol = "side", archer = "bow", crossbow = "cross_bow" }
local function lay(pos, dir, face) local z, x = -dir, V3(0, 0, face); return CFrame.fromMatrix(pos, x, z:Cross(x), z) end
local function rest(f, src, left)
	local kind, c = WHERE[f.w.style or "blade"], f.char
	local hip, body = c:FindFirstChild("LowerTorso"), c:FindFirstChild("UpperTorso")
	local s, base = left and -1 or 1, src:GetAttribute("Base") or -0.6
	if kind == "hip" then
		local at = CF(-hip.Size.X / 2 - 0.24, 0.12, -0.4) * ANG(0, math.pi, 0) * ANG(rad(-30), 0, 0)
		return hip, at * CF(0, 0, -base), at
	elseif kind == "side" then return hip, CF(s * (hip.Size.X / 2 + 0.2), 0.1, -0.1) * ANG(rad(-78), 0, 0) end
	local w, h, z = body.Size.X / 2, body.Size.Y / 1.6, body.Size.Z / 2 + 0.24
	if kind == "bow" then -- คันธนูแนบหลังเฉียง ทับกระบอกลูกธนู
		local a = rad(40); local Y, Z = V3(math.cos(a), math.sin(a), 0), V3(math.sin(a), -math.cos(a), 0)
		return body, CFrame.fromMatrix(V3(-0.15, -0.1, z + 0.66), Y:Cross(Z), Y, Z)
	elseif kind == "cross_bow" then local a = rad(30); local Y, Z = V3(0, 0, 1), V3(math.sin(a), -math.cos(a), 0); return body, CFrame.fromMatrix(V3(0, 0.1, z + 0.3), Y:Cross(Z), Y, Z) * CF(0, 0, 0.1) end
	if kind == "back" or kind == "cross" then -- ด้ามโผล่เหนือไหล่ ปลายชี้ลง
		local a = rad(kind == "back" and 40 or 38)
		local at = lay(V3(s * w * (kind == "back" and 0.42 or 0.55), h * 0.55, z + (left and 0.24 or 0)), V3(-s * math.sin(a), -math.cos(a), 0), s)
		if f.w.style == "axe" then return body, lay(V3(-s * w * 0.35, -h * 0.35, z + (left and 0.2 or 0)), V3(s * math.sin(a), math.cos(a), 0), s) end
		return body, at * CF(0, 0, -base), at
	end
	-- หอก ไม้เท้า ปืนยาว: พาดเฉียงกลางหลัง
	local lo, hi = 1e9, -1e9
	for _, p in ipairs(src:GetDescendants()) do if p:IsA("BasePart") then lo, hi = math.min(lo, p.Position.Z), math.max(hi, p.Position.Z) end end
	local gun = kind == "sling"; local a = rad(gun and 32 or 34)
	return body, lay(V3(0, h * (gun and 0.05 or 0.3), z + 0.04), V3((gun and -1 or 1) * math.sin(a), math.cos(a), 0), gun and -1 or 1) * CF(0, 0, -(lo + hi) / 2)
end
---------------- สายธนูและลูกที่พาดอยู่ ----------------
-- n = จุดที่ดึงสายไป (พิกัดของคันธนู) ไม่ใส่ = สายตึงปกติ
local function strung(f, n)
	if not f.strings or f.nockN == n then return end
	f.nockN = n
	for _, s in ipairs(f.strings) do
		local b = n or s.home; local v = b - s.a
		s.q.p.Size = V3(0.05, 0.05, v.Magnitude); s.q.cf = CFrame.lookAt(s.a + v / 2, b, V3(1, 0, 0)); s.q.w.C0 = (f.stowed and f.sets[1].at or GRIP) * s.q.cf
	end
end
local function nockAt(f, cf)
	if (cf ~= nil) ~= f.nocked then f.nocked = cf ~= nil; for _, q in ipairs(f.nock) do q.p.Transparency = cf and 0 or 1 end end
	if cf then for _, q in ipairs(f.nock) do q.w.C0 = GRIP * cf * q.cf end end
end
local function bowStep(f, act, carry, now)
	local src, w = f.bowSrc, f.w
	if f.stowed then strung(f); nockAt(f); return end
	local sy, sz = src:GetAttribute("Sy"), src:GetAttribute("Sz")
	if w.bow.cross then
		local nut, slack = V3(0, src:GetAttribute("Ny"), src:GetAttribute("Nz")), V3(0, sy, sz + 0.02)
		local p, on = 1, true
		if act and act.kind == "step" then p, on = 0, false
		elseif act and act.kind == "reload" then local c = f.st.reload.cock; p = math.clamp((act.u - c[1]) / (c[2] - c[1]), 0, 1); on = act.u > 0.78
		elseif now < (f.slack or 0) then p, on = 0, false end
		strung(f, p < 1 and slack:Lerp(nut, p) or nil); nockAt(f, on and CF(nut + V3(0, 0.04, 0)) or nil)
		return
	end
	local n = V3(0, sy, -0.14)
	local hold = (f.pull0 or f.aim) and not act
	if hold then
		local lh, rh = f.char:FindFirstChild("LeftHand"), f.hand
		local p = (lh.CFrame * GRIP):PointToObjectSpace((rh.CFrame * GRIP).Position + rh.CFrame.LookVector * 0.1)
		if p.Y > sy and math.abs(p.X) < 0.9 and math.abs(p.Z) < 1.2 then n = V3(p.X, math.min(p.Y, 2.6), p.Z) end
	end
	local on = hold or not act and f.ready and not carry or act and act.kind == "step" and act.u > 0.84
	strung(f, hold and n or nil)
	nockAt(f, on and CFrame.lookAt(n, V3(0.04, -0.3, -0.36), V3(0, 0, -1)) or nil)
end
-- เงยหรือก้มทั้งแขนและตัวตามเป้า
local function tilt(key, p)
	local b = key.body; key.body = { b[1], b[2], (b[3] or 0) + p }; key.b = { key.b[1], key.b[2] + p, key.b[3] }
	key.off = { key.off[1], { key.off[2][1], key.off[2][2] + p, key.off[2][3] } }
	return key
end
local function stow(f, on)
	if on and f.strings then strung(f); nockAt(f) end
	f.stowed, f.put = on, nil
	for _, s in ipairs(f.sets or {}) do
		local part, at = s.hand, GRIP
		if on then part, at = s.part, s.at end
		for _, q in ipairs(s.list) do q.w.Part0, q.w.C0 = part, at * q.cf end
		local hide = on and s.sheath
		for _, q in ipairs(s.glow) do q.w.Part0, q.w.C0 = part, at * q.cf; q.p.LocalTransparencyModifier = hide and 1 or 0 end
		local b = s.b; b.trail.Enabled = false
		for _, x in ipairs({ b.a, b.b }) do
			x.Parent = part; x.CFrame = at * (x == b.a and s.ra or s.rb)
			for _, e in ipairs(x:GetChildren()) do if e:IsA("ParticleEmitter") or e:IsA("PointLight") then e.Enabled = not hide end end
		end
	end
end
local function bare(f) f.w, f.st, f.stowed, f.arcs = G.fist, M.styles.fist, true, {} end -- ไม่ถืออาวุธ = มวยไทย (stowed = ยังไม่ตั้งการ์ด)
local function drop(f)
	if f.folder then f.folder:Destroy() end
	for _, b in ipairs({ f.main, f.off }) do b.a:Destroy(); b.b:Destroy() end
	f.folder, f.main, f.off, f.id, f.w, f.st, f.up, f.sets, f.stowed, f.put = nil, nil, nil, nil, nil, nil, nil, nil, nil, nil
	f.strings, f.nock, f.nocked, f.nockN, f.bowSrc, f.pull0, f.slack, f.aimP = nil, nil, nil, nil, nil, nil, nil, nil
end
-- เส้นวาดตามหมัด ศอก เข่า เท้า
local function streak(f, limb, on)
	f.streaks = f.streaks or {}
	for n, t in pairs(f.streaks) do if t.Parent and n ~= limb then t.Enabled = false end end
	local t, part = limb and f.streaks[limb], limb and f.char:FindFirstChild(limb)
	if not part then return end
	if on and not (t and t.Parent == part) then
		local a, b = Instance.new("Attachment"), Instance.new("Attachment"); local s = limb:find("Hand") and 0.28 or 0.42; a.Position, b.Position = V3(0, s, 0), V3(0, -s, 0); a.Parent, b.Parent = part, part
		t = Instance.new("Trail"); t.Attachment0, t.Attachment1, t.Lifetime, t.MinLength, t.LightEmission, t.LightInfluence, t.FaceCamera = a, b, 0.16, 0.02, 0.5, 0.2, true
		t.Color, t.Transparency, t.WidthScale = ColorSequence.new(WHITE), NumberSequence.new(0.55, 1), NumberSequence.new(1, 0.2); t.Enabled = false; t.Parent = part; f.streaks[limb] = t
	end
	if t then t.Enabled = on end
end
local function arm(f, id, lv)
	drop(f); if f.stows and not id then bare(f) end
	lv = lv or 0; f.plus = lv
	local w = G.weapons[id or ""] or G.foeArms[id or ""]; local set = Assets:FindFirstChild(w and w.model or id or "")
	if not (set and w and set:FindFirstChild("Main")) then return end
	local c = f.char
	local rh, lh, hip = c:FindFirstChild("RightHand"), c:FindFirstChild("LeftHand"), c:FindFirstChild("LowerTorso")
	if not (rh and lh and hip) then return end
	local folder = Instance.new("Folder"); folder.Name = "WeaponView"
	local L1, L2, G1, G2 = {}, {}, {}, {}
	local mh = w.style == "archer" and lh or rh -- ธนูถือมือซ้าย
	local g = f.spec and f.spec.grow or 1 -- หัวหน้าตัวใหญ่ อาวุธใหญ่ตาม
	attach(set.Main, mh, GRIP, folder, g, L1)
	if lv >= 5 then local _, c = N.look(lv); f.up = c end
	local color = f.up or w.fx or WHITE
	f.main = blade(set.Main, mh, GRIP, folder, color, g, w.style == "pole" and 0.62 or nil); aura(w, f.main, folder); shine(lv, set.Main, mh, f.main, folder, G1)
	if set:FindFirstChild("Aura") then attach(set.Aura, rh, GRIP, folder, 1, G1) end
	if set:FindFirstChild("Off") then attach(set.Off, lh, GRIP, folder, g, L2); f.off = blade(set.Off, lh, GRIP, folder, color, g); aura(w, f.off, folder); shine(lv, set.Off, lh, f.off, folder, G2) end
	f.w = w
	local scab = set:FindFirstChild("Scabbard")
	if f.stows then
		f.sets = {}
		for i, src in ipairs({ set.Main, set:FindFirstChild("Off") }) do
			local part, at, sat = rest(f, src, i == 2); local b = i == 1 and f.main or f.off
			table.insert(f.sets, { list = i == 1 and L1 or L2, glow = i == 1 and G1 or G2, b = b, hand = i == 1 and mh or lh, part = part, at = at, sheath = scab ~= nil and sat ~= nil, ra = GRIP:Inverse() * b.a.CFrame, rb = GRIP:Inverse() * b.b.CFrame })
			if scab and sat then attach(scab, part, sat, folder, 1) end
		end
	elseif scab and w.effect then attach(scab, hip, CF(-hip.Size.X / 2 - 0.22, 0.05, -0.55) * ANG(0, math.pi, 0) * ANG(rad(-24), 0, 0), folder, 1) end
	if w.bow and set:FindFirstChild("Arrow") then
		f.bowSrc, f.strings, f.nock, f.nocked = set.Main, {}, {}, true
		local a = function(n) return set.Main:GetAttribute(n) end
		for _, q in ipairs(L1) do
			local s = q.p.Name == "String1" and 1 or q.p.Name == "String2" and -1
			if s then table.insert(f.strings, { q = q, a = w.bow.cross and V3(s * a("Sx"), a("Sy"), a("Sz")) or V3(0, a("Sy"), -s * a("Sz")), home = w.bow.cross and V3(0, a("Ny"), a("Nz")) or V3(0, a("Sy"), 0) }) end
		end
		attach(set.Arrow, mh, GRIP, folder, 1, f.nock); nockAt(f)
		local back = c:FindFirstChild("UpperTorso")
		if back and set:FindFirstChild("Quiver") then attach(set.Quiver, back, CF(0, -0.05, back.Size.Z / 2 - 0.5), folder, 1) end
	end
	folder.Parent = c
	f.folder, f.id, f.w, f.st, f.hand, f.arcs = folder, id, w, M.of(w), rh, {}
end

---------------- ตัวละครผู้เล่น ----------------
local function near(p) return (p - cam.CFrame.Position).Magnitude end
function F.of(char) return F.list[char] end
local function track(char)
	local f = { char = char, stows = true, cur = {}, wt = {}, check = 0, fight = 0, t = 0, lean = 0, side = 0, ribbons = {}, arcs = {}, hop = 0, hop0 = 0, spin = 0, spin0 = 0 }
	F.list[char] = f; bare(f)
	return f
end
-- เริ่มท่า: kind = "step" (ฟัน/ยิง) "roll" (หลบ) "reload"
function F.play(char, kind, o)
	local f = F.list[char]
	if not f then return end
	o = o or {}
	o.kind, o.u, o.t = kind, 0, -(o.wind or 0)
	f.act = o; if kind ~= "roll" or f.fight > os.clock() then f.fight = os.clock() + 4.5 end
	f.hop0, f.spin0 = f.hop, (f.spin + math.pi) % (2 * math.pi) - math.pi
	if kind == "step" then o.step = f.st and (o.step or f.st.steps[1]); if not o.step then f.act = nil; return end; o.keys, o.dur, o.speed = o.step.keys, o.step.dur, (f.w.speed or 1) * (char:GetAttribute("Haste") or 1)
	elseif kind == "draw" then o.step = f.st and f.st.draw; if not o.step then f.act = nil; return end; o.keys, o.dur, o.speed = o.step.keys, o.step.dur, 1
	elseif kind == "reload" then o.keys, o.dur, o.speed = f.st.reload.keys, o.dur, 1
	else o.dur, o.speed = M.dodge.dur, 1 end
	return o
end
function F.stop(char, t) local f = F.list[char]; if f then f.freeze = math.max(f.freeze or 0, os.clock() + t) end end -- จังหวะค้างเมื่อฟันโดน
function F.flinch(char, dir) local f = F.list[char]; if f then f.hurt, f.hurtDir = os.clock(), dir or 1; if f.w then f.fight = math.max(f.fight, f.hurt + 4) end end end
function F.tip(char, left) local f = F.list[char]; local b = f and (left and f.off or f.main); return b and (b.hand.CFrame * b.tip) end
local BARE = { r = { 0.95, -0.6, -0.9 }, b = { 0, 20, 0 }, body = { 0, 4, 0 }, hip = { 0, -0.1, 0, 0 }, feet = { l = { -0.6, -0.4, 6 }, r = { 0.65, 0.5, -20 } } }
local function rollKeys(guard, back)
	local tuck = table.clone(guard)
	tuck.body, tuck.hip, tuck.feet, tuck.ease = back and { 0, -8, 0 } or { 0, 62, 0 }, back and { 0, -0.55, 0, 0 } or { 0, -1.15, 0, 0 }, back and { l = { -0.6, -0.9, 6, 0.3 }, r = { 0.65, 0.4, -10, 0.1 } } or { l = { -0.45, -0.75, 0, 1.25 }, r = { 0.45, -0.55, 0, 1.15 } }, "out"
	local a, b, c, d = table.clone(guard), table.clone(tuck), table.clone(tuck), table.clone(guard)
	a.t, b.t, c.t, d.t, d.ease, c.ease = 0, 0.2, 0.68, 1, "io", nil
	return { a, b, c, d }
end
-- หลบตามทิศ: ก้มม้วนหน้า หมุนหลบซ้ายขวา ตีลังกาหลัง
local function dodgeKeys(guard, way, free)
	local function at(t, o) local k = table.clone(guard); k.t = t; for n, v in pairs(o or {}) do k[n] = v end; return k end
	if way == "front" then
		local ball = { body = { 0, 74, 0 }, hip = { 0, -0.95, 0, 0 }, feet = { l = { -0.42, -0.85, 0, 1.35 }, r = { 0.42, -0.65, 0, 1.3 } }, ease = "out" }
		if free then ball.r = { 0.55, -0.35, -1.1 }; ball.left = { -0.55, -0.45, -1.1 } end
		return { at(0), at(0.16, ball), at(0.66, ball), at(0.82, { body = { 0, 24, 0 }, hip = { 0, -0.95, 0, 0 }, feet = { l = { -0.6, -1.1, 6 }, r = { 0.65, 0.7, -14, 0.25 } }, ease = "io" }), at(1, { ease = "io" }) }
	elseif way == "back" then
		local tuck = { body = { 0, 40, 0 }, hip = { 0, 0, 0, 0 }, feet = { l = { -0.4, -0.95, 0, 1.45 }, r = { 0.4, -0.85, 0, 1.4 } }, ease = "out" }
		return { at(0), at(0.12, { body = { 0, -14, 0 }, hip = { 0, -0.75, 0, 0 }, ease = "out" }), at(0.32, tuck), at(0.6, tuck), at(0.8, { body = { 0, 22, 0 }, hip = { 0, -0.9, 0, 0 }, feet = { l = { -0.7, -0.9, 8 }, r = { 0.75, 0.8, -20, 0.1 } }, ease = "io" }), at(1, { ease = "io" }) }
	end
	local s = way == "right" and 1 or -1
	local open = { body = { 0, 8, s * 10 }, hip = { 0, -0.25, 0, 0 }, feet = { l = { -0.4, -0.35, 6, 0.1 }, r = { 0.4, 0.45, -8, 0.35 } }, ease = "out" }
	if free then open.r, open.b, open.left = { 1.55, 0.15, -0.35 }, { -76, -4, -90 }, { -1.5, 0.25, -0.1 }; if guard.off then open.off = { { -1.55, 0.15, -0.35 }, { 76, -4, 90 } } end end
	return { at(0), at(0.14, open), at(0.62, open), at(0.8, { body = { 0, 14, 0 }, hip = { 0, -0.75, 0, 0 }, feet = { l = { -0.85, -0.8, 14 }, r = { 0.9, 0.75, -30, 0.1 } }, ease = "io" }), at(1, { ease = "io" }) }
end
-- คืน หมุนรอบตัว, ม้วน, ลอย ณ เวลา u
local function dodgeMove(way, u)
	local function q(a, b) local x = math.clamp((u - a) / (b - a), 0, 1); return x end
	local function sm(x) return x * x * (3 - 2 * x) end
	if way == "front" then local x = q(0.06, 0.74); return 0, -math.pi * 2 * (x * 0.55 + sm(x) * 0.45), math.sin(math.pi * x) * 1.15
	elseif way == "back" then local x = q(0.12, 0.76); local h = q(0.08, 0.8); return 0, math.pi * 2 * sm(x), 4 * h * (1 - h) * 2.7 end
	local x = q(0.03, 0.74); return (way == "right" and -1 or 1) * math.pi * 2 * (x * 0.5 + sm(x) * 0.5), 0, 4 * x * (1 - x) * 0.45
end
-- ท่าเก็บอาวุธ: มือพาอาวุธไปหาที่เก็บก่อนย้ายจริง
local PUT_T = 0.3
local PUT = {
	hip = { r = { -0.5, -0.7, -0.85 }, b = { 150, -34, 0 }, body = { 18, 8, 0 } },
	back = { r = { 0.95, 0.95, 0.1 }, b = { -10, 150, 0 } }, long = { r = { 1.05, 0.6, 0 }, b = { -10, 96, 0 } },
	cross = { r = { 1.0, 0.95, 0.1 }, b = { -10, 150, 0 }, off = { { -1.0, 0.95, 0.1 }, { 10, 150, 0 } } },
	sling = { r = { 0.8, -0.2, -0.6 }, b = { 40, 66, 0 }, left = "grip" },
	bow = { r = { 1.2, -0.9, -0.2 }, b = { 0, -40, 0 }, off = { { -1.0, 0.9, 0.15 }, { 20, 130, 0 } } }, cross_bow = { r = { 0.8, -0.2, -0.6 }, b = { 40, 66, 0 }, left = "grip" },
	side = { r = { 1.3, -0.75, -0.25 }, b = { 0, -66, 55 }, off = { { -1.3, -0.75, -0.25 }, { 0, -66, -55 } } },
}
local ALL = {}
for _, n in ipairs(P.UPPER) do ALL[n] = "up" end
for _, n in ipairs(P.LOWER) do ALL[n] = "low" end
local RIGHT = { RightShoulder = true, RightElbow = true, RightWrist = true }
local LEFT = { LeftShoulder = true, LeftElbow = true, LeftWrist = true }

local function step(f, dt, now)
	local char = f.char
	f.check = f.check - dt
	if f.check <= 0 or not f.rig then
		f.check = 0.25
		local r = P.rig(char)
		f.rig = r
		if not r then return end
		f.c = P.measure(r)
		local tool = char:FindFirstChildOfClass("Tool")
		local id = tool and tool:GetAttribute("WeaponId")
		local lv = tool and tool:GetAttribute("Plus") or 0
		if id and id == f.id and lv ~= f.plus then arm(f, id, lv) end
		if id ~= f.id or id and f.folder and (not f.folder.Parent or f.hand ~= char:FindFirstChild("RightHand")) then arm(f, id, lv); f.act = f.act and f.act.kind == "roll" and f.act or nil; if f.st and f.st.draw and not f.act and not char:GetAttribute("Mount") then F.play(char, "draw") elseif id and f.w then f.fight = math.max(f.fight, now + 2.5) end end
	end
	local r = f.rig
	if near(r.root.Position) > 220 or r.hum.Health <= 0 then return end
	local mounted = char:GetAttribute("Mount") ~= nil
	local seated = r.hum.SeatPart ~= nil or char:GetAttribute("Cannon")
	local v = r.root.AssemblyLinearVelocity; local speed = V3(v.X, 0, v.Z).Magnitude
	local air = r.hum.FloorMaterial == Enum.Material.Air and not mounted and not f.still
	local act, key, legs, rate, carry = f.act, nil, false, 13, false
	f.t = f.t + dt
	local rootSpin, hop, spinX, slow = 0, 0, 0, dt
	if act then
		local d = dt; if (f.freeze or 0) > now then d = dt * 0.05 end
		slow = d
		act.t = act.t + d * act.speed
		local u = math.clamp(act.t / act.dur, 0, 1); act.u = u
		if act.t >= act.dur then f.act = nil; if act.after then act.after() end; act = f.act end
	end
	-- ไม่ได้สู้ = เก็บอาวุธเข้าฝักหรือสะพายหลัง
	f.ready = false
	if f.w and f.w.fist then f.stowed = seated or mounted or not (act and act.kind ~= "roll" or f.fight > now); if not (act and act.step) then streak(f) end end; if f.pull0 then f.fight = math.max(f.fight, now + 1.5) end
	if f.sets then
		if not seated and (act and act.kind ~= "roll" or f.fight > now) then if f.stowed then stow(f, false) end; f.put = nil
		elseif not f.stowed then f.put = f.put or now; if seated or act or now - f.put > PUT_T then stow(f, true) end end
	end
	if act then
		if act.kind == "roll" then
			local way = act.way
			if way then
				local out = f.st and not f.stowed
				act.keys = act.keys or dodgeKeys(out and f.st.guard or BARE, way, out and f.st.guard.left ~= "grip" and not f.st.gun)
				rootSpin, spinX, hop = dodgeMove(way, act.u)
				if out and f.main and not f.st.gun and way ~= "front" and way ~= "back" then local on = act.u > 0.08 and act.u < 0.72; f.main.trail.Enabled = on; if f.off then f.off.trail.Enabled = on end end
			end
			act.keys = act.keys or rollKeys(f.st and not f.stowed and f.st.guard or BARE, act.back)
			if not way and not act.back then local q = math.clamp((act.u - 0.1) / 0.66, 0, 1); spinX = -math.pi * 2 * (q * q * (3 - 2 * q)) end
			legs, rate = true, 34
			if act.t > (act.g or 0.04) and act.u < 0.7 and near(r.root.Position) < 90 then act.g = act.t + 0.085; ghost(f, way and way ~= "front" and Color3.fromRGB(150, 226, 255) or Color3.fromRGB(255, 214, 130)) end
		else legs, rate = not mounted and not air or act.step and act.step.air and not mounted, act.t < 0.05 and 32 or 80 end
		key = P.sample(act.keys, act.t < 0 and 0 or act.u, act.step and not f.st.gun and { dur = act.dur, center = f.st.center } or nil)
		if f.st and f.st.pull and act.kind == "step" then
			key = table.clone(key); if act.pitch then local q = math.clamp((0.55 - act.u) / 0.3, 0, 1); tilt(key, act.pitch * q) end
			if speed > 1.2 then legs, key.hip = false, { 0, 0, 0, 0 } end
		end
		if act.step then
			local s = act.step
			if not mounted then rootSpin, spinX, hop = M.extra(s, act.t < 0 and 0 or act.u) end
			local on = s.trail and act.t > s.trail[1] and act.t < s.trail[2] or false
			if s.limb then streak(f, s.limb, on) end
			if f.main and not f.st.gun then f.main.trail.Enabled = on and (not s.left or s.both == true); if f.off then f.off.trail.Enabled = on and (s.left or s.both) == true end end
			if s.trail and f.main and not f.st.gun and not act.cut and act.t >= s.trail[1] and near(r.root.Position) < 130 then
				act.cut = true
				if s.thrust then task.delay(0.045, function() if f.main and f.act == act then lance(f) end end) elseif not mounted then if not s.left or s.both then cut(f, s) end; if f.off and (s.left or s.both) then cut(f, s, true) end end
			end
			if s.ghost and act.t > 0.06 and act.t < s.hit and act.t > (act.g or 0) and near(r.root.Position) < 90 then act.g = act.t + 0.075; ghost(f, f.w.fx or Color3.fromRGB(150, 190, 235)) end
		end
	elseif f.w and not seated and not f.stowed then
		if f.main then f.main.trail.Enabled = false; if f.off then f.off.trail.Enabled = false end end
		local ready = f.fight > now
		key = ready and (speed > 1.2 and f.st.run or f.st.guard) or PUT[WHERE[f.w.style or "blade"]]
		legs = ready and speed < 1.2 and not air and not mounted
		if legs or speed < 1.2 then key = table.clone(key); local s = math.sin(f.t * 2.1) * (ready and 0.05 or 0.022); key.r = { key.r[1], key.r[2] + s, key.r[3] }; if ready and key.hip then key.hip = { key.hip[1] + math.sin(f.t * 1.05) * 0.05, key.hip[2] + math.sin(f.t * 2.1 - 0.6) * 0.045, key.hip[3], key.hip[4] }; key.body = { key.body[1], key.body[2] + math.sin(f.t * 2.1 - 1) * 1.6, key.body[3] }; key.b = { key.b[1] + math.sin(f.t * 1.05) * 3, key.b[2] + math.sin(f.t * 2.1 - 1.4) * 3, key.b[3] } end; if key.off then key.off = { { key.off[1][1], key.off[1][2] + s, key.off[1][3] }, key.off[2] } end end
		f.ready = ready; carry = ready and speed > 1.2 and not mounted and not f.w.fist
		if f.w.fist and speed > 20 then key, f.ready = nil, false end -- วิ่งเต็มที่ แขนแกว่งปกติ
		-- เล็งปืน: ยกปืนขึ้นแนบไหล่ เงยก้มตามกล้อง
		if f.st.pull and (f.pull0 or f.aim) then -- ยกคันธนูและง้างสาย
			key = table.clone(P.sample(f.st.pull, f.pull0 and 1 - (1 - math.clamp((now - f.pull0) / f.w.bow.draw, 0, 1)) ^ 1.6 or 0))
			legs, carry, f.ready, rate = speed < 1.2 and not air and not mounted, false, true, 17
			if not legs then key.hip = { 0, 0, 0, 0 } end
			tilt(key, math.clamp(f.aimP or f.aim or 0, -38, 48))
		elseif f.aim and f.st.gun and not mounted then
			key = table.clone(f.st.steps[1].keys[1]); legs, carry, f.ready = speed < 1.2 and not air, false, true
			if not legs then key.hip = { 0, 0, 0, 0 } end
			local p = f.aim; local b, body = key.b, key.body or { 0, 0, 0 }
			key.b = { b[1], b[2] + p, b[3] }; key.body = { body[1], body[2] - p * 0.45, body[3] }
			if key.off then key.off = { key.off[1], { key.off[2][1], key.off[2][2] + p, key.off[2][3] } } end
		end
	end
	if key and f.w and f.w.fist then key = table.clone(key); key.fist = true end
	local ride = mounted and not seated and Ride.key(f, dt) or nil
	if ride then key = Ride.merge(ride, f.w and key or nil, act ~= nil or f.w ~= nil and f.ready) end
	if carry then -- แขนแกว่งตามขาที่แอนิเมชันกำลังก้าวอยู่จริง
		local a, b = r.j.RightHip.Transform:ToEulerAnglesXYZ(), r.j.LeftHip.Transform:ToEulerAnglesXYZ()
		local g, k = air and 0 or math.clamp((a - b) / 1.4, -1, 1), math.clamp((speed - 17) / 7, 0, 1)
		f.gait, f.jog = (f.gait or 0) + (g - (f.gait or 0)) * (1 - math.exp(-dt * 22)), (f.jog or k) + (k - (f.jog or k)) * (1 - math.exp(-dt * 8))
		f.carried = math.min(1, (f.carried or 0) + dt * 3); rate = 10 + 30 * f.carried
	else f.carried, f.jog, f.gait = 0, nil, 0 end
	local out = carry and P.carry(f.c, M.carryOf(f.w), f.gait, f.jog, -f.main.p1.Z, f.off ~= nil) or key and not seated and P.solve(f.c, key, { grip = f.st and f.st.grip or 0.5, legs = legs }) or nil
	if f.act and f.act.kind ~= "roll" and not f.w and not ride then out = nil end
	-- ลอยและหมุนต่อเนื่องเมื่อท่าใหม่แทรกกลางท่าเก่า
	if act then
		local q = math.exp(-math.max(0, act.t + (act.wind or 0)) * 11); hop, rootSpin = hop + f.hop0 * q, rootSpin + f.spin0 * q
	else f.hop0, f.spin0 = f.hop, 0; hop = f.hop * math.exp(-dt * 12); if hop < 0.01 then hop = 0 end end
	f.hop, f.spin = hop, rootSpin
	ribbons(f, slow)
	if f.strings and near(r.root.Position) < 130 then bowStep(f, act, carry, now) end
	-- เอนตัวตามทิศที่วิ่งและเลี้ยว
	local lv = r.root.CFrame:VectorToObjectSpace(v)
	local lean = (act or mounted or seated or air) and 0 or math.clamp(-lv.Z / 16, -0.5, 1.2) * (speed > 2 and 1 or 0)
	local side = (act or mounted or seated or air or speed < 6) and 0 or math.clamp(r.root.AssemblyAngularVelocity.Y * 0.035, -0.22, 0.22)
	local lk = 1 - math.exp(-dt * 7); f.lean, f.side = f.lean + (lean - f.lean) * lk, f.side + (side - f.side) * lk
	if near(r.root.Position) < 70 then mood(f, f.hurt and "hurt" or act and act.step and act.kind == "step" and not f.st.gun and "yell" or f.w and f.fight > now and "fight" or nil) end
	-- สะดุ้งเมื่อโดนตี
	local hurt = 0; if f.hurt then local h = (now - f.hurt) / 0.32; if h < 1 then hurt = math.sin(math.pi * h ^ 0.6) * 0.42 else f.hurt = nil end end
	for n, part in pairs(ALL) do
		local j, goal = r.j[n], out and out[n]
		if goal and not ride and not carry then
			if part == "low" and not legs then goal = nil
			elseif key.fist and not act then -- เดินตั้งการ์ด: มือสองข้างอยู่ระดับคาง
			elseif not act and speed > 1.2 and not f.aim and not f.pull0 and (n == "Neck" or LEFT[n] and key.left ~= "grip" and not key.off) then goal = nil
			elseif not act and not f.ready and not (RIGHT[n] or LEFT[n] and (key.left == "grip" or key.off)) then goal = nil
			elseif act and act.kind == "roll" and (not f.w or f.stowed) and part == "up" and n ~= "Waist" and n ~= "Neck" then goal = nil end
		end
		if n == "Root" then
			if rootSpin ~= 0 or spinX ~= 0 then goal = (goal or CFrame.identity) end
		end
		local w = f.wt[n] or 0
		local anim = j.Transform
		if goal then
			if w < 0.01 then f.cur[n] = anim end
			w = math.min(1, w + dt * (act and 16 or 7)); f.cur[n] = (f.cur[n] or anim):Lerp(goal, 1 - math.exp(-dt * (ride and part == "low" and 26 or rate)))
		else w = math.max(0, w - dt * 6) end
		f.wt[n] = w
		local x = w > 0 and anim:Lerp(f.cur[n], w * w * (3 - 2 * w)) or anim
		if n == "Root" and (rootSpin ~= 0 or spinX ~= 0 or hop ~= 0) then x = CF(0, hop, 0) * x * ANG(0, rootSpin, 0) * ANG(spinX, 0, 0) end
		local tilt = n == "Root" and (math.abs(f.lean) > 0.01 or math.abs(f.side) > 0.005)
		if tilt then x = ANG(-0.13 * f.lean, 0, f.side) * x end
		if n == "Waist" and hurt > 0 then x = x * ANG(hurt * (f.hurtDir or 1), hurt * 0.4, 0) end
		if w > 0 or hurt > 0 or rootSpin ~= 0 or spinX ~= 0 or hop ~= 0 or tilt then j.Transform = x end
	end
end

---------------- ท่าของศัตรู (หุ่น R6 และบอสชั่วคราว) ----------------
local R6 = { root = "RootJoint", ra = "Right Shoulder", la = "Left Shoulder", rl = "Right Hip", ll = "Left Hip", neck = "Neck" }
local function foe(m)
	local f = { m = m, j = {}, seen = 0 }
	F.foes[m] = f
	return f
end
local function wear(f)
	local id, hand = f.m:GetAttribute("Weapon"), f.m:FindFirstChild("Right Arm")
	local w = id and (G.weapons[id] or G.foeArms[id]); local set = w and Assets:FindFirstChild(w.model or id)
	if not (set and hand) then f.none = true; return end
	local s = f.m:GetScale()
	local folder = Instance.new("Folder"); folder.Name = "WeaponView"
	local at = CF(0, -1.0 * s, -0.1 * s) * ANG(rad(w.style == "pole" and -6 or 12), 0, 0)
	attach(set.Main, hand, at, folder, s)
	f.blade = blade(set.Main, hand, at, folder, f.m:GetAttribute("Boss") and Color3.fromRGB(255, 120, 80) or w.fx or WHITE, s)
	local lh = f.m:FindFirstChild("Left Arm")
	if set:FindFirstChild("Off") and lh then attach(set.Off, lh, at, folder, s); f.blade2 = blade(set.Off, lh, at, folder, WHITE, s) end
	folder.Parent = f.m; f.folder = folder
end
local function ease(t) t = math.clamp(t, 0, 1); return t * t * (3 - 2 * t) end
-- คืน แขนขวา แขนซ้าย (ยกไปข้างหน้า, กางออก) ลำตัว (หัน, ก้ม) สูง
local ACT = {
	swing = function(u, w) if u < w then local t = ease(u / w); return 172 * t, 10 * t, -20 * t, 0, -34 * t, -10 * t end; local t = math.min(1, (u - w) / 0.13); local b = 1 - ease((u - w - 0.22) / 0.3); return (172 - 150 * t) * b, (10 + 26 * t) * b, -20 * b, 0, (-34 + 72 * t) * b, (-10 + 34 * t) * b end,
	slam = function(u, w) if u < w then local t = ease(u / w); return 185 * t, -6 * t, 185 * t, 6 * t, 0, -24 * t, 1.1 * math.sin(math.pi * t * 0.5) end; local t = math.min(1, (u - w) / 0.1); local b = 1 - ease((u - w - 0.45) / 0.35); return (185 - 150 * t) * b, 0, (185 - 150 * t) * b, 0, 0, (-24 + 66 * t) * b, (1.1 - 1.7 * t) * b end,
	charge = function(u, w) if u < w then local t = ease(u / w); return -50 * t, 20 * t, 40 * t, 0, -30 * t, 24 * t, -0.4 * t end; local b = 1 - ease((u - w - 0.65) / 0.35); return 88 * b, 0, 70 * b, 0, 10 * b, 34 * b, -0.3 * b end,
	spin = function(u, w) if u < w then local t = ease(u / w); return 80 * t, 60 * t, 80 * t, 60 * t, -70 * t, 8 * t end; local q = math.min(1, (u - w) / 0.7); local b = 1 - ease((u - w - 0.7) / 0.25); return 84 * b, 72 * b, 84 * b, 72 * b, -70 * b + 790 * q, 10 * b end,
	call = function(u, w) local b = math.min(ease(u / (w * 0.7)), 1 - ease((u - w - 0.3) / 0.4)); return 150 * b, 50 * b, 150 * b, 50 * b, 0, -22 * b, 0.2 * b end,
	flinch = function(u, _, r) local b = math.sin(math.pi * math.min(1, u / r) ^ 0.55); return 34 * b, 24 * b, 30 * b, 30 * b, 22 * b, -22 * b end,
	stun = function(u, _, r) local b = math.min(ease(u / 0.25), 1 - ease((u - r + 0.3) / 0.3)); return 22 * b, 10, 26 * b, 10, math.sin(u * 5) * 10 * b, 44 * b, -0.9 * b end,
}
ACT.blink, ACT.orbs, ACT.rocks, ACT.loot = ACT.call, ACT.call, ACT.slam, ACT.slam
function F.foeAct(m, name, wind, rest)
	local f = F.foes[m]
	if f then f.act = { name = name, t = 0, wind = wind, dur = wind + rest, rest = rest } end
end
function F.foeTip(m) local f = F.foes[m]; local b = f and f.skin and f.skin.main; return b and (b.hand.CFrame * b.tip).Position end
function F.foeStop(m, t) local f = F.foes[m]; if f then f.freeze = os.clock() + t end end
local function foeStep(f, dt, now)
	local m = f.m
	local root = m:FindFirstChild("HumanoidRootPart")
	if not root then return end
	if f.skin then -- มีหุ่นใหม่แล้ว Foes.client.lua ขยับให้
		if f.folder then f.folder:Destroy(); f.folder = nil; for _, b in ipairs({ f.blade, f.blade2 }) do b.a:Destroy(); b.b:Destroy() end; f.blade, f.blade2 = nil, nil end
		return
	end
	local far = near(root.Position)
	if far < 130 and not f.folder and not f.none then wear(f) elseif far > 170 and f.folder then f.folder:Destroy(); f.folder = nil; for _, b in ipairs({ f.blade, f.blade2 }) do b.a:Destroy(); b.b:Destroy() end; f.blade, f.blade2 = nil, nil end
	local a = f.act
	if not a or far > 200 or m:GetAttribute("OwnModel") and m:FindFirstChild("Anims") then return end
	a.t = a.t + (((f.freeze or 0) > now) and dt * 0.08 or dt)
	if a.t > a.dur then f.act = nil; if f.blade then f.blade.trail.Enabled = false end; if f.blade2 then f.blade2.trail.Enabled = false end; return end
	local torso = m:FindFirstChild("Torso")
	if not torso then return end
	local fn = ACT[a.name] or ACT.swing
	local ra, ro, la, lo, yaw, lean, up = fn(a.t, a.wind, a.rest)
	if f.blade and ACT[a.name] and a.name ~= "flinch" and a.name ~= "stun" then local on = a.t > a.wind and a.t < a.wind + (a.name == "spin" and 0.75 or 0.24); f.blade.trail.Enabled = on; if f.blade2 then f.blade2.trail.Enabled = on end end
	local s = m:GetScale()
	local function set(parent, name, cf, mix) local j = parent:FindFirstChild(name); if j then j.Transform = mix and j.Transform * cf or cf end end
	-- แกน Z ของข้อไหล่ R6 คือยกแขนไปข้างหน้า แกน Z ของ RootJoint คือหันตัว
	set(torso, R6.ra, ANG(rad(ro), 0, 0) * ANG(0, 0, rad(ra))); set(torso, R6.la, ANG(rad(lo), 0, 0) * ANG(0, 0, rad(-la)))
	set(root, R6.root, CF(0, 0, (up or 0) * s) * ANG(0, 0, rad(yaw)) * ANG(rad(lean), 0, 0))
	if a.name == "slam" or a.name == "stun" then set(torso, R6.rl, ANG(0, 0, rad(lean * 0.6))); set(torso, R6.ll, ANG(0, 0, rad(-lean * 0.4))) end
end

F.step, F.track, F.cut, F.arm, F.ribbons, F.lance, F.ghost, F.mood = step, track, cut, arm, ribbons, lance, ghost, mood -- ใช้กับตัวละครอื่นที่ไม่ใช่ผู้เล่น
for _, m in ipairs(CS:GetTagged("EnemyBody")) do foe(m) end
CS:GetInstanceAddedSignal("EnemyBody"):Connect(foe)
CS:GetInstanceRemovedSignal("EnemyBody"):Connect(function(m) F.foes[m] = nil end)
-- ต้องเป็น PreSimulation: ตั้งท่าหลังแอนิเมชันปกติทำงานเสร็จในเฟรมนั้น
Run.PreSimulation:Connect(function(dt)
	local now = os.clock()
	dt = math.min(dt, 0.05)
	for _, p in ipairs(Players:GetPlayers()) do
		local c = p.Character
		if c and c.Parent then
			local f = F.list[c] or track(c)
			local ok, err = pcall(step, f, dt, now)
			if not ok and not f.bad then f.bad = true; warn("ท่าต่อสู้: " .. tostring(err)) end
		end
	end
	for c in pairs(F.list) do if not c.Parent then F.list[c] = nil end end
	for m, f in pairs(F.foes) do
		if not m.Parent then F.foes[m] = nil else
			local ok, err = pcall(foeStep, f, dt, now)
			if not ok and not f.bad then f.bad = true; warn("ท่าศัตรู: " .. tostring(err)) end
		end
	end
end)
return F
