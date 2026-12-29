-- นักแสดงของฉากเปิดเรื่อง (Intro.client.lua): คน ม้า ช้าง ทหารไกล ๆ และฉาก   ทุกอย่างอยู่นอกแมพ เห็นเฉพาะเครื่องของคนดู
local RS, Run = game:GetService("ReplicatedStorage"), game:GetService("RunService")
local Shared = RS:WaitForChild("Shared")
local Art, Sets = require(Shared:WaitForChild("IntroArt")), require(Shared:WaitForChild("IntroSets"))
local Rig = require(Shared:WaitForChild("HorseRig"))
local Faces = require(Shared:WaitForChild("Faces"))
local P, Bodies = require(script.Parent:WaitForChild("Poses")), require(script.Parent:WaitForChild("Bodies"))
local Parts, Horse, Folk = require(script.Parent:WaitForChild("FoeParts")), require(script.Parent:WaitForChild("HorseAnim")), require(script.Parent:WaitForChild("Folk"))
local V3, CF, ANG, rad, sin, cos, pi, clamp = Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.cos, math.pi, math.clamp
local A = { keys = {} }
local FAR = CF(12000, 3000, -3000); A.far = FAR -- ที่พักของที่ยังไม่เข้าฉาก (สูงบนฟ้า ไม่ใช่ใต้ดิน เกมลบของที่ต่ำกว่า -300)
local folder
local JOINTS = {}
for _, l in ipairs({ P.UPPER, P.LOWER }) do for _, n in ipairs(l) do table.insert(JOINTS, n) end end
function A.open() folder = Instance.new("Folder"); folder.Name = "IntroStage"; folder.Parent = workspace; return folder end
function A.close() if folder then folder:Destroy(); folder = nil end end

---------------- ก้อน ----------------
function A.block(size, color, o)
	local p = Instance.new("Part"); p.Size, p.Color, p.Material, p.TopSurface, p.BottomSurface = size, color, Enum.Material.SmoothPlastic, 0, 0
	p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CFrame = true, false, false, false, FAR
	for k, v in pairs(o or {}) do p[k] = v end
	p.Parent = folder; return p
end
-- วางฉากทั้งชุดที่ base ทำทีละนิดไม่ให้เครื่องค้าง   lite = เครื่องมือถือ ตัดของชิ้นเล็กออกครึ่งหนึ่ง
function A.set(name, base, lite)
	local m = Instance.new("Folder"); m.Name = name; m.Parent = folder
	for i, r in ipairs(Sets[name]) do
		local big = math.max(r[5], r[6], r[7])
		if not (lite and i % 2 == 0 and big < 3) then
			local p
			if r[1] == "K" then p = Instance.new("CornerWedgePart") else p = Instance.new("Part") end
			p.Size, p.Color, p.Material = V3(r[5], r[6], r[7]), Color3.fromHex(r[11]), r[12] and Enum.Material.Neon or Enum.Material.SmoothPlastic
			if r[1] ~= "K" then p.TopSurface, p.BottomSurface = 0, 0 end
			if r[1] == "C" then p.Shape = Enum.PartType.Cylinder elseif r[1] == "W" then p.Shape = Enum.PartType.Wedge
			elseif r[1] == "E" then local s = Instance.new("SpecialMesh"); s.MeshType, s.Parent = Enum.MeshType.Sphere, p end
			p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, big > 100, big > 2.4 and not r[12]
			p.CFrame = base * CF(r[2], r[3], r[4]) * ANG(rad(r[8]), rad(r[9]), rad(r[10])); p.Parent = m
			if i % 90 == 0 then Run.Heartbeat:Wait() end
		end
	end
	return m
end

---------------- คน ----------------
local Man = {}; Man.__index = Man
-- look = หน้าตาผู้เล่น (ใช้กับตัวเอกเท่านั้น): หัว ผม หนวด และสีผิวเป็นของผู้เล่น ชุดเป็นของฉาก
local function spec(id, look)
	local a = Art[id]; if not look then return Parts.look(a) end
	a = table.clone(a); a.p = table.clone(a.p); a.keepFace = true
	for i, r in ipairs(a.p) do if r[12] == "SKIN" then r = table.clone(r); r[12] = look.skin; a.p[i] = r end end
	local s = Parts.look(a); local l = table.clone(look)
	l.shirt, l.pant, l.sash, l.acc = "none", "none", "none", {}
	if id == "hero" then l.hair = "bald" end -- ผมอยู่ใต้หมวกเหล็ก
	s.look = l; return s
end
function A.man(id, look)
	local s = type(id) == "string" and spec(id, look) or id
	local u = Bodies.build(s); if not u then return end
	u.m.Parent = folder; u.id = id; setmetatable(u, Man); u:hide(); return u
