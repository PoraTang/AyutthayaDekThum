-- ท่าสัตว์ขี่: ม้า ยืน เดิน ควบ กระโดด / ช้างและควายที่มีคนขี่ใช้ท่าใน HeavyGait.lua / สัตว์ลากเกวียนใช้ H.pull  คำนวณทุกเฟรมบนเครื่องผู้เล่น (ต้นแบบอยู่ใน concepts/horse_models และ concepts/horse_gallop)
local RS = game:GetService("ReplicatedStorage")
local me = game:GetService("Players").LocalPlayer
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local R = require(RS.Shared:WaitForChild("HorseRig"))
local P = require(script.Parent:WaitForChild("Poses"))
local Heavy = require(script.Parent:WaitForChild("HeavyGait"))
local H = { run = false, tired = false } -- run = กำลังสั่งวิ่ง, tired = ม้าเหนื่อย (Drive.client เป็นคนตั้ง)
local sin, cos, rad, pi, clamp = math.sin, math.cos, math.rad, math.pi, math.clamp
local START_SPEED, ACCEL_WALK, ACCEL, BRAKE = 9, 16, 34, 40 -- เดินก่อน กดวิ่งแล้วเร่งเป็นควบ ปล่อยแล้วค่อย ๆ ผ่อน

-- เส้นโค้งผ่านจุด K = { {เวลา, ค่า, ค่า...}, ... } ไม่เลยค่าของจุด; loop = วนรอบ 0-1
local function curve(K, u, loop)
	local n, i = #K, 1
	while i < n - 1 and u > K[i + 1][1] do i = i + 1 end
	local a, b = K[i], K[i + 1]
	local h = b[1] - a[1]
	local x = clamp((u - a[1]) / h, 0, 1)
	local p, q, pt, qt = K[i - 1], K[i + 2], nil, nil
	pt, qt = p and p[1], q and q[1]
	if loop and not p then p = K[n - 1]; pt = p[1] - 1 end
	if loop and not q then q = K[2]; qt = q[1] + 1 end
	local out = {}
	for j = 2, #a do
		local A = (b[j] - a[j]) / h
		local B = p and (a[j] - p[j]) / (a[1] - pt) or A
		local C = q and (q[j] - b[j]) / (qt - b[1]) or A
		local m0, m1 = A * B > 0 and 2 * A * B / (A + B) or 0, A * C > 0 and 2 * A * C / (A + C) or 0
		out[j - 1] = (2 * x ^ 3 - 3 * x * x + 1) * a[j] + (x ^ 3 - 2 * x * x + x) * m0 * h + (3 * x * x - 2 * x ^ 3) * b[j] + (x ^ 3 - x * x) * m1 * h
	end
	return out
end
-- ท่าหนึ่งท่า: 1 ย่อ/ยืด 2 มุมตัว 3 มุมคอ 4 หาง 5 หางงอ 6 หางส่าย 7-14 เท้า 4 ข้าง (ไปหน้า, สูง)
local FORE = { { 0, 1.45, 0 }, { 0.125, -0.1, 0 }, { 0.25, -1.65, 0 }, { 0.38, -1.75, 1.2 }, { 0.52, -0.9, 2.35 }, { 0.68, 0.6, 2.3 }, { 0.86, 1.85, 1.0 }, { 1, 1.45, 0 } }
local HIND = { { 0, 1.35, 0 }, { 0.125, -0.2, 0 }, { 0.25, -1.75, 0 }, { 0.38, -2.0, 0.95 }, { 0.52, -1.3, 1.65 }, { 0.7, 0.3, 1.35 }, { 0.87, 1.6, 0.5 }, { 1, 1.35, 0 } }
local function gallop(t)
	local bob = (t > 0.62 or t < 0.04) and 0.34 * math.max(0, sin(((t < 0.04 and t + 1 or t) - 0.62) / 0.42 * pi)) or 0
	local o = { bob, 4.5 * sin(2 * pi * (t + 0.12)), 6 * sin(2 * pi * (t + 0.05)), 62, 5, 10 }
	for i, s in ipairs({ 0.30, 0.42, 0, 0.11 }) do local v = curve(i < 3 and FORE or HIND, (t - s) % 1, true); o[5 + 2 * i], o[6 + 2 * i] = v[1], math.max(0, v[2]) end
	return o
