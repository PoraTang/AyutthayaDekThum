-- ชาวเมือง: หน้าตา ชุด ของในมือ และท่าประจำตัวของแต่ละคน (ตัวที่ทำให้เห็นและขยับอยู่ใน People.client.lua)
-- look = เหมือนที่ผู้เล่นแต่งใน Wardrobe, extra = ชิ้นส่วนเฉพาะคน, item = ของในมือ, pose = ท่า, greet = "wai" ไหว้ / "nod" ก้มหัว
local RS = game:GetService("ReplicatedStorage")
local W = require(RS:WaitForChild("Shared"):WaitForChild("Wardrobe"))
local F = {}
local V3, CF, ANG, rad, sin, cos, pi = Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.cos, math.pi
local function H(h) return Color3.fromHex(h) end
local GOLD, WHITE, WOOD, DARK, IRON = H("E2B04A"), H("F6F0E2"), H("6E4526"), H("241B17"), H("5C6068")
local BOTH = { "Left", "Right" }

---------------- ชิ้นส่วนเฉพาะคน ----------------
local function shoes(k, c) for _, s in ipairs(BOTH) do k.B(s .. "LowerLeg", 0, -0.72, -0.1, 1.08, 0.36, 1.3, 0, 0, 0, c) end end
local function stockings(k, c) for _, s in ipairs(BOTH) do k.shell(s .. "LowerLeg", { 1.06, 0.98, 1.06 }, c) end end
local function hat(k, brim, crown, h, c, band)
	k.C("Head", 0, 0.46, 0, 0.1, brim, brim, 0, 0, 90, c); k.C("Head", 0, 0.46 + h / 2, 0.02, h, crown, crown, 0, 0, 90, c); k.C("Head", 0, 0.58, 0.02, 0.16, crown + 0.06, crown + 0.06, 0, 0, 90, band)
end
local function apron(k, c, edge)
	k.B("UpperTorso", 0, -0.12, -0.62, 1.36, 1.3, 0.08, 0, 0, 0, c); k.B("LowerTorso", 0, -0.62, -0.74, 1.6, 1.4, 0.08, -4, 0, 0, c); k.B("LowerTorso", 0, -1.3, -0.79, 1.62, 0.1, 0.1, -4, 0, 0, edge)
	for _, s in ipairs({ -1, 1 }) do k.B("UpperTorso", s * 0.5, 0.66, -0.6, 0.14, 0.5, 0.07, 0, 0, s * -8, edge) end
end
local function lomphok(k)
	k.C("Head", 0, 0.42, 0.03, 0.2, 1.5, 1.5, 0, 0, 90, GOLD)
	for i = 0, 6 do local d = 1.38 - i * 0.18; k.C("Head", 0, 0.62 + i * 0.27, 0.03 + i * 0.012, 0.28, d, d, 0, 0, 90, i % 3 == 2 and GOLD or WHITE) end
	k.E("Head", 0, 2.56, 0.12, 0.16, 0.6, 0.16, 0, 0, 0, GOLD)
	for i = 0, 4 do k.E("Head", (i - 2) * 0.26, 0.62, -0.72 + math.abs(i - 2) * 0.09, 0.16, 0.3, 0.1, 0, 0, 0, i == 2 and H("B23428") or GOLD) end
end
local function warhat(k, c) -- หมวกทหารปีกกว้างยอดแหลม
	for i = 0, 1 do k.C("Head", 0, 0.42 + i * 0.1, 0, 0.12, 2.0 - i * 0.24, 2.0 - i * 0.24, 0, 0, 90, i == 0 and GOLD or c) end
	for i = 0, 3 do local d = 1.4 - i * 0.32; k.C("Head", 0, 0.64 + i * 0.2, 0, 0.21, d, d, 0, 0, 90, c) end
	k.E("Head", 0, 1.5, 0, 0.18, 0.5, 0.18, 0, 0, 0, GOLD)
