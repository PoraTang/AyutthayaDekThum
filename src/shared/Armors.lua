-- รูปทรงชุดพิเศษ (ค่าสถานะอยู่ใน GameData.armors) วิธีสร้างเหมือน Wardrobe.lua: k.E ทรงรี k.B กล่อง k.C ทรงกระบอก k.W ลิ่ม k.shell เปลือก k.band แถบรัด
-- colors = สีของแต่ละชื่อ, metal = ชื่อที่เป็นผิวโลหะ { วัสดุ, ความเงา }, helmet = มีหมวก (ซ่อนผม)
local A = {}
local function each(fn) fn("Left", -1); fn("Right", 1) end
local UP, LO = "UpperTorso", "LowerTorso"
-- ลายกนก: เปลวสามกลีบโค้งไล่ขนาด
local function kanok(k, host, x, y, z, s, flip, tone)
	for i = 0, 3 do
		local t = i / 3
		k.E(host, x + flip * (0.02 + 0.2 * t * t) * s, y + (0.42 * t - 0.12) * s, z, (0.17 - 0.09 * t) * s, 0.3 * s, 0.09, 0, 0, -flip * (18 + 34 * t), tone)
	end
	k.E(host, x - flip * 0.1 * s, y - 0.1 * s, z, 0.17 * s, 0.17 * s, 0.09, 0, 0, 0, tone); k.E(host, x - flip * 0.13 * s, y + 0.06 * s, z, 0.09 * s, 0.22 * s, 0.08, 0, 0, flip * 24, tone)
end
local function star(k, host, x, y, z, s, a, b) -- ดอกประจำยามกลางอก
	for i = 0, 3 do k.E(host, x, y, z, 0.13 * s, 0.56 * s, 0.1, 0, 0, i * 45, i % 2 == 0 and a or b) end
	k.E(host, x, y, z - 0.03, 0.19 * s, 0.19 * s, 0.13, 0, 0, 0, b)
end
local function torso(k, tone, grow) grow = grow or 1.08; k.shell(UP, { grow, 1.02, grow + 0.06 }, tone); k.shell(LO, { grow, 1.12, grow + 0.05 }, tone) end
local function pants(k, tone, cuff)
	k.shell(LO, { 1.05, 1.04, 1.08 }, tone)
	each(function(s) k.shell(s .. "UpperLeg", { 1.1, 1.01, 1.14 }, tone); k.shell(s .. "LowerLeg", { 1.06, 0.72, 1.1 }, tone, { 0, 0.16, 0 }); if cuff then k.band(s .. "LowerLeg", -0.18, 0.1, 1.12, 1.15, cuff) end end)
end
-- เกราะไหล่ซ้อนแผ่น n ชั้น ลดหลั่นลงแขน
local function pauldron(k, n, tone, edge, wide, step)
	each(function(s, d)
		for i = 0, n - 1 do
			k.B(s .. "UpperArm", d * (0.1 + i * 0.03), 0.6 - i * (step or 0.23), 0, (wide or 1.36) - i * 0.07, 0.24, 1.36 - i * 0.05, 0, 0, d * -(16 - i * 5), tone)
			k.B(s .. "UpperArm", d * (0.12 + i * 0.03), 0.485 - i * (step or 0.23), 0, (wide or 1.36) - i * 0.07 + 0.05, 0.055, 1.41 - i * 0.05, 0, 0, d * -(16 - i * 5), edge)
		end
	end)
end
local function bracer(k, tone, edge, stud)
	each(function(s, d)
		k.shell(s .. "LowerArm", { 1.13, 0.66, 1.13 }, tone, { 0, 0.02, 0 }); k.band(s .. "LowerArm", 0.34, 0.08, 1.2, 1.2, edge); k.band(s .. "LowerArm", -0.32, 0.08, 1.2, 1.2, edge)
		if stud then k.E(s .. "LowerArm", d * 0.57, 0.02, 0, 0.1, 0.42, 0.3, 0, 0, 0, stud); k.E(s .. "LowerArm", d * 0.6, 0.02, 0, 0.1, 0.2, 0.14, 0, 0, 0, edge) end
	end)
end
local function greave(k, tone, edge)
	each(function(s)
		k.shell(s .. "LowerLeg", { 1.12, 0.62, 1.16 }, tone, { 0, 0.04, 0 }); k.band(s .. "LowerLeg", 0.36, 0.08, 1.18, 1.22, edge); k.band(s .. "LowerLeg", -0.26, 0.08, 1.18, 1.22, edge)
		k.E(s .. "LowerLeg", 0, 0.36, -0.56, 0.62, 0.5, 0.22, 0, 0, 0, edge); k.E(s .. "LowerLeg", 0, 0.36, -0.62, 0.36, 0.28, 0.2, 0, 0, 0, tone)
	end)
