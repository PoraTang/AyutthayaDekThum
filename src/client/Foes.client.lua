-- กองโจรหุ่นใหม่: วาดทับหุ่นก้อนของเซิร์ฟเวอร์ (ฝั่งเครื่องผู้เล่นเท่านั้น)  วิ่ง ตั้งการ์ด เดินวน ฟันหลายท่า เซ และล้มกระเด็น
-- เซิร์ฟเวอร์ยังเป็นคนตัดสินตำแหน่ง จังหวะโดน และความเสียหายเหมือนเดิม
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local UIS = game:GetService("UserInputService")
local Debris = game:GetService("Debris")
local Shared = RS:WaitForChild("Shared")
local W = require(Shared:WaitForChild("Wardrobe"))
local Moves = require(Shared:WaitForChild("Moves"))
local P = require(script.Parent:WaitForChild("Poses"))
local Art = require(Shared:WaitForChild("FoeArt"))
Art.m_fist = require(Shared:WaitForChild("MasterArt")).m_fist -- ครูหมัดเหล็กตอนสู้บนเสา
do local S = require(Shared:WaitForChild("SitaArt")); Art.sb1, Art.sb2, Art.buffalo = S.sb1, S.sb2, S.buffalo end -- โจรบุกบ้านสีทา
do local S = require(Shared:WaitForChild("MonkeyArt")); for _, k in ipairs({ "kong", "mk1", "mk2", "mk3" }) do Art[k] = S[k] end end -- รังโจรลิง
local BOSS = { sg_lead = true, boss_buffalo = true, boss_monkey = true } -- บอสที่ใช้หุ่นแบบเดียวกับกองโจร
local Parts = require(script.Parent:WaitForChild("FoeParts"))
local Bodies = require(script.Parent:WaitForChild("Bodies"))
local F = require(script.Parent:WaitForChild("Fighter"))
local cam = workspace.CurrentCamera
local V3, CF, ANG, rad, sin, cos, pi, clamp = Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.cos, math.pi, math.clamp
local touch = UIS.TouchEnabled and not UIS.MouseEnabled
local CAP, NEAR, FAR = touch and 5 or 12, touch and 95 or 140, touch and 130 or 185
local TINT = Color3.fromRGB(255, 150, 110) -- สีรอยฟันของศัตรู ให้แยกจากของผู้เล่นได้
local function H(h) return Color3.fromHex(h) end

---------------- หน้าตา (จาก FoeArt ตามแบบที่เซิร์ฟเวอร์เลือก) ----------------
local LOOKS, HANDS = {}, { CarryL = true, LeftHand = true }
local function look(id)
	local a = Art[id or ""]; if not a or a.kind then return end
	if not LOOKS[id] then local l = Parts.look(a, HANDS); l.glow, l.foe = a.skin == "78B09C", true; LOOKS[id] = l end
	return LOOKS[id]
end
-- โล่ คบเพลิง และดวงไฟ: ตามมือซ้ายแต่ตั้งตรงเสมอ
local function carry(u, id)
	if Art[id].exact then return end
	local rows = {}; for _, r in ipairs(Art[id].p) do if HANDS[r[1]] then table.insert(rows, r) end end
	if id == "e12" then rows = Art.torch end
	if #rows == 0 then return end
	local b = Parts.bone(u.m, "Carry"); for _, r in ipairs(rows) do Parts.add(b, r) end
	u.carry = b; u.shield = rows[1][1] == "CarryL"
	if not u.shield then local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Parent = id == "e12" and Color3.fromRGB(255, 160, 70) or Color3.fromRGB(90, 240, 180), 14, 1.1, b end