end
local function band(k, c, c2) k.shell("Head", { 1.15, 0.17, 1.15 }, c, { 0, 0.24, 0.03 }); if c2 then k.E("Head", 0, 0.24, -0.69, 0.22, 0.22, 0.08, 0, 0, 0, c2) end end
local function monk(k)
	local o, d = H("E08A24"), H("B8661A")
	k.shell("UpperTorso", { 1.09, 1.0, 1.16 }, o); k.shell("LowerTorso", { 1.1, 1.12, 1.18 }, o)
	k.shell("UpperTorso", { 0.36, 0.42, 1.18 }, "skin", { 0.66, 0.5, 0 })
	k.shell("LeftUpperArm", { 1.2, 1.03, 1.2 }, o); k.shell("LeftLowerArm", { 1.26, 0.86, 1.26 }, o, { 0, 0.08, 0 })
	for _, z in ipairs({ -0.62, 0.62 }) do k.B("UpperTorso", -0.5, 0, z, 0.56, 1.66, 0.1, 0, 0, 0, d); for i = 0, 2 do k.B("UpperTorso", -0.68 + i * 0.18, 0, z * 1.08, 0.04, 1.66, 0.04, 0, 0, 0, o) end; k.B("UpperTorso", 0.2, 0.2, z, 0.12, 1.5, 0.08, 0, 0, -42, d) end
	k.B("UpperTorso", -0.5, 0.82, 0, 0.6, 0.1, 1.3, 0, 0, 0, d)
end
local function cassock(k)
	local c = H("24222A")
	k.shell("UpperTorso", { 1.08, 1.01, 1.14 }, c); for _, s in ipairs(BOTH) do k.shell(s .. "UpperArm", { 1.12, 1.03, 1.12 }, c); k.shell(s .. "LowerArm", { 1.14, 0.94, 1.14 }, c, { 0, 0.04, 0 }) end
	k.B("LowerTorso", 0, -0.1, 0, 2.28, 0.7, 1.34, 0, 0, 0, c); k.B("LowerTorso", 0, -1.25, 0, 2.42, 1.7, 1.5, 0, 0, 0, c); k.B("LowerTorso", 0, 0.14, 0, 2.32, 0.34, 1.4, 0, 0, 0, H("7A1F1C")); k.B("LowerTorso", 0.6, -0.6, -0.76, 0.34, 1.3, 0.08, 0, 0, 4, H("7A1F1C"))
	for i = 0, 6 do k.E("UpperTorso", 0, 0.55 - i * 0.22, -0.6, 0.09, 0.09, 0.08, 0, 0, 0, GOLD) end
	k.C("UpperTorso", 0, 0.84, 0, 0.16, 1.08, 1.08, 0, 0, 90, WHITE); k.B("UpperTorso", 0, 0.05, -0.67, 0.12, 0.62, 0.08, 0, 0, 0, GOLD); k.B("UpperTorso", 0, 0.16, -0.67, 0.4, 0.12, 0.08, 0, 0, 0, GOLD)
	k.E("Head", 0, 0.62, 0.1, 0.86, 0.26, 0.86, 0, 0, 0, c)
end
local function ruff(k, c) for i = 0, 1 do k.C("UpperTorso", 0, 0.8 + i * 0.11, 0, 0.1, 1.84 - i * 0.2, 1.84 - i * 0.2, 0, 0, 90, i == 0 and WHITE or c) end end

