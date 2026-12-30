-- คำนวณท่าทางของตัวละครเอง: รู้ว่ามือต้องอยู่ตรงไหนและอาวุธชี้ไปทางใด แล้วหามุมไหล่ ศอก ข้อมือ สะโพก เข่า ข้อเท้าให้
-- ไม่ต้องอัปโหลดไฟล์แอนิเมชัน ทุกท่าอยู่ใน Shared/Moves
local P = {}
local V3, CF, ANG, rad = Vector3.new, CFrame.new, CFrame.Angles, math.rad
local JOINTS = { Root = "LowerTorso", Waist = "UpperTorso", Neck = "Head", RightShoulder = "RightUpperArm", RightElbow = "RightLowerArm", RightWrist = "RightHand", LeftShoulder = "LeftUpperArm", LeftElbow = "LeftLowerArm", LeftWrist = "LeftHand", RightHip = "RightUpperLeg", RightKnee = "RightLowerLeg", RightAnkle = "RightFoot", LeftHip = "LeftUpperLeg", LeftKnee = "LeftLowerLeg", LeftAnkle = "LeftFoot" }
P.UPPER = { "Waist", "Neck", "RightShoulder", "RightElbow", "RightWrist", "LeftShoulder", "LeftElbow", "LeftWrist" }
P.LOWER = { "Root", "RightHip", "RightKnee", "RightAnkle", "LeftHip", "LeftKnee", "LeftAnkle" }

-- รวบรวมข้อต่อของตัวละคร R15 (คืน nil ถ้ายังโหลดไม่ครบ)
function P.rig(char)
	local r = { j = {}, char = char }
	for name, part in pairs(JOINTS) do
		local p = char:FindFirstChild(part)
		local m = p and p:FindFirstChild(name)
		if not (m and (m:IsA("Motor6D") or m:IsA("AnimationConstraint"))) then return end
		r.j[name] = m
	end
	r.hum = char:FindFirstChildOfClass("Humanoid"); r.root = char:FindFirstChild("HumanoidRootPart")
	return r.hum and r.root and r or nil
end
P.base = {} -- ข้อที่ระบบขี่สัตว์เลื่อน C0 อยู่ -> C0 เดิม (HorseAnim ใส่ให้)
local function c0(m) return P.base[m] or m:IsA("Motor6D") and m.C0 or m.Attachment0.CFrame end
local function c1(m) return m:IsA("Motor6D") and m.C1 or m.Attachment1.CFrame end
-- ขนาดเปลี่ยนได้เมื่อปรับรูปร่าง จึงวัดใหม่ก่อนใช้
function P.measure(r)
	local c = { a = {}, b = {} }
	for n, m in pairs(r.j) do c.a[n], c.b[n] = c0(m), c1(m) end
	c.floor = -(r.hum.HipHeight + r.root.Size.Y / 2)
	c.foot = r.char.RightFoot.Size.Y / 2
	c.arm = ((c.a.RightElbow.Position - c.b.RightShoulder.Position).Magnitude + (c.a.RightWrist.Position - c.b.RightElbow.Position).Magnitude) / 1.64
	c.wide = math.abs(c.a.RightShoulder.Position.X)
	c.leg = math.abs(c.a.RightKnee.Position.Y - c.b.RightHip.Position.Y) + math.abs(c.a.RightAnkle.Position.Y - c.b.RightKnee.Position.Y)
	return c
end

-- หมุนชิ้นที่มีแกนยาว u และแกนบานพับ X ให้ชี้ไปทาง U โดยบานพับอยู่แนว h
local function orient(pos, u, U, h, pivot)
	local x = Vector3.xAxis; x = (x - u * u:Dot(x)).Unit
	h = h - U * U:Dot(h); h = h.Magnitude > 1e-4 and h.Unit or U:Cross(Vector3.yAxis).Unit
	local L = CFrame.fromMatrix(Vector3.zero, x, u, x:Cross(u))
	local G = CFrame.fromMatrix(Vector3.zero, h, U, h:Cross(U))
	local R = G * L:Inverse()
	return CF(pos) * R * CF(-pivot)