end
function Man:hide() if not self.off then self.off = true; self.root.CFrame = FAR; for _, l in ipairs(self.loose) do l.b.CFrame = FAR end end end
-- root = ตำแหน่งกลางตัวจริง ๆ (ใช้ตอนล้ม ลอย หรือขี่สัตว์)
function Man:put(root, key, c)
	self.off = nil; self.root.CFrame = root
	local out, weapon = P.solve(c or self.c, key, { grip = key.grip or 0.5, legs = true })
	if key.nod or key.turn then out.Neck = out.Neck * ANG(0, rad(key.turn or 0), 0) * ANG(rad(key.nod or 0), 0, 0) end
	for _, n in ipairs(JOINTS) do if out[n] then self.r.j[n].Transform = out[n] end end
	for _, l in ipairs(self.loose) do if l.hand then l.b.CFrame = CF(l.hand.Position) * root.Rotation end end
	return weapon and root * weapon -- ปลายอาวุธชี้ไปทาง -Z ของค่านี้
end
function Man:mood(name) if self.face == name then return end; self.face = name; local f = self.m:FindFirstChild("LookParts"); f = f and f:FindFirstChild("Face"); if f and Faces.custom(f) then Faces.express(f, name) end end
-- ซ่อนหรือโชว์อาวุธในมือ
function Man:arm(on) if self.armed == on then return end; self.armed = on; for _, p in ipairs(self.m.Held:GetDescendants()) do if p:IsA("BasePart") then p.LocalTransparencyModifier = on and 0 or 1 end end end
function Man:pose(ground, key) return self:put(ground * CF(0, -self.c.floor, 0), key) end

---------------- สัตว์ขี่ ----------------
local Beast = {}; Beast.__index = Beast
local SEAT = 1.6 -- ตรงกับ Ride.lua
function A.beast(kind)
	local src = RS:WaitForChild("Assets"):WaitForChild(kind .. "Mount", 20); if not src then return end
	local m = src:Clone(); local body = m.PrimaryPart; local rest = CF(body.Position)
	local core = A.block(V3(0.2, 0.2, 0.2), Color3.new(), { Transparency = 1, CastShadow = false })
	for _, p in ipairs(m:GetDescendants()) do
		if p:IsA("BasePart") then
			p.CanCollide, p.CanTouch, p.CanQuery, p.Massless, p.Anchored = false, false, false, true, false
			if p ~= body and not Rig.join(m, body, p) then local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = body, p, body.CFrame:ToObjectSpace(p.CFrame), body end
		end
	end
	local j = Instance.new("Motor6D"); j.Name, j.Part0, j.Part1, j.Parent = "MountRoot", core, body, body
	m.Parent = folder
	local b = setmetatable({ m = m, body = body, core = core, rest = rest, lift = kind:find("Elephant") and 11.95 or 5.2, big = kind:find("Elephant") ~= nil }, Beast); b:hide(); return b
end
function Beast:hide() if not self.off then self.off = true; self.core.CFrame = FAR end end
-- วางบนพื้น ground แล้วขยับขาตามความเร็ว   tilt = เอียงทั้งตัว (ยกขาหน้า)
function Beast:go(ground, speed, dt, tilt)
	self.off = nil; self.at = ground * (tilt or CFrame.identity); self.core.CFrame = self.at * self.rest
	local T, st = Horse.film(self.m, self.body, speed, dt); self.st = st
	self.frame = self.at * self.rest * T * self.rest:Inverse() -- พื้นที่ขยับตามหลังสัตว์
end
-- คนขี่: key = ท่าแขนกับลำตัว (ไม่มี = จับบังเหียน)
function Beast:carry(u, key)
	local c = u.ride; if not c then c = table.clone(u.c); c.floor = c.floor - self.lift; u.ride = c end
	local st, low = self.st, u.m.LowerTorso
	local pelvis = low.Size.Y / 2 - c.a.Root.Position.Y + c.b.Root.Position.Y
	local seat, g, beat, w = c.floor + self.lift + SEAT, st.gait or 0, 2 * pi * st.t, clamp(st.s / 5, 0, 1)
	local k = key and table.clone(key) or {}; local b = k.body or { 0, 0, 0 }
	if self.big then
		local function leg(s, z) return { CF(-s * 0.3, seat + 0.34, z) * ANG(0, rad(s * 62), 0), V3(s, 0.12, -0.35) } end
		k.hipAt, k.legs = V3(0, seat + 0.36 + pelvis, 0.25), { Left = leg(-1, -0.98), Right = leg(1, -0.62) }
		k.body = { b[1], b[2] + 2, (b[3] or 0) + sin(beat) * 2.5 * w }
		if not k.left then k.left = { -0.62, -1.12, -0.62 } end
	else
		local bob, push = 0.07 * math.abs(sin(beat)) * w * (1 - g) + 0.1 * sin(beat + 2.4) * g, 0.16 * sin(beat + 0.6) * g
		local function leg(s) return { CF(s * 1.78, seat - 1.3 + 0.03 * sin(beat) * w, -0.12 + 0.2 * g) * ANG(0, rad(-s * 12), 0) * ANG(rad(6 + 6 * g), 0, 0), V3(s * 0.7, 0.35, -0.8) } end
		k.hipAt, k.legs = V3(0, seat + 0.06 + 0.08 * g + bob + pelvis, 0.2 + 0.1 * g), { Left = leg(-1), Right = leg(1) }
		k.body = { b[1], b[2] + (key and 2 + 10 * g or 3 + 20 * g) + 3 * sin(beat + 1) * g, b[3] or 0 }
		if not k.left then k.left = { -0.3, -0.72 + 0.12 * g, -0.86 - 0.18 * g - push } end
		if not k.r and not k.right then k.right = { 0.3, -0.72 + 0.12 * g, -0.86 - 0.18 * g - push } end
	end
	k.feet, k.hip = nil, nil
	return u:put(self.frame * CF(0, -c.floor, 0), k, c)