---------------- ของในมือ  add(ขนาด, ตำแหน่ง, สี, ค่าอื่น) ปลายของชี้ไปทาง -Z ----------------
local M = Enum.Material
local CYL, BALL = { Shape = Enum.PartType.Cylinder }, { Shape = Enum.PartType.Ball }
local function rod(add, d, len, z, c, mat) add(V3(len, d, d), CF(0, 0, z) * ANG(0, rad(90), 0), c, { Shape = Enum.PartType.Cylinder, Material = mat or M.Wood }) end
F.items = {
	hammer = function(add) rod(add, 0.2, 2, -0.5, WOOD); add(V3(0.6, 0.62, 0.6), CF(0, 0.05, -1.5), IRON, { Material = M.Metal }); add(V3(0.7, 0.2, 0.7), CF(0, -0.26, -1.5), H("8A8F98"), { Material = M.Metal }) end,
	fan = function(add) rod(add, 0.12, 0.9, -0.2, WOOD); for i = -2, 2 do add(V3(0.34, 0.05, 1.2), CF(0, 0, -0.6) * ANG(0, rad(i * -16), 0) * CF(0, 0, -0.6), i % 2 == 0 and H("E8CF8E") or H("D4B36A")) end end,
	staff = function(add) rod(add, 0.22, 6, -0.4, WOOD); add(V3(0.36, 0.36, 0.36), CF(0, 0, -3.4), H("8A5A36"), BALL) end,
	skull = function(add)
		rod(add, 0.26, 6.6, -0.5, H("3A2A22")); for i = 0, 2 do add(V3(0.34, 0.34, 0.12), CF(0, 0, -1.4 - i * 0.8), H("6B3A63")) end
		add(V3(0.95, 0.95, 0.95), CF(0, 0, -4.1), H("E9E0C8"), BALL); add(V3(0.6, 0.46, 0.4), CF(0, -0.34, -3.8), H("E9E0C8"))
		for _, s in ipairs({ -1, 1 }) do add(V3(0.26, 0.26, 0.26), CF(s * 0.2, -0.4, -4.2), H("B36BFF"), { Shape = Enum.PartType.Ball, Material = M.Neon }); add(V3(0.12, 0.12, 1), CF(s * 0.5, 0, -4.6) * ANG(0, rad(s * -24), 0), H("CFC4A6")) end
		return { H("A05CFF"), 14, 1.2, -4.1 }
	end,
	ankus = function(add) rod(add, 0.2, 3.2, -0.4, WOOD); add(V3(0.16, 0.16, 0.9), CF(0, 0, -2.3), H("C9CED3"), { Material = M.Metal }); add(V3(0.14, 0.6, 0.16), CF(0, -0.26, -2.05) * ANG(rad(24), 0, 0), H("C9CED3"), { Material = M.Metal }); add(V3(0.3, 0.3, 0.16), CF(0, 0, -1.9), GOLD, { Material = M.Metal }); add(V3(0.1, 0.7, 0.06), CF(0, -0.36, -1.7), H("B23428")) end,
	pick = function(add) rod(add, 0.22, 3.6, -0.6, WOOD); add(V3(0.26, 1.2, 0.3), CF(0, 0.5, -2.3) * ANG(rad(-14), 0, 0), IRON, { Material = M.Metal }); add(V3(0.26, 1.2, 0.3), CF(0, -0.5, -2.3) * ANG(rad(14), 0, 0), IRON, { Material = M.Metal }) end,
	pan = function(add) for i = 0, 2 do add(V3(0.12, 2.1 - i * 0.3, 2.1 - i * 0.3), CF(0, 0.06 - i * 0.1, -0.9) * ANG(0, 0, rad(90)), i == 0 and H("8A5A36") or H("6E4526"), CYL) end; add(V3(0.06, 1.5, 1.5), CF(0, 0.1, -0.9) * ANG(0, 0, rad(90)), H("7FB4C4"), CYL); for i = 0, 6 do add(V3(0.13, 0.13, 0.13), CF(cos(i * 2.1) * 0.12 * i, 0.15, -0.9 + sin(i * 2.1) * 0.1 * i), H("FFD24A"), { Shape = Enum.PartType.Ball, Material = M.Neon }) end end,
	book = function(add) add(V3(1.2, 0.14, 0.9), CF(0, 0, -0.4), H("6B2A22")); for _, s in ipairs({ -1, 1 }) do add(V3(0.56, 0.12, 0.8), CF(s * 0.29, 0.1, -0.4) * ANG(0, 0, rad(s * 6)), H("F3E8CC")) end; for i = 0, 3 do add(V3(0.4, 0.02, 0.05), CF(-0.28, 0.19, -0.68 + i * 0.17), DARK) end end,
	quill = function(add) add(V3(0.06, 0.06, 0.5), CF(0, 0, -0.2), H("E9E0C8")); add(V3(0.04, 0.26, 0.8), CF(0, 0.1, 0.36), WHITE) end,
	scroll = function(add) add(V3(0.9, 0.16, 0.16), CF(0, 0, -0.1), H("EFE2BF"), CYL); add(V3(0.16, 0.2, 0.2), CF(0, 0, -0.1), H("B23428"), CYL) end,
	broom = function(add) rod(add, 0.16, 4.6, -0.6, H("B08E55")); for i = -2, 2 do add(V3(0.16, 0.12, 1.4), CF(0, 0, -2.7) * ANG(0, rad(i * -9), 0) * CF(0, 0, -0.6), i % 2 == 0 and H("A07A3C") or H("BC9450")) end end,
	basket = function(add) for i = 0, 2 do add(V3(0.34, 1.3 + i * 0.16, 1.3 + i * 0.16), CF(0, -0.9 + i * 0.32, 0) * ANG(0, 0, rad(90)), i % 2 == 0 and H("B08E55") or H("957240"), CYL) end; for _, s in ipairs({ -1, 1 }) do add(V3(0.1, 1, 0.1), CF(s * 0.5, 0.2, 0) * ANG(0, 0, rad(s * 34)), H("957240")) end; for i = 0, 4 do add(V3(0.5, 0.5, 0.5), CF(cos(i * 1.26) * 0.36, 0.02, sin(i * 1.26) * 0.36), i % 2 == 0 and H("E98A3A") or H("8FBF4A"), BALL) end end,
	lantern = function(add) add(V3(0.08, 0.7, 0.08), CF(0, -0.4, 0), DARK); add(V3(0.7, 0.8, 0.7), CF(0, -1.05, 0), H("FFB45A"), { Material = M.Neon }); for _, y in ipairs({ -0.62, -1.5 }) do add(V3(0.84, 0.12, 0.84), CF(0, y, 0), WOOD) end; return { H("FFA24A"), 18, 1.1, 0, -1 } end,
}

