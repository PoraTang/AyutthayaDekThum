-- ท่าคนขี่สัตว์: ม้าและควายนั่งคร่อมจับบังเหียน ช้างนั่งขัดสมาธิบนแคร่ ท่าเปลี่ยนตามจังหวะเดิน วิ่ง กระโดด และเลี้ยว
local RS = game:GetService("ReplicatedStorage")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local Horse = require(script.Parent:WaitForChild("HorseAnim"))
local R = {}
local V3, CF, ANG, rad, sin, pi, clamp = Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.pi, math.clamp
local SEAT = 1.6 -- ผิวอานสูงกว่าค่า lift ของสัตว์ทุกตัวเท่านี้ (ดู tools/animals.py)

-- สายบังเหียนจากปากม้าถึงมือ (ม้าแบบอื่นมีสายในโมเดลอยู่แล้ว)
local function reins(mm, char)
	local neck = mm:FindFirstChild("HNeck")
	local f = Instance.new("Folder"); f.Name = "Reins"
	for _, s in ipairs({ -1, 1 }) do
		local hand = char:FindFirstChild(s < 0 and "LeftHand" or "RightHand")
		if neck and hand then
			-- ปาก -> ข้างคอ -> มือ (ถ้าลากตรงสายจะจมในคอ)
			local function at(name, p, parent) local a = Instance.new("Attachment"); a.Name, a.Position, a.Parent = name, p, parent; return a end
			local tilt = ANG(rad(-34), 0, 0):Inverse()
			local p = { at("ReinBit", tilt * V3(s * 0.66, 1.2, -3.2), neck), at("ReinNeck", tilt * V3(s * 0.98, 0.25, -0.6), neck), at("ReinHand", V3(0, -0.1, 0), hand) }
			mm.Destroying:Once(function() p[3]:Destroy() end)
			for i = 1, 2 do
				local m = Instance.new("Beam")
				m.Attachment0, m.Attachment1, m.Width0, m.Width1, m.Color, m.LightInfluence, m.Segments, m.FaceCamera, m.Transparency = p[i], p[i + 1], 0.13, 0.13, ColorSequence.new(Color3.fromRGB(58, 34, 22)), 1, 1, true, NumberSequence.new(0)
				m.Parent = f
			end
		end
	end
	f.Parent = mm
end

-- คืนท่าพื้นฐานของคนขี่ในเฟรมนี้ (nil ถ้าสัตว์ยังโหลดไม่ครบ) f = ข้อมูลตัวละครจาก Fighter
function R.key(f, dt)
	local char, r, c = f.char, f.rig, f.c
	local kind = char:GetAttribute("Mount")
	local info, mm = G.mounts[kind], char:FindFirstChild("MountModel")
	local st = mm and Horse.state(mm)
	if not (info and st and st.pose) then return end
	local fam = info.family or kind
	if (kind == "Horse" or kind == "WarHorse") and not mm:FindFirstChild("Reins") then reins(mm, char) end
	local q = f.ride
	if not q or q.mm ~= mm then q = { mm = mm, lean = 0, turn = 0, up = 0 }; f.ride = q end
	local k = 1 - math.exp(-dt * 9)
	local v, g, w = r.root.AssemblyLinearVelocity, st.gait or 0, clamp(st.s / 5, 0, 1)
	local beat = 2 * pi * st.t
	local low = char.LowerTorso
	local pelvis = low.Size.Y / 2 - c.a.Root.Position.Y + c.b.Root.Position.Y
	local seat = c.floor + info.lift + SEAT
	q.turn = q.turn + (clamp(-r.root.AssemblyAngularVelocity.Y * 5, -11, 11) * w - q.turn) * k
	if fam == "Elephant" then
		local sway = sin(beat) * 2.5 * w
		local function leg(s, z) return { CF(-s * 0.3, seat + 0.34, z) * ANG(0, rad(s * 62), 0), V3(s, 0.12, -0.35) } end
		return { hipAt = V3(0, seat + 0.36 + pelvis, 0.25), body = { 0, 3 + sin(st.clock * 1.6), sway }, legs = { Left = leg(-1, -0.98), Right = leg(1, -0.62) }, left = { -0.62, -1.12, -0.62 }, right = { 0.62, -1.12, -0.62 } }
	end
	-- วิ่ง: โน้มตัว ก้นลอยจากอาน มือยื่นตามคอม้า / เดิน: หลังตรง ขยับตามจังหวะก้าว
	local lean = 3 + 27 * g + (st.fly and clamp(v.Y, -30, 40) * 0.45 or 0)
	q.lean = q.lean + (lean - q.lean) * k
	q.up = q.up + ((st.fly and 0.2 or 0.08 * g) - q.up) * k
	local bob = 0.07 * math.abs(sin(beat)) * w * (1 - g) + 0.1 * sin(beat + 2.4) * g
	local push = 0.16 * sin(beat + 0.6) * g + 0.05 * sin(2 * beat) * w * (1 - g)
	local wide = fam == "Buffalo" and 1.72 or 1.76
	local function leg(s)
		return { CF(s * wide, seat - 1.3 + 0.03 * sin(beat) * w, -0.12 + 0.2 * g) * ANG(0, rad(-s * 12), 0) * ANG(rad(6 + 6 * g), 0, 0), V3(s * 0.7, 0.35, -0.8) }
	end
	local y, z = -0.72 + 0.12 * g, -0.86 - 0.18 * g - push
	return {
		hipAt = V3(0, seat + 0.06 + q.up + bob + pelvis, 0.2 + 0.1 * g),
		body = { 0, q.lean + 3 * sin(beat + 1) * g + sin(st.clock * 1.8) * (1 - w), q.turn },
		legs = { Left = leg(-1), Right = leg(1) },
		left = { -0.3, y, z }, right = { 0.3, y, z },
	}
end

-- ถืออาวุธบนหลังม้าตอนไม่ได้สู้: ตั้งขึ้นข้างตัว ไม่ทิ่มม้า
local CARRY, CARRY_L = { { 0.86, -0.72, -0.5 }, { -8, 66, 0 } }, { { -0.86, -0.72, -0.5 }, { 8, 66, 0 } }
function R.merge(ride, key, busy)
	local o = key and table.clone(key) or {}
	local b = key and busy and key.body or { 0, 0, 0 }
	local n = busy and 0.4 or 1
	o.body = { b[1], b[2] + ride.body[2] * n, (b[3] or 0) + ride.body[3] * n }
	o.hip, o.hipAt, o.legs, o.feet = nil, ride.hipAt, ride.legs, nil
	if not key then o.right = ride.right
	elseif not busy then
		o.r, o.b, o.pole, o.world = CARRY[1], CARRY[2], nil, nil
		if key.off then o.off = CARRY_L end
	end
	if not o.off and not (busy and o.left) then o.left = ride.left end
	return o
end
return R
