-- ท่าของช้างและควายที่มีคนขี่: ยืน เดิน วิ่ง (ช้างม้วนงวงพุ่งชน ควายก้มหัวพุ่งชน)  ต้นแบบอยู่ใน concepts/elephant_buffalo/gait/new.py
-- จังหวะก้าวคิดจากความเร็วจริง เท้าจึงไม่ไถล: รอบต่อวินาที = ความเร็ว x ช่วงแตะพื้น / ระยะที่เท้ากวาด
local V = {}
local sin, cos, rad, pi, clamp = math.sin, math.cos, math.rad, math.pi, math.clamp
local ang = CFrame.Angles
local function s2(t, a) return sin(2 * pi * (t + (a or 0))) end
local function s4(t, a) return sin(4 * pi * (t + (a or 0))) end

-- ท่าหนึ่งท่าเป็นตัวเลขเรียงกัน: 1 สูง 2 ก้มเงย 3 เอียง 4 หันตัว 5 เยื้องข้าง 6 คอก้มเงย 7 คอเอียง 8 คอหัน 9 หูกาง
-- 10-21 เท้า 4 ข้าง (ไปหน้า, สูง, มุมเท้า)  22-28 งวงแต่ละท่อนก้มเงย 29-35 งวงแกว่งข้าง 36-37 หางก้มเงย 38-39 หางแกว่งข้าง  40 งวงม้วน (0-1)
local FEET, TRUNK, TROLL, TAIL, LROLL, CURL = 9, 21, 28, 35, 37, 40
local function pose(t) local o = table.create(CURL, 0); for i, v in ipairs(t) do o[i] = v end; return o end
-- เท้าหนึ่งข้าง: p < D แตะพื้นและเลื่อนถอยเท่าความเร็วตัวพอดี
local function foot(o, i, t, s, r, D, H, toe, pw)
	local p, f, h, a = (t - s) % 1, nil, nil, nil
	if p < D then
		local u = p / D; local e = math.max(0, (u - 0.72) / 0.28)
		f, h, a = r - 2 * r * u, 0.16 * e * e, -14 * e * e
	else
		local u = (p - D) / (1 - D)
		f, h = -r + 2 * r * u * u * (3 - 2 * u), 0.16 * (1 - u) ^ 4 + H * math.max(0, sin(pi * u ^ (pw or 1))) ^ 1.15
		if u < 0.74 then a = -14 - (toe - 14) * sin(pi * math.min(1, u * 1.35)) else a = -14 * (1 - (u - 0.74) / 0.26) + 10 * sin(pi * (u - 0.74) / 0.26) end
	end
	local n = FEET + 3 * i - 3
	o[n + 1], o[n + 2], o[n + 3] = f, h, a