---------------- ท่า: คืนคีย์ท่าให้ Poses.solve  t = เวลา, w = จังหวะเฉพาะคน ----------------
local FEET = { l = { -0.72, 0.18, 12 }, r = { 0.74, -0.16, -15 } }
local HANG_L, HANG_R = { -1.42, -0.92, -0.22 }, { 1.42, -0.92, -0.22 }
local function base(t, lean) local s = sin(t * 1.7); return { body = { 0, (lean or 1) + s * 1.1, 0 }, hip = { sin(t * 0.55) * 0.05, -0.03 + s * 0.012, 0, 0 }, feet = FEET, left = { HANG_L[1], HANG_L[2] + s * 0.015, HANG_L[3] }, right = { HANG_R[1], HANG_R[2] + s * 0.015, HANG_R[3] } } end
local function hold(k, r, b) k.right, k.r, k.b = nil, r, b; return k end
F.poses = {
	stand = function(t) return base(t) end,
	clasp = function(t) local k = base(t, 2); local s = sin(t * 1.7) * 0.015; k.left, k.right = { -0.14, -0.62 + s, -0.7 }, { 0.14, -0.58 + s, -0.76 }; return k end,
	behind = function(t) local k = base(t, -2); k.left, k.right = { -0.5, -0.9, 0.62 }, { 0.5, -0.9, 0.62 }; return k end,
	hips = function(t) local k = base(t, -1); k.left, k.right = { -1.02, -0.72, -0.12 }, { 1.02, -0.72, -0.12 }; return k end,
	fan = function(t) local k = base(t, 3); k.left = { -0.62, -0.86, -0.5 }; return hold(k, { 0.62, -0.28, -0.82 }, { 40 + sin(t * 5) * 24, 52, -40 }) end,
	staff = function(t) return hold(base(t), { 1.02, -0.36, -0.62 }, { 0, 88 + sin(t * 0.8), 0 }) end,
	guard = function(t) return hold(base(t, -1), { 1.08, -0.5, -0.5 }, { 0, 88, 0 }) end,
	ankus = function(t) local k = base(t, -1); k.left = { -1.02, -0.72, -0.12 }; return hold(k, { 0.86, -0.42, -0.66 }, { -12, 62 + sin(t * 1.2) * 3, 0 }) end,
	shoulder = function(t) local k = base(t); k.left = { -1.02, -0.72, -0.12 }; return hold(k, { 0.72, -0.24, -0.66 }, { 172, 32, 0 }) end,
	book = function(t)
		local k = base(t, 6); local q = t % 7; local w = q < 4.5 and 1 or 0
		k.off = { { -0.34, -0.42, -0.92 }, { -8, 22, 0 } }
		return hold(k, { 0.12 + sin(t * 7) * 0.05 * w + 0.1, -0.22 + (1 - w) * 0.12, -1.02 }, { 24, -46, 0 })
	end,
	scroll = function(t) local k = base(t, -1); k.left = { -0.3, -0.62, -0.72 }; return hold(k, { 0.5, -0.5, -0.86 }, { 0, 14, 0 }) end,
	-- ตีเหล็ก: ยก เงื้อ ทุบ กระดอน
	hammer = function(t)
		local u = t % 1.25 / 1.25; local a = u < 0.5 and (1 - cos(u * 2 * pi)) / 2 or u < 0.62 and 1 - ((u - 0.5) / 0.12) ^ 2 or 0.12 * math.max(0, sin((u - 0.62) / 0.38 * pi))
		local k = { body = { -10 - 8 * a, 24 - 15 * a, 0 }, hip = { 0, -0.16, 0.05, 0 }, feet = { l = { -0.7, -0.45, 6 }, r = { 0.6, 0.45, -24 } }, left = { -0.34, -0.74, -1.02 } }
		k.r, k.b, k.hit = { 0.42 + 0.3 * a, -0.62 + 1.0 * a, -1.0 + 0.45 * a }, { 8 * a, -16 + 104 * a, 0 }, u >= 0.62 and u < 0.7
		return k
	end,
	pan = function(t) local k = base(t, 16); k.hip = { 0, -0.12, 0.08, 0 }; local x, z = sin(t * 3) * 0.1, cos(t * 3) * 0.08; k.left = { -0.62 + x, -0.66, -1.0 + z }; return hold(k, { 0.62 + x, -0.66, -0.96 + z }, { 58, 4 + sin(t * 3) * 5, 0 }) end,
	sweep = function(t) local s = sin(t * 2.4); local k = base(t, 14); k.body[1] = s * 12; k.left = "grip"; k.grip = 1.0; return hold(k, { 0.42 + s * 0.2, -0.62, -0.72 }, { -s * 26, -58, 0 }) end,
	carry = function(t) local k = base(t, 2); k.left = { -0.44, -0.62, -0.72 }; return hold(k, { 0.44, -0.56, -0.8 }, { 0, 0, 0 }) end,
	wave = function(t) local k = base(t, 2); local s = math.max(0, sin(t * 0.7)); k.right = { 1.0 + sin(t * 9) * 0.14 * s, -0.98 + 1.7 * s, -0.4 }; k.left = { -0.62, -0.84, -0.5 }; return k end,
	chat = function(t) local k = base(t, 2); local a, b = math.max(0, sin(t * 0.9)), math.max(0, sin(t * 0.9 + 2.4)); k.right = { 0.86, -0.92 + 0.5 * a + 0.05 * sin(t * 6) * a, -0.3 - 0.5 * a }; k.left = { -0.86, -0.92 + 0.45 * b, -0.3 - 0.45 * b }; k.body[1] = sin(t * 0.6) * 6; return k end,
	-- นั่งขัดสมาธิ มือวางบนตัก
	sit = function(t, c, char)
		local pelvis = char.LowerTorso.Size.Y / 2 - c.a.Root.Position.Y + c.b.Root.Position.Y
		local function leg(s, z) return { CF(-s * 0.3, c.floor + 0.34, z) * ANG(0, rad(s * 62), 0), V3(s, 0.12, -0.35) } end
		local s = sin(t * 1.1)
		return { hipAt = V3(0, c.floor + 0.36 + pelvis, 0.25), body = { 0, 2 + s * 1.2, 0 }, legs = { Left = leg(-1, -0.98), Right = leg(1, -0.62) }, left = { -0.16, -0.92 + s * 0.01, -0.62 }, right = { 0.16, -0.88 + s * 0.01, -0.66 } }
	end,
}
function F.wai(k) k = table.clone(k); k.r, k.b, k.off, k.raw = nil, nil, nil, nil; if k.feet then k.feet = FEET end; k.body = { 0, 13, 0 }; k.right = { 0.09, 0.06, -0.78, fingers = { 0, 1, -0.25 } }; k.left = { -0.09, 0.06, -0.78, fingers = { 0, 1, -0.25 } }; return k end
-- ก้าวเดิน: v = ความเร็ว, p = จังหวะ 0-1 (เท้าที่ยันพื้นถอยหลังเท่าความเร็วจริง จึงไม่ลื่น)
function F.walk(k, p, c)
	k = table.clone(k); k.raw = nil
	local function foot(q, x, yaw) q = q % 1; if q < 0.5 then return { x, -0.8 + q * 3.2, yaw } end; local u = (q - 0.5) * 2; return { x, 0.8 - 1.6 * u * u * (3 - 2 * u), yaw, sin(u * pi) * 0.42 } end
	k.feet, k.hipAt, k.legs = { l = foot(p, -0.44, 4), r = foot(p + 0.5, 0.44, -4) }, nil, nil
	local s = cos(p * 2 * pi)
	k.hip = { 0, -0.12 + 0.05 * cos(p * 4 * pi), 0, 4 * s }; k.body = { -5 * s, 5, 0 }
	if type(k.left) == "table" and k.left[2] < -0.8 then k.left = { -1.1, -0.96, -0.12 + 0.42 * s } end
	if k.right and k.right[2] < -0.8 then k.right = { 1.1, -0.96, -0.12 - 0.42 * s } end
	return k