end
-- ชายไหวชายแครง: แผ่นห้อยรอบเอว n แผ่นด้านหน้า
local function tasset(k, tone, edge, len, rows)
	rows = rows or 3
	for r = 0, rows - 1 do
		for i = -1, 1, 2 do
			k.B(LO, i * 0.72, -0.3 - r * len / rows, -0.62 - r * 0.03, 0.8, len / rows + 0.04, 0.1, -5, 0, i * 5, tone); k.B(LO, i * 0.725, -0.3 - (r + 0.46) * len / rows, -0.655 - r * 0.03, 0.84, 0.05, 0.1, -5, 0, i * 5, edge)
			k.B(LO, i * 0.72, -0.3 - r * len / rows, 0.62 + r * 0.03, 0.8, len / rows + 0.04, 0.1, 5, 0, i * 5, tone)
		end
		each(function(s, d) k.B(LO, d * (1.08 + r * 0.03), -0.3 - r * len / rows, 0, 0.1, len / rows + 0.04, 0.96, 0, 0, d * 6, tone); k.B(LO, d * (1.11 + r * 0.03), -0.3 - (r + 0.46) * len / rows, 0, 0.1, 0.05, 1, 0, 0, d * 6, edge) end)
	end
end
local function sash(k, tone, fold, len) -- ผ้าคาดเอวผูกปมหน้า
	k.band(LO, 0.17, 0.3, 1.13, 1.17, tone); k.band(LO, 0.22, 0.06, 1.16, 1.2, fold); k.band(LO, 0.1, 0.05, 1.16, 1.2, fold)
	k.E(LO, 0.05, 0.16, -0.66, 0.36, 0.34, 0.2, 0, 0, 0, tone)
	k.B(LO, -0.1, -0.12 - len / 2, -0.74, 0.32, len, 0.07, -3, 0, -5, tone); k.B(LO, 0.18, -0.08 - len * 0.42, -0.72, 0.26, len * 0.84, 0.07, -3, 0, 7, fold)
	for i = -1, 1 do k.B(LO, -0.13 + i * 0.1 - 0.01, -0.12 - len - 0.05, -0.76, 0.04, 0.14, 0.05, 0, 0, 0, fold) end
end

