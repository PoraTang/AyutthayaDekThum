-- ตู้เสื้อผ้า: รายการทรงผม หนวด เสื้อ ผ้านุ่ง ผ้าคาดเอว เครื่องประดับ และสี
-- เพิ่มแบบใหม่ได้ที่นี่: ใส่หนึ่งแถว { "รหัส", "ชื่อ", function(k) ... end } แล้วหน้าแต่งตัวจะแสดงให้เอง
-- k.E = ทรงรี, k.B = กล่อง, k.C = ทรงกระบอก, k.W = ลิ่ม, k.shell = เปลือกหุ้มส่วนของร่างกาย, k.band = แถบรัดรอบ (ระดับ, ความสูง, หนา x, หนา z, สี, เอียง)
-- ค่าที่ส่ง: ส่วนของร่างกาย, ตำแหน่ง x y z, ขนาด x y z, มุมหมุน x y z (องศา), สี (1 = สีหลัก, 2 = สีรอง, หรือ Color3)
-- หน่วยวัดตามตัวละครมาตรฐาน ด้านหน้าคือ -z ระบบจะยืดตามรูปร่างของแต่ละคนให้เอง
local W = {}
local rgb = Color3.fromRGB
-- หุ่นตัวละคร: เลขคือรหัสชิ้นส่วนร่างกายของ Roblox (ว่าง = ตัวเหลี่ยมดั้งเดิม)
W.body = {
	{ "block", "ตัวเหลี่ยม", {} },
	{ "man", "ตัวสมส่วน", { Torso = 86500008, LeftArm = 86500054, RightArm = 86500036, LeftLeg = 86500064, RightLeg = 86500078 } },
}
local GOLD, LEATHER, DARK = rgb(226, 176, 74), rgb(104, 66, 40), rgb(52, 36, 28)
local sin, cos, abs, rad = math.sin, math.cos, math.abs, math.rad

---------------- ทรงผม (หัวกว้าง 1.2, กลางหัว = 0,0,0) ----------------
-- ผิวโค้งของหัว/ก้อนผม: { ครึ่งกว้าง, ครึ่งสูง, ครึ่งลึก, กลาง x, y, z, ความเหลี่ยม } ใช้วางเส้นผมให้แนบไปกับผิว
local CAP = { 0.655, 0.51, 0.655, 0, 0.2, 0.09, 3.6 }
local TOP = { 0.6, 0.35, 0.6, 0, 0.33, 0.02, 3.2 } -- ผมเฉพาะกลางกระหม่อม (ข้างไถ)
local BACK = { 0.69, 0.95, 0.38, 0, -0.36, 0.42, 3.4 } -- ผมยาวปิดหลังคอ
local function cap(k) k.shell("Head", { 1.1, 0.86, 1.1 }, 1, { 0, 0.2, 0.09 }) end
local function shaved(k) k.shell("Head", { 1.04, 0.84, 1.04 }, "scalp", { 0, 0.125, 0.055 }) end
local function top(k) shaved(k); k.shell("Head", { 1.0, 0.58, 1.0 }, 1, { 0, 0.33, 0.02 }) end
local function back(k) k.shell("Head", { 1.15, 1.58, 0.62 }, 1, { 0, -0.36, 0.42 }) end
local function surf(c, d)
	local q, p = c[7], nil
	local m = (abs(d[1]) ^ q + abs(d[2]) ^ q + abs(d[3]) ^ q) ^ (1 / q)
	p = Vector3.new(d[1] / m, d[2] / m, d[3] / m)
	local function g(v) return (v < 0 and -1 or 1) * abs(v) ^ (q - 1) end
	return Vector3.new(c[4] + p.X * c[1], c[5] + p.Y * c[2], c[6] + p.Z * c[3]), Vector3.new(g(p.X) / c[1], g(p.Y) / c[2], g(p.Z) / c[3]).Unit
end
-- ปอยผมแบนหนึ่งท่อน จากจุด a ไป b หันหน้าออกทาง nor
local function lock(k, a, b, nor, w, th, tone, over)
	local y = b - a; local len = y.Magnitude; y = y.Unit
	local x = y:Cross(nor).Unit; local m = (a + b) / 2
	local rx, ry, rz = CFrame.fromMatrix(Vector3.zero, x, y, x:Cross(y)):ToEulerAnglesXYZ()
	k.E("Head", m.X, m.Y, m.Z, w, len * (over or 1.75), th, math.deg(rx), math.deg(ry), math.deg(rz), tone)
end
-- เส้นผมยาวไปตามผิว: fn(t) บอกทิศจากกลางก้อน, n = จำนวนท่อน, up0/up1 = ยกปลายขึ้นจากผิว
local function lay(k, c, fn, n, w, th, tone, up0, up1)
	local function at(t) local p, m = surf(c, fn(t)); return p + m * ((up0 or 0) + ((up1 or up0 or 0) - (up0 or 0)) * t), m end
	local a = at(0)
	for i = 1, n do local b = at(i / n); local mid, m = at((i - 0.5) / n); local lift, d = (mid - (a + b) / 2) * 0.6, b - a
		lock(k, a + lift - d * (i == 1 and 0.08 or 0.36), b + lift + d * (i == n and 0.08 or 0.36), m, w, th, tone, 1); a = b
	end
end
local function mix(a, b, t) return a + (b - a) * t end
local function hi(i) return i % 3 == 1 and 2 or 1 end
-- เส้นผมแผ่จากกลางหัว: n เส้น เริ่มมุม a0 ถึง a1 (0 = ด้านหน้า)
local function fan(n, a0, a1, fn) for i = 0, n - 1 do fn(rad(a0 + (a1 - a0) * i / math.max(n - 1, 1)), i) end end
-- หวีรวบทุกด้านไปยังจุดเดียว (ทิศ tx ty tz)
local function gather(k, n, ty, tz, half)
	fan(n, half and -115 or -180 + 180 / n, half and 115 or 180 - 180 / n, function(a, i)
		local c = cos(a); local y0 = c > 0 and mix(half and 0.35 or -0.1, 0.72, c) or mix(-0.1, -0.55, -c)
		lay(k, CAP, function(t) return { mix(sin(a), sin(a) * 0.14, t), mix(y0, ty, t), mix(-c, tz, t) } end, 4, 0.3, 0.09, hi(i))
	end)
end
-- หวีจากหน้าผากไปหลังหัว
local function comb(k, c, n, x1, t0, t1, seg, pinch, th, up0) for i = 0, n - 1 do local x = (i / (n - 1) * 2 - 1) * x1; lay(k, c, function(t) local a = rad(mix(t0, t1, t)); return { x * (1 - t * (pinch or 0)), sin(a), -cos(a) } end, seg, x1 * 2.0 / n, th or 0.12, hi(i), up0 or 0, 0) end end
-- แสกแล้วปัดลงข้าง
local function sweep(k, s, x0, rows, y1) for i = 0, rows - 1 do local z = -0.86 + i * 1.7 / (rows - 1); lay(k, CAP, function(t) return { mix(x0, s, t), mix(1, y1 or 0.1, t * t), z + t * 0.12 } end, 3, 0.36, 0.12, hi(i)) end end
local function bun(k, x, y, z, r, tilt)
	k.E("Head", x, y, z, r * 2, r * 1.86, r * 2, 0, 0, 0, 1)
	for i = 0, 5 do local a0 = i * math.pi / 3; lay(k, { r, r * 0.93, r, x, y, z, 2 }, function(t) local a, e = a0 + t * 1.5, mix(-0.8, 1.35, t); local u, v = sin(e), cos(e) * cos(a); if tilt then u, v = -v, u end; return { cos(e) * sin(a), u, v } end, 3, r * 0.62, r * 0.24, i % 2 + 1) end
end
-- หางผมห้อย: รวมปอยยาวหลายเส้น ปลายสอบ
local function hang(k, pts, r, n)
	for j = 0, n - 1 do local a = j / n * math.pi * 2; local ox, oz = sin(a) * r * 0.5, cos(a) * r * 0.5
		for i = 1, #pts - 1 do local f, g = i == 1 and 0.6 or 1, i == #pts - 1 and 0.25 or 1; lock(k, Vector3.new(pts[i][1] + ox * f, pts[i][2], pts[i][3] + oz * f), Vector3.new(pts[i + 1][1] + ox * g, pts[i + 1][2], pts[i + 1][3] + oz * g), Vector3.new(sin(a), 0.01, cos(a)), r * 1.25 * (i == #pts - 1 and 0.8 or 1), r * 0.9, j % 2 + 1, 1.6) end
	end