end
-- แขนหรือขาสองท่อน: S = จุดหมุนบน, W = จุดที่ข้อปลายต้องไปถึง, pole = ทิศที่ศอก/เข่าชี้
local function limb(S, W, a, b, pole, flip, reach)
	local la, lb = a.Magnitude, b.Magnitude
	local d = W - S; local l = math.clamp(d.Magnitude, math.abs(la - lb) + 0.02, (la + lb) * (reach or 0.999))
	d = d.Magnitude > 1e-4 and d.Unit or Vector3.new(0, -1, 0)
	local p = pole - d * d:Dot(pole); p = p.Magnitude > 1e-3 and p.Unit or d:Cross(Vector3.xAxis).Unit
	local x = (la * la - lb * lb + l * l) / (2 * l); local y = math.sqrt(math.max(0, la * la - x * x))
	local E = S + d * x + p * y; W = S + d * l
	local h = p:Cross(d) * (flip and -1 or 1)
	return E, W, h, p
end
function P.aim(b) return ANG(0, rad(b[1]), 0) * ANG(rad(b[2]), 0, 0) * ANG(0, 0, rad(b[3] or 0)) end
local function vec(t, s) return V3(t[1] * s, t[2] * s, t[3] * s) end

-- key = ท่า (จาก P.sample), คืนตาราง ข้อต่อ -> Transform และตำแหน่งอาวุธเทียบกับ HumanoidRootPart
-- opt: grip = ระยะมือซ้ายบนด้าม, look = หันหัวตรงหน้า, legs = คำนวณขาด้วย
function P.solve(c, key, opt)
	local A, B, out = c.a, c.b, {}
	local hip, body = key.hip or { 0, 0, 0, 0 }, key.body or { 0, 0, 0 }
	out.Root = CF(hip[1], hip[2] * c.leg / 1.72, hip[3]) * ANG(0, rad(hip[4] or 0), 0)
	if key.hipAt then out.Root = CF(key.hipAt) end -- ขี่สัตว์: ก้นอยู่บนอานพอดี
	local LT = A.Root * out.Root * B.Root:Inverse()
	-- ลำตัวหันเทียบกับตัวละคร ไม่ใช่เทียบกับสะโพก
	out.Waist = ANG(0, rad(body[1] - (hip[4] or 0)), 0) * ANG(-rad(body[2]), 0, 0) * ANG(0, 0, -rad(body[3] or 0))
	local UT = LT * A.Waist * out.Waist * B.Waist:Inverse()
	local face = UT.Rotation:Inverse() * ANG(0, rad(body[1] * 0.12), 0) * ANG(-rad(body[2] * 0.25), 0, 0)
	out.Neck = CFrame.identity:Lerp(face, 0.92)
	local spin = UT.Rotation
	-- หุ่นที่เป็นแบบทั้งตัว (c.exact): แขนพับตามทิศศอกของแบบ และคนตัวกว้างกางมือออกตามไหล่   key.raw = ท่าจากแบบตรง ๆ ไม่ปรับอะไร
	local E3, step = c.exact, key.raw and c.leg / 1.9 or c.leg / 1.72
	local function vec(t, s) return V3((E3 and not key.raw and t[1] + c.out * math.clamp(t[1] / 1.2, -1, 1) or t[1]) * s, (E3 and not key.raw and t[2] - 0.22 * math.clamp(-t[2], 0, 1) or t[2]) * s, t[3] * s) end -- ไหล่ของแบบต่ำกว่าหุ่นปกติ แขนที่ห้อยจึงลงต่ำตาม
	local function arm(side, hand, pole)
		local s = side == "Right" and 1 or -1
		local sh, el, wr = side .. "Shoulder", side .. "Elbow", side .. "Wrist"
		local S = UT * A[sh].Position
		local a, b = A[el].Position - B[sh].Position, A[wr].Position - B[el].Position
		local E, W, h, p = limb(S, hand * B[wr].Position, a, b, spin * (pole or E3 and V3(E3[side][1], E3[side][2], E3[side][3]) or V3(s * 0.75, -1, 0.35)))
		if E3 then h = p * s end
		local up = orient(S, a.Unit, (E - S).Unit, h, B[sh].Position)
		local lo = orient(E, b.Unit, (W - E).Unit, h, B[el].Position)
		out[sh] = A[sh]:Inverse() * UT:Inverse() * up * B[sh]
		out[el] = A[el]:Inverse() * up:Inverse() * lo * B[el]
		out[wr] = (A[wr]:Inverse() * lo:Inverse() * hand * B[wr]).Rotation
	end
	-- มือเปล่า: ฝ่ามือต่อแนวแขน
	local function bare(side, t, pole)
		local at = UT * vec(t, c.arm)
		local dn = t.fingers and (spin * vec(t.fingers, 1)).Unit or (at - UT * A[side .. "Shoulder"].Position).Unit; local f = V3(0, 0, -1); f = f - dn * dn:Dot(f); f = f.Magnitude > 0.05 and f.Unit or V3(0, 1, 0)
		arm(side, CFrame.fromMatrix(at, dn:Cross(f) * 1, -dn, -f) * CF(0, E3 and 0.15 or 0.1, 0), pole and vec(pole, 1))
	end
	local function leg(side, foot, pole)
		local hp, kn, an = side .. "Hip", side .. "Knee", side .. "Ankle"
		local S = LT * A[hp].Position
		local a, b = A[kn].Position - B[hp].Position, A[an].Position - B[kn].Position
		local E, W, h = limb(S, foot * B[an].Position, a, b, pole, true, c.reach)
		local up = orient(S, a.Unit, (E - S).Unit, h, B[hp].Position)
		local lo = orient(E, b.Unit, (W - E).Unit, h, B[kn].Position)
		out[hp] = A[hp]:Inverse() * LT:Inverse() * up * B[hp]
		out[kn] = A[kn]:Inverse() * up:Inverse() * lo * B[kn]
		out[an] = A[an]:Inverse() * lo:Inverse() * foot * B[an]
		local slip = out[an].Position; out[an] = out[an].Rotation; if c.slip and slip.Magnitude > 1e-4 then out[an] = out[an] + slip * math.min(1, c.slip / slip.Magnitude) end -- เท้าของแบบแบนติดพื้น ขาสั้นกว่านิดได้
	end
	-- ตำแหน่งในท่าอิงไหล่มาตรฐาน จึงเลื่อนตามความกว้างและช่วงแขนจริง
	local function place(t, dir) return UT * CF(vec(t, c.arm)) * (key.world and spin:Inverse() or CFrame.identity) * dir end
	local GRIP = CF(0, -0.15, 0)
	local weapon
	if key.fist then bare("Right", key.r, key.pr)
	elseif key.r then
		-- ทิศอาวุธเทียบกับด้านหน้าของตัวละคร ตำแหน่งมือเทียบกับอก
		local dir = P.aim(key.b)
		weapon = CF((UT * CF(vec(key.r, c.arm))).Position) * dir
		arm("Right", weapon * GRIP:Inverse(), key.pole and vec(key.pole, 1))
	end
	if key.off then
		out.offhand = CF((UT * CF(vec(key.off[1], c.arm))).Position) * P.aim(key.off[2])
		arm("Left", out.offhand * GRIP:Inverse())
	elseif key.left == "grip" and weapon and opt.grip then
		arm("Left", weapon * CF(0, 0, opt.grip) * GRIP:Inverse())
	elseif type(key.left) == "table" then bare("Left", key.left, key.pl)
	end
	if key.right then bare("Right", key.right) end
	if key.legs then for side, t in pairs(key.legs) do leg(side, t[1], t[2]) end end
	if opt.legs and key.feet then
		for side, t in pairs({ Left = key.feet.l, Right = key.feet.r }) do
			local yaw = ANG(0, rad(t[3] or 0), 0)
			local foot = CF((c.skirt and math.clamp(t[1], -0.52, 0.52) or t[1]) * step, c.floor + c.foot + (t[4] or 0) * (t[6] and c.leg / 1.72 or 1), t[2] * step) * yaw
			if t[4] then foot = foot * ANG(-rad(t[6] and t[5] or 28 * t[4]), 0, 0) end
			leg(side, foot, t[6] and V3(t[6], t[7], t[8]) or yaw * V3((side == "Left" and -1 or 1) * (E3 and 0.12 or 0.15), 0, -1)) -- t[5-8] = กดปลายเท้าและทิศเข่า (เข่า เตะ)
		end
	end
	return out, weapon