-- ชุดออกรบ: เกราะเหล็กสลักกนก หมวกยอดแหลมมีผ้าหนังกันคอ ผ้าคาดสีนวล กางเกงลาย
A.war = { helmet = true, colors = { steel = "8E959C", dark = "4A4E54", bright = "C9CFD6", brass = "A98848", leather = "5B3A26", strap = "3A2519", cream = "D9C7A0", fold = "B7A27A", pant = "5A2A2C", print = "B08A4C", cloth = "33241F" },
	metal = { steel = { "Metal", 0.12 }, dark = { "Metal", 0.05 }, bright = { "Metal", 0.2 }, brass = { "Metal", 0.12 } },
	make = function(k)
		pants(k, "pant", "print")
		each(function(s, d) for i = 0, 2 do k.B(s .. "UpperLeg", d * 0.02, 0.32 - i * 0.34, -0.585, 0.24, 0.24, 0.04, 0, 0, 45, "print"); k.B(s .. "UpperLeg", d * 0.58, 0.2 - i * 0.34, 0, 0.04, 0.2, 0.2, 45, 0, 0, "print") end end)
		each(function(s) k.shell(s .. "UpperArm", { 1.07, 1.0, 1.07 }, "cloth") end)
		torso(k, "steel", 1.1); k.shell(LO, { 1.12, 1.14, 1.16 }, "leather")
		-- แผ่นอกนูนสองข้าง ขอบทองเหลือง และลายสลัก
		each(function(_, d) k.E(UP, d * 0.46, 0.34, -0.5, 0.94, 0.78, 0.34, 0, 0, d * 6, "steel"); kanok(k, UP, d * 0.52, 0.3, -0.69, 1.05, d, "bright"); kanok(k, UP, d * 0.3, -0.42, -0.62, 0.8, d, "brass"); k.B(UP, d * 0.5, 0.81, 0, 0.5, 0.1, 1.24, 0, 0, d * -5, "leather"); k.B(UP, d * 0.5, 0.72, -0.62, 0.26, 0.2, 0.08, 0, 0, 0, "brass") end)
		star(k, UP, 0, 0.12, -0.67, 1.05, "brass", "bright"); k.B(UP, 0, -0.18, -0.6, 0.09, 1.0, 0.1, 0, 0, 0, "dark"); k.B(UP, 0, 0.74, -0.56, 1.0, 0.1, 0.12, 0, 0, 0, "brass")
		for i = 0, 2 do k.band(UP, -0.36 - i * 0.2, 0.05, 1.13, 1.19, i == 1 and "brass" or "dark") end
		k.B(UP, 0, 0.1, 0.62, 0.5, 1.2, 0.08, 0, 0, 0, "dark"); for i = 0, 3 do k.B(UP, 0, 0.55 - i * 0.3, 0.66, 0.9 - i * 0.08, 0.06, 0.06, 0, 0, 0, "brass") end
		pauldron(k, 4, "steel", "brass", 1.42, 0.2); each(function(s, d) k.E(s .. "UpperArm", d * 0.3, 0.8, 0, 0.7, 0.3, 0.9, 0, 0, d * -28, "bright"); kanok(k, s .. "UpperArm", d * 0.22, 0.42, -0.72, 0.8, d, "bright") end)
		bracer(k, "steel", "brass", "bright"); greave(k, "steel", "brass")
		tasset(k, "steel", "brass", 0.96, 3); each(function(_, d) kanok(k, LO, d * 0.74, -0.52, -0.74, 0.9, d, "bright") end)
		sash(k, "cream", "fold", 0.95)
		-- หมวกเหล็กยอดแหลม
		k.shell("Head", { 1.16, 0.7, 1.06 }, "steel", { 0, 0.27, 0.11 }); k.E("Head", 0, 0.62, 0.02, 1.3, 0.66, 1.3, 0, 0, 0, "steel"); k.C("Head", 0, 0.42, 0.02, 0.12, 1.5, 1.5, 0, 0, 90, "brass"); k.C("Head", 0, 0.5, 0.02, 0.06, 1.46, 1.46, 0, 0, 90, "dark")
		for i = 0, 3 do k.C("Head", 0, 0.98 + i * 0.16, 0.02, 0.18, 0.46 - i * 0.12, 0.46 - i * 0.12, 0, 0, 90, i % 2 == 0 and "brass" or "bright") end; k.E("Head", 0, 1.66, 0.02, 0.1, 0.5, 0.1, 0, 0, 0, "bright")
		for i = 0, 5 do local a = math.rad(i * 60 + 30); k.E("Head", math.sin(a) * 0.5, 0.64, 0.02 - math.cos(a) * 0.5, 0.09, 0.62, 0.09, math.deg(math.cos(a) * 0.62), 0, math.deg(math.sin(a) * 0.62), "brass") end
		star(k, "Head", 0, 0.52, -0.67, 0.6, "brass", "bright")
		each(function(_, d) k.B("Head", d * 0.69, -0.16, 0.06, 0.09, 0.8, 0.74, 0, 0, d * 5, "leather"); for i = 0, 2 do k.E("Head", d * 0.75, 0.1 - i * 0.24, 0.06, 0.06, 0.09, 0.09, 0, 0, 0, "brass") end end)
		k.B("Head", 0, -0.18, 0.7, 1.3, 0.86, 0.09, 8, 0, 0, "leather"); for i = -2, 2 do k.E("Head", i * 0.26, -0.5, 0.79, 0.09, 0.09, 0.06, 0, 0, 0, "brass") end
	end }