end
local STEP = { 0.25, 0.75, 0, 0.5 }          -- ลำดับก้าวทีละเท้า
local BOUND = { 0.40, 0.51, 0, 0.11 }        -- ควายควบ
local CURLED = { 16, -8, -26, -40, -46, -44, -30 }  -- มุมงวงม้วนที่เพิ่มจากงวงห้อย
local HANG = { 34.5, 17.4, 3.6, -3.8, 4.1, 28.6, 71.6 } -- มุมของงวงห้อยแต่ละท่อน (0 = ชี้ลง บวก = ไปหน้า) ตรงกับ DOWN ใน tools/animals.py
local GAIT = {
	Elephant = {
		walkR = 2.6, walkD = 0.62, runR = 3, runD = 0.4, from = 14, to = 24, step = STEP, dust = 1,
		idle = function(c)
			local o = pose({ 0.03 * sin(c * 1.5), 0, 0, 0, 0, 1.3 * sin(c * 0.8), 0, 1.5 * sin(c * 0.37), 9 + 9 * sin(c * 1.6) })
			for n = 1, 7 do o[TRUNK + n], o[TROLL + n] = 2 * sin(c * 1.3 - n * 0.55), 1.8 * sin(c * 0.9 - n * 0.5) end
			for n = 1, 2 do o[TAIL + n], o[LROLL + n] = 2 * sin(c * 1.3 - n * 0.55), 7 * sin(c * 1.1 - n * 0.6) end
			return o
		end,
		walk = function(t)
			local o = pose({ -0.6 + 0.1 * s4(t, 0.1), s4(t, 0.05), 3.2 * s2(t, 0.08), 2.4 * s2(t, 0.3), 0.22 * s2(t, 0.58), 1.5 + 2.6 * s4(t, 0.02), -2.2 * s2(t, 0.05), -2 * s2(t, 0.3), 17 + 15 * s2(t, 0.15) })
			for i = 1, 4 do foot(o, i, t, STEP[i], 2.6, 0.62, 1.25, 35) end
			for n = 1, 7 do o[TRUNK + n], o[TROLL + n] = 3 + 5 * s2(t, -0.09 * n), 6 * s2(t, 0.2 - 0.08 * n) end
			for n = 1, 2 do o[TAIL + n], o[LROLL + n] = -6, 13 * s2(t, -0.12 * n) end
			return o
		end,
		run = function(t)
			local o = pose({ -0.95 + 0.22 * s4(t, 0.12), -1.5 + 2.4 * s4(t, 0.02), 2 * s2(t, 0.08), 1.8 * s2(t, 0.3), 0.12 * s2(t, 0.58), -10 + 3.4 * s4(t), 0, 0, 66 + 6 * s4(t, 0.1) })
			for i = 1, 4 do foot(o, i, t, STEP[i], 3, 0.4, 1.7, 50) end
			for n = 1, 7 do o[TRUNK + n], o[TROLL + n] = CURLED[n] + 2 * s4(t, -0.05 * n), 2 * s2(t, -0.07 * n) end
			for n = 1, 2 do o[TAIL + n], o[LROLL + n] = n == 1 and -52 or -8 + 6 * s4(t, 0.1), 7 * s2(t, -0.1 * n) end
			o[CURL] = 1
			return o
		end,
	},
	Buffalo = {
		walkR = 1.75, walkD = 0.56, runR = 2, runD = 0.25, from = 14, to = 25, step = BOUND, dust = 0.6,
		idle = function(c)
			local o = pose({ 0.02 * sin(c * 1.7), 0, 0, 0, 0, -3 + 3 * sin(c * 0.7), 0, 2 * sin(c * 0.4), 0 })
			for n = 1, 2 do o[TAIL + n], o[LROLL + n] = -2, 12 * sin(c * 1.4 - n * 0.7) end
			return o
		end,
		walk = function(t)
			local o = pose({ -0.45 + 0.05 * s4(t, 0.1), 0.8 * s4(t, 0.05), 2.4 * s2(t, 0.08), 2.2 * s2(t, 0.3), 0.1 * s2(t, 0.58), -7 + 5 * s4(t, 0.04), -2 * s2(t, 0.05), -2 * s2(t, 0.3), 0 })
			for i = 1, 4 do foot(o, i, t, STEP[i], 1.75, 0.56, 0.75, 45) end
			for n = 1, 2 do o[TAIL + n], o[LROLL + n] = -5, 20 * s2(t, -0.12 * n) end
			return o
		end,
		run = function(t)
			local sp = 0.5 - 0.5 * cos(2 * pi * clamp(((t - 0.70) % 1) / 0.34, 0, 1))
			local o = pose({ -0.62 + 0.42 * sp, -2.5 + 5.5 * s2(t, 0.22), 1.5 * s2(t, 0.1), 0, 0, -27 - 6 * s2(t, 0.14), 0, 0, 0 })
			for i = 1, 4 do foot(o, i, t, BOUND[i], 2, 0.25, i < 3 and 1.35 or 1.1, 65, 0.85) end
			for n = 1, 2 do o[TAIL + n], o[LROLL + n] = n == 1 and -58 or -10 + 10 * s2(t, 0.1), 8 * s2(t, -0.1 * n) end
			return o
		end,
	},
}
local function mix(a, b, w)
	if w <= 0 then return a elseif w >= 1 then return b end
	for i = 1, CURL do a[i] = a[i] + (b[i] - a[i]) * w end
	return a