end
local function held(u, key)
	for _, l in ipairs(u.loose) do l.b.CFrame = CF((l.hand.CFrame * (l.at or CFrame.identity)).Position) * u.root.CFrame.Rotation end
	if u.spec.art.exact and key then local off = key.left == "grip"; if off ~= u.stow then u.stow = off; for _, p in ipairs(u.m.Held:GetChildren()) do p.LocalTransparencyModifier = off and 1 or 0 end end end -- มือซ้ายต้องจับด้าม เก็บของที่ถืออยู่ก่อน
	local h = u.carry and u.m:FindFirstChild("LeftHand"); if not h then return end
	local r = u.root.CFrame.Rotation; u.carry.CFrame = CF(h.Position) * r * CF(0, 0, u.shield and -0.55 or 0)
end

---------------- ท่าประกอบ ----------------
local UP = {}
for _, l in ipairs({ P.UPPER, P.LOWER }) do for _, n in ipairs(l) do table.insert(UP, n) end end
local function angle(a) return (a + pi) % (2 * pi) - pi end
local function ease(t) t = clamp(t, 0, 1); return t * t * (3 - 2 * t) end
local function near(p) return (p - cam.CFrame.Position).Magnitude end
local HANG = { -1.5, -0.9, -0.25 }
-- ท่าเซ: s = ข้างที่โดน, big = โดนหนัก
local function stagger(st, s, big)
	local g = st.guard
	local function key(t, o) local k = table.clone(o); k.t = t; return k end
	local q = big and 1.5 or 1
	local hit = { r = { 1.45, 0.35 + 0.2 * q, 0.1 }, b = { -70, 56, 30 }, body = { 30 * s * q, -17 * q, 9 * s }, hip = { 0.12 * s, -0.5 - 0.2 * (q - 1), 0.34 * q, 16 * s }, feet = { l = { -0.66, -0.5, 10, 0.25 }, r = { 0.78, 1.4 + 0.2 * q, -40 } }, left = { -1.45, 0.3 * q, -0.1 }, ease = "out" }
	if st.guard.off then hit.left = nil; hit.off = { { -1.45, 0.35, 0.1 }, { 70, 56, -30 } } end
	local low = table.clone(hit); low.body, low.hip, low.left, low.ease = { 14 * s, 26 * (q - 0.4), 5 * s }, { 0, -0.62 * q, 0.24, 8 * s }, not low.off and { -0.75, -0.85, -0.85 } or nil, "io"
	low.r, low.b = { 1.2, -0.75, -0.6 }, { 10, -34, 55 }; if low.off then low.off = { { -1.1, -0.75, -0.6 }, { -10, -34, -55 } } end
	local back = key(1, g); back.ease = "io"
	return { key(0, g), key(big and 0.16 or 0.26, hit), key(big and 0.6 or 0.62, low), back }
end
-- เท้าก้าวตามทิศที่ไปจริง: d = ทิศ (เทียบกับตัว), p = จังหวะ, amp = ครึ่งช่วงก้าว
local function gait(k, d, p, amp, duty, lift, base)
	local function foot(q, b)
		q = q % 1; local a, up = 0, 0
		if q < duty then a = amp * (1 - 2 * q / duty) else local u = (q - duty) / (1 - duty); a = -amp * cos(u * pi); up = sin(u * pi) ^ 0.8 * lift * (1.25 - 0.5 * u) end
		return { b[1] + d.X * a, b[2] + d.Z * a, b[3], up }
	end
	k.feet = { l = foot(p, base.l), r = foot(p + 0.5, base.r) }
end
local RUNF, FIGHTF = { l = { -0.34, 0.1, 2 }, r = { 0.34, 0.1, -2 } }, { l = { -0.66, -0.55, 8 }, r = { 0.72, 0.6, -34 } }
-- ท่านอนหมดสติ
local DOWN = { r = { 1.6, 0.55, 0.15 }, b = { -94, 0, 0 }, body = { 8, -6, 4 }, hip = { 0, 0, 0, 0 }, feet = { l = { -0.72, 0.1, 22 }, r = { 0.6, -0.75, -16, 0.55 } }, left = { -1.55, 0.35, 0.1 } }
local FLUNG = { r = { 1.35, 0.8, -0.9 }, b = { -40, 74, 20 }, body = { 14, 24, 6 }, hip = { 0, 0, 0.3, 8 }, feet = { l = { -0.5, -1.3, 8, 0.7 }, r = { 0.6, -0.9, -10, 1.0 } }, left = { -1.4, 0.7, -1.0 } }