end

---------------- รายชื่อ (รหัสตรงกับ npc/folk ใน tools/world.py) ----------------
-- หน้าตา ของในมือ และท่ายืนมาจาก FolkArt ตามภาพใน concepts/npcs (แก้ภาพแล้วรัน tools/foeart.py)
local Art = require(RS.Shared:WaitForChild("FolkArt"))
for k, v in pairs(require(RS.Shared:WaitForChild("MasterArt"))) do Art[k] = v end -- อาจารย์ 8 คน
do local S = require(RS.Shared:WaitForChild("SitaArt")); Art.bua, Art.seng = S.bua, S.seng end -- บ้านสีทา
Art.cham = require(RS.Shared:WaitForChild("MonkeyArt")).cham -- พ่อค้าหน้ารังโจรลิง
local Parts = require(script.Parent:WaitForChild("FoeParts"))
local function copy(t) return { t[1], t[2], t[3] } end
local function A(id, t)
	local a = Art[id]; local spec = Parts.look(a); t = t or {}
	for k, v in pairs(t) do spec[k] = v end
	spec.greet = spec.greet or "nod"
	if a.exact then spec.rest = "art_" .. id; F.poses[spec.rest] = function(time) return Parts.stand(a, time) end; spec.pose = spec.pose or spec.rest end
	if not spec.pose then
		local R, L = a.pose.R, a.pose.L; if t.at then R = { at = t.at, aim = R.aim } end
		F.poses["art_" .. id] = function(time)
			local k = base(time); local s = sin(time * 1.7) * 0.02
			if R.aim then hold(k, { R.at[1], R.at[2] + s, R.at[3] }, { R.aim[1], R.aim[2] + sin(time * 1.1) * 1.5, R.aim[3] }) else k.right = { R.at[1], R.at[2] + s, R.at[3] } end
			if L.aim then k.off = { { L.at[1], L.at[2] + s, L.at[3] }, copy(L.aim) }; k.left = nil else k.left = { L.at[1], L.at[2] + s, L.at[3] } end
			return k
		end
		spec.pose = "art_" .. id
	end
	return spec