end
-- ท่ากระโดดเดิม (รูปแบบของ HorseAnim) -> รูปแบบใหม่
local function convert(j, rg)
	local o, k, z = pose({ (j[1] - 0.45) * rg.k / rg.size, j[2] * rg.nod, 0, 0, 0, j[3] * rg.nod }), rg.k / rg.size, FEET
	for i = 1, 4 do local h = j[6 + 2 * i]; o[z + 1], o[z + 2], o[z + 3] = j[5 + 2 * i] * k, h * k, -35 * math.min(1, h); z = z + 3 end
	o[TAIL + 1], o[TAIL + 2] = -45, -8
	return o
end

-- งวงของแต่ละแบบไม่เหมือนกัน (ห้อย ชูอยู่แล้ว หรือสามเศียร): จำทิศของแต่ละท่อนไว้ เพื่อม้วนให้ได้รูปเดียวกัน
local cache = setmetatable({}, { __mode = "k" })
local SIDE = { L = 44, R = -44 } -- เศียรข้างของเอราวัณหันออก
local function joints(mm, body, dust)
	local q = { chain = {}, ears = {}, dust = {}, step = {} }
	for _, j in ipairs(body:GetChildren()) do
		if j:IsA("Motor6D") then
			local c, n = j.Name:match("^HS(%a)(%d+)$")
			if c then
				local e = { j = j, n = tonumber(n), tail = c == "D", yaw = ang(0, rad(SIDE[c] or 0), 0), c = c }
				local d = e.yaw:Inverse() * (j.C1.Rotation:Inverse() * Vector3.new(0, -1, 0))
				e.rest = math.deg(math.atan2(-d.Z, -d.Y))
				table.insert(q.chain, e)
			elseif j.Name == "HEarL" then table.insert(q.ears, { j, -1 }) elseif j.Name == "HEarR" then table.insert(q.ears, { j, 1 }) end
		end
	end
	table.sort(q.chain, function(a, b) return a.c == b.c and a.n < b.n or a.c < b.c end)
	-- มุมที่ต้องหมุนเพิ่มให้เป็นงวงห้อย (เทียบกับท่อนก่อนหน้า)
	local prev, last = 0, nil
	for _, e in ipairs(q.chain) do
		if e.n == 1 or not last then prev = 0 else while e.rest - last < -180 do e.rest = e.rest + 360 end; while e.rest - last > 180 do e.rest = e.rest - 360 end end
		last = e.rest
		local off = (HANG[e.n] or 0) - e.rest
		e.add = e.tail and 0 or off - prev; prev = off
	end
	for i = 1, 4 do
		local h = mm["HHoof" .. i]
		local a = Instance.new("Attachment"); a.Name, a.Position, a.Parent = "Dust", Vector3.new(0, -h.Size.Y / 2, 0), h
		local e = Instance.new("ParticleEmitter")
		e.Enabled, e.Texture, e.Rate, e.LightEmission = false, "rbxasset://textures/particles/smoke_main.dds", 0, 0
		e.Color = ColorSequence.new(Color3.fromRGB(206, 184, 140)); e.Lifetime, e.Speed = NumberRange.new(0.45, 0.8), NumberRange.new(2 * dust, 6 * dust)
		e.SpreadAngle, e.Acceleration, e.Drag = Vector2.new(65, 65), Vector3.new(0, 3, 0), 3
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.9 * dust), NumberSequenceKeypoint.new(1, 3.2 * dust) })
		e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.5), NumberSequenceKeypoint.new(1, 1) })
		e.Rotation, e.EmissionDirection, e.Parent = NumberRange.new(0, 360), Enum.NormalId.Top, a
		q.dust[i] = e
	end
	return q