---------------- สร้างและเก็บ ----------------
local list, dead = {}, {}
local function hide(m) for _, p in ipairs(m:GetDescendants()) do if p:IsA("BasePart") then p.LocalTransparencyModifier = 1 end end end
local function show(m) for _, p in ipairs(m:GetDescendants()) do if p:IsA("BasePart") then p.LocalTransparencyModifier = 0 end end end
local flash = {}
for i = 1, 3 do local h = Instance.new("Highlight"); h.FillColor, h.FillTransparency, h.OutlineTransparency, h.DepthMode, h.Enabled, h.Parent = Color3.fromRGB(255, 236, 214), 0.35, 1, Enum.HighlightDepthMode.Occluded, false, Bodies.folder; flash[i] = { h = h, t = 0 } end
local function blink(m) local b = flash[1]; for _, x in ipairs(flash) do if x.h.Adornee == m then b = x; break end; if x.t < b.t then b = x end end; b.h.Adornee, b.h.Enabled, b.t = m, true, os.clock() end
local function make(m)
	local kind, id = m:GetAttribute("Enemy"), m:GetAttribute("Form")
	local spec = table.clone(look(id)); spec.look = table.clone(spec.look); local g = m:GetScale(); spec.grow = g; for _, k in ipairs({ "h", "w", "hd", "d" }) do spec.look[k] = (spec.look[k] or 1) * g end -- ตัวใหญ่ขยายทุกด้าน ไม่ใช่ยืดแค่ความสูง
	local u = Bodies.build(spec)
	local hum, root = m:FindFirstChildOfClass("Humanoid"), m:FindFirstChild("HumanoidRootPart")
	if not u then return end
	if not (m.Parent and hum and root and F.foes[m]) or hum.Health <= 0 then u.m:Destroy(); return end
	u.char, u.rig, u.ribbons, u.arcs, u.tint, u.src, u.hum, u.foe = u.m, u.r, {}, {}, TINT, m, hum, F.foes[m]
	if m:GetAttribute("Weapon") == "fist" then u.w, u.st = require(Shared.GameData).fist, require(Shared.Moves).styles.fist else F.arm(u, m:GetAttribute("Weapon")) end
	if not u.st then u.m:Destroy(); error("ไม่มีอาวุธ " .. tostring(m:GetAttribute("Weapon"))) end
	carry(u, id)
	if u.spec.glow then local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Parent = Color3.fromRGB(90, 230, 176), 11, 0.8, u.m.UpperTorso end
	u.pos, u.v, u.p, u.stand, u.side, u.jolt = root.Position, Vector3.zero, math.random(), m:GetAttribute("Stand") or 3, 1, 0
	u.hp, u.yaw, u.tough = hum.Health, select(2, root.CFrame:ToOrientation()), kind == "cave" or kind == "naga" or m:GetAttribute("Lead")
	u.watch = hum.HealthChanged:Connect(function(h) if h < u.hp - 0.5 then u.jolt, u.side = os.clock(), -u.side; if near(u.pos) < 90 then blink(u.m) end end; u.hp = h end)
	hide(m); u.foe.skin = u; list[m] = u
end
local function drop(m, u) list[m] = nil; u.watch:Disconnect(); if u.foe.skin == u then u.foe.skin = nil end; u.m:Destroy() end