end
local function monkLook() -- พระนั่งสมาธิ: จีวรเดิม หน้าตามแบบใหม่
	local o = Parts.look(Art.monk); local face = o.extra; o.look.pant, o.look.pantC = "long", "D4603A"; o.tint = { pant1 = "D07C1E" }
	o.extra = function(k) monk(k); face(k) end; o.pose, o.greet, o.still, o.side = "sit", "nod", true, true; return o
end
F.list = {
	market = A("market"), palace = A("palace"), monk = monkLook(), fort = A("fort", { side = true }), japan = A("japan"), dutch = A("dutch", { side = true }), portugal = A("portugal", { side = true }), priest = A("priest", { side = true }),
	smith = A("smith", { pose = "hammer", work = true }), lopburi = A("lopburi", { side = true, at = { 1.45, -0.2, -0.95 } }), bang = A("bang", { item = "pan", pose = "pan" }), mahout = A("mahout", { side = true }), north = A("north", { side = true }), shaman = A("shaman", { side = true }), stable = A("stable", { side = true }),
	bua = A("bua", { greet = "wai" }), cham = A("cham", { greet = "wai" }), seng = A("seng", { pose = "hammer", work = true }),
	herder = A("c6", { pose = "stand", greet = "wai" }), port = A("c3", { pose = "clasp", greet = "wai" }),
	m_fist = A("m_fist"), m_tiger = A("m_tiger"), m_fire = A("m_fire", { side = true }), m_shade = A("m_shade", { side = true, greet = "wai" }), m_stone = A("m_stone", { side = true }), m_hawk = A("m_hawk", { side = true }), m_naga = A("m_naga", { side = true }), m_bolt = A("m_bolt", { side = true }),
	-- ทหารเฝ้าประตู: 13 หอก 14 ธนู 15 ปืนไฟ 16 ขุนศึก
	g13 = A("t13", { still = true }), g14 = A("t14", { still = true }), g15 = A("t15", { still = true }), g16 = A("t16", { still = true }),
	-- แม่ค้าพ่อค้า และชาวบ้าน
	vendor1 = A("t4"), vendor2 = A("t2"), vendor3 = A("t3"), vendor4 = A("t5"),
	sweep = A("c12", { item = "broom", pose = "sweep", work = true }), novice = A("t11", { item = "broom", pose = "sweep", work = true }),
	boxer = A("t8", { still = true }), farmer = A("c6", { pose = "chat", greet = "wai", still = true }), dancer = A("t7", { still = true }), cloth = A("t4", { still = true }), china = A("c3", { pose = "chat", still = true }), doctor = A("c5", { pose = "chat", greet = "wai", still = true }),
}
-- คนเดินในเมือง: สุ่มจากรายการนี้
F.walkers = { A("t1"), A("t6"), A("t9", { speed = 7.5 }), A("t10", { speed = 7 }), A("t12", { speed = 4 }), A("t13"), A("t4"), A("t2"), A("t15"), A("c3", { pose = "clasp", greet = "wai" }), A("c5", { pose = "stand", greet = "wai" }) }
return F