end

-- ท่าถืออาวุธตอนเดินหรือวิ่ง: หมุนไหล่กับศอกตรง ๆ ให้แขนแกว่งเหมือนคนเดินจริง แล้วข้อมือคุมทิศอาวุธ
-- S = Moves.carry, g = จังหวะก้าว (-1 ถึง 1, บวก = ขาขวาอยู่หน้า), k = 0 เดิน 1 วิ่ง, reach = ความยาวอาวุธหน้ามือ (กันปลายจมพื้น), two = มีอาวุธมือซ้าย
function P.carry(c, S, g, k, reach, two)
	local A, B, out, w, r = c.a, c.b, {}, S.walk, S.run
	local function n(f) return w[f] + (r[f] - w[f]) * k end
	local function m(f, i) return w[f][i] + (r[f][i] - w[f][i]) * k end
	local lean, turn = n("lean"), -n("twist") * g
	out.Waist = ANG(0, rad(turn), 0) * ANG(-rad(lean), 0, 0)
	out.Neck = ANG(rad(lean * 0.8), 0, 0) * ANG(0, -rad(turn), 0)
	local UT = A.Root * B.Root:Inverse() * A.Waist * out.Waist * B.Waist:Inverse()
	local low = -math.deg(math.asin(math.min(0.95, 0.88 * c.arm / math.max(reach, 1)))) -- ก้มได้แค่ไหนก่อนปลายอาวุธแตะพื้น
	local function hold(side, s)
		local sh, el, wr = side .. "Shoulder", side .. "Elbow", side .. "Wrist"
		local sw = -s * n("swing") * g
		out[sh] = ANG(rad(m("arm", 1) + sw), 0, s * rad(m("arm", 2)))
		out[el] = ANG(rad(m("arm", 3) + math.max(0, sw) * 0.35), 0, 0)
		local lo = UT * A[sh] * out[sh] * B[sh]:Inverse() * A[el] * out[el] * B[el]:Inverse()
		local hand = P.aim({ s * m("aim", 1), math.max(low, m("aim", 2) + n("follow") * sw), s * m("aim", 3) })
		out[wr] = (A[wr].Rotation:Inverse() * lo.Rotation:Inverse() * hand * B[wr].Rotation).Rotation
	end
	if S.left then hold("Left", -1); return out end -- ธนู: ถือมือซ้าย มือขวาแกว่งตามปกติ
	hold("Right", 1)
	if two then hold("Left", -1) end
	return out