---------------- เลือกท่าฟัน ----------------
-- แผนที่เวลา: ง้างช้าให้ผู้เล่นอ่านออก แล้วสะบัดเร็ว โดนตรงจังหวะที่เซิร์ฟเวอร์คิดความเสียหายพอดี
local function pick(u)
	local bag = {}
	for i, s in ipairs(u.st.steps) do for _ = 1, s.slam and (u.tough and 2 or 1) or s.spin and 2 or 3 do if i ~= u.last or #u.st.steps == 1 then table.insert(bag, i) end end end
	u.last = bag[math.random(#bag)]; return u.st.steps[u.last]
end
local function clockOf(s, t, wind)
	local a = s.trail and math.min(s.trail[1], s.hit) or s.hit * 0.5
	local w0 = math.max(0.05, wind - (s.hit - a))
	if t < w0 then local q = t / w0; return a * (1 - (1 - q) ^ 1.8) end
	return a + (t - w0)
end
local ray = RaycastParams.new(); ray.RespectCanCollide = true
local function cast(a, d)
	local skip = { Bodies.folder, workspace:FindFirstChild("Enemies") }; for _, p in ipairs(Players:GetPlayers()) do if p.Character then table.insert(skip, p.Character) end end
	ray.FilterDescendantsInstances = skip; return workspace:Raycast(a, d, ray)
end
local function dust(p, n)
	local a = Instance.new("Attachment"); a.WorldPosition, a.Parent = p, workspace.Terrain
	local e = Instance.new("ParticleEmitter"); e.Texture, e.Rate, e.Lifetime, e.Speed, e.SpreadAngle = "rbxasset://textures/particles/smoke_main.dds", 0, NumberRange.new(0.4, 0.8), NumberRange.new(4, 9), Vector2.new(84, 84)
	e.Size, e.Transparency, e.Color, e.Drag, e.Parent = NumberSequence.new(0.8, 2.6), NumberSequence.new(0.55, 1), ColorSequence.new(Color3.fromRGB(178, 158, 128)), 3, a
	e:Emit(n); Debris:AddItem(a, 1)
end
local function eyeOf(p) -- ผู้เล่นที่ใกล้ที่สุด
	local best, bd
	for _, plr in ipairs(Players:GetPlayers()) do
		local c = plr.Character; local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid")
		if r and h and h.Health > 0 then local d = (r.Position - p).Magnitude; if not bd or d < bd then best, bd = r.Position, d end end
	end
	return best, bd or 999
end
local function apply(u, out, dt, rate, spin, flip, hop)
	local q = 1 - math.exp(-dt * rate)
	for _, n in ipairs(UP) do
		local goal = out[n]
		if goal then
			local c = u.cur[n]; c = c and c:Lerp(goal, q) or goal; u.cur[n] = c
			if n == "Root" and (spin ~= 0 or flip ~= 0 or hop ~= 0) then c = P.spun(u.c, c, spin, flip, hop) end
			u.r.j[n].Transform = c
		end
	end
end

---------------- ขยับ ----------------
local function animate(u, dt, now)
	local root = u.src:FindFirstChild("HumanoidRootPart"); if not root then return end
	local foe = u.foe
	u.t = u.t + dt
	-- ตำแหน่งและความเร็วจากหุ่นของเซิร์ฟเวอร์
	local pos = root.Position
	local v = (pos - u.pos) / dt; v = V3(v.X, 0, v.Z); if v.Magnitude > 60 then v = Vector3.zero end
	u.pos = pos; u.v = u.v:Lerp(v, 1 - math.exp(-dt * 12))
	local speed = u.v.Magnitude
	local eye, dist = eyeOf(pos)
	-- เว้นระยะในภาพ ไม่ให้ตัวซ้อนกันเองหรือซ้อนผู้เล่น
	local off = u.off2 or Vector3.zero; local at, push = pos + off, Vector3.zero
	for _, o in pairs(list) do if o ~= u then local g = at - (o.pos + (o.off2 or Vector3.zero)); g = V3(g.X, 0, g.Z); local m = g.Magnitude; if m < 4.4 and math.abs(o.pos.Y - pos.Y) < 5 then push = push + (m > 0.05 and g / m or V3(cos(u.t), 0, sin(u.t))) * (4.4 - m) * 0.6 end end end
	if eye and math.abs(eye.Y - pos.Y) < 6 then local g = V3(at.X - eye.X, 0, at.Z - eye.Z); local m = g.Magnitude; if m < 4.8 then push = push + (m > 0.05 and g / m or V3(0, 0, 1)) * (4.8 - m) end end
	off = (off * math.exp(-dt * 1.5)) + push * (1 - math.exp(-dt * 10)); if off.Magnitude > 3 then off = off.Unit * 3 end
	u.off2 = off
	local flat = eye and V3(eye.X - pos.X - off.X, 0, eye.Z - pos.Z - off.Z) or V3(0, 0, -1)
	if dist < 34 and not u.hot then u.hot = true; if not foe.act and u.st.draw then u.draw = 0 end elseif dist > 60 then u.hot = nil end
	local frozen = (foe.freeze or 0) > now
	local d = frozen and dt * 0.06 or dt
	-- ท่าที่เซิร์ฟเวอร์สั่ง
	local a, key, u0 = foe.act, nil, 0
	local spin, flip, hop, rate, lunge = 0, 0, 0, 16, 0
	local _, ry = root.CFrame:ToOrientation()
	local want = ry
	if a then
		a.t = a.t + d
		if a.t >= a.dur then foe.act = nil; a = nil end
	end
	if a then
		u.draw = nil
		if a.name == "flinch" or a.name == "stun" then
			a.keys = a.keys or stagger(u.st, u.side, a.dur > 0.5); key = P.sample(a.keys, clamp(a.t / a.dur, 0, 1)); rate = 45
		else
			if not a.step then a.step = pick(u); if a.name == "slam" then for _, x in ipairs(u.st.steps) do if x.slam then a.step = x end end end; a.reach = clamp(flat.Magnitude - 5, 0, a.step.slam and 5 or 3) end
			local s = a.step; local t = clockOf(s, a.t, a.wind); u0 = clamp(t / s.dur, 0, 1); rate = a.t < 0.12 and 18 or 60
			key = P.sample(s.keys, u0, { dur = s.dur, center = u.st.center })
			spin, flip, hop = Moves.extra(s, u0)
			-- ก้าวเข้าหาเป้าตอนฟัน แล้วถอยกลับ
			lunge = a.reach * (a.t < a.wind and ease((a.t - a.wind + 0.24) / 0.24) or 1 - ease((a.t - a.wind - 0.16) / 0.32))
			if s.trail and not a.cut and t >= s.trail[1] and near(pos) < 120 then
				a.cut = true
				if s.thrust then F.lance(u) else if not s.left or s.both then F.cut(u, s) end; if u.off and (s.left or s.both) then F.cut(u, s, true) end end
			end
			if s.slam and hop > 0.5 and a.t > (a.g or 0) and near(pos) < 70 then a.g = a.t + 0.08; F.ghost(u, TINT) end
			if s.slam and not a.boom and a.t >= a.wind then a.boom = true; if near(pos) < 90 then dust((u.root.CFrame * CF(0, u.c.floor, -4)).Position, 9) end end
		end
	else
		local ready = u.hot
		if ready and flat.Magnitude > 1 and flat.Magnitude < 17 then want = math.atan2(-flat.X, -flat.Z) end -- ประชิดแล้วหันหน้าเข้าหา เดินวนด้วยข้างตัว
		if speed > 1 then
			local dir = CFrame.fromOrientation(0, u.yaw, 0):VectorToObjectSpace(u.v / speed)
			local run = clamp((speed - 5) / 7, 0, 1) * clamp(-dir.Z * 1.6 - 0.2, 0, 1) -- วิ่งจริงเฉพาะไปข้างหน้า
			local amp, duty = 0.72 + 0.78 * run, 0.56 - 0.17 * run
			u.p = (u.p + d * speed * duty / (2 * amp * u.c.leg / 1.72)) % 1
			key = table.clone(ready and (run > 0.35 and u.st.run or u.st.guard) or u.st.free)
			local s, base = cos(u.p * 2 * pi), ready and run <= 0.35 and FIGHTF or RUNF
			gait(key, dir, u.p, amp, duty, 0.3 + 0.62 * run, base)
			local bd = key.body or { 0, 0, 0 }
			local tw = ready and run <= 0.35 and 0.3 or 1
			key.body = { bd[1] - 9 * s * tw, math.max(bd[2], 4 + 13 * run), 0 }
			key.hip = { 0, -0.2 - 0.12 * run + (0.07 + 0.13 * run) * cos((u.p * 2 - (0.12 + 0.3 * run)) * 2 * pi), 0.02, 9 * s * tw }
			key.r = { key.r[1], key.r[2] + 0.05 * math.abs(s), key.r[3] + 0.22 * s * tw }
			if key.off then key.off = { { key.off[1][1], key.off[1][2], key.off[1][3] - 0.22 * s * tw }, key.off[2] }
			elseif not (ready and run <= 0.35) then key.left = { -1.0, -0.72 + 0.2 * run + 0.12 * math.abs(s), -0.22 - (0.35 + 0.4 * run) * s } end
			rate = 24
		else
			key = not ready and u.spec.art.exact and Parts.stand(u.spec.art, u.t) or table.clone(ready and u.st.guard or u.st.free) -- ยังไม่เห็นผู้เล่น ยืนท่าเดียวกับแบบ
			local b = sin(u.t * (ready and 2.6 or 1.7)); local w = sin(u.t * 1.1)
			if not key.raw then key.r = { key.r[1], key.r[2] + 0.04 * b, key.r[3] } end
			local bd, hp = key.body or { 0, 2, 0 }, key.hip or { 0, -0.04, 0, 0 }
			if not key.raw then key.body = { bd[1] + (ready and 3 * w or 0), bd[2] + 1.6 * sin(u.t * 2.6 - 1), bd[3] or 0 }
			key.hip = { hp[1] + 0.06 * w, hp[2] + 0.04 * b, hp[3], hp[4] } end
			key.feet = key.feet or { l = { -0.8, 0.22, 16 }, r = { 0.82, -0.22, -20 } }
			key.left = key.left or not key.off and HANG or nil
			local turn = angle(want - u.yaw)
			if math.abs(turn) > 0.2 then local s = sin(u.t * 13); local f = key.feet; key.feet = { l = { f.l[1], f.l[2], f.l[3], math.max(0, s) * 0.25 }, r = { f.r[1], f.r[2], f.r[3], math.max(0, -s) * 0.25 } } end
			rate = 12
		end
		-- เห็นผู้เล่นแล้วชักอาวุธ
		if u.draw then
			local s = u.st.draw; u.draw = u.draw + d
			if u.draw >= s.dur then u.draw = nil else
				local k = P.sample(s.keys, u.draw / s.dur, { dur = s.dur, center = u.st.center })
				if speed > 1 then k = table.clone(k); k.feet, k.hip = key.feet, key.hip end
				key, rate = k, 30
			end
		end
	end
	local turn = angle(want - u.yaw); u.yaw = u.yaw + turn * (1 - math.exp(-dt * (a and 22 or 10)))
	local shake = frozen and V3(sin(now * 90) * 0.09, 0, cos(now * 77) * 0.07) or Vector3.zero
	-- เอนตัวตามการเลี้ยว
	local bank = clamp(angle(u.yaw - (u.yaw0 or u.yaw)) / dt * 0.03, -0.2, 0.2) * clamp(speed / 12, 0, 1); u.yaw0 = u.yaw
	u.bank = (u.bank or 0) + (bank - (u.bank or 0)) * (1 - math.exp(-dt * 8))
	u.root.CFrame = CF(pos.X + off.X, pos.Y - u.stand - u.c.floor, pos.Z + off.Z) * CF(shake) * ANG(0, u.yaw, 0) * CF(0, 0, -lunge) * CF(0, u.c.floor, 0) * ANG(0, 0, u.bank) * CF(0, -u.c.floor, 0)
	local out = P.solve(u.c, key, { grip = u.st.grip or 0.5, legs = true })
	-- หัวมองผู้เล่น
	local ly, lx = 0, 0
	if u.hot and eye and spin == 0 and flip == 0 then ly = angle(math.atan2(-flat.X, -flat.Z) - u.yaw); ly = math.abs(ly) < 1.9 and clamp(ly, -0.9, 0.9) or 0; lx = clamp(math.atan2(eye.Y - (pos.Y - u.stand + 3), math.max(dist, 2)), -0.35, 0.45) elseif not u.hot then ly = sin(u.t * 0.5) * 0.4 end
	local k = 1 - math.exp(-dt * 7); u.lookY, u.lookX = u.lookY + (ly - u.lookY) * k, u.lookX + (lx - u.lookX) * k
	if not (a and a.name == "flinch") then out.Neck = out.Neck * ANG(0, u.lookY * 0.8, 0) * ANG(u.lookX, 0, 0) end
	-- สะเทือนทุกครั้งที่โดน แม้ไม่เสียจังหวะ
	local j = (now - u.jolt) / 0.26
	apply(u, out, dt, rate, spin, flip, hop)
	if j < 1 then local h = sin(pi * j ^ 0.55) * 0.34; u.r.j.Waist.Transform = u.r.j.Waist.Transform * ANG(h, h * 0.8 * u.side, 0); u.r.j.Neck.Transform = u.r.j.Neck.Transform * ANG(h * 0.6, 0, 0) end
	held(u, key); F.ribbons(u, d)
	if near(pos) < 75 then F.mood(u, j < 1 and "hurt" or a and a.name ~= "flinch" and a.t > a.wind * 0.4 and "yell" or u.hot and "fight" or nil) end
end

---------------- ล้ม ----------------
local function kill(m, u)
	list[m] = nil; u.watch:Disconnect()
	local cf = u.root.CFrame; local pos = cf.Position
	local eye = eyeOf(pos)
	local away = eye and V3(pos.X - eye.X, 0, pos.Z - eye.Z) or -cf.LookVector; away = away.Magnitude > 0.1 and away.Unit or -cf.LookVector
	local far = 5.5 + math.random() * 2
	local wall = cast(pos, away * (far + 3)); if wall then far = math.max(0, (wall.Position - pos).Magnitude - 3) end
	local floor = pos.Y + u.c.floor
	local g = cast(pos + away * far + V3(0, 1, 0), V3(0, -14, 0))
	u.dead = { t = 0, from = V3(pos.X, floor, pos.Z), to = V3(pos.X + away.X * far, g and g.Position.Y or floor, pos.Z + away.Z * far), yaw0 = u.yaw, yaw = math.atan2(away.X, away.Z), twist = (math.random() - 0.5) * 0.9 }
	table.insert(dead, u)
	for _, s in ipairs(u.ribbons) do s.t = 99 end
	F.ribbons(u, 1); F.mood(u, "hurt")
end
local AIR = 0.52
local function fall(u, dt)
	local e = u.dead
	-- วูบแรกช้าลงนิดให้เห็นว่าโดนปิดฉาก
	e.t = e.t + dt * (e.t < 0.1 and 0.45 or 1)
	local x = clamp(e.t / AIR, 0, 1)
	local at = e.from:Lerp(e.to, 1 - (1 - x) ^ 1.6)
	local tip = x < 1 and ease(x) ^ 0.85 * 96 or 90 + 6 * math.exp(-(e.t - AIR) * 14)
	local up = -u.c.floor + (0.66 + u.c.floor) * ease(x) + 1.7 * sin(pi * x)
	local b = clamp((e.t - AIR) / 0.24, 0, 1); if b > 0 and b < 1 then up = up + 0.5 * sin(pi * b); at = at:Lerp(e.to + (e.to - e.from) * 0.12, b) elseif b >= 1 then at = e.to + (e.to - e.from) * 0.12 end
	local yaw = e.yaw0 + angle(e.yaw - e.yaw0) * ease(x * 2) + e.twist * ease(x)
	u.root.CFrame = CF(at + V3(0, up, 0)) * ANG(0, yaw, 0) * ANG(rad(tip), 0, 0); held(u)
	if e.t < 1.4 then apply(u, P.solve(u.c, P.mix(FLUNG, DOWN, ease((e.t - 0.3) / 0.32)), { grip = 0.5, legs = true }), dt, 20, 0, 0, 0) end
	if e.t >= AIR and not e.hit then e.hit = true; if near(at) < 100 then dust(e.to + V3(0, 0.3, 0), 12) end end
	if e.t > 2.3 then
		local q = clamp((e.t - 2.3) / 0.7, 0, 1)
		e.all = e.all or u.m:GetDescendants()
		for _, p in ipairs(e.all) do if p:IsA("BasePart") or p:IsA("Decal") then p.LocalTransparencyModifier = q end end
		if q >= 1 then u.m:Destroy(); return true end
	end
end

---------------- วนทำงาน ----------------
local function fits(m) return look(m:GetAttribute("Form")) ~= nil and (not m:GetAttribute("Boss") or BOSS[m:GetAttribute("Enemy")]) and not m:GetAttribute("OwnModel") end
task.spawn(function()
	local n = 0
	while true do
		task.wait(0.1); n = n + 1
		local c = cam.CFrame.Position
		local best, bd, count, last, ld = nil, NEAR, 0, nil, 0
		for m, u in pairs(list) do
			if not m.Parent or not F.foes[m] then drop(m, u) else
				count = count + 1; local d = (u.pos - c).Magnitude
				if n % 12 == 0 then hide(m) end
				if d > FAR then drop(m, u); show(m); count = count - 1 elseif d > ld then last, ld = m, d end
			end
		end
		for m in pairs(F.foes) do
			local r = not list[m] and m.Parent and fits(m) and m:FindFirstChild("HumanoidRootPart")
			if r and m:FindFirstChildOfClass("Humanoid") and m:FindFirstChildOfClass("Humanoid").Health > 0 then local d = (r.Position - c).Magnitude; if d < bd then best, bd = m, d end end
		end
		if best and count >= CAP then
			if last and ld > bd + 25 then local u = list[last]; drop(last, u); show(last) else best = nil end -- เต็มแล้ว สลับตัวไกลออก
		end
		if best then local ok, e = pcall(make, best); if not ok then warn("สร้างกองโจรไม่สำเร็จ: " .. tostring(e)); task.wait(2) end end
	end
end)
local bad = {}
local function safe(f, ...) local ok, r = pcall(f, ...); if not ok and not bad[r] then bad[r] = true; warn("กองโจร: " .. tostring(r)) end; return ok and r end
Run.PreSimulation:Connect(function(dt)
	dt = clamp(dt, 0.001, 0.05)
	local now, c = os.clock(), cam.CFrame
	for m, u in pairs(list) do
		if m.Parent then
			if u.hum.Health <= 0 then safe(kill, m, u) else
				u.late = u.late + dt
				local v = u.pos - c.Position; local d = v.Magnitude
				-- ไกลหรืออยู่นอกจอ ขยับห่างขึ้นเพื่อประหยัดเครื่อง
				if u.late >= ((d > 25 and v.Unit:Dot(c.LookVector) < 0.3) and 0.2 or d > 100 and 0.05 or 0) then local l = u.late; u.late = 0; safe(animate, u, l, now) end
			end
		end
	end
	for i = #dead, 1, -1 do if safe(fall, dead[i], dt) then table.remove(dead, i) end end
	for _, b in ipairs(flash) do if b.h.Enabled and now - b.t > 0.075 then b.h.Enabled = false end end
end)