-- ชุดเสือดำ: หนังเสือพาดบ่า เกราะหนัง
A.tiger = { helmet = true, colors = { fur = "D9862C", pale = "F0D9A8", stripe = "1D1512", hide = "4A2F20", edge = "6E4A30", bone = "EFE4C8", pant = "2B2220", red = "8E2A22" }, metal = {},
	make = function(k)
		pants(k, "pant", "red"); torso(k, "hide", 1.05); for i = 0, 3 do k.band(UP, 0.42 - i * 0.32, 0.07, 1.1, 1.16, "edge") end
		k.B(UP, 0, 0.3, -0.61, 0.09, 0.9, 0.06, 0, 0, 0, "red"); for i = 0, 3 do k.B(UP, 0, 0.62 - i * 0.24, -0.63, 0.4, 0.05, 0.05, 0, 0, i % 2 == 0 and 24 or -24, "bone") end
		-- หนังเสือบนบ่าและแผ่นหลัง
		each(function(s, d)
			k.B(s .. "UpperArm", d * 0.06, 0.48, 0, 1.32, 0.46, 1.34, 0, 0, d * -12, "fur"); k.B(s .. "UpperArm", d * 0.1, 0.2, 0, 1.36, 0.22, 1.36, 0, 0, d * -8, "pale")
			for i = -1, 1 do k.B(s .. "UpperArm", d * 0.07 + i * 0.36, 0.5, 0, 0.1, 0.49, 1.37, 0, 0, d * -12, "stripe") end
			for i = 0, 2 do k.E(s .. "UpperArm", d * (0.72 + i * 0.02), 0.2, -0.36 + i * 0.36, 0.12, 0.36, 0.12, 0, 0, d * 20, "bone") end
			k.shell(s .. "LowerArm", { 1.1, 0.6, 1.1 }, "hide"); k.band(s .. "LowerArm", 0.28, 0.16, 1.2, 1.2, "fur"); k.band(s .. "LowerArm", -0.2, 0.06, 1.17, 1.17, "edge")
			k.shell(s .. "LowerLeg", { 1.12, 0.5, 1.15 }, "hide", { 0, 0.05, 0 }); k.band(s .. "LowerLeg", 0.3, 0.16, 1.22, 1.25, "fur")
		end)
		k.B(UP, 0, 0.0, 0.66, 1.7, 1.7, 0.12, 5, 0, 0, "fur"); k.B(LO, 0, -0.34, 0.78, 1.4, 1.0, 0.1, 7, 0, 0, "fur"); for i = 0, 4 do k.B(UP, (i % 2 - 0.5) * 0.3, 0.66 - i * 0.34, 0.72, 1.2 - i * 0.1, 0.1, 0.1, 5, 0, i % 2 * 14 - 7, "stripe") end
		k.E(LO, 0.1, -1.1, 0.95, 0.2, 1.1, 0.2, -10, 0, 8, "fur"); for i = 0, 2 do k.E(LO, 0.08 + i * 0.02, -0.85 - i * 0.28, 0.92 + i * 0.03, 0.22, 0.12, 0.22, 0, 0, 0, "stripe") end
		k.band(LO, 0.12, 0.28, 1.13, 1.17, "red"); k.E(LO, 0, 0.12, -0.66, 0.42, 0.42, 0.16, 0, 0, 0, "bone"); k.B(LO, 0, -0.55, -0.68, 0.7, 0.95, 0.08, -3, 0, 0, "fur"); for i = 0, 2 do k.B(LO, 0, -0.35 - i * 0.26, -0.73, 0.72 - i * 0.12, 0.07, 0.05, -3, 0, i % 2 * 12 - 6, "stripe") end
		-- หัวเสือสวมหัว
		k.shell("Head", { 1.16, 0.66, 1.06 }, "fur", { 0, 0.27, 0.11 }); k.E("Head", 0, 0.58, 0.04, 1.4, 0.62, 1.4, 0, 0, 0, "fur"); k.E("Head", 0, 0.54, -0.66, 0.72, 0.36, 0.5, 0, 0, 0, "pale"); k.E("Head", 0, 0.62, -0.9, 0.2, 0.13, 0.12, 0, 0, 0, "stripe")
		each(function(_, d) k.E("Head", d * 0.5, 0.94, 0, 0.36, 0.42, 0.16, 0, 0, d * -18, "fur"); k.E("Head", d * 0.5, 0.92, -0.06, 0.2, 0.26, 0.12, 0, 0, d * -18, "pale"); k.E("Head", d * 0.27, 0.68, -0.6, 0.17, 0.13, 0.1, 0, 0, d * 14, "bone"); k.E("Head", d * 0.27, 0.68, -0.65, 0.07, 0.1, 0.05, 0, 0, 0, "stripe"); k.E("Head", d * 0.2, 0.37, -0.8, 0.09, 0.22, 0.09, 0, 0, d * 6, "bone"); k.B("Head", d * 0.72, -0.05, 0.12, 0.1, 0.7, 0.72, 0, 0, d * 5, "fur"); k.B("Head", d * 0.76, 0.1, 0.12, 0.06, 0.08, 0.6, 0, 0, 0, "stripe") end)
		for i = -1, 1 do k.B("Head", i * 0.24, 0.88, -0.14, 0.09, 0.1, 0.62, 8, i * 14, 0, "stripe") end; k.B("Head", 0, -0.12, 0.72, 1.32, 0.9, 0.1, 8, 0, 0, "fur"); for i = 0, 1 do k.B("Head", 0, 0.1 - i * 0.32, 0.77, 1.0, 0.1, 0.08, 8, 0, 0, "stripe") end
	end }