end
-- ผมยาวปิดหลัง + ปอยแนบ wave = ความหยัก
local function curtain(k, wave)
	back(k)
	for i = 0, 8 do local x = (i / 8 * 2 - 1); lay(k, BACK, function(t) return { x * 0.95 + sin(t * 9 + i) * wave, mix(0.75, -0.92, t), mix(1, 0.98, t) * (abs(x) > 0.9 and 0.55 or 1) } end, wave > 0 and 6 or 4, 0.24, 0.12, hi(i)) end
	for _, s in ipairs({ -1, 1 }) do for i = 0, 1 do lay(k, BACK, function(t) return { s, mix(0.8, -0.94 + i * 0.05, t), (i == 0 and 0.15 or -0.6) + sin(t * 9 + i * 2) * wave } end, wave > 0 and 6 or 4, 0.26, 0.12, i + 1) end end
end
local RED = rgb(168, 46, 38)
W.hair = {
	{ "slick", "เสยหลัง", function(k) cap(k); comb(k, CAP, 9, 0.86, 48, 205, 5, 0.1, 0.13, 0.03) end },
	{ "part", "แสกข้าง", function(k) cap(k); sweep(k, 1, -0.4, 5); sweep(k, -1, -0.44, 4); lay(k, CAP, function(t) return { mix(-0.4, 1, t), mix(1, 0.5, t), -1 } end, 4, 0.34, 0.16, 2, 0.03, 0.05); lay(k, CAP, function(t) return { mix(-0.4, 1, t), mix(0.86, 0.3, t), -1 } end, 4, 0.26, 0.14, 1, 0.05, 0.06) end },
	{ "curtain", "แสกกลาง", function(k) cap(k); for _, s in ipairs({ -1, 1 }) do sweep(k, s, 0.02 * s, 4); for i = 0, 2 do lay(k, CAP, function(t) return { s * mix(0.04 + i * 0.05, 0.98 - i * 0.07, t ^ 0.8), mix(1 - i * 0.06, -0.3 + i * 0.26, t * t), -1 } end, 5, 0.24, 0.13, i % 2 + 1, 0.05, 0.08) end end end },
	{ "crew", "รองทรงสั้น", function(k) cap(k); for r = 0, 3 do for i = 0, 4 do local x = (i - 2) * 0.36 + (r % 2) * 0.14 - 0.07; lay(k, CAP, function(t) local a = rad(50 + r * 26 + t * 26); return { x, sin(a), -cos(a) } end, 1, 0.24, 0.1, hi(i + r * 2)) end end end },
	{ "mahat", "ทรงมหาดไทย", function(k) top(k); fan(12, 0, 330, function(a, i) lay(k, TOP, function(t) local q = mix(0.08, 0.95, t); return { sin(a) * q, 1, -cos(a) * q } end, 2, 0.26, 0.13, hi(i), 0.02, -0.01) end) end },
	{ "juk", "ผมจุก", function(k) shaved(k); fan(10, 0, 324, function(a, i) lay(k, { 0.63, 0.5, 0.63, 0, 0.125, 0.04, 3.6 }, function(t) local q = mix(0.7, 0.1, t); return { sin(a) * q, 1, -cos(a) * q } end, 1, 0.2, 0.07, hi(i)) end); k.C("Head", 0, 0.68, 0.04, 0.12, 0.42, 0.42, 0, 0, 90, GOLD); bun(k, 0, 0.92, 0.04, 0.27); k.B("Head", 0, 0.88, 0.02, 0.8, 0.06, 0.06, 0, 30, 8, GOLD) end },
	{ "klae", "ผมแกละ", function(k) shaved(k); for _, s in ipairs({ -1, 1 }) do for i = 0, 5 do local a = i * math.pi / 3; lay(k, { 0.63, 0.5, 0.63, 0, 0.125, 0.04, 3.6 }, function(t) return { s * 0.78 + sin(a) * 0.3 * (1 - t), 0.86 + (s * sin(a) < 0 and 0.12 or -0.3) * (1 - t), cos(a) * 0.34 * (1 - t) } end, 1, 0.22, 0.12, hi(i)) end; k.C("Head", s * 0.6, 0.6, 0.04, 0.1, 0.24, 0.24, 0, 0, s * 40, RED); hang(k, { { s * 0.6, 0.62, 0.04 }, { s * 0.8, 0.58, 0.04 }, { s * 0.88, 0.32, 0.04 }, { s * 0.84, 0.02, 0.04 } }, 0.2, 4) end; for i = -1, 1 do lay(k, { 0.63, 0.5, 0.63, 0, 0.125, 0.04, 3.6 }, function(t) return { i * 0.24, 1 - t * 0.12, mix(-0.35, -0.95, t) } end, 1, 0.2, 0.12, i == 0 and 2 or 1) end end },
	{ "knot", "มวยผม", function(k) cap(k); gather(k, 14, 1, 0.02); k.C("Head", 0, 0.75, 0.09, 0.14, 0.4, 0.4, 0, 0, 90, RED); bun(k, 0, 0.98, 0.09, 0.3) end },
	{ "lowbun", "มวยต่ำ", function(k) cap(k); comb(k, CAP, 9, 0.86, 48, 205, 5, 0.6, 0.12, 0.02); bun(k, 0, -0.08, 0.86, 0.29, true); k.B("Head", 0, -0.04, 0.88, 1.0, 0.07, 0.07, 0, 0, 14, GOLD) end },
	{ "pony", "หางม้า", function(k) cap(k); gather(k, 14, 0.66, 1); k.C("Head", 0, 0.52, 0.78, 0.14, 0.32, 0.32, 0, 90, 20, RED); hang(k, { { 0, 0.52, 0.76 }, { 0, 0.5, 0.98 }, { 0, 0.18, 1.12 }, { 0, -0.26, 1.08 }, { 0, -0.74, 0.96 } }, 0.24, 5) end },
	{ "long", "ยาวประบ่า", function(k) cap(k); for _, s in ipairs({ -1, 1 }) do sweep(k, s, 0.02 * s, 5, -0.3); lay(k, CAP, function(t) return { s * mix(0.04, 0.99, t ^ 0.7), mix(1, -0.55, t * t), -1 } end, 5, 0.22, 0.13, 1, 0.04, 0.08) end; curtain(k, 0) end },
	{ "wavy", "ลอนยาว", function(k) cap(k); for _, s in ipairs({ -1, 1 }) do for i = 0, 4 do local z = -0.86 + i * 0.42; lay(k, CAP, function(t) return { s * mix(0.02, 1, t), mix(1, -0.3, t * t), z + sin(t * 8 + i) * 0.12 } end, 4, 0.34, 0.15, hi(i), 0.02) end; lay(k, CAP, function(t) return { s * (mix(0.04, 0.95, t ^ 0.7) + sin(t * 9) * 0.06), mix(1, -0.6, t * t), -1 } end, 6, 0.24, 0.15, 2, 0.05, 0.1) end; curtain(k, 0.13) end },
	{ "halfbun", "มัดครึ่งหัว", function(k) cap(k); gather(k, 11, 1, 0.55, true); curtain(k, 0); k.C("Head", 0, 0.68, 0.46, 0.12, 0.34, 0.34, 0, 90, 60, GOLD); bun(k, 0, 0.82, 0.56, 0.24) end },
	{ "braid", "เปียยาว", function(k) cap(k); comb(k, CAP, 9, 0.86, 48, 200, 5, 0.75, 0.12, 0.02); for i = 0, 11 do k.E("Head", (i % 2 == 0 and 0.06 or -0.06) * (1 - i * 0.04), 0.04 - i * 0.135, 0.76 + sin(i * 0.3) * 0.05, 0.34 - i * 0.012, 0.25, 0.26 - i * 0.009, 0, 0, i % 2 == 0 and 38 or -38, i % 2 + 1) end; k.C("Head", 0, -1.6, 0.74, 0.12, 0.2, 0.2, 0, 0, 90, RED); k.E("Head", 0, -1.76, 0.74, 0.2, 0.34, 0.2, 0, 0, 0, 1) end },
	{ "messy", "ผมยุ่ง", function(k) cap(k); local r = Random.new(4); for i = 1, 34 do local a, q = i * 2.39996, (i / 34) ^ 0.5 * 1.25; local x, z, y = sin(a) * q, -cos(a) * q, 1 - q * 0.55; if z < -0.55 then y = math.max(y, 0.72) end; local tx, tz = r:NextNumber(-0.35, 0.35), r:NextNumber(-0.35, 0.35); lay(k, CAP, function(t) return { x * (1 + t * 0.3) + tx * t, y - t * 0.25, z * (1 + t * 0.3) + tz * t } end, 1, 0.24, 0.15, hi(i), 0.01, 0.1) end; for i = -3, 3 do lay(k, CAP, function(t) return { i * 0.25 + (i % 2 == 0 and 0.2 or -0.14) * t, mix(0.98, 0.3 + abs(i % 2) * 0.16, t), -1 } end, 2, 0.22, 0.13, hi(i + 6), 0.03, 0.07) end end },
	{ "curly", "ผมหยิก", function(k) cap(k); for i = 1, 60 do local y = 1 - i * 0.026; local q = math.sqrt(math.max(0, 1 - y * y)); local a = i * 2.39996; local x, z = sin(a) * q, -cos(a) * q; if not (z < -0.4 and y < 0.5) then local p = surf({ 0.655, 0.51, 0.655, 0, 0.2, 0.09, 2.6 }, { x, y, z }); local d = 0.36 + (i % 3) * 0.05; k.E("Head", p.X, p.Y, p.Z, d, d, d, 0, 0, 0, i % 4 == 0 and 2 or 1) end end end },
	{ "spiky", "ตั้งแหลม", function(k) cap(k); for r = 0, 2 do local n = ({ 1, 7, 12 })[r + 1]; for i = 0, n - 1 do local a = i / n * math.pi * 2 + r; local q = r * 0.25; k.E("Head", cos(a) * q, 0.8 - q * q * 0.6, sin(a) * q + 0.06, 0.26, 0.66 - r * 0.05, 0.26, sin(a) * q * 105 + 8, 0, -cos(a) * q * 105, hi(i + r)) end end end },
	{ "undercut", "ไถข้าง", function(k) top(k); comb(k, TOP, 6, 0.8, 52, 150, 4, 0.1, 0.2, 0.09) end },
	{ "mohawk", "หงอนไก่", function(k) shaved(k); for i = 0, 11 do local a = rad(-52 + i * 15); k.E("Head", 0, 0.12 + cos(a) * 0.62, sin(a) * 0.64 + 0.04, 0.2, 0.7 - abs(i - 4) * 0.03, 0.3, math.deg(a), 0, 0, hi(i)) end end },
	{ "bowl", "ทรงกะลา", function(k) k.shell("Head", { 1.13, 0.66, 1.13 }, 1, { 0, 0.33, 0.02 }); fan(18, 0, 340, function(a, i) lay(k, { 0.678, 0.396, 0.678, 0, 0.33, 0.02, 3.6 }, function(t) return { sin(a), mix(0.95, -0.7, t), -cos(a) } end, 2, 0.27, 0.09, hi(i)) end) end },
	{ "wrap", "โพกผ้า", function(k) cap(k); k.shell("Head", { 1.17, 0.36, 1.17 }, "cloth", { 0, 0.36, 0.03 }); for j = 0, 1 do lay(k, { 0.7, 0.216, 0.7, 0, 0.36, 0.03, 3.6 }, function(t) local a = t * math.pi * 2 + 1.5; return { sin(a), (j == 0 and 0.35 or -0.35) + sin(a) * (j == 0 and 0.3 or -0.3), -cos(a) } end, 14, 0.17, 0.09, "clothdark") end; k.E("Head", 0.72, 0.36, 0.14, 0.24, 0.3, 0.3, 0, 0, 0, "cloth"); k.B("Head", 0.78, 0.02, 0.1, 0.06, 0.62, 0.22, 0, 0, 10, "cloth"); k.B("Head", 0.76, 0.08, 0.28, 0.06, 0.5, 0.2, 14, 0, 8, "clothdark"); comb(k, CAP, 7, 0.7, 60, 130, 2, 0, 0.12) end },
	{ "turban", "ผ้าโพกใหญ่", function(k) k.shell("Head", { 1.06, 0.6, 1.06 }, 1, { 0, 0.05, 0.08 }); k.E("Head", 0, 0.52, 0.02, 1.56, 0.96, 1.56, 0, 0, 0, "cloth"); for j = 0, 3 do lay(k, { 0.78, 0.48, 0.78, 0, 0.52, 0.02, 2 }, function(t) local a = t * math.pi * 2; local e = -0.25 + j * 0.36 + sin(a + j * 1.6) * 0.16; return { sin(a) * cos(e), sin(e), -cos(a) * cos(e) } end, 14 - j * 2, 0.27, 0.13, j % 2 == 0 and "clothdark" or "cloth") end; k.E("Head", 0, 0.62, -0.78, 0.2, 0.26, 0.12, 0, 0, 0, GOLD); k.E("Head", 0, 0.62, -0.84, 0.1, 0.14, 0.06, 0, 0, 0, RED) end },
	{ "old", "หัวล้านกลาง", function(k) k.shell("Head", { 1.09, 0.44, 1.09 }, 1, { 0, 0, 0.1 }); fan(13, -258, -102, function(a, i) lay(k, { 0.65, 0.264, 0.65, 0, 0, 0.1, 3.6 }, function(t) return { sin(a), mix(0.85, -0.85, t), -cos(a) } end, 1, 0.26, 0.1, hi(i)) end) end },
	{ "bald", "โกนหัว", function() end },
}
-- หมวดของแต่ละทรง ใช้กับปุ่มกรองในหน้าแต่งตัว
local GROUP = { short = "slick part curtain crew messy curly spiky undercut mohawk bowl", long = "long wavy", bun = "juk klae knot lowbun pony halfbun braid", shave = "mahat wrap turban old bald" }
W.hairGroups = { { "all", "ทั้งหมด" }, { "new", "ใหม่" }, { "modern", "ทันสมัย" }, { "short", "สั้น" }, { "long", "ยาว" }, { "bun", "มวย เปีย" }, { "shave", "โกน โพก" } }
W.hairGroup, W.isNew, W.modern = {}, {}, {}
function W.inGroup(id, g) return g == "all" or g == "new" and W.isNew[id] or g == "modern" and W.modern[id] or W.hairGroup[id] == g end
for g, ids in pairs(GROUP) do for id in ids:gmatch("%w+") do W.hairGroup[id] = g end end
local fresh = require(script.Parent.Hair)({ CAP = CAP, TOP = TOP, BACK = BACK, cap = cap, shaved = shaved, surf = surf, lock = lock, lay = lay, mix = mix, hi = hi, fan = fan, gather = gather, comb = comb, bun = bun, hang = hang })
for i, v in ipairs(fresh) do W.hairGroup[v[1]], W.isNew[v[1]] = v[4], true; table.insert(W.hair, i, v) end
-- ทรงทันสมัย: โมเดลเส้นผม + ของประดับ + ข้างไถไล่ระดับ
for i, v in ipairs(require(script.Parent.HairMesh)) do
	W.hairGroup[v[1]], W.isNew[v[1]], W.modern[v[1]] = v[3], true, true
	table.insert(W.hair, i, { v[1], v[2], function(k)
		if v[5] then for n = 1, 3 do local lo = mix(v[5][1], v[5][2], ({ 0.1, 0.45, 0.8 })[n]); local g = 1.025 + n * 0.012; k.shell("Head", { g, (0.62 - lo) / 1.2, g }, "fade" .. n, { 0, (0.62 + lo) / 2, 0.055 }) end end
		-- โคนผมรองข้างใต้ กันเห็นหนังศีรษะตามช่องระหว่างปอย
		if v[5] then local lo = v[5][2]; k.shell("Head", { 1.075, (0.635 - lo) / 1.2, 1.045 }, 1, { 0, (0.635 + lo) / 2, 0.055 }) else k.shell("Head", { 1.037, 0.53, 0.975 }, 1, { 0, 0.32, 0.125 }) end
		k.mesh(v[1], v[4])
		for _, o in ipairs(v[6]) do
			local rx, ry, rz = CFrame.new(0, 0, 0, table.unpack(o, 8, 16)):ToEulerAnglesXYZ()
			k[o[1]]("Head", o[2], o[3], o[4], o[5], o[6], o[7], math.deg(rx), math.deg(ry), math.deg(rz), Color3.fromHex(o[17]))
		end
	end, v[3] })