end
-- q = ก้าวยาวขึ้นตามความเร็ว 1-1.5; ก้าวยาวแล้วขาทแยงมุมจะลงพร้อมกันแบบวิ่งเหยาะ
local function walk(t, q)
	local tr = clamp((q - 1.05) / 0.3, 0, 1)
	local o = { 0.4 - 0.34 * (q - 1) + (0.05 + 0.05 * tr) * cos(4 * pi * (t - 0.06)), 1.1 * sin(4 * pi * (t + 0.05)), 4 + 3.5 * sin(4 * pi * (t + 0.1)), 30, -5, 5 }
	for i, s in ipairs({ 0.25 + 0.25 * tr, 0.75 + 0.25 * tr, 0, 0.5 }) do
		local p, r, f, h = (t - s) % 1, (i < 3 and 1.05 or 1) * q, nil, 0
		if p < 0.62 then f = r - 2 * r * p / 0.62
		else local u = (p - 0.62) / 0.38; f = -r + 2 * r * (3 * u * u - 2 * u ^ 3); h = (i < 3 and 0.95 or 0.7) * math.max(0, sin(pi * u)) ^ 1.3 end
		o[5 + 2 * i], o[6 + 2 * i] = f, h
	end
	return o
end
local function idle(c) return { 0.45 + 0.025 * sin(c * 1.7), 0, 2.5 * sin(c * 0.8), 27, -5, 6, 0, 0, 0, 0, 0, 0, 0, 0 } end
local BODY = { { 0, 0.45, 0, 0 }, { 0.12, -0.45, -3, -8 }, { 0.25, -0.25, 15, 4 }, { 0.32, 0, 17, 0 }, { 0.5, 0, 6, -10 }, { 0.66, 0, -9, -2 }, { 0.8, -0.1, -10, 8 }, { 0.89, -0.6, -2, 5 }, { 1, 0.45, 0, 0 } }
local FL = { { 0, 0, 0 }, { 0.12, 0.1, 0 }, { 0.2, 0.5, 1.3 }, { 0.32, 0.9, 2.1 }, { 0.5, 0.5, 2.35 }, { 0.66, 1.2, 0.9 }, { 0.78, 1.05, 0 }, { 0.89, -0.1, 0 }, { 0.94, -0.2, 0.35 }, { 1, 0, 0 } }
local HL = { { 0, 0, 0 }, { 0.12, 0.55, 0 }, { 0.25, -0.5, 0 }, { 0.31, -1.35, 0 }, { 0.4, -2.1, 0.8 }, { 0.55, -1.1, 1.75 }, { 0.7, 0.4, 1.6 }, { 0.8, 1.0, 0.9 }, { 0.88, 0.8, 0 }, { 1, 0, 0 } }
local function jump(u)
	local b, f, h = curve(BODY, u), curve(FL, u), curve(HL, u)
	local f2, h2 = curve(FL, math.max(0, u - 0.02)), curve(HL, math.max(0, u - 0.02))
	return { b[1], b[2], b[3], 25 + 45 * sin(pi * u), 2, 5, f[1], math.max(0, f[2]), f2[1], math.max(0, f2[2]), h[1], math.max(0, h[2]), h2[1], math.max(0, h2[2]) }
end
local function mix(a, b, w)
	if w <= 0 then return a elseif w >= 1 then return b end
	local o = {}
	for i = 1, #a do o[i] = a[i] + (b[i] - a[i]) * w end
	return o
end