-- ชุดอาสาญี่ปุ่น: แผ่นเกราะร้อยเชือก หมวกเขาทอง
A.samurai = { helmet = true, colors = { plate = "2A2C34", red = "9C2B2A", lace = "D8B25A", gold = "D9A83C", cloth = "2F3E63", under = "1E2436", white = "E8E2D2" }, metal = { plate = { "Metal", 0.06 }, gold = { "Metal", 0.18 } },
	make = function(k)
		pants(k, "cloth", "white"); each(function(s) k.shell(s .. "UpperArm", { 1.06, 1, 1.06 }, "cloth") end)
		torso(k, "plate", 1.08)
		for i = 0, 4 do k.band(UP, 0.42 - i * 0.24, 0.09, 1.12, 1.18, i % 2 == 0 and "red" or "lace") end
		k.B(UP, 0, 0.66, -0.6, 1.1, 0.24, 0.1, 0, 0, 0, "gold"); k.E(UP, 0, 0.1, -0.68, 0.5, 0.5, 0.1, 0, 0, 0, "gold"); k.E(UP, 0, 0.1, -0.72, 0.34, 0.34, 0.08, 0, 0, 0, "red")
		each(function(s, d)
			for i = 0, 4 do k.B(s .. "UpperArm", d * 0.62, 0.66 - i * 0.22, 0, 0.12, 0.2, 1.26, 0, 0, d * 9, i % 2 == 0 and "plate" or "red"); k.B(s .. "UpperArm", d * 0.655, 0.57 - i * 0.22, 0, 0.1, 0.04, 1.28, 0, 0, d * 9, "lace") end
			k.B(s .. "UpperArm", d * 0.3, 0.74, 0, 0.8, 0.12, 1.24, 0, 0, d * -14, "plate")
			for i = -1, 1 do k.B(LO, d * 0.68, -0.34 - (i + 1) * 0.24, -0.64, 0.8, 0.21, 0.1, -4, 0, d * 3, i == 0 and "red" or "plate"); k.B(LO, d * 0.68, -0.44 - (i + 1) * 0.24, -0.68, 0.82, 0.04, 0.08, -4, 0, d * 3, "lace"); k.B(LO, d * 1.1, -0.34 - (i + 1) * 0.24, 0, 0.1, 0.21, 0.96, 0, 0, d * 5, i == 0 and "red" or "plate"); k.B(LO, d * 0.5, -0.34 - (i + 1) * 0.24, 0.64, 0.9, 0.21, 0.1, 4, 0, 0, i == 0 and "red" or "plate") end
		end)
		bracer(k, "plate", "lace"); greave(k, "plate", "red"); k.band(LO, 0.15, 0.24, 1.14, 1.18, "white"); k.E(LO, 0, 0.13, -0.68, 0.3, 0.26, 0.16, 0, 0, 0, "white"); each(function(_, d) k.E(LO, d * 0.2, 0.1, -0.68, 0.3, 0.14, 0.12, 0, 0, d * 18, "white") end)
		-- หมวกคาบูโตะ
		k.shell("Head", { 1.16, 0.62, 1.06 }, "plate", { 0, 0.3, 0.11 }); k.E("Head", 0, 0.62, 0.02, 1.36, 0.7, 1.36, 0, 0, 0, "plate"); k.E("Head", 0, 0.97, 0.02, 0.3, 0.14, 0.3, 0, 0, 0, "gold"); k.B("Head", 0, 0.42, -0.74, 1.12, 0.07, 0.34, -14, 0, 0, "plate")
		for i = 0, 7 do local a = math.rad(i * 45 + 22); k.E("Head", math.sin(a) * 0.48, 0.68, 0.02 - math.cos(a) * 0.48, 0.05, 0.6, 0.05, math.deg(math.cos(a) * 0.66), 0, math.deg(math.sin(a) * 0.66), "lace") end
		each(function(_, d) k.E("Head", d * 0.26, 0.92, -0.72, 0.13, 0.74, 0.08, 0, 0, d * -30, "gold"); k.E("Head", d * 0.5, 1.32, -0.72, 0.1, 0.5, 0.07, 0, 0, d * -12, "gold"); for i = 0, 2 do k.B("Head", d * (0.76 + i * 0.09), 0.18 - i * 0.2, 0.16, 0.1, 0.2, 1.1, 0, 0, d * 24, i % 2 == 0 and "plate" or "red") end end)
		k.E("Head", 0, 0.56, -0.76, 0.32, 0.32, 0.1, 0, 0, 0, "gold"); for i = 0, 2 do k.B("Head", 0, 0.18 - i * 0.2, 0.76 + i * 0.08, 1.5 + i * 0.1, 0.2, 0.1, 24, 0, 0, i % 2 == 0 and "plate" or "red") end
	end }

-- ชุดเกล็ดนาค: เกล็ดมรกตซ้อน หงอนทอง
local function scales(k, host, y0, rows, n, w, z, a, b)
	for r = 0, rows - 1 do for i = 0, n - 1 + r % 2 do local x = (i - (n - 1 + r % 2) / 2) * w; if math.abs(x) < 0.98 then k.E(host, x, y0 - r * 0.21, z, w * 1.08, 0.34, 0.12, z < 0 and -14 or 14, 0, 0, (r + i) % 3 == 0 and b or a) end end end