end

local function apply(body, rg, q, S, air)
	local z, BY = rg.size, rg.body.Y
	local T = CFrame.new(S[5] * z, S[1] * z, 0) * CFrame.fromEulerAnglesYXZ(rad(S[2]), rad(S[4]), rad(S[3]))
	body.MountRoot.Transform = T
	body.HNeck.Transform = CFrame.fromEulerAnglesYXZ(rad(S[6]), rad(S[8]), rad(S[7]))
	for i = 1, 4 do
		local n = FEET + 3 * i - 3
		local hip, f, h, toe = rg.hips[i], S[n + 1] * z, S[n + 2] * z, rad(S[n + 3])
		local at = Vector3.new(hip.X, h + rg.ank - BY, hip.Z - f)
		local d = T:PointToObjectSpace(at):Lerp(at + Vector3.new(0, 0.35 * z, 0), air) - hip
		local L = clamp(math.sqrt(d.Y * d.Y + d.Z * d.Z), 0.5 * rg.up, rg.up + rg.lo - 0.02)
		local base = math.atan2(-d.Z, -d.Y)
		local up = base + math.acos(clamp((rg.up ^ 2 + L * L - rg.lo ^ 2) / (2 * rg.up * L), -1, 1)) * rg.knee[i]
		local ay, az = -cos(base) * L + cos(up) * rg.up, -sin(base) * L + sin(up) * rg.up
		local lo = math.atan2(-az, -ay)
		body["HUp" .. i].Transform = ang(up, 0, 0)
		body["HLo" .. i].Transform = ang(lo - up, 0, 0)
		body["HHoof" .. i].Transform = (T.Rotation * ang(lo, 0, 0)):Inverse() * ang(toe + rad(S[2]) * air, 0, 0)
	end
	for _, e in ipairs(q.ears) do e[1].Transform = ang(0, rad(S[9] * e[2]), 0) end
	for _, e in ipairs(q.chain) do
		local n = math.min(e.n, e.tail and 2 or 7)
		local a = S[(e.tail and TAIL or TRUNK) + n] + e.add * S[CURL]
		e.j.Transform = e.yaw * ang(rad(a), 0, rad(S[(e.tail and LROLL or TROLL) + n])) * e.yaw:Inverse()
	end
	return T
end

-- เรียกจาก HorseAnim ทุกเฟรม; leap = ท่ากระโดด, k = น้ำหนักของท่ากระโดด
function V.step(mm, body, rg, st, dt, leap, k)
	local A = GAIT[rg.gait]
	local q = cache[mm]
	if not q or not q.dust[1].Parent then q = joints(mm, body, A.dust * rg.size); cache[mm] = q end
	local w, g = clamp(st.s / 4, 0, 1), clamp((st.s - A.from) / (A.to - A.from), 0, 1)
	g = g * g * (3 - 2 * g)
	local t0 = st.t
	st.t = (t0 + dt * st.s / rg.size * (A.walkD / (2 * A.walkR) * (1 - g) + A.runD / (2 * A.runR) * g)) % 1
	local S = A.idle(st.clock)
	if w > 0 then S = mix(S, g >= 1 and A.run(st.t) or mix(A.walk(st.t), A.run(st.t), g), w) end
	if leap then S = mix(S, convert(leap, rg), k) end
	local tired = st.weary or 0
	if tired > 0.01 then S[6] = S[6] + tired * (-9 + 3 * sin(st.clock * 7)); S[1] = S[1] + tired * 0.05 * sin(st.clock * 7) end
	-- ฝุ่นตอนเท้าลงพื้น
	if g > 0.5 and not st.fly then
		for i = 1, 4 do if (st.t - A.step[i]) % 1 < (t0 - A.step[i]) % 1 then q.dust[i]:Emit(5) end end
	end
	st.pose, st.gait = S, g
	return apply(body, rg, q, S, leap and st.air or 0)
end
return V