local ang = CFrame.Angles
-- ใส่ท่า S ลงข้อต่อของโครง rg; air = 1 คือลอยอยู่ (เท้าเอียงไปกับตัว) คืนค่าการขยับของลำตัว
local function apply(body, rg, S, air, t, clock, w)
	local pit, k, BY, BZ = rad(S[2] * rg.nod), rg.k, rg.body.Y, rg.body.Z
	local total = rg.up + rg.lo - 0.02
	local T = CFrame.new(0, (S[1] - 0.45) * k, 0) * ang(pit, 0, 0)
	body.MountRoot.Transform = T
	body.HNeck.Transform = ang(rad(S[3] * rg.nod), 0, 0)
	for i = 1, 4 do
		local hip, f, h = rg.hips[i], S[5 + 2 * i] * k, S[6 + 2 * i] * k
		local y = h + rg.ank - BY
		local onGround = T:PointToObjectSpace(Vector3.new(hip.X, y, hip.Z - f))
		local d = onGround:Lerp(Vector3.new(hip.X, y + 0.45 * k, hip.Z - f), air) - hip
		local L = clamp(math.sqrt(d.Y * d.Y + d.Z * d.Z), 0.6 * k, total)
		local base = math.atan2(-d.Z, -d.Y)
		local up = base + math.acos(clamp((rg.up ^ 2 + L * L - rg.lo ^ 2) / (2 * rg.up * L), -1, 1)) * rg.knee[i]
		local ay, az = -cos(base) * L + cos(up) * rg.up, -sin(base) * L + sin(up) * rg.up
		local lo = math.atan2(-az, -ay)
		local sw, world = math.min(1, h / k), lo + pit
		local hoof = world * 0.12 * (1 - sw) + sw * (world - rad(35))
		body["HUp" .. i].Transform = ang(up, 0, 0)
		body["HLo" .. i].Transform = ang(lo - up, 0, 0)
		body["HHoof" .. i].Transform = ang(hoof - world, 0, 0)
	end
	if rg.tail and body:FindFirstChild("HTail4") then
		local a, prev = rad(S[4]), 0
		for i = 1, 4 do
			a = a + rad(S[5] + S[6] * sin(2 * pi * t - (i - 1) * 0.9))
			body["HTail" .. i].Transform = ang(prev - a, 0, 0)
			prev = a
		end
	end
	-- งวงและหางแบบโซ่: แกว่งเป็นคลื่น แรงขึ้นตอนเดิน
	for _, j in ipairs(body:GetChildren()) do
		local c, n = j.Name:match("^HS(%a)(%d+)$")
		if c and j:IsA("Motor6D") then
			local amp = (c == "D" and 0.07 or 0.035) * (1 + w)
			local ph = clock * (1.3 + 1.2 * w) - n * 0.55 + c:byte()
			j.Transform = ang(amp * sin(ph), 0, (c == "D" and 1.6 or 0.8) * amp * sin(ph * 0.7 + 1))
		end
	end
	return T
end

