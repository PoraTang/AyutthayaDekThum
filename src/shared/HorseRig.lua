-- โครงข้อต่อของสัตว์ขี่ (ม้า ช้าง ควาย): ตัวเลขต้องตรงกับ horse() ใน tools/kit.py และ legs() ใน tools/animals.py
-- up/lo = ความยาวขาท่อนบน/ล่าง, ank = ความสูงข้อเท้า, foot = จากข้อเท้าถึงกลางเท้า, hipY/hx/hz = ตำแหน่งสะโพก, body = กลางชิ้น Body
-- k = ขนาดท่าทางเทียบกับม้า, drop = ย่อตัวตอนเดิน, cap = จังหวะเดินเร็วสุด, walk/gallop = ความเร็วที่เริ่มเปลี่ยนเป็นควบ (ไม่มี = เดินอย่างเดียว)
-- gait = ใช้ท่าเดินและวิ่งใน HeavyGait.lua ตอนมีคนขี่ (ตอนลากเกวียนยังใช้ท่าเดิม), size = ขนาดเทียบกับตัวเต็มวัย
local R = { rigs = {} }
local function rig(t)
	t.hips = {}
	for i = 1, 4 do t.hips[i] = Vector3.new(i % 2 == 1 and -t.hx or t.hx, t.hipY - t.body.Y, t.hz[i < 3 and 1 or 2] - t.body.Z) end
	return t
end
local function scaled(a, s)
	local t = table.clone(a)
	for _, n in ipairs({ "up", "lo", "ank", "foot", "hipY", "hx", "k", "tailL" }) do t[n] = a[n] and a[n] * s end
	t.size = (a.size or 1) * s; t.hz = { a.hz[1] * s, a.hz[2] * s }; t.body = a.body * s; t.tail = a.tail and a.tail * s
	return rig(t)
end
R.rigs.Horse = rig({ up = 2.2, lo = 2.0, ank = 0.55, foot = 0.28, hipY = 4.5, hx = 0.78, hz = { -2.25, 2.4 }, body = Vector3.new(0, 5.2, 0.1), knee = { 1, 1, -1, -1 },
	tail = Vector3.new(0, 1, 2.95), tailL = 1.2, k = 1, drop = 0, cap = 2.8, nod = 1, walk = 17, gallop = 32 })
R.rigs.Pony = scaled(R.rigs.Horse, 0.84)
R.rigs.Elephant = rig({ up = 3, lo = 2.84, ank = 0.8, foot = 0.35, hipY = 6.6, hx = 2.25, hz = { -3.3, 3.7 }, body = Vector3.new(0, 8.6, 0.2), knee = { 1, 1, 1, 1 },
	k = 1.7, drop = 0.2, cap = 1.5, nod = 0.5, gait = "Elephant", size = 1 })
R.rigs.Calf = scaled(R.rigs.Elephant, 0.62)
R.rigs.Buffalo = rig({ up = 1.65, lo = 1.65, ank = 0.5, foot = 0.25, hipY = 3.7, hx = 0.98, hz = { -2.15, 2.55 }, body = Vector3.new(0, 4.35, 0.3), knee = { 1, 1, -1, -1 },
	k = 0.78, drop = 0.1, cap = 3, nod = 0.7, walk = 17, gallop = 27, gait = "Buffalo", size = 1 })
R.rigs.Ox = scaled(R.rigs.Buffalo, 0.92); R.rigs.Ox.hx = 0.98 * 0.84 * 0.92; R.rigs.Ox.cap, R.rigs.Ox.gallop = 2.1, nil; rig(R.rigs.Ox) -- วัวเทียมเกวียน (tools/carts.py) ตัวผอมกว่าควาย เดินอย่างเดียว
function R.of(m) return R.rigs[m:GetAttribute("Rig") or "Horse"] end

local function top(l) return CFrame.new(0, l / 2, 0) end
-- ต่อชิ้นส่วน p เข้ากับตัวสัตว์ คืน true ถ้าเป็นชิ้นของแบบมีข้อ (Transform = 0 คือขาและหางม้าชี้ลงตรง ส่วนคอ งวง หางช้าง คือท่าเดิม)
function R.join(m, body, p)
	local on = p.Name:match("^W:(.+)")
	if on then
		local a = m:FindFirstChild(on)
		local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = a, p, a.CFrame:ToObjectSpace(p.CFrame), p
		return true
	end
	local kind, n = p.Name:match("^H(%a+)(%d*)$")
	if not kind then return false end
	n = tonumber(n)
	local rg = R.of(m)
	local from, c0, c1 = body, nil, nil
	if kind == "Up" then c0, c1 = CFrame.new(rg.hips[n]), top(rg.up)
	elseif kind == "Lo" then from, c0, c1 = m["HUp" .. n], CFrame.new(0, -rg.up / 2, 0), top(rg.lo)
	elseif kind == "Hoof" then from, c0, c1 = m["HLo" .. n], CFrame.new(0, -rg.lo / 2, 0), CFrame.new(0, rg.foot, 0)
	elseif kind == "Tail" then
		if n == 1 then c0 = CFrame.new(rg.tail) else from, c0 = m["HTail" .. n - 1], CFrame.new(0, -rg.tailL / 2, 0) end
		c1 = top(rg.tailL)
	elseif kind == "Neck" or kind:match("^S%a$") or kind:match("^Ear") then
		-- จุดหมุนเก็บไว้ใน attribute J (เทียบกับกลาง Body); โซ่ HST1, HST2.. ต่อกันไป โคนงวงติดหัว โคนหางติดตัว
		local j = p:GetAttribute("J")
		local at = Vector3.new(0, 0.95, -2.5)
		if j then local a = j:split(","); at = Vector3.new(tonumber(a[1]), tonumber(a[2]), tonumber(a[3])) end
		local w = body.CFrame * CFrame.new(at)
		if kind:match("^Ear") then from = m.HNeck elseif kind ~= "Neck" then from = n > 1 and m["H" .. kind .. n - 1] or kind == "SD" and body or m.HNeck end
		c0, c1 = from.CFrame:ToObjectSpace(w), p.CFrame:ToObjectSpace(w)
	else return false end
	local j = Instance.new("Motor6D"); j.Name, j.Part0, j.Part1, j.C0, j.C1, j.Parent = p.Name, from, p, c0, c1, body
	return true
end
return R