end

---------------- ทหารไกล ๆ: สามชิ้นใหญ่ ตัว ขาซ้าย ขาขวา ----------------
local Mob = {}; Mob.__index = Mob
function A.mob(id)
	local bones = {}
	for _, n in ipairs({ "B", "L", "R" }) do bones[n] = Parts.bone(folder, "Mob") end
	for _, r in ipairs(Sets.crowd[id]) do
		local b, q = bones[r[1]], r
		if r[1] ~= "B" then q = table.clone(r); q[4] = r[4] - 1.95 end -- ขาหมุนที่สะโพก
		local p = Parts.add(b, q); p.CastShadow = r[6] * r[7] * r[8] > 0.6
	end
	return setmetatable({ b = bones, off = true }, Mob)
end
function Mob:hide() if not self.off then self.off = true; for _, b in pairs(self.b) do b.CFrame = FAR end end end
-- p = จังหวะก้าว (รอบ), k = กว้างของก้าว (0 = ยืน), lean = เอนไปหน้า, sit = คร่อมบนหลังม้า
function Mob:go(cf, p, k, lean, sit)
	self.off = nil; local s = sin(p * 2 * pi); k = k or 0
	local at = cf * CF(0, k * 0.22 * math.abs(cos(p * 2 * pi)), 0) * ANG(-rad(lean or 0), 0, 0)
	self.b.B.CFrame = at
	for n, q in pairs({ L = -1, R = 1 }) do self.b[n].CFrame = at * CF(sit and q * 0.7 or 0, 1.95 + (sit and 0.5 or 0), 0) * ANG(sit and 0.5 or q * s * k, 0, sit and q * 0.45 or 0) end
end

---------------- ท่า ----------------
local K = A.keys
-- วิ่งเต็มฝีเท้า p = จังหวะ (รอบ)
function K.run(p, lean, hands)
	local s = cos(p * 2 * pi)
	local function foot(q, x)
		q = q % 1
		if q < 0.4 then local u = q / 0.4; local e = math.max(0, u - 0.6) / 0.4; return { x, -1.35 + 2.95 * u, 0, 0.35 * e, 46 * e, 0, 0.1, -1 } end
		local u = (q - 0.4) / 0.6; return { x, 1.6 - 2.95 * u * u * (3 - 2 * u), 0, 0.35 * (1 - u) + 1.35 * sin(pi * u ^ 0.8), 60 * (1 - u), 0, 0.25, -1 }
	end
	local o = { body = { -14 * s, lean or 20, 0 }, hip = { 0, -0.3 + 0.12 * sin(p * 4 * pi), -0.1, 10 * s }, feet = { l = foot(p + 0.5, -0.42), r = foot(p, 0.42) } }
	o.right = { 0.98, -0.62 + 0.28 * s, -0.12 + 0.72 * s }; o.left = { -0.98, -0.62 - 0.28 * s, -0.12 - 0.72 * s } -- แขนสวนกับขา
	if hands then for k, v in pairs(hands) do o[k] = v end; if hands.r then o.right = nil end end
	return o
end
function K.stand(t) return Folk.poses.stand(t) end
function K.sit(t, c, m) local k = Folk.poses.sit(t, c, m); return k end
-- ผสมสองท่า
function K.mix(a, b, t)
	t = clamp(t, 0, 1); local o = P.mix(a, b, t); o.grip = (t < 0.5 and a or b).grip
	for _, n in ipairs({ "nod", "turn" }) do if a[n] or b[n] then o[n] = (a[n] or 0) + ((b[n] or 0) - (a[n] or 0)) * t end end
	local x, y = a.right, b.right; if x and y then o.right = { x[1] + (y[1] - x[1]) * t, x[2] + (y[2] - x[2]) * t, x[3] + (y[3] - x[3]) * t } elseif x or y then if t < 0.5 then o.right = x else o.right = y end end
	if not (a.r and b.r) then if t < 0.5 then o.r, o.b = a.r, a.b else o.r, o.b = b.r, b.b end end
	return o
end
-- ลอยคว้าง แขนขากาง
function K.fly(t, k) local s = sin(t * 7) * (k or 1); return { body = { 8 * s, -14, 6 * s }, hip = { 0, 0, 0, 0 }, right = { 1.75, 0.55 + 0.25 * s, -0.5 }, left = { -1.75, 0.6 - 0.25 * s, -0.4 }, feet = { l = { -0.75, -0.9 + 0.4 * s, 10, 0.9, 20, 0, 0.1, -1 }, r = { 0.75, 0.7 - 0.4 * s, -10, 0.5, 50, 0, 0.1, -1 } } } end
return A