end

---------------- หนวดเครา ----------------
local function face(x) return -(0.6 ^ 2.15 - math.min(abs(x), 0.56) ^ 2.15) ^ (1 / 2.15) - 0.01 end
-- เส้นหนวดตามจุด: ไล่จากหนาไปบาง วาดสองข้างให้เอง
local function whisker(k, pts, r0, r1, one)
	for _, s in ipairs(one and { 1 } or { -1, 1 }) do
		for i = 1, #pts - 1 do
			local a, b = pts[i], pts[i + 1]
			local x, y, dx, dy = (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, b[1] - a[1], b[2] - a[2]
			local t = r0 + (r1 - r0) * (i - 1) / math.max(#pts - 2, 1)
			k.E("Head", s * x, y, face(x) - (a[3] or 0), math.sqrt(dx * dx + dy * dy) * 1.55 + t * 0.5, t, 0.12, 0, s * math.deg(x) * 0.5, s * math.deg(math.atan2(dy, dx)), 1)
		end
	end
end
local MO = -0.1
local function jaw(k, y, h, thick, tone) fan(13, -84, 84, function(a, i) local x = sin(a) * 0.57; k.E("Head", x, y + abs(sin(a)) * 0.16, -cos(a) * 0.57, 0.26, h, thick or 0.16, 0, -math.deg(a), 0, tone or i % 2 + 1) end) end
W.beard = {
	{ "none", "ไม่มีหนวด", function() end },
	{ "thin", "หนวดบาง", function(k) whisker(k, { { 0, MO + 0.02 }, { 0.12, MO + 0.01 }, { 0.24, MO - 0.05 } }, 0.05, 0.035) end },
	{ "curl", "หนวดโง้ง", function(k) whisker(k, { { 0, MO }, { 0.11, MO + 0.01 }, { 0.22, MO - 0.04 }, { 0.32, MO - 0.04 }, { 0.39, MO + 0.03 }, { 0.38, MO + 0.1 }, { 0.33, MO + 0.1 } }, 0.12, 0.045) end },
	{ "sky", "หนวดชี้ฟ้า", function(k) whisker(k, { { 0, MO }, { 0.1, MO - 0.03 }, { 0.2, MO - 0.04 }, { 0.29, MO + 0.01 }, { 0.34, MO + 0.09 }, { 0.36, MO + 0.19 } }, 0.11, 0.035) end },
	{ "thick", "หนวดดก", function(k) whisker(k, { { 0, MO + 0.02 }, { 0.12, MO }, { 0.24, MO - 0.05 }, { 0.32, MO - 0.12 } }, 0.17, 0.1) end },
	{ "walrus", "หนวดปิดปาก", function(k) for i = -4, 4 do k.E("Head", i * 0.075, MO - 0.05 - abs(i) * 0.012, face(i * 0.075), 0.13, 0.24, 0.1, 0, 0, i * 7, i % 2 == 0 and 1 or 2) end end },
	{ "droop", "หนวดยาวห้อย", function(k) whisker(k, { { 0, MO + 0.01 }, { 0.12, MO + 0.01 }, { 0.24, MO - 0.05 }, { 0.3, MO - 0.2 }, { 0.31, MO - 0.42 }, { 0.3, MO - 0.66, 0.02 } }, 0.1, 0.05) end },
	{ "catfish", "หนวดปลาดุก", function(k) whisker(k, { { 0.04, MO }, { 0.18, MO - 0.02 }, { 0.32, MO - 0.12 }, { 0.42, MO - 0.3 }, { 0.44, MO - 0.52 } }, 0.05, 0.03) end },
	{ "stub", "ตอหนวด", function(k) local r = Random.new(3); for i = 0, 63 do local x, y = ((i % 13) / 12 - 0.5) * 0.9 + r:NextNumber(-0.03, 0.03), -0.09 - (i // 13) * 0.095 + r:NextNumber(-0.03, 0.03); if y > -0.4 and abs(x) > 0.27 then y = y - 0.03 end; if not (abs(x) < 0.24 and y < -0.15 and y > -0.3) then k.E("Head", x, y, face(x) + 0.012, 0.055, 0.055, 0.05, 0, 0, 0, 1) end end end },
	{ "chin", "เคราคาง", function(k) for i = -2, 2 do k.E("Head", i * 0.08, -0.52 + abs(i) * 0.02, face(0) + 0.05, 0.13, 0.32, 0.18, -8, 0, i * -6, i % 2 == 0 and 1 or 2) end end },
	{ "goat", "เคราแพะ", function(k) whisker(k, { { 0, MO + 0.02 }, { 0.12, MO + 0.01 }, { 0.24, MO - 0.05 } }, 0.06, 0.04); for i = 0, 3 do k.E("Head", 0, -0.46 - i * 0.14, face(0) + 0.04 + i * 0.01, 0.34 - i * 0.075, 0.26, 0.2 - i * 0.03, -6, 0, 0, i % 2 + 1) end end },
	{ "anchor", "เคราสมอ", function(k) whisker(k, { { 0.03, MO + 0.01 }, { 0.12, MO + 0.01 }, { 0.22, MO - 0.05 } }, 0.07, 0.045); whisker(k, { { 0, -0.5 }, { 0.12, -0.48 }, { 0.22, -0.4 }, { 0.27, -0.3 } }, 0.12, 0.06); k.E("Head", 0, -0.37, face(0), 0.08, 0.16, 0.08, 0, 0, 0, 1); k.E("Head", 0, -0.56, face(0) + 0.05, 0.22, 0.24, 0.16, -8, 0, 0, 2) end },
	{ "mutton", "จอนหนา", function(k) for _, s in ipairs({ -1, 1 }) do for i = 0, 4 do k.E("Head", s * (0.61 - i * i * 0.012), 0.12 - i * 0.12, -0.12 - i * 0.07, 0.14, 0.26, 0.28, 0, s * -20, 0, i % 2 + 1) end end end },
	{ "short", "เคราสั้น", function(k) jaw(k, -0.44, 0.34); whisker(k, { { 0, MO + 0.02 }, { 0.12, MO + 0.01 }, { 0.24, MO - 0.05 }, { 0.34, MO - 0.16 } }, 0.1, 0.1) end },
	{ "full", "เคราดก", function(k) jaw(k, -0.46, 0.5, 0.22); for i = -3, 3 do k.E("Head", i * 0.15, -0.62 + i * i * 0.014, face(i * 0.15) + 0.06, 0.24, 0.44, 0.26, -6, 0, i * -5, i % 2 == 0 and 1 or 2) end; whisker(k, { { 0, MO + 0.02 }, { 0.12, MO }, { 0.24, MO - 0.05 }, { 0.34, MO - 0.14 } }, 0.16, 0.12) end },
	{ "sage", "เคราฤๅษี", function(k) jaw(k, -0.44, 0.44, 0.2); for i = -2, 2 do for j = 0, 3 do k.E("Head", i * (0.13 - j * 0.022), -0.66 - j * 0.24, face(0) + 0.06 - j * 0.01, 0.2 - j * 0.02, 0.42, 0.2, -4, 0, i * -4, (i + j) % 2 + 1) end end; whisker(k, { { 0, MO + 0.01 }, { 0.12, MO }, { 0.24, MO - 0.07 }, { 0.3, MO - 0.26 }, { 0.3, MO - 0.5 } }, 0.13, 0.07) end },
	{ "braid", "เคราถัก", function(k) jaw(k, -0.46, 0.4, 0.2); for _, s in ipairs({ -1, 1 }) do for i = 0, 3 do k.E("Head", s * 0.16, -0.68 - i * 0.16, face(0) + 0.04, 0.19 - i * 0.02, 0.22, 0.18 - i * 0.02, 0, 0, i % 2 == 0 and 26 or -26, i % 2 + 1) end; k.C("Head", s * 0.16, -1.24, face(0) + 0.04, 0.08, 0.14, 0.14, 0, 0, 90, GOLD) end; whisker(k, { { 0, MO + 0.02 }, { 0.12, MO }, { 0.26, MO - 0.08 } }, 0.15, 0.1) end },
}

---------------- เสื้อ (อก กว้าง 2 สูง 1.6 ลึก 1 / สะโพก สูง 0.4 / ต้นแขน 1 x 1.17 / ปลายแขน 1 x 1.05) ----------------
local function each(fn) fn("Left", -1); fn("Right", 1) end
local function body(k, tone) k.shell("UpperTorso", { 1.07, 1.01, 1.12 }, tone or 1); k.shell("LowerTorso", { 1.07, 1.1, 1.12 }, tone or 1) end
local function hem(k, tone, len) k.B("LowerTorso", 0, -0.12 - (len or 0.3) / 2, 0, 2.34, (len or 0.3) + 0.16, 1.42, 0, 0, 0, tone or 1) end
local function sleeves(k, long, trim)
	each(function(s)
		k.shell(s .. "UpperArm", { 1.12, 1.03, 1.12 }, 1)
		if long then k.shell(s .. "LowerArm", { 1.1, 0.96, 1.1 }, 1, { 0, 0.03, 0 }) end
		if trim then if long then k.band(s .. "LowerArm", -0.42, 0.16, 1.18, 1.18, 2) else k.band(s .. "UpperArm", -0.48, 0.15, 1.2, 1.2, 2) end end
	end)
end
local function vneck(k, depth, half, trim)
	depth, half = depth or 0.75, half or 0.36
	for _, s in ipairs({ -1, 1 }) do
		k.W("UpperTorso", s * half / 2, 0.81 - depth / 2, -0.44, 0.26, depth, half, 180, -s * 90, 0, "skin")
		k.B("UpperTorso", s * half / 2, 0.81 - depth / 2, -0.57, 0.08, math.sqrt(depth * depth + half * half) - 0.02, 0.05, 0, 0, -s * math.deg(math.atan2(half, depth)), trim or 2)
	end
end
local function drape(k, tone)
	for _, z in ipairs({ -0.6, 0.6 }) do for i = 0, 2 do k.B("UpperTorso", -0.14 + i * 0.19, 0.03 + i * 0.02, z, 0.2, 1.8, 0.09 + (i % 2) * 0.03, 0, 0, -42, tone or 2) end end
	for i = 0, 2 do k.B("UpperTorso", 0.46 + i * 0.18, 0.8 - i * 0.02, 0, 0.2, 0.1 + (i % 2) * 0.03, 1.28, 0, 0, -6, tone or 2) end
end
local function vest(k) -- เสื้อกั๊กเปิดหน้า
	body(k); k.shell("UpperTorso", { 0.31, 1.02, 1.06 }, "skin", { 0, 0, -0.05 }); k.shell("LowerTorso", { 0.31, 1.12, 1.06 }, "skin", { 0, 0, -0.05 })
	for _, s in ipairs({ -1, 1 }) do k.B("UpperTorso", s * 0.33, 0, -0.56, 0.08, 1.62, 0.07, 0, 0, 0, 2) end
end
W.shirt = {
	{ "v", "คอวีผ่าหน้า", function(k) body(k); hem(k); sleeves(k, false, true); vneck(k); k.B("UpperTorso", 0, -0.37, -0.57, 0.05, 0.86, 0.04, 0, 0, 0, 2) end },
	{ "vlong", "คอวีแขนยาว", function(k) body(k); hem(k); sleeves(k, true, true); vneck(k); k.B("UpperTorso", 0, -0.37, -0.57, 0.05, 0.86, 0.04, 0, 0, 0, 2) end },
	{ "round", "คอกลม", function(k) body(k); hem(k, 1, 0.2); sleeves(k, false, true); k.C("UpperTorso", 0, 0.8, 0, 0.1, 1.02, 1.02, 0, 0, 90, 2) end },
	{ "roundlong", "คอกลมแขนยาว", function(k) body(k); hem(k, 1, 0.2); sleeves(k, true, true); k.C("UpperTorso", 0, 0.8, 0, 0.1, 1.02, 1.02, 0, 0, 90, 2); for i = 0, 3 do k.E("UpperTorso", 0, 0.5 - i * 0.32, -0.58, 0.1, 0.1, 0.08, 0, 0, 0, 2) end end },
	{ "tank", "แขนกุด", function(k) body(k); hem(k, 1, 0.2); vneck(k, 0.5, 0.4) end },
	{ "vest", "เสื้อกั๊ก", vest },
	{ "vestdrape", "กั๊กพาดผ้า", function(k) vest(k); drape(k) end },
	{ "leather", "กั๊กหนังนักรบ", function(k) vest(k); for i = 0, 2 do k.B("UpperTorso", 0, 0.45 - i * 0.45, -0.6, 0.66, 0.06, 0.05, 0, 0, i % 2 == 0 and 14 or -14, DARK) end; each(function(s, d) k.shell(s .. "UpperArm", { 1.14, 0.46, 1.14 }, 1, { 0, 0.34, 0 }); k.band(s .. "UpperArm", 0.1, 0.09, 1.2, 1.2, 2) end) end },
	{ "drape", "ผ้าพาดไหล่", function(k) drape(k, 1) end },
	{ "cross", "ผ้าไขว้อก", function(k) for _, z in ipairs({ -0.58, 0.58 }) do for _, s in ipairs({ -1, 1 }) do k.B("UpperTorso", 0, 0.03, z + s * 0.015, 0.34, 1.86, 0.1, 0, 0, s * 41, s == 1 and 1 or 2) end end; for _, s in ipairs({ -1, 1 }) do k.B("UpperTorso", s * 0.66, 0.8, 0, 0.36, 0.1, 1.24, 0, 0, 0, s == 1 and 1 or 2) end; k.E("UpperTorso", 0, 0, -0.68, 0.34, 0.34, 0.12, 0, 0, 0, GOLD) end },
	{ "soldier", "เสื้อทหาร", function(k) body(k); hem(k, 1, 0.42); sleeves(k, true, true); k.B("LowerTorso", 0, -0.58, 0, 2.38, 0.1, 1.46, 0, 0, 0, 2); k.C("UpperTorso", 0, 0.84, 0, 0.2, 0.98, 0.98, 0, 0, 90, 2); k.B("UpperTorso", 0, -0.02, -0.57, 0.2, 1.6, 0.05, 0, 0, 0, 2); for i = 0, 3 do for _, s in ipairs({ -1, 1 }) do k.B("UpperTorso", s * 0.34, 0.5 - i * 0.34, -0.57, 0.5, 0.07, 0.05, 0, 0, 0, 2) end end end },
	{ "noble", "เสื้อขุนนาง", function(k) body(k); hem(k, 1, 0.55); sleeves(k, true, true); vneck(k, 0.6, 0.3); k.B("UpperTorso", 0, -0.3, -0.58, 0.16, 1.0, 0.06, 0, 0, 0, 2); k.B("LowerTorso", 0, -0.7, 0, 2.38, 0.12, 1.46, 0, 0, 0, 2); each(function(s, d) k.band(s .. "UpperArm", 0.1, 0.1, 1.2, 1.2, 2); k.E("UpperTorso", d * 0.98, 0.74, 0, 0.66, 0.24, 1.14, 0, 0, d * -12, 2) end); for i = 0, 5 do k.E("UpperTorso", (i % 3 - 1) * 0.58, i < 3 and 0.2 or -0.45, -0.58, 0.15, 0.15, 0.05, 0, 0, 45, 2) end end },
	{ "armor", "เกราะเกล็ด", function(k) body(k, "dark1"); for r = 0, 4 do for c = 0, 5 do for _, z in ipairs({ -0.58, 0.58 }) do k.B("UpperTorso", -0.84 + c * 0.336, 0.58 - r * 0.32, z, 0.31, 0.3, 0.07, z < 0 and 8 or -8, 0, 0, (r + c) % 2 == 0 and 1 or "fold1") end end end; k.C("UpperTorso", 0, 0.8, 0, 0.12, 1.04, 1.04, 0, 0, 90, 2); each(function(s, d) for i = 0, 2 do k.shell(s .. "UpperArm", { 1.12 + i * 0.04, 0.3, 1.12 + i * 0.04 }, i == 2 and 2 or i == 1 and "fold1" or 1, { 0, 0.42 - i * 0.26, 0 }) end end); for i = -2, 2 do k.B("LowerTorso", i * 0.44, -0.4, -0.72, 0.4, 0.62, 0.1, 6, 0, 0, i % 2 == 0 and 1 or "fold1"); k.B("LowerTorso", i * 0.44, -0.7, -0.755, 0.41, 0.09, 0.1, 6, 0, 0, 2) end end },
	{ "robe", "เสื้อครุย", function(k) k.shell("UpperTorso", { 1.1, 1.01, 1.16 }, 1); k.shell("UpperTorso", { 0.4, 1.02, 1.08 }, "skin", { 0, 0, -0.06 }); each(function(s, d) k.shell(s .. "UpperArm", { 1.18, 1.03, 1.18 }, 1); k.shell(s .. "LowerArm", { 1.28, 0.9, 1.28 }, 1, { 0, 0.05, 0 }); k.band(s .. "LowerArm", -0.4, 0.14, 1.36, 1.36, 2); k.B("UpperTorso", d * 0.44, 0, -0.6, 0.12, 1.62, 0.06, 0, 0, 0, 2); k.B("LowerTorso", d * 0.79, -0.75, 0, 0.78, 1.9, 1.46, 0, 0, d * 2, 1); k.B("LowerTorso", d * 0.42, -0.75, -0.74, 0.12, 1.9, 0.08, 0, 0, d * 2, 2); k.B("LowerTorso", d * 0.81, -1.66, 0, 0.82, 0.12, 1.5, 0, 0, d * 2, 2) end); k.B("LowerTorso", 0, -0.75, 0.63, 1.2, 1.9, 0.2, 0, 0, 0, 1) end },
	{ "wrapchest", "ผ้าแถบ", function(k) k.shell("UpperTorso", { 1.08, 0.5, 1.14 }, 1, { 0, 0.02, 0 }); k.band("UpperTorso", 0.38, 0.08, 1.085, 1.15, 2); k.band("UpperTorso", -0.36, 0.08, 1.085, 1.15, 2); k.E("UpperTorso", 0, 0.05, -0.6, 0.3, 0.4, 0.14, 0, 0, 0, 1) end },
	{ "sabai", "สไบเฉียง", function(k) k.shell("UpperTorso", { 1.07, 0.6, 1.13 }, 1, { 0, -0.1, 0 }); drape(k); k.B("UpperTorso", 0.7, -0.35, 0.66, 0.56, 2.2, 0.07, 3, 0, 0, 2) end },
	{ "none", "ไม่ใส่เสื้อ", function() end },
}

---------------- ผ้านุ่ง (ต้นขา 1 x 1.22 / แข้ง 1 x 1.19) ----------------
local function hips(k) k.shell("LowerTorso", { 1.05, 1.06, 1.08 }, 1) end
local function thigh(k, w, h, y) each(function(s) k.shell(s .. "UpperLeg", { w, h or 1.02, w }, 1, { 0, y or 0, 0 }) end) end
local function chong(k)
	hips(k); thigh(k, 1.14)
	each(function(s, d)
		k.shell(s .. "UpperLeg", { 1.24, 0.72, 1.26 }, 1, { d * 0.02, -0.08, 0 })
		k.shell(s .. "LowerLeg", { 1.17, 0.42, 1.19 }, 1, { d * 0.01, 0.4, 0 })
		k.band(s .. "LowerLeg", 0.16, 0.09, 1.2, 1.22, "fold1")
		for i = -1, 1 do for _, z in ipairs({ -0.585, 0.585 }) do k.E(s .. "UpperLeg", i * 0.3 - d * 0.02, -0.08, z, 0.08, 0.7, 0.14, 0, 0, i * 7 - d * 6, "fold1") end end
	end)
	for i = -1, 1 do k.B("LowerTorso", i * 0.16, -0.5 + math.abs(i) * 0.12, -0.62, 0.18, 1.0 - math.abs(i) * 0.24, 0.1 + (1 - math.abs(i)) * 0.05, -2, 0, i * 6, i == 0 and 1 or "fold1") end
	k.B("LowerTorso", 0, -0.5, 0.61, 0.42, 0.84, 0.12, 3, 0, 0, 1)
end
local function skirt(k, len, tone) k.B("LowerTorso", 0, 0.1 - len / 2, 0, 2.26, len, 1.3, 0, 0, 0, tone or 1) end
W.pant = {
	{ "chong", "โจงกระเบน", chong },
	{ "chonggold", "โจงขอบลาย", function(k) chong(k); each(function(s) k.C(s .. "LowerLeg", 0, 0.24, 0, 0.12, 1.16, 1.16, 0, 0, 90, 2) end); for i = 0, 2 do k.B("LowerTorso", 0, -0.12 - i * 0.24, -0.66, 0.34 - i * 0.04, 0.09, 0.06, 0, 0, 0, 2) end end },
	{ "short", "ขาสั้น", function(k) hips(k); thigh(k, 1.13, 0.86, 0.1); each(function(s) k.band(s .. "UpperLeg", -0.38, 0.14, 1.2, 1.2, 2) end) end },
	{ "knee", "ขาสามส่วน", function(k) hips(k); thigh(k, 1.16); each(function(s) k.shell(s .. "LowerLeg", { 1.2, 0.5, 1.2 }, 1, { 0, 0.32, 0 }); k.band(s .. "LowerLeg", 0.04, 0.12, 1.26, 1.26, 2) end) end },
	{ "long", "ขาก๊วย", function(k) hips(k); thigh(k, 1.18); each(function(s) k.shell(s .. "LowerLeg", { 1.28, 0.86, 1.28 }, 1, { 0, 0.1, 0 }) end) end },
	{ "wrap", "ผ้าเตี่ยว", function(k) hips(k); thigh(k, 1.12, 0.6, 0.24); k.B("LowerTorso", 0, -0.62, -0.62, 0.8, 1.1, 0.08, -4, 0, 0, 1); k.B("LowerTorso", 0, -1.14, -0.655, 0.82, 0.1, 0.09, -4, 0, 0, 2) end },
	{ "sarong", "โสร่ง", function(k) hips(k); skirt(k, 1.85); for i = 0, 2 do k.B("LowerTorso", 0, -0.4 - i * 0.5, 0, 2.29, 0.08, 1.33, 0, 0, 0, 2) end; for i = -2, 2 do k.B("LowerTorso", i * 0.48, -0.825, 0, 0.07, 1.85, 1.325, 0, 0, 0, 2) end end },
	{ "royal", "สนับเพลา", function(k) hips(k); thigh(k, 1.14); each(function(s) k.shell(s .. "LowerLeg", { 1.12, 0.7, 1.12 }, 2, { 0, 0.2, 0 }); k.band(s .. "LowerLeg", -0.22, 0.14, 1.22, 1.22, GOLD) end); each(function(_, d) k.B("LowerTorso", d * 0.62, -0.62, -0.64, 0.6, 1.0, 0.1, -5, 0, d * 8, 1); k.B("LowerTorso", d * 0.69, -1.1, -0.68, 0.62, 0.1, 0.11, -5, 0, d * 8, 2) end); k.B("LowerTorso", 0, -0.72, -0.7, 0.44, 1.3, 0.1, -5, 0, 0, 2) end },
}

---------------- ผ้าคาดเอว ----------------
local function belt(k, h, tone, g) k.B("LowerTorso", 0, 0.14, 0, 2.24 + (g or 0), h, 1.3 + (g or 0), 0, 0, 0, tone or 1) end
local function ends(k, x, len, tone, rot) k.B("LowerTorso", x, 0.1 - len / 2, -0.74, 0.3, len, 0.07, -3, 0, rot or 0, tone or 1) end
local function sash(k) belt(k, 0.44); k.B("LowerTorso", 0, 0.22, 0, 2.27, 0.06, 1.34, 0, 0, 3 * 0.6, "dark1"); k.B("LowerTorso", 0, 0.06, 0, 2.27, 0.06, 1.34, 0, 0, -3 * 0.6, "dark1"); k.E("LowerTorso", 0.24, 0.14, -0.72, 0.4, 0.38, 0.3, 0, 0, 0, 1) end
W.sash = {
	{ "knot", "ผูกปม", function(k) sash(k); ends(k, 0.2, 1.2, 1, 5); ends(k, 0.44, 0.95, 1, 16) end },
	{ "long", "ชายยาว", function(k) sash(k); ends(k, 0.16, 1.8, 1, 3); ends(k, 0.46, 1.5, 2, 12) end },
	{ "side", "ผูกข้าง", function(k) belt(k, 0.42); k.E("LowerTorso", 1.1, 0.14, -0.3, 0.32, 0.4, 0.4, 0, 0, 0, 1); for i = 0, 1 do k.B("LowerTorso", 1.2, -0.5 - i * 0.1, -0.42 + i * 0.26, 0.07, 1.2 + i * 0.2, 0.28, 0, 0, 8, i + 1) end end },
	{ "two", "สองสี", function(k) sash(k); k.B("LowerTorso", 0, 0.3, 0, 2.3, 0.16, 1.36, 0, 0, 0, 2); ends(k, 0.2, 1.2, 1, 5); ends(k, 0.44, 0.95, 2, 16) end },
	{ "front", "ผ้าห้อยหน้า", function(k) belt(k, 0.4); k.B("LowerTorso", 0, -0.72, -0.72, 0.72, 1.5, 0.08, -3, 0, 0, 1); k.B("LowerTorso", 0, -1.4, -0.75, 0.74, 0.16, 0.1, -3, 0, 0, 2); k.B("LowerTorso", 0, 0.14, -0.7, 0.5, 0.46, 0.1, 0, 0, 0, 2) end },
	{ "leather", "เข็มขัดหนัง", function(k) belt(k, 0.3, LEATHER); k.B("LowerTorso", 0, 0.14, -0.68, 0.4, 0.38, 0.1, 0, 0, 0, GOLD); k.B("LowerTorso", 0, 0.14, -0.72, 0.2, 0.18, 0.08, 0, 0, 0, LEATHER); k.B("LowerTorso", 0.86, -0.06, -0.68, 0.4, 0.44, 0.24, 0, 0, 0, DARK) end },
	{ "gold", "เข็มขัดทอง", function(k) belt(k, 0.26, GOLD); for i = -3, 3 do k.B("LowerTorso", i * 0.32, 0.14, -0.67, 0.2, 0.2, 0.08, 0, 0, 45, i % 2 == 0 and 1 or GOLD) end; k.E("LowerTorso", 0, 0.14, -0.72, 0.46, 0.46, 0.16, 0, 0, 0, GOLD); k.E("LowerTorso", 0, 0.14, -0.78, 0.2, 0.2, 0.14, 0, 0, 0, 1) end },
	{ "rope", "เชือกฟาง", function(k) for i = 0, 1 do k.B("LowerTorso", 0, 0.06 + i * 0.16, 0, 2.24, 0.12, 1.3, 0, 0, i == 0 and 1 or -1, rgb(196, 164, 104)) end; k.E("LowerTorso", 0, 0.12, -0.7, 0.26, 0.26, 0.2, 0, 0, 0, rgb(176, 142, 86)); ends(k, 0.08, 0.7, rgb(196, 164, 104), 10); ends(k, -0.1, 0.56, rgb(196, 164, 104), -8) end },
	{ "none", "ไม่คาด", function() end },
}

---------------- เครื่องประดับ (ใส่พร้อมกันได้หลายชิ้น) ----------------
local function necklace(k, r, drop, n, fn) for i = 0, n do local a = math.pi * i / n; fn(-cos(a) * r, 0.8 - sin(a) * drop, -0.62 + (1 - sin(a)) * 0.1, i) end end
W.acc = {
	{ "takrut", "ตะกรุด", function(k) necklace(k, 0.42, 0.5, 10, function(x, y, z) k.E("UpperTorso", x, y, z, 0.15, 0.1, 0.1, 0, 0, 0, DARK) end); k.C("UpperTorso", 0, 0.24, -0.68, 0.5, 0.16, 0.16, 0, 0, 0, GOLD) end },
	{ "beads", "ลูกประคำ", function(k) necklace(k, 0.5, 0.86, 15, function(x, y, z) k.E("UpperTorso", x, y, z - 0.02, 0.19, 0.19, 0.19, 0, 0, 0, rgb(96, 48, 30)) end); k.E("UpperTorso", 0, -0.18, -0.68, 0.2, 0.32, 0.16, 0, 0, 0, rgb(178, 48, 40)) end },
	{ "chain", "สร้อยทอง", function(k) for j = 0, 1 do necklace(k, 0.4 + j * 0.1, 0.34 + j * 0.2, 11, function(x, y, z, i) k.E("UpperTorso", x, y, z - 0.01, 0.14, 0.11, 0.1, 0, 0, 0, GOLD) end) end; k.E("UpperTorso", 0, 0.24, -0.7, 0.26, 0.3, 0.1, 0, 0, 0, GOLD); k.E("UpperTorso", 0, 0.24, -0.74, 0.13, 0.16, 0.08, 0, 0, 0, rgb(190, 40, 50)) end },
	{ "fang", "เขี้ยวเสือ", function(k) necklace(k, 0.42, 0.44, 10, function(x, y, z) k.E("UpperTorso", x, y, z, 0.15, 0.09, 0.09, 0, 0, 0, DARK) end); for _, s in ipairs({ -1, 1 }) do k.E("UpperTorso", s * 0.12, 0.2, -0.68, 0.12, 0.36, 0.12, 0, 0, s * 26, rgb(244, 234, 208)) end; k.C("UpperTorso", 0, 0.36, -0.68, 0.22, 0.12, 0.12, 0, 0, 0, GOLD) end },
	{ "armband", "ผ้ารัดแขน", function(k) each(function(s, d) k.band(s .. "UpperArm", -0.12, 0.2, 1.2, 1.2, rgb(168, 44, 38)); k.B(s .. "UpperArm", d * 0.64, -0.36, 0, 0.06, 0.44, 0.16, 0, 0, d * 10, rgb(168, 44, 38)) end) end },
	{ "bracer", "สนับแขนหนัง", function(k) each(function(s) k.shell(s .. "LowerArm", { 1.14, 0.66, 1.14 }, LEATHER, { 0, -0.05, 0 }); for i = -1, 1 do k.band(s .. "LowerArm", -0.05 + i * 0.26, 0.07, 1.18, 1.18, i == 0 and DARK or GOLD) end end) end },
	{ "bangle", "กำไลทอง", function(k) each(function(s) for i = 0, 1 do k.band(s .. "LowerArm", -0.42 + i * 0.16, 0.08, 1.14, 1.14, GOLD) end end) end },
	{ "earring", "ต่างหู", function(k) for _, s in ipairs({ -1, 1 }) do k.E("Head", s * 0.62, -0.18, 0, 0.1, 0.18, 0.18, 0, 0, 0, GOLD); k.E("Head", s * 0.62, -0.32, 0, 0.08, 0.16, 0.1, 0, 0, 0, rgb(190, 40, 50)) end end },
	{ "flower", "ดอกไม้ทัดหู", function(k) for i = 0, 4 do local a = i / 5 * math.pi * 2; k.E("Head", 0.68, 0.2 + sin(a) * 0.13, -0.16 + cos(a) * 0.13, 0.08, 0.2, 0.2, 0, 0, 0, rgb(255, 246, 236)) end; k.E("Head", 0.73, 0.2, -0.16, 0.08, 0.13, 0.13, 0, 0, 0, rgb(250, 190, 60)); k.E("Head", 0.66, 0.02, 0.02, 0.05, 0.16, 0.26, 30, 0, 0, rgb(84, 140, 66)) end },
	{ "ngop", "หมวกงอบ", function(k) for i = 0, 4 do k.C("Head", 0, 0.42 + i * 0.13, 0, 0.14, 2.5 - i * 0.48, 2.5 - i * 0.48, 0, 0, 90, i % 2 == 0 and rgb(222, 190, 124) or rgb(202, 166, 100)) end; k.E("Head", 0, 1.02, 0, 0.5, 0.3, 0.5, 0, 0, 0, rgb(202, 166, 100)) end },
	{ "quiver", "กระบอกธนูหลัง", function(k) k.C("UpperTorso", 0.1, 0.1, 0.82, 1.7, 0.5, 0.5, 0, 0, 62, LEATHER); k.C("UpperTorso", -0.24, 0.76, 0.82, 0.12, 0.56, 0.56, 0, 0, 62, GOLD); for i = 0, 3 do k.C("UpperTorso", -0.48 + (i % 2) * 0.14, 1.18 + (i // 2) * 0.05, 0.74 + (i // 2) * 0.16, 0.8, 0.06, 0.06, 0, 0, 62, rgb(196, 164, 104)); k.B("UpperTorso", -0.62 + (i % 2) * 0.14, 1.46 + (i // 2) * 0.05, 0.74 + (i // 2) * 0.16, 0.26, 0.16, 0.05, 0, 0, 62, rgb(236, 226, 204)) end; k.B("UpperTorso", 0, 0, -0.6, 0.16, 2.2, 0.06, 0, 0, 42, LEATHER) end },
	{ "cape", "ผ้าคลุมหลัง", function(k) k.B("UpperTorso", 0, 0.76, 0.5, 2.2, 0.2, 0.44, 0, 0, 0, rgb(140, 34, 34)); for i = -2, 2 do k.B("UpperTorso", i * 0.42, -0.6, 0.76 + (i % 2) * 0.05, 0.46, 2.8, 0.08, 5, 0, i * 1.5, rgb(140, 34, 34)) end; for _, s in ipairs({ -1, 1 }) do k.E("UpperTorso", s * 0.8, 0.76, -0.5, 0.26, 0.26, 0.16, 0, 0, 0, GOLD) end end },
}
W.MAX_ACC = 5

---------------- หน้าตา ----------------
-- รหัสตรงกับชื่อภาพใน concepts/player_faces/export.py (ห้ามเปลี่ยนรหัส)
W.eye = { { "oval", "ตากลมเดิม" }, { "round", "ตากลมโต" }, { "soft", "ตาอ่อนโยน" }, { "sharp", "ตาคม" }, { "mono", "ตาชั้นเดียว" }, { "fierce", "ตาดุ" }, { "sleepy", "ตาง่วง" }, { "side", "ตาชำเลือง" }, { "doe", "ตาหวาน" }, { "fox", "ตาจิ้งจอก" }, { "down", "ตาเขิน" }, { "shut", "ตายิ้ม" }, { "shutf", "ตายิ้มขนงอน" } }
W.brow = { { "none", "ไม่มีคิ้ว" }, { "soft", "คิ้วธรรมดา" }, { "thick", "คิ้วเข้ม" }, { "straight", "คิ้วตรง" }, { "arch", "คิ้วโก่ง" }, { "angry", "คิ้วขมวด" }, { "up", "คิ้วเลิก" }, { "sad", "คิ้วตก" }, { "cut", "คิ้วบาก" } }
W.mouth = { { "smile", "ยิ้ม" }, { "smirk", "ยิ้มมุมปาก" }, { "small", "ยิ้มเล็ก" }, { "cat", "ปากแมว" }, { "laugh", "หัวเราะ" }, { "fang", "ยิ้มเขี้ยว" }, { "flat", "ปากตรง" }, { "frown", "ปากคว่ำ" }, { "grit", "กัดฟัน" }, { "lips", "ปากอิ่ม" }, { "red", "ปากแดง" } }
W.nose = { { "none", "ไม่มีจมูก" }, { "0", "จมูกเล็ก" }, { "1", "จมูกโด่ง" }, { "2", "จมูกใหญ่" } }
W.mark = { { "none", "ไม่มีลาย" }, { "blush", "แก้มแดง" }, { "shy", "แก้มเขิน" }, { "freck", "กระ" }, { "mole", "ไฝเสน่ห์" }, { "scar", "แผลที่ตา" }, { "war", "ลายออกศึก" }, { "powder", "ดินสอพอง" }, { "bless", "แป้งเจิม" }, { "yant", "ยันต์หน้าผาก" } }
W.faceParts = { "eye", "brow", "mouth", "nose", "mark" }
-- หน้าสำเร็จ: รหัส ชื่อ ตา คิ้ว ปาก จมูก ลาย สีตา
W.face = {
	{ "classic", "หน้าเดิม", "classic", "none", "smile", "none", "none" },
	{ "cheer", "ยิ้มแย้ม", "round", "soft", "smile", "0", "none", "6E3E20" }, { "keen", "คมเข้ม", "sharp", "thick", "smirk", "1", "none", "3C2418" }, { "mono", "ตี๋ตาชั้นเดียว", "mono", "straight", "smile", "0", "none", "3C2418" }, { "warlord", "ขุนศึก", "fierce", "thick", "flat", "2", "none", "3C2418" },
	{ "tease", "กวน ๆ", "side", "up", "fang", "0", "none", "B8741E" }, { "sleepy", "ง่วงนอน", "sleepy", "soft", "flat", "0", "none", "6E3E20" }, { "scar", "นักรบแผลเป็น", "sharp", "cut", "frown", "2", "scar", "3C2418" }, { "fierce", "ดุดัน", "fierce", "angry", "grit", "2", "war", "B02820" },
	{ "joy", "ร่าเริง", "round", "arch", "laugh", "0", "blush", "B8741E" }, { "sweet", "หน้าหวาน", "doe", "arch", "lips", "0", "blush", "6E3E20" }, { "fox", "ตาจิ้งจอก", "fox", "arch", "red", "1", "mole", "B8741E" }, { "neat", "เรียบร้อย", "soft", "soft", "small", "0", "bless", "3C2418" },
	{ "shy", "ขี้อาย", "down", "sad", "small", "0", "shy", "8A54C8" }, { "freck", "แก้มกระ", "round", "soft", "cat", "0", "freck", "3F9A5C" }, { "beam", "ตายิ้ม", "shutf", "soft", "laugh", "0", "powder", "6E3E20" }, { "cold", "เย็นชา", "sharp", "straight", "flat", "1", "none", "2F86D0" },
}
W.eyeColors = { "3C2418", "6E3E20", "B8741E", "3F9A5C", "2F86D0", "7A8694", "8A54C8", "B02820" }
function W.setFace(look, id) for _, v in ipairs(W.face) do if v[1] == id then for i, k in ipairs(W.faceParts) do look[k] = v[i + 2] end; if v[8] then look.eyeC = v[8] end end end end
function W.isFace(look, id) for _, v in ipairs(W.face) do if v[1] == id then for i, k in ipairs(W.faceParts) do if look[k] ~= v[i + 2] then return false end end; return true end end end
W.kinds = { "hair", "beard", "shirt", "pant", "sash", "acc" }
W.byId = { body = {} }
for _, v in ipairs(W.body) do W.byId.body[v[1]] = v end
for _, kind in ipairs(W.kinds) do W.byId[kind] = {}; for _, v in ipairs(W[kind]) do W.byId[kind][v[1]] = v end end

for _, kind in ipairs(W.faceParts) do W.byId[kind] = {}; for _, v in ipairs(W[kind]) do W.byId[kind][v[1]] = v end end
W.byId.eye.classic = { "classic" } -- หน้ายิ้มเดิมทั้งหน้า

---------------- สี ----------------
W.skins = { "F6D7BC", "E9BE98", "D9A47A", "C68E63", "B07850", "976040", "7C4C32", "5A3524" }
W.hairColors = { "241B17", "33211A", "573524", "7D4E2D", "A8743C", "D2A35A", "EAD7A4", "F4F1EA", "A7A49F", "5F6066", "8C2A1E", "C4502A", "E98A3A", "E3719B", "8A4BB8", "3D4FB0", "2F8FC4", "2FA08A", "5C9A3E", "B8D24A" }
W.clothColors = { "F1E6CE", "8D8A99", "4A4A52", "25211F", "7A1F1C", "B23428", "D4603A", "E0A43A", "F0D27A", "6E7F3A", "3F5A40", "2C7A6B", "7F9C98", "2B5F94", "24405F", "33306B", "6B3A63", "A84A78", "5C2A20", "8A5A36" }
W.default = { body = "block", skin = "C68E63", h = 1, w = 1, hd = 1, hair = "slick", hairC = "241B17", hairC2 = "33211A", eye = "classic", brow = "none", mouth = "smile", nose = "none", mark = "none", eyeC = "3C2418", browC = "241B17", beard = "none", shirt = "v", shirtC = "8D8A99", shirtC2 = "4A4A52", pant = "chong", pantC = "5C2A20", pantC2 = "E0A43A", sash = "knot", sashC = "24405F", sashC2 = "E0A43A", acc = {} }
-- ช่วงที่ปรับรูปร่างได้ (เท่าของตัวมาตรฐาน)
W.ranges = { h = { 0.8, 1.25 }, w = { 0.75, 1.5 }, hd = { 0.8, 1.35 } }

-- ตรวจข้อมูลที่ผู้เล่นส่งมา คืนค่าที่ใช้ได้เสมอ
local function hex(v, or_) return type(v) == "string" and #v == 6 and v:match("^%x+$") and v:upper() or or_ end
function W.clean(t)
	t = type(t) == "table" and t or {}
	local o, d = { acc = {} }, W.default
	for k, r in pairs(W.ranges) do local v = t[k]; o[k] = type(v) == "number" and v == v and math.clamp(math.floor(v * 100 + 0.5) / 100, r[1], r[2]) or 1 end
	for _, k in ipairs({ "body", "hair", "beard", "shirt", "pant", "sash", "eye", "brow", "mouth", "nose", "mark" }) do o[k] = type(t[k]) == "string" and W.byId[k][t[k]] and t[k] or d[k] end
	for _, k in ipairs({ "hairC", "hairC2", "shirtC", "shirtC2", "pantC", "pantC2", "sashC", "sashC2", "eyeC", "browC" }) do o[k] = hex(t[k], d[k]) end
	o.beardC, o.skin = hex(t.beardC), hex(t.skin, d.skin) -- สีหนวดว่าง = ตามสีผม
	local seen = {}
	if type(t.acc) == "table" then for i = 1, W.MAX_ACC do local a = t.acc[i]; if type(a) == "string" and W.byId.acc[a] and not seen[a] then seen[a] = true; table.insert(o.acc, a) end end end
	return o
end
-- ครึ่งหนึ่งเป็นหน้าสำเร็จ อีกครึ่งผสมชิ้น
function W.randomFace(o, rng)
	local function pick(l) return l[rng:NextInteger(1, #l)] end
	W.setFace(o, W.face[rng:NextInteger(2, #W.face)][1])
	if rng:NextNumber() < 0.5 then o.eye, o.mouth, o.brow = pick(W.eye)[1], pick(W.mouth)[1], W.brow[rng:NextInteger(2, #W.brow)][1]; o.mark = rng:NextNumber() < 0.6 and "none" or pick(W.mark)[1] end
	o.eyeC, o.browC = pick(W.eyeColors), "241B17"
end
function W.random(rng)
	local function pick(l) return l[rng:NextInteger(1, #l)] end
	local function id(kind) return pick(W[kind])[1] end
	local o = { body = id("body"), skin = pick(W.skins), h = rng:NextNumber(0.88, 1.15), w = rng:NextNumber(0.85, 1.3), hd = rng:NextNumber(0.92, 1.12), hair = id("hair"), beard = rng:NextNumber() < 0.35 and "none" or id("beard"), shirt = id("shirt"), pant = id("pant"), sash = id("sash"), acc = {} }
	o.hairC, o.hairC2 = pick(W.hairColors), pick(W.hairColors)
	W.randomFace(o, rng)
	for _, k in ipairs({ "shirtC", "shirtC2", "pantC", "pantC2", "sashC", "sashC2" }) do o[k] = pick(W.clothColors) end
	for _ = 1, rng:NextInteger(0, 3) do table.insert(o.acc, id("acc")) end
	return W.clean(o)
end
return W