end
A.naga = { helmet = true, colors = { scale = "1F8A68", light = "46C79A", deep = "0F4A40", gold = "E0B040", gem = "7DF7D0", pant = "143A3C", red = "B23A2E" }, metal = { scale = { "Metal", 0.1 }, light = { "Metal", 0.14 }, gold = { "Metal", 0.2 }, gem = { "Neon", 0 } },
	make = function(k)
		pants(k, "pant", "gold"); each(function(s) k.shell(s .. "UpperArm", { 1.06, 1, 1.06 }, "pant") end); torso(k, "deep", 1.05)
		scales(k, UP, 0.56, 6, 5, 0.42, -0.58, "scale", "light"); scales(k, UP, 0.56, 6, 5, 0.42, 0.58, "scale", "light")
		k.C(UP, 0, 0.76, 0, 0.16, 1.24, 1.24, 0, 0, 90, "gold"); k.E(UP, 0, 0.5, -0.7, 0.36, 0.5, 0.16, 0, 0, 0, "gold"); k.E(UP, 0, 0.5, -0.77, 0.2, 0.32, 0.12, 0, 0, 0, "gem"); each(function(_, d) kanok(k, UP, d * 0.36, 0.5, -0.69, 0.95, d, "gold") end)
		each(function(s, d)
			for i = 0, 2 do k.E(s .. "UpperArm", d * (0.14 + i * 0.05), 0.58 - i * 0.24, 0, 1.4 - i * 0.08, 0.4, 1.4 - i * 0.08, 0, 0, d * -18, i % 2 == 0 and "scale" or "light") end
			-- หัวนาคบนบ่า
			k.E(s .. "UpperArm", d * 0.3, 0.86, -0.34, 0.42, 0.42, 0.7, 0, 0, 0, "light"); k.E(s .. "UpperArm", d * 0.3, 0.8, -0.7, 0.28, 0.24, 0.4, 0, 0, 0, "scale"); for i = 0, 2 do k.E(s .. "UpperArm", d * 0.3, 1.14 + i * 0.1, -0.24 + i * 0.16, 0.1, 0.5 - i * 0.08, 0.2, 24, 0, 0, "gold") end; for q = -1, 1, 2 do k.E(s .. "UpperArm", d * 0.3 + q * 0.17, 0.94, -0.54, 0.1, 0.1, 0.1, 0, 0, 0, "gem") end
			for i = -1, 1 do k.E(LO, d * 0.72 + i * 0.27, -0.5, -0.66, 0.32, 0.74, 0.12, -5, 0, 0, i == 0 and "light" or "scale"); k.E(LO, d * 0.72 + i * 0.27, -0.5, 0.66, 0.32, 0.74, 0.12, 5, 0, 0, i == 0 and "light" or "scale"); k.E(LO, d * 1.1, -0.5, i * 0.3, 0.12, 0.74, 0.36, 0, 0, d * 5, i == 0 and "light" or "scale") end
		end)
		bracer(k, "scale", "gold", "gem"); greave(k, "scale", "gold"); k.band(LO, 0.14, 0.24, 1.14, 1.18, "gold"); k.E(LO, 0, 0.13, -0.68, 0.36, 0.36, 0.14, 0, 0, 0, "gem"); k.B(LO, 0, -0.6, -0.72, 0.46, 1.1, 0.07, -3, 0, 0, "red"); k.B(LO, 0, -1.1, -0.75, 0.5, 0.1, 0.07, -3, 0, 0, "gold")
		k.shell("Head", { 1.14, 0.62, 1.06 }, "scale", { 0, 0.3, 0.11 }); k.E("Head", 0, 0.6, 0.03, 1.36, 0.6, 1.36, 0, 0, 0, "scale"); k.C("Head", 0, 0.42, 0.02, 0.12, 1.46, 1.46, 0, 0, 90, "gold"); k.E("Head", 0, 0.5, -0.72, 0.24, 0.34, 0.12, 0, 0, 0, "gem")
		for i = -2, 2 do local h = 1.0 - math.abs(i) * 0.2; k.E("Head", i * 0.24, 0.86 + h * 0.3, -0.34 + math.abs(i) * 0.08, 0.2, h, 0.16, 10, 0, -i * 13, "gold"); k.E("Head", i * 0.24, 0.84 + h * 0.24, -0.42 + math.abs(i) * 0.08, 0.1, h * 0.6, 0.12, 10, 0, -i * 13, "light") end
		each(function(_, d) k.E("Head", d * 0.74, 0.12, 0.1, 0.14, 0.72, 0.6, 0, 0, d * 10, "light"); k.E("Head", d * 0.86, 0.2, 0.36, 0.1, 0.7, 0.3, -24, 0, d * 22, "gold") end)
	end }