local state = setmetatable({}, { __mode = "k" })
local seat = setmetatable({}, { __mode = "k" })   -- ข้อสะโพกคนขี่ -> C0 เดิม
local function getC0(j) return j:IsA("Motor6D") and j.C0 or j.Attachment0.CFrame end
local function setC0(j, cf) if j:IsA("Motor6D") then j.C0 = cf elseif j.Attachment0 then j.Attachment0.CFrame = cf end end
local rp = RaycastParams.new(); rp.FilterType, rp.RespectCanCollide = Enum.RaycastFilterType.Exclude, true
-- เรียกทุกเฟรมต่อม้าหนึ่งตัว
function H.step(plr, char, mm, body, root, dt)
	if not (body:FindFirstChild("MountRoot") and body:FindFirstChild("HNeck") and body:FindFirstChild("HHoof4")) then return end
	local hum = char:FindFirstChildOfClass("Humanoid")
	if not hum then return end
	local st = state[mm]
	if not st then
		st = { t = 0, clock = 0, s = 0, air = 0, land = 1, v0 = 40 }; state[mm] = st
	end
	local rg = R.of(mm)
	local v = root.AssemblyLinearVelocity
	local speed = Vector3.new(v.X, 0, v.Z).Magnitude
	st.clock = st.clock + dt
	st.s = st.s + (speed - st.s) * math.min(1, dt * 10)
	-- ออกตัวแล้วค่อยเร่ง (เฉพาะม้าของเรา)
	if plr == me and (rg.gallop or rg.gait) then
		local info = G.mounts[char:GetAttribute("Mount") or "Horse"]
		local top = info.speed
		if not H.run then top = math.min(top, info.walk or G.MOUNT_WALK) end
		local now = math.max(st.run or START_SPEED, START_SPEED)
		if hum.MoveDirection.Magnitude < 0.1 and speed < 3 then st.run = START_SPEED
		elseif now > top then st.run = math.max(top, now - BRAKE * dt)
		else st.run = math.min(top, now + (rg.gait and (now < 13 and 10 or 20) or now < rg.walk and ACCEL_WALK or ACCEL) * dt) end
		hum.WalkSpeed = st.run
	end
	-- ลอยหรือแตะพื้น
	rp.FilterDescendantsInstances = { char }
	local stand = hum.HipHeight + root.Size.Y / 2 + (hum.RigType == Enum.HumanoidRigType.R6 and 2 or 0)
	local hit = workspace:Raycast(root.Position, Vector3.new(0, -stand - 40, 0), rp)
	local gap = hit and root.Position.Y - hit.Position.Y - stand or 40
	local flying = gap > (st.fly and 0.35 or 1.1) and (st.fly or math.abs(v.Y) > 8)
	if flying and not st.fly then st.v0 = math.max(30, v.Y); st.u = v.Y > 0 and 0.27 or 0.55 end
	if st.fly and not flying then st.land = 0 end
	st.fly = flying
	st.air = clamp(st.air + (flying and dt / 0.07 or -dt / 0.09), 0, 1)
	st.land = math.min(1, st.land + dt / 0.26)
	st.weary = (st.weary or 0) + ((plr == me and H.tired and 1 or 0) - (st.weary or 0)) * math.min(1, dt * 3) -- เหนื่อย: คอตก หายใจแรง
	-- กระโดด: ใช้ความเร็วขึ้นลงเป็นตัวบอกจังหวะ ท่าจึงพอดีกับความสูงจริง
	if flying then
		local want = 0.32 + 0.4 * clamp((1 - v.Y / st.v0) / 2, 0, 1)
		if v.Y < 0 and gap < 4 then want = math.max(want, 0.78 - gap * 0.015) end
		st.u = st.u + (want - st.u) * math.min(1, dt * 14)
	end
	st.gap = gap
	local T
	if rg.gait then
		local leap, k
		if rg.gallop and (st.air > 0 or st.land < 1) then leap, k = jump(clamp(st.fly and st.u or 0.8 + 0.2 * st.land, 0, 1)), st.fly and st.air or math.max(st.air, (1 - st.land) * 0.7) end
		T = Heavy.step(mm, body, rg, st, dt, leap, k)
	else
	-- ท่าบนพื้น
	local w, g = clamp(st.s / 4, 0, 1), rg.gallop and clamp((st.s - rg.walk) / (rg.gallop - rg.walk), 0, 1) or 0
	local q = rg.gallop and clamp(st.s / 10.5, 1, 1.5) or 1
	st.t = (st.t + dt * (math.min(st.s / (3.4 * rg.k * q), rg.cap) * (1 - g) + clamp(st.s / 18, 1.7, 2.6) * g)) % 1
	local S = idle(st.clock)
	if w > 0 then
		local W = g < 1 and walk(st.t, q) or nil
		if W then W[1] = W[1] - rg.drop end
		S = mix(S, W and (g > 0 and mix(W, gallop(st.t), g) or W) or gallop(st.t), w)
	end
	if rg.gallop and (st.air > 0 or st.land < 1) then
		local u = st.fly and st.u or 0.8 + 0.2 * st.land
		local k = st.fly and st.air or math.max(st.air, (1 - st.land) * (1 - 0.45 * g))
		S = mix(S, jump(clamp(u, 0, 1)), k)
	end
	if st.weary > 0.01 then S[3] = S[3] + st.weary * (-15 + 3 * sin(st.clock * 7)); S[1] = S[1] + st.weary * 0.03 * sin(st.clock * 7) end
	T = apply(body, rg, S, rg.gallop and st.air or 0, st.t + st.clock * 0.35 * (1 - w), st.clock, w)
	st.pose, st.gait = S, g
	end
	-- คนขี่ขยับตามหลังม้า
	local low = char:FindFirstChild("LowerTorso")
	local j = low and low:FindFirstChild("Root") or root:FindFirstChild("RootJoint")
	-- ข้อต่อของตัวละครเป็น Motor6D หรือ AnimationConstraint (ตัวละครรุ่นใหม่) แล้วแต่การตั้งค่าของเกม
	if j and (j:IsA("Motor6D") or j:IsA("AnimationConstraint") and j.Attachment0) then
		if not seat[j] then seat[j] = getC0(j); P.base[j] = seat[j] end
		local c = body.MountRoot.C0
		setC0(j, c * T * c:Inverse() * seat[j])
	end