end

---------------- ผสมท่าระหว่างเฟรมหลัก ----------------
local EASE = { ["in"] = function(t) return t * t * (1.6 * t - 0.6) + 0 * t end, out = function(t) return 1 - (1 - t) ^ 3 end, io = function(t) return t * t * (3 - 2 * t) end }
EASE["in"] = function(t) return t ^ 1.7 end
local function mixT(a, b, t)
	if type(a) ~= "table" or type(b) ~= "table" then if t < 0.5 then return a else return b end end
	local o = {}
	for i = 1, math.max(#a, #b) do o[i] = (a[i] or 0) + ((b[i] or 0) - (a[i] or 0)) * t end
	return o
end
local DOWN = { 0.75, -1, 0.35 } -- ศอกขวาชี้ลง (ท่าปกติ)
local Z3, Z4 = { 0, 0, 0 }, { 0, 0, 0, 0 }
function P.mix(a, b, t)
	local o = { r = mixT(a.r, b.r, t), b = mixT(a.b, b.b, t), body = mixT(a.body or Z3, b.body or Z3, t), hip = mixT(a.hip or Z4, b.hip or Z4, t) }
	if a.feet and b.feet then o.feet = { l = mixT(a.feet.l, b.feet.l, t), r = mixT(a.feet.r, b.feet.r, t) } else o.feet = b.feet or a.feet end
	if a.pr and b.pr then o.pr, o.pl = mixT(a.pr, b.pr, t), mixT(a.pl, b.pl, t) end -- ทิศศอกของมวย
	if a.off and b.off then o.off = { mixT(a.off[1], b.off[1], t), mixT(a.off[2], b.off[2], t) } else o.off = b.off or a.off end
	if a.pole or b.pole then o.pole = mixT(a.pole or DOWN, b.pole or DOWN, t) end
	if a.left == b.left or type(a.left) == "table" and type(b.left) == "table" then o.left = mixT(a.left, b.left, t) else o.left = t < 0.5 and a.left or b.left; o.leftMix = { a.left, b.left, t } end
	return o
end
-- มือเหวี่ยงเป็นวงรอบไหล่ (ไม่ลากเป็นเส้นตรงผ่านอก แขนจึงเหยียดเต็มตอนฟัน)
local function swing(a, b, t, S)
	local x, y = V3(a[1] - S[1], a[2] - S[2], a[3] - S[3]), V3(b[1] - S[1], b[2] - S[2], b[3] - S[3])
	local la, lb = x.Magnitude, y.Magnitude
	if la < 0.15 or lb < 0.15 then return mixT(a, b, t) end
	local w = math.acos(math.clamp(x:Dot(y) / (la * lb), -1, 1))
	if w < 0.05 or w > 2.9 then return mixT(a, b, t) end
	local d = (x / la * math.sin((1 - t) * w) + y / lb * math.sin(t * w)) / math.sin(w) * (la + (lb - la) * t)
	return { S[1] + d.X, S[2] + d.Y, S[3] + d.Z }
end
local ONE, OFF, MID = { 0.95, 0.45, 0 }, { -0.95, 0.45, 0 }, { 0.3, 0.2, 0.25 }
local plain
-- แรงส่งเป็นทอด: สะโพกนำ ลำตัวตาม มือ แล้วคมอาวุธสะบัดมาทีหลัง (หน่วยวินาที)
local LEAD = { hip = 0.05, body = 0.03, b = -0.014 }
-- o = { dur = ความยาวท่า, center = จับสองมือ }  ไม่ใส่ o = ผสมแบบธรรมดา
function P.sample(keys, u, o)
	if not o then return plain(keys, u) end
	local function near(v) v = math.clamp(v, keys[1].t, 1); for i = 1, #keys - 1 do local a, b = keys[i], keys[i + 1]; if v <= b.t or i == #keys - 1 then local t = math.clamp((v - a.t) / math.max(b.t - a.t, 1e-4), 0, 1); local e = EASE[b.ease]; return a, b, e and e(t) or t end end end
	local k = plain(keys, u)
	if #keys < 2 then return k end
	k = table.clone(k)
	local h, bd = plain(keys, math.min(1, u + LEAD.hip / o.dur)), plain(keys, math.min(1, u + LEAD.body / o.dur))
	k.hip, k.body, k.b = h.hip, bd.body, plain(keys, math.max(0, u + LEAD.b / o.dur)).b
	local a, b, t = near(u)
	k.r = swing(a.r, b.r, t, (o.center or a.left == "grip" and b.left == "grip") and MID or ONE)
	if a.off and b.off then k.off = { swing(a.off[1], b.off[1], t, OFF), plain(keys, math.max(0, u + LEAD.b / o.dur)).off[2] } end
	return k
end
-- หมุน ตีลังกา ลอยตัว: คืน Root ใหม่ และการย้ายที่ใช้กับอาวุธ
function P.spun(c, root, spin, flip, hop)
	local A, B = c.a.Root, c.b.Root:Inverse()
	local r = CF(0, hop, 0) * root * ANG(0, spin, 0) * ANG(flip, 0, 0)
	return r, A * r * B * (A * root * B):Inverse()
end
function plain(keys, u)
	for i = 1, #keys - 1 do
		local a, b = keys[i], keys[i + 1]
		if u <= b.t then
			local t = (u - a.t) / math.max(b.t - a.t, 1e-4)
			local e = EASE[b.ease]; if e then t = e(math.clamp(t, 0, 1)) end
			-- ก้าวเท้า: ยกเท้าที่กำลังย้ายขึ้นเล็กน้อย
			local o = P.mix(a, b, t)
			if o.feet and a.feet and b.feet then
				for _, n in ipairs({ "l", "r" }) do
					local f, g = a.feet[n], b.feet[n]; local far = math.abs(f[2] - g[2]) + math.abs(f[1] - g[1])
					if far > 0.3 then o.feet[n][4] = (o.feet[n][4] or 0) + math.sin(math.pi * t) * math.min(0.35, far * 0.18) end
				end
			end
			return o
		end
	end
	return keys[#keys]
end
return P