-- ชุดอาคมผีหลวง: ผ้าคลุมม่วงดำ ยันต์เรืองแสง เกราะกระดูก
A.spirit = { helmet = true, colors = { robe = "2C2146", fold = "3E3066", dark = "17112A", bone = "DDD3BC", shade = "A89C82", glow = "A78BFF", gold = "B8954A" }, metal = { glow = { "Neon", 0 }, gold = { "Metal", 0.12 } },
	make = function(k)
		pants(k, "dark", "gold"); torso(k, "robe", 1.07); each(function(s, d) k.shell(s .. "UpperArm", { 1.12, 1.02, 1.12 }, "robe"); k.shell(s .. "LowerArm", { 1.14, 0.8, 1.18 }, "robe", { 0, 0.1, 0 }); k.band(s .. "LowerArm", -0.26, 0.12, 1.3, 1.34, "fold"); k.band(s .. "LowerArm", -0.2, 0.04, 1.34, 1.38, "glow") end)
		-- ซี่โครงและแนวกระดูกสันหลัง
		for i = 0, 3 do each(function(_, d) k.E(UP, d * 0.36, 0.42 - i * 0.24, -0.62, 0.72 - i * 0.07, 0.13, 0.14, 0, d * 8, d * -14, "bone"); k.E(UP, d * 0.36, 0.42 - i * 0.24, 0.62, 0.72 - i * 0.07, 0.12, 0.12, 0, 0, d * -14, "shade") end) end
		k.B(UP, 0, 0.05, -0.6, 0.12, 1.0, 0.12, 0, 0, 0, "shade"); k.E(UP, 0, 0.58, -0.68, 0.42, 0.42, 0.14, 0, 0, 0, "gold"); k.E(UP, 0, 0.58, -0.74, 0.24, 0.24, 0.12, 0, 0, 0, "glow")
		each(function(s, d)
			k.E(s .. "UpperArm", d * 0.12, 0.6, 0, 1.36, 0.56, 1.36, 0, 0, d * -16, "bone"); k.E(s .. "UpperArm", d * 0.2, 0.5, -0.56, 0.34, 0.3, 0.2, 0, 0, 0, "dark"); k.E(s .. "UpperArm", d * 0.2, 0.5, -0.63, 0.14, 0.14, 0.12, 0, 0, 0, "glow")
			for i = 0, 2 do k.E(s .. "UpperArm", d * (0.42 + i * 0.1), 0.92 - i * 0.1, 0.1 + i * 0.12, 0.14, 0.62 - i * 0.1, 0.14, 0, 0, d * -(26 + i * 18), "bone") end
		end)
		-- ชายผ้าขาดรุ่งริ่ง
		for i = -3, 3 do local l = 1.25 + (i * i * 7 % 5) * 0.09; k.B(LO, i * 0.31, -0.18 - l / 2, -0.66, 0.33, l, 0.08, -4, 0, i * 1.5, i % 2 == 0 and "robe" or "fold"); k.B(LO, i * 0.31, -0.18 - l / 2, 0.68, 0.33, l + 0.1, 0.08, 5, 0, i * 1.5, i % 2 == 0 and "fold" or "robe") end
		each(function(_, d) for i = -1, 1 do local l = 1.3 + i * 0.08; k.B(LO, d * 1.1, -0.18 - l / 2, i * 0.36, 0.08, l, 0.38, 0, 0, d * 6, i == 0 and "fold" or "robe") end; k.B(LO, d * 0.62, -0.55, -0.72, 0.24, 0.66, 0.05, -4, 0, 0, "bone"); for j = 0, 2 do k.B(LO, d * 0.62, -0.36 - j * 0.18, -0.75, 0.15, 0.04, 0.05, -4, 0, j * 40, "glow") end end)
		k.band(LO, 0.13, 0.22, 1.15, 1.19, "gold"); k.E(LO, 0, 0.13, -0.7, 0.32, 0.32, 0.14, 0, 0, 0, "glow")
		-- ฮู้ดและมงกุฎกระดูก
		k.shell("Head", { 1.2, 0.66, 1.06 }, "robe", { 0, 0.3, 0.11 }); k.E("Head", 0, 0.6, 0.1, 1.5, 0.7, 1.5, 0, 0, 0, "robe"); each(function(_, d) k.B("Head", d * 0.73, -0.1, 0.1, 0.14, 1.0, 1.0, 0, 0, d * 5, "robe") end); k.B("Head", 0, -0.12, 0.74, 1.46, 1.1, 0.14, 6, 0, 0, "robe")
		k.C("Head", 0, 0.45, 0, 0.12, 1.5, 1.5, 0, 0, 90, "gold"); for i = -2, 2 do k.E("Head", i * 0.26, 0.86 - math.abs(i) * 0.06, -0.62 + math.abs(i) * 0.1, 0.13, 0.86 - math.abs(i) * 0.16, 0.13, 6, 0, -i * 9, "bone") end; k.E("Head", 0, 0.46, -0.76, 0.2, 0.26, 0.12, 0, 0, 0, "glow")
	end }