end
-- สัตว์ที่ลากเกวียนหรือรถม้า: ยืนกับเดินตามความเร็วของรถ
function H.pull(m, body, speed, dt)
	if not (body:FindFirstChild("MountRoot") and body:FindFirstChild("HNeck") and body:FindFirstChild("HHoof4")) then return end
	local st = state[m]
	if not st then local r = (body.Position.X * 0.37 + body.Position.Z * 0.61) % 1; st = { t = r, clock = r * 9, s = 0 }; state[m] = st end
	local rg = R.of(m)
	st.clock = st.clock + dt
	st.s = st.s + (math.abs(speed) - st.s) * math.min(1, dt * 6)
	local w, g = clamp(st.s / 4, 0, 1), rg.gallop and clamp((st.s - rg.walk) / (rg.gallop - rg.walk), 0, 1) or 0
	local q = clamp(st.s / 10.5, 1, 1.5)
	st.t = (st.t + (speed < 0 and -dt or dt) * (math.min(st.s / (3.4 * rg.k * q), rg.cap) * (1 - g) + clamp(st.s / 18, 1.7, 2.6) * g)) % 1
	local S = idle(st.clock)
	if w > 0 then
		local W = walk(st.t, q); W[1] = W[1] - rg.drop
		S = mix(S, g > 0 and mix(W, gallop(st.t), g) or W, w)
	end
	st.pose, st.gait = S, g
	return apply(body, rg, S, 0, st.t + st.clock * 0.35 * (1 - w), st.clock, w), st
end
-- สัตว์ในคัตซีน: วิ่งตามความเร็วที่บอก คืนการขยับของลำตัวกับสถานะ (ใช้วางคนขี่)
function H.film(m, body, speed, dt)
	local rg = R.of(m); if not rg.gait then return H.pull(m, body, speed, dt) end
	local st = state[m]; if not st then st = { t = 0, clock = 0, s = speed, air = 0, land = 1 }; state[m] = st end
	st.clock = st.clock + dt; st.s = st.s + (speed - st.s) * math.min(1, dt * 6)
	return Heavy.step(m, body, rg, st, dt), st
end
-- ลงจากม้าแล้ว: คืนท่าเดิมให้คนขี่
function H.sweep()
	for j, c0 in pairs(seat) do
		local char = j:FindFirstAncestorOfClass("Model")
		if not (char and char:FindFirstChild("MountModel")) then setC0(j, c0); seat[j] = nil; P.base[j] = nil end
	end
end
function H.state(mm) return state[mm] end
return H