-- ชุดจอมทัพทองคำ: เกราะทองลงยาแดง ชฎา ผ้าคลุมไหล่
A.royal = { helmet = true, colors = { gold = "E0AC3A", bright = "FFD873", deep = "9C6A1E", red = "8E1F22", ruby = "FF4B4B", white = "F3EAD2", pant = "6A1A1E", green = "1F7A56" }, metal = { gold = { "Metal", 0.2 }, bright = { "Metal", 0.28 }, deep = { "Metal", 0.1 }, ruby = { "Neon", 0 } },
	make = function(k)
		pants(k, "pant", "bright"); each(function(s, d) k.shell(s .. "UpperArm", { 1.07, 1, 1.07 }, "red"); for i = 0, 2 do k.B(s .. "UpperLeg", 0, 0.32 - i * 0.34, -0.585, 0.26, 0.26, 0.04, 0, 0, 45, "gold") end end)
		torso(k, "gold", 1.1); each(function(_, d) k.E(UP, d * 0.46, 0.34, -0.5, 0.94, 0.78, 0.36, 0, 0, d * 6, "gold"); kanok(k, UP, d * 0.5, 0.3, -0.7, 1.15, d, "bright"); kanok(k, UP, d * 0.32, -0.42, -0.63, 0.95, d, "bright"); k.E(UP, d * 0.5, 0.05, -0.68, 0.16, 0.16, 0.1, 0, 0, 0, "green") end)
		star(k, UP, 0, 0.14, -0.7, 1.35, "bright", "gold"); k.E(UP, 0, 0.14, -0.8, 0.24, 0.24, 0.12, 0, 0, 0, "ruby"); for i = 0, 2 do k.band(UP, -0.34 - i * 0.2, 0.07, 1.14, 1.2, i == 1 and "red" or "bright") end; k.C(UP, 0, 0.78, 0, 0.16, 1.3, 1.3, 0, 0, 90, "bright")
		pauldron(k, 4, "gold", "bright", 1.5, 0.21)
		each(function(s, d) for i = 0, 3 do k.E(s .. "UpperArm", d * (0.5 + i * 0.1), 0.98 - i * 0.13, 0, 0.16, 0.66 - i * 0.1, 0.42 - i * 0.05, 0, 0, d * -(20 + i * 17), i % 2 == 0 and "bright" or "gold") end; k.E(s .. "UpperArm", d * 0.2, 0.5, -0.76, 0.26, 0.26, 0.12, 0, 0, 0, "ruby") end)
		bracer(k, "gold", "bright", "ruby"); greave(k, "gold", "bright"); tasset(k, "gold", "bright", 1.02, 3); each(function(_, d) kanok(k, LO, d * 0.74, -0.52, -0.75, 1, d, "bright") end)
		sash(k, "red", "bright", 1.2)
		-- ผ้าคลุมหลัง
		for i = -2, 2 do k.B(UP, i * 0.36, -0.62, 0.74 + (i % 2) * 0.03, 0.4, 2.9, 0.08, 9, 0, i * 1.6, i % 2 == 0 and "red" or "pant"); k.B(UP, i * 0.385, -2.0, 0.96 + (i % 2) * 0.03, 0.42, 0.14, 0.09, 9, 0, i * 1.6, "bright") end
		-- ชฎาทรงยอด
		k.shell("Head", { 1.14, 0.6, 1.06 }, "gold", { 0, 0.3, 0.11 }); k.E("Head", 0, 0.58, 0.02, 1.34, 0.56, 1.34, 0, 0, 0, "gold"); k.C("Head", 0, 0.42, 0.02, 0.14, 1.5, 1.5, 0, 0, 90, "bright")
		for i = 0, 6 do local w = 1.12 - i * 0.155; k.C("Head", 0, 0.78 + i * 0.15, 0.02, 0.16, w, w, 0, 0, 90, i % 3 == 2 and "red" or i % 2 == 0 and "bright" or "gold") end; k.E("Head", 0, 2.02, 0.02, 0.13, 0.72, 0.13, 0, 0, 0, "bright")
		for i = -2, 2 do k.E("Head", i * 0.25, 0.62 - math.abs(i) * 0.05, -0.72 + math.abs(i) * 0.08, 0.2, 0.56 - math.abs(i) * 0.08, 0.1, 6, 0, -i * 10, i % 2 == 0 and "bright" or "gold") end; k.E("Head", 0, 0.56, -0.79, 0.15, 0.2, 0.1, 0, 0, 0, "ruby")
		each(function(_, d) k.E("Head", d * 0.76, 0.02, 0.02, 0.12, 0.8, 0.34, 0, 0, d * 6, "bright"); k.E("Head", d * 0.86, 0.42, 0.14, 0.1, 0.66, 0.24, -16, 0, d * -18, "gold"); k.E("Head", d * 0.78, -0.3, -0.02, 0.1, 0.12, 0.12, 0, 0, 0, "ruby") end)
	end }
return A
