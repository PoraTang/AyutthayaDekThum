-- ฉากพิธีลงยันต์ 4 สำนัก (เห็นเฉพาะเครื่องผู้เล่นคนนั้น) ตามแบบใน concepts/class_yant/ritual_1..4
-- ศิษย์นั่งหันหลังให้กล้อง (หันไป +Z) ครูนั่งทางซ้ายของภาพ (+X)  S.ink S.ch S.bu S.up = ลงเข็ม ปลุกเสก ระเบิดพลัง ลุกขึ้น (0-1)
local RS = game:GetService("ReplicatedStorage")
local L = require(RS:WaitForChild("Shared"):WaitForChild("Yantra"))
local U = require(script.Parent:WaitForChild("UI"))
local Fx = require(script.Parent:WaitForChild("Fx"))
local P = require(script.Parent:WaitForChild("Poses"))
local Folk = require(script.Parent:WaitForChild("Folk"))
local Bodies = require(script.Parent:WaitForChild("Bodies"))
local Parts = require(script.Parent:WaitForChild("FoeParts"))
local Art = require(RS.Shared:WaitForChild("FolkArt"))
local V3, CF, ANG, rad, pi, sin, cos = Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.pi, math.sin, math.cos
local NEON, SOFT, STONE = Enum.Material.Neon, Enum.Material.SmoothPlastic, Enum.Material.Slate
local O = CF(0, 3300, 0)
local function C(h) return Color3.fromRGB(h // 65536, h // 256 % 256, h % 256) end
local GOLD, LG, CY, VI, CR, OR, INK, WHITE = C(0xE0A43A), C(0xFFD75A), C(0x8FE8FF), C(0xB04CFF), C(0xFF4A38), C(0xFF9A2E), C(0x15100E), Color3.new(1, 1, 1)
local M = {}

-- สีฉาก: ฟ้าบน ฟ้าล่าง พื้น พื้นรอง สีแสงของสำนัก ไฟส่องหน้า
local LOOK = {
	kong = { C(0x8E86A6), C(0xE6CDB2), C(0xC8B48C), C(0xA8926A), LG, C(0xFFF0D8) }, hermit = { C(0x4E6C9C), C(0xA8D4E4), C(0x6E86A0), C(0x55708E), CY, C(0xE4F6FF) },
	shaman = { C(0x2A2038), C(0x6E5480), C(0x4A4650), C(0x38343E), VI, C(0xE6D4FF) }, tiger = { C(0x34283E), C(0x8A5A62), C(0x6E6048), C(0x54482F), CR, C(0xFFDCC0) },
}
function M.color(s) return LOOK[s][5] end

-- ศิษย์: หน้าตาของผู้เล่นเอง ถอดเสื้อ ผมยาวรวบขึ้นไม่ให้บังหลัง
local function pupil(look)
	local l = table.clone(look); l.shirt, l.acc = "none", {}
	local b = Bodies.build({ look = l }); if not b then return end
	local h = b.m.Head
	for _, p in ipairs(b.m.LookParts:GetDescendants()) do
		if p:IsA("BasePart") and p.Transparency < 1 then
			local q = h.CFrame:PointToObjectSpace(p.Position)
			if q.Z > 0.15 and q.Y - (p:IsA("MeshPart") and p.Size.Y / 2 or 0) < -0.85 and q.Y > -3 and math.abs(q.X) < 1.3 and p.CFrame.Position.Y > b.m.UpperTorso.Position.Y - 1.2 and l.hair ~= "knot" and (tostring(p:GetAttribute("Tone")):match("^hair") or p:IsA("MeshPart")) then
				b.m:Destroy(); l.hair = "knot"; return Bodies.build({ look = l })
			end
		end
	end
	return b
end
local TEACH = { kong = function() return Folk.list.monk end, shaman = function() return Folk.list.shaman end, hermit = function() return Parts.look(Art.hermit) end, tiger = function() return Parts.look(Art.tigerman) end }
-- เข็มสัก ยาวไปทาง -Z ปลายอยู่ที่ LONG
local LONG = 1.75
local NEEDLE = { kong = { C(0xB08E55), GOLD }, hermit = { C(0xA8D8E8), CY }, shaman = { C(0xE9E0C8), VI }, tiger = { C(0x3A2A22), C(0xFF6A2A) } }

-- สร้างฉาก (รอไม่กี่เฟรม)  id = ลาย, look = หน้าตาผู้เล่น
function M.new(id, look)
	local kind = L.school(id); local K = LOOK[kind]; local main = K[5]
	local S = { kind = kind, color = main, ink = 0, ch = 0, bu = 0, up = 0, t = 0, tap = 0, wai = 0, shake = 0, close = false, tipUV = Vector2.new(0.5, 0.2), haunt = 0 }
	local f = Instance.new("Folder"); f.Name = "RitualStage"; f.Parent = workspace; S.folder = f
	local function raw(size, cf, color, mat, shape, tr)
		local p = Instance.new("Part"); p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow, p.TopSurface, p.BottomSurface = true, false, false, false, mat ~= NEON, 0, 0
		if shape == "E" then Instance.new("SpecialMesh", p).MeshType = Enum.MeshType.Sphere elseif shape then p.Shape = shape end
		p.Size, p.CFrame, p.Color, p.Material, p.Transparency, p.Parent = size, O * cf, color, mat or SOFT, tr or 0, f
		return p
	end
	-- y = ฐานของชิ้น เหมือนภาพออกแบบ
	local function box(x, y, z, w, h, d, c, mat, r) return raw(V3(w, h, d), CF(x, y + h / 2, z) * (r or CFrame.identity), c, mat) end
	local function cyl(x, y, z, d, h, c, mat) return raw(V3(h, d, d), CF(x, y + h / 2, z) * ANG(0, 0, pi / 2), c, mat, Enum.PartType.Cylinder) end
	local anim = {}
	local function each(fn) table.insert(anim, fn) end
	local function light(p, c, r, b) local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = c, r, b, false, p; return l end
	local FAR = CF(0, -60, 0)
	-- กลุ่มชิ้นที่ขยับไปด้วยกัน { ขนาด, CFrame, สี, วัสดุ, ทรง }
	local function group(list) local g = {}; for i, x in ipairs(list) do g[i] = { raw(x[1], FAR, x[3], x[4], x[5]), x[2], x[1] } end; return function(cf, k) k = k or 1; for _, x in ipairs(g) do x[1].Size = x[3] * math.max(k, 0.02); x[1].CFrame = O * cf * CF(x[2].Position * k) * x[2].Rotation end end end

	---------------- พื้นและฉากหลัง ----------------
	cyl(0, -0.6, 0, 16, 0.6, K[3], STONE); cyl(0, -1.5, 0, 17, 0.9, K[4], STONE)
	local r0 = Random.new(kind == "kong" and 1 or kind == "hermit" and 2 or kind == "shaman" and 3 or 4)
	for _ = 1, 16 do local a, q = r0:NextNumber(0, 2 * pi), r0:NextNumber(2, 7); box(cos(a) * q, 0, sin(a) * q, r0:NextNumber(0.6, 1.5), 0.04, r0:NextNumber(0.4, 1), K[4], STONE, ANG(0, a, 0)) end
	local wall = raw(V3(170, 110, 1), CF(0, 2, 42), K[1])
	local sg = U.new("SurfaceGui", { Face = Enum.NormalId.Front, LightInfluence = 0, SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud, PixelsPerStud = 6 }, wall)
	U.new("UIGradient", { Rotation = 90, Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, K[1]), ColorSequenceKeypoint.new(0.3, K[1]), ColorSequenceKeypoint.new(0.56, K[2]), ColorSequenceKeypoint.new(0.74, K[1]:Lerp(INK, 0.35)), ColorSequenceKeypoint.new(1, K[1]:Lerp(INK, 0.6)) }) }, U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = WHITE }, sg))
	raw(V3(170, 1, 120), CF(0, 40, 0), INK) -- กันแดดจริงส่องลงมา ให้แสงเหมือนกันทุกเวลา
	local key = raw(V3(0.2, 0.2, 0.2), CFrame.lookAt(V3(-7, 11, -13), V3(0.5, 2, 0)), WHITE, nil, nil, 1); local sp = Instance.new("SpotLight"); sp.Face, sp.Angle, sp.Range, sp.Brightness, sp.Color, sp.Shadows, sp.Parent = Enum.NormalId.Front, 80, 44, (kind == "kong" or kind == "hermit") and 0.62 or 0.7, K[6], true, key
	light(raw(V3(0.2, 0.2, 0.2), CF(0, 6, -9), WHITE, nil, nil, 1), K[6], 26, 0.16)
	local aura = light(raw(V3(0.2, 0.2, 0.2), CF(0, 2.6, 2.2), WHITE, nil, nil, 1), main, 16, 0); each(function() aura.Brightness = 0.25 + 0.6 * S.ch + 0.9 * S.bu end)

	---------------- วงแสงบนพื้น เสาแสง ----------------
	local function circle(r, n, w, spin, col)
		local p = {}; for i = 1, n do p[i] = raw(V3(2 * pi * r / n * 0.82, 0.06, w), FAR, col or main, NEON) end
		each(function(t) for i, x in ipairs(p) do local a = i * 2 * pi / n + t * spin; x.CFrame = O * CF(cos(a) * r, 0.07, sin(a) * r) * ANG(0, -a + pi / 2, 0); x.Size = V3(x.Size.X, 0.06, w * (1 + 0.8 * S.ch)); if kind == "shaman" then x.Color = CR:Lerp(VI, S.ch) end end end)
	end
	if kind == "kong" then circle(2.9, 24, 0.14, 0.5); circle(3.5, 28, 0.1, -0.35) else circle(kind == "hermit" and 3.2 or 3, 24, 0.17, kind == "tiger" and 0.4 or -0.7) end
	local n, h = kind == "hermit" and 12 or 10, kind == "tiger" and 4 or 5.6; local rays = {}
	for i = 1, n do rays[i] = raw(V3(0.18, 1, 0.18), FAR, main, NEON, nil, 0.1) end
	each(function(t) for i, p in ipairs(rays) do local a, q = i * 2 * pi / n + t * 1.2, h * S.bu * (1 - 0.2 * (i % 3)); if q < 0.05 then p.CFrame = O * FAR else p.Size = V3(0.18, q, 0.18); p.CFrame = O * CF(cos(a) * 2.7, q / 2, sin(a) * 2.7) end end end)

	---------------- ของแต่ละสำนัก ----------------
	local function flame(x, y, z, s, c) local p = raw(V3(0.2, 0.42, 0.2) * s, CF(x, y, z), c, NEON, "E"); each(function(t) local q = 1 + 0.2 * sin(t * 13 + x * 5) + 0.1 * sin(t * 23 + z); p.Size = V3(0.2, 0.42 * q, 0.2) * s; p.CFrame = O * CF(x, y + 0.2 * s * q, z) end); return p end
	local function ghost(c) return group({ { V3(1.1, 1.1, 1.1), CF(), c, NEON, "E" }, { V3(0.2, 0.3, 0.12), CF(-0.22, 0.05, -0.52), INK }, { V3(0.2, 0.3, 0.12), CF(0.22, 0.05, -0.52), INK }, { V3(0.16, 0.2, 0.12), CF(0, -0.26, -0.5), INK }, { V3(0.62, 0.4, 0.5), CF(0, -0.6, 0), c, NEON }, { V3(0.44, 0.4, 0.38), CF(0.05, -0.95, 0), c, NEON }, { V3(0.26, 0.4, 0.26), CF(-0.03, -1.28, 0), c, NEON } }) end
	local function haunt(c) -- พรายลอยวน พุ่งเข้าตัวตอนปลุกเสก และมารุมตอนคุมผี
		local SIDE = { V3(2.0, 3.0, -0.4), V3(-2.05, 3.15, -0.3), V3(2.05, 1.5, -0.5), V3(-2.0, 1.65, -0.5) }
		for i = 1, 6 do
			local at, g, last = ghost(c), 0, nil
			each(function(t, dt)
				local want = S.close and (S.haunt > 0 and i <= 4 and 1 or 0) or (S.ink > 0.05 * i and 1 or 0) * (kind == "shaman" and 1 or S.haunt); g = g + (want - g) * (1 - math.exp(-dt * 4))
				if g < 0.03 then at(FAR, 0.02); last = nil; return end
				local p, k
				if S.close and SIDE[i] then local s = SIDE[i]; p = V3(s.X * (1.12 - 0.22 * S.haunt), s.Y + 0.12 * sin(t * 2.4 + i * 2), s.Z); k = (0.42 + (i % 2) * 0.08) * g * (0.75 + 0.45 * S.haunt)
				else local a = i * pi / 3 + t * 1.1; local q = 4.2 - 2 * S.ch + 3 * S.bu; p = V3(cos(a) * q, 1 + 2.6 * g + 0.4 * sin(t * 2.6 + i), sin(a) * q * 0.75); k = 0.72 * g end
				last = last and last:Lerp(p, 1 - math.exp(-dt * 7)) or p
				at(CF(last) * ANG(0, 0, 0.12 * sin(t * 3 + i)), k)
			end)
		end
	end
	if kind == "kong" then
		for _, q in ipairs({ -1, 1 }) do for i = 0, 2 do local x, z = q * (5 - 0.7 * i), 3.6 - 0.2 * i; cyl(x, 0, z, 0.3, 1 + 0.3 * i, C(0xF1E6CE)); flame(x, 1 + 0.3 * i, z, 1, OR) end end
		box(0, 0, 4.6, 5.2, 1.2, 1.4, C(0x8C1F1C)); box(0, 1.2, 4.6, 5.4, 0.2, 1.6, GOLD); box(0, 0, 4.6, 5.3, 0.16, 1.5, GOLD)
		for x = -1.6, 1.6, 1.6 do cyl(x, 1.4, 4.6, 0.4, 0.3, GOLD); for i = 0, 5 do local a = i * pi / 3; raw(V3(0.34, 0.8, 0.2), CF(x + cos(a) * 0.24, 2, 4.6 + sin(a) * 0.24) * ANG(0, -a, 0) * ANG(0, 0, -0.35), i % 2 == 0 and C(0xFF9ACB) or C(0xFFC2DE), nil, "E") end; raw(V3(0.5, 0.86, 0.5), CF(x, 2.05, 4.6), C(0xFFB4D6), nil, "E") end
		local petals = {}; for i = 1, 24 do petals[i] = { raw(V3(0.36, 0.08, 0.22), FAR, i % 2 == 0 and C(0xFFC2DE) or C(0xFFF0C8), nil, "E"), r0:NextNumber(-5, 5), r0:NextNumber(-2.5, 4), r0:NextNumber(0.6, 1.3), r0:NextNumber(0, 8) } end
		each(function(t) for i, q in ipairs(petals) do local on = math.clamp(S.ch * 24 - i + 1, 0, 1); q[1].CFrame = O * (on <= 0 and FAR or CF(q[2] + 0.4 * sin(t * 1.4 + i), (q[5] - t * 1.1 * q[4]) % 8 + 0.1, q[3]) * ANG(t + i, t * 1.7, 0.4 * sin(t + i))) end end)
		local leaf = {}; for i = 1, 9 do leaf[i] = raw(V3(0.5, 0.9, 0.16), FAR, LG, NEON) end
		each(function(t) for i, p in ipairs(leaf) do local a = i * 2 * pi / 9 + t * 0.8; p.CFrame = O * (S.bu < 0.03 and FAR or CF((3.4 + 1.2 * S.bu) * cos(a), 1.4 + 3.4 * S.bu + 0.2 * sin(t * 2 + i), (3.4 + 1.2 * S.bu) * 0.7 * sin(a)) * ANG(0, -a, 0.2)) end end)
	elseif kind == "hermit" then
		for i, q in ipairs({ { -5.6, 2.6, 1 }, { -4.6, 3.8, 1.4 }, { -3, 4.8, 0.9 }, { 3.4, 4.8, 1.2 }, { 5, 3.4, 1 }, { 5.9, 2, 0.7 }, { 1.2, 6, 1.1 }, { -7, 5, 1.8 }, { 7, 5.4, 1.9 } }) do
			local c = ({ C(0xA8D8E8), C(0xC8B8E8), C(0x9AE0D8) })[i % 3 + 1]; local tilt = ANG(0, i * 0.6, 0) * ANG(r0:NextNumber(-0.24, 0.24), 0, r0:NextNumber(-0.24, 0.24))
			local p = box(q[1], -0.2, q[2], q[3], 4 * q[3], q[3], c, Enum.Material.Glass, tilt); p.Transparency = 0.12; p.Reflectance = 0.12
			local w = raw(V3(q[3], q[3] * 0.7, q[3]) * 0.72, p.CFrame:ToObjectSpace(p.CFrame), c, NEON, nil, 0.35); w.CFrame = p.CFrame * CF(0, 2 * q[3], 0) * ANG(pi / 4, 0, pi / 4)
		end
		for i = 1, 6 do local at = group({ { V3(0.4, 0.4, 0.4), ANG(pi / 4, 0, pi / 4), CY, NEON }, { V3(0.18, 0.5, 0.18), CF(0, 0.45, 0), CY, NEON }, { V3(0.18, 0.5, 0.18), CF(0, -0.45, 0), CY, NEON } }); each(function(t) local a = i * pi / 3 + t * 0.9; local q = 2.8 - 1.1 * S.bu; at(CF(q * cos(a), 1.5 + 1.5 * (S.lift or 0) + 0.4 * sin(a * 2), q * sin(a)) * ANG(0, t * 2 + i, 0), S.close and 0.02 or 1) end) end
		for i = 1, 2 do local at = group({ { V3(0.8, 1.3, 2.3), CF(), C(0xFFD24A), NEON, "E" }, { V3(0.16, 1.4, 0.9), CF(0, 0, 1.4), C(0xFFB03A), NEON, "E" }, { V3(0.14, 0.7, 0.9), CF(0, 0.75, 0.1), OR, NEON, "E" }, { V3(0.9, 0.22, 0.22), CF(0, 0.15, -0.72), INK, nil, "E" } }); each(function(t) if S.bu < 0.03 then return at(FAR, 0.02) end; local a = t * 1.5 + i * pi; at(CF(3.2 * cos(a), 2.6 + 2.2 * S.bu, 2.4 * sin(a)) * ANG(0, -a + pi, 0.12 * sin(t * 9)), 0.75 * math.min(1, S.bu * 2)) end) end
		local nxt = 0; each(function(t) if S.needle and t > nxt and not S.close then nxt = t + 0.12; local b = S.tip(); Fx.bolt(b + V3(1.1, 3.2, -0.5), b, CY, 0.09) end end)
	elseif kind == "shaman" then
		local function grave(x, z, k, tilt) local r = ANG(0, tilt, tilt * 0.4); local a, b = C(0x6E6A76), C(0x5C5864); box(x, 0, z, 1.9 * k, 0.6 * k, 1.5 * k, b, STONE, r); box(x, 0.6 * k, z, 1.4 * k, 2.6 * k, 0.9 * k, a, STONE, r); box(x, 3.2 * k, z, 1.7 * k, 0.34 * k, 1.2 * k, b, STONE, r); box(x, 3.5 * k, z, 0.9 * k, 0.7 * k, 0.8 * k, a, STONE, r) end
		for _, q in ipairs({ { -5.4, 2.8, 0.8 }, { -3.4, 4.6, 1 }, { 4, 4.4, 0.95 }, { 6.6, 4.6, 0.8 }, { -7.4, 5.6, 1.1 } }) do grave(q[1], q[2], q[3], r0:NextNumber(-0.2, 0.2)) end
		for i = 0, 8 do local a = i * 2 * pi / 9 + 0.3; local x, z = 4 * cos(a), 3.6 * sin(a); if not (x > 1.8 and z < 1.2) then cyl(x, 0, z, 0.32, 0.7, C(0x221A28)); flame(x, 0.7, z, 1, VI) end end
		for i = 0, 7 do -- หมึกดำไหลจากพื้นเข้าหาตัว
			local a, seg = i * pi / 4 + 0.4, {}; for j = 1, 7 do seg[j] = raw(V3(0.34 - 0.03 * j, 0.08, 0.72), FAR, C(0x120A18), Enum.Material.Glass) end
			each(function() local g = S.close and 1 or math.clamp(S.ink * 2.4, 0, 1) * (1 - S.bu); for j, p in ipairs(seg) do local u = (j - 0.5) / 7; if g < u then p.CFrame = O * FAR else local function at(v) local q = a + v * 1.6; return V3(3.7 * (1 - v) * cos(q), 0.05, 3.5 * (1 - v) * sin(q)) end; p.CFrame = O * CFrame.lookAt(at(u), at(u + 0.03)) end end end)
		end
		haunt(VI)
	else
		local function tree(x, z, k) cyl(x, 0, z, 1 * k, 4.4 * k, C(0x4A3322), Enum.Material.Wood); for i, q in ipairs({ { 0, 5.6, 0, 5.4, 3 }, { 1.2, 7.4, 0.4, 3.8, 2.2 }, { -1.6, 4.6, -0.4, 3, 2 } }) do local p = box(x + q[1] * k, (q[2] - q[5] / 2) * k, z + q[3] * k, q[4] * k, q[5] * k, q[4] * 0.9 * k, i == 2 and C(0x3E6A3A) or C(0x2F5732), Enum.Material.Grass, ANG(0, i * 0.5, 0)); p.CastShadow = false end end
		tree(5.4, 5, 0.95); tree(-6.2, 5.4, 1.05); tree(-10, 8, 1.2); tree(10.5, 8.6, 1.25)
		local X, Z = -4.6, -0.2; for i = 0, 3 do raw(V3(0.32, 0.32, 1.5), CF(X, 0.3, Z) * ANG(0, i * pi / 4, 0) * ANG(0.3, 0, 0), C(0x4A2E1A), Enum.Material.Wood) end; for i = 0, 7 do local a = i * pi / 4; raw(V3(0.5, 0.4, 0.5), CF(X + cos(a), 0.15, Z + sin(a)), C(0x6A6460), STONE, "E") end
		for i = 1, 18 do -- เปลวไฟเป็นก้อนเหลี่ยมลอยขึ้นแล้วเล็กลง ข้างในเหลือง ข้างนอกแดงส้ม
			local lane = i % 3; local p = raw(V3(1, 1, 1), FAR, ({ C(0xFFC43A), C(0xFF7A1E), C(0xE8380E) })[lane + 1], NEON); local a0 = i * 2.4
			each(function(t) local u = (t * (0.75 + 0.1 * lane) + i / 18) % 1; local k = 1 + 0.4 * S.ch; local z = (0.72 - 0.08 * lane) * (1 - u) ^ 0.8 * math.min(1, u * 8 + 0.35); local q = (0.12 + 0.24 * lane) * (1 - 0.8 * u); p.Size = V3(z, z * 1.25, z); p.CFrame = O * CF(X + cos(a0) * q + 0.1 * sin(t * 5 + i) * u, 0.4 + 2.3 * u * k * (1 - 0.14 * lane), Z + sin(a0) * q) * ANG(0.25 * sin(t * 4 + i), a0 + t, pi / 4 * (lane == 1 and 1 or 0.6)) end)
		end
		local e = Instance.new("ParticleEmitter"); local s = raw(V3(1, 0.2, 1), CF(X, 1, Z), INK, nil, nil, 1); e.Texture, e.Rate, e.Lifetime, e.Speed, e.Size, e.LightEmission, e.Color, e.Acceleration, e.Parent = "rbxasset://textures/particles/sparkles_main.dds", 14, NumberRange.new(0.8, 1.8), NumberRange.new(2, 5), NumberSequence.new(0.22, 0), 1, ColorSequence.new(OR), V3(0, 2, 0), s; light(s, OR, 15, 1.4)
		local D, F1 = C(0x2A1410), C(0xFF7A2E); local list = { { V3(2.6, 2.3, 1.8), CF(), F1, NEON, "E" }, { V3(1.3, 0.8, 0.8), CF(0, -0.6, -0.8), C(0xFFE0B0), NEON }, { V3(0.5, 0.3, 0.2), CF(0, -0.18, -1.24), D }, { V3(1.1, 0.5, 0.7), CF(0, -1.3, -0.7), C(0x7A1410) } }
		for _, q in ipairs({ -1, 1 }) do for _, x in ipairs({ { V3(0.2, 0.56, 0.16), CF(q * 0.34, -1.08, -1.22), WHITE }, { V3(0.5, 0.3, 0.2), CF(q * 0.6, 0.35, -0.9) * ANG(0, 0, q * 0.28), LG, NEON }, { V3(0.7, 0.8, 0.3), CF(q * 0.95, 1.3, 0) * ANG(0, 0, -q * 0.2), F1, NEON }, { V3(0.4, 0.5, 0.32), CF(q * 0.95, 1.25, -0.02) * ANG(0, 0, -q * 0.2), D }, { V3(0.16, 0.6, 0.2), CF(q * 0.42, 0.85, -0.7) * ANG(0, 0, q * 0.14), D } }) do table.insert(list, x) end; for i = 0, 2 do table.insert(list, { V3(0.5, 0.14, 0.5), CF(q * 1.12, -0.43 + 0.34 * i, -0.4) * ANG(0, 0, q * 0.17), D }) end end
		table.insert(list, { V3(0.16, 0.6, 0.2), CF(0, 0.85, -0.78), D })
		local at = group(list); each(function(t) if S.bu < 0.03 then return at(FAR, 0.02) end; at(CF(0, 6.6 + 0.35 * S.bu + 0.12 * sin(t * 3), 1.8), 0.5 + 0.5 * S.bu) end) -- เงาเสือไฟผงาดเหนือหัว
		haunt(C(0xFF6A3A))
	end

	---------------- ศิษย์และครู ----------------
	local a, b = pupil(look), Bodies.build(TEACH[kind]()); if not (a and b) then f:Destroy(); return end
	a.m.Parent, b.m.Parent = f, f; S.student, S.master = a, b
	for _, x in ipairs(b.loose) do if x.b then x.b:Destroy() end end; local held = b.m:FindFirstChild("Held"); if held then held:ClearAllChildren() end
	local ut = a.m.UpperTorso; local wide, view = 1.52 * ut.Size.X / 2, 1.68 * ut.Size.X / 2 -- ลายต้องพ้นผ้าคาดเอวและต้นคอ
	local plate = Instance.new("Part"); plate.Name, plate.Size, plate.Transparency, plate.CanCollide, plate.CanTouch, plate.CanQuery, plate.Massless, plate.CastShadow = "Yant", V3(wide, wide, 0.02), 1, false, false, false, true, false
	local back = CF(0, 0.07 * ut.Size.Y / 1.6, ut.Size.Z / 2 + 0.03); plate.CFrame = ut.CFrame * back; local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = ut, plate, back, plate; plate.Parent = a.m; S.plate = plate
	S.gui = U.new("SurfaceGui", { Face = Enum.NormalId.Back, SizingMode = Enum.SurfaceGuiSizingMode.FixedSize, CanvasSize = Vector2.new(512, 512), LightInfluence = 0.25, Brightness = 1.2, ZOffset = 0.1 }, plate)
	-- จุดบนลาย (0-1) เป็นตำแหน่งในโลก: หน้า Back มองจากด้านหลัง ซ้ายของภาพ = +X ของแผ่นที่หันไป -Z
	function S.point(u, v) return plate.CFrame * V3((u - 0.5) * wide, (0.5 - v) * wide, 0.01) end
	function S.tip() return S.point(S.tipUV.X, S.tipUV.Y) end
	local hand, q = b.m.RightHand, NEEDLE[kind]
	local function rod(d, z0, z1, c, mat) local p = Instance.new("Part"); p.Shape, p.Size, p.Color, p.Material, p.CanCollide, p.CanTouch, p.CanQuery, p.Massless = Enum.PartType.Cylinder, V3(z1 - z0, d, d), c, mat or SOFT, false, false, false, true; local at = CF(0, -0.15, -(z0 + z1) / 2) * ANG(0, pi / 2, 0); p.CFrame = hand.CFrame * at; local j = Instance.new("Weld"); j.Part0, j.Part1, j.C0, j.Parent = hand, p, at, p; p.Parent = b.m end
	rod(0.13, -0.9, LONG - 0.35, q[1], Enum.Material.Wood); rod(0.07, LONG - 0.45, LONG, q[2], kind == "kong" and Enum.Material.Metal or NEON)
	local floorA, floorB = a.c.floor, b.c.floor
	local seat = O * CFrame.lookAt(V3(3.4, 0, -0.1), V3(0, 0, -0.75))
	local function apply(x, key, k) local out = P.solve(x.c, key, { grip = 0.5, legs = true }); for n, g in pairs(out) do local j = x.r.j[n]; if j then local c = x.cur[n]; c = c and c:Lerp(g, k) or g; x.cur[n] = c; j.Transform = c end end end
	function S.step(dt)
		S.t = S.t + dt; local t = S.t; S.tap = math.max(0, S.tap - dt * 7); S.shake = math.max(0, S.shake - dt * 5)
		for _, fn in ipairs(anim) do fn(t, dt) end
		-- ศิษย์
		local sit = Folk.poses.sit(t, a.c, a.m); local key = sit
		if S.up > 0.02 then key = Folk.poses.stand(t); key.body = { 0, -4, 0 }; key.right, key.left = { 1.22, 0.5 + 0.75 * S.up, -0.15 }, { -1.22, 0.5 + 0.75 * S.up, -0.15 }
		elseif S.wai > 0.02 then key = Folk.wai(sit); key.body = { 0, 24 * S.wai, 0 }
		else key.body = { 0, 3 + sin(t * 1.3), 0 } end
		apply(a, key, 1 - math.exp(-dt * 7))
		local lift = 0
		if kind == "hermit" then S.lift = (S.lift or 0) + ((S.wai > 0.02 and 0 or S.up > 0.5 and 0.35 or 1) - (S.lift or 0)) * (1 - math.exp(-dt * 2)); lift = (S.lift) * (1.15 + 0.08 * sin(t * 1.6)) elseif S.up < 0.5 then lift = 0.7 * S.bu end
		if S.close and kind ~= "hermit" then lift = 0 end
		local j = S.shake * 0.035; a.root.CFrame = O * CF(j * sin(t * 71), lift - floorA + j * sin(t * 57), 0) * ANG(0, pi, 0)
		-- ครู: มือถือเข็มชี้ไปที่ปลายลาย เสร็จแล้วพนมมือ
		b.root.CFrame = (S.close and O * CF(0, -80, 0) or seat) * CF(0, -floorB, 0)
		if S.close then return end
		local mk = Folk.poses.sit(t, b.c, b.m)
		if S.needle then
			local uw = b.m.UpperTorso; local tip = b.root.CFrame:PointToObjectSpace(S.tip()); local ul = b.root.CFrame:ToObjectSpace(uw.CFrame)
			local from = ul * V3(0.55, 0.25, -0.2); local d = (tip - from).Unit; local pull = kind == "tiger" and 0.5 or 0.16; local at = tip - d * (LONG + pull * (0.5 + 0.5 * sin(t * (kind == "tiger" and 11 or 26))))
			local l = ul:PointToObjectSpace(at) / b.c.arm; mk.right = nil; mk.r = { l.X, l.Y, l.Z }; mk.b = { math.deg(math.atan2(-d.X, -d.Z)), math.deg(math.asin(math.clamp(d.Y, -1, 1))), 0 }
			mk.left = { 0.1, l.Y - 0.05, l.Z * 0.75 }; mk.body = { 0, 8, 0 }
		elseif S.ch > 0.02 then mk = Folk.wai(mk); mk.body = { 0, 8, 0 } end
		apply(b, mk, 1 - math.exp(-dt * 14))
	end
	function S.destroy() f:Destroy() end
	-- กล้อง: ภาพกว้าง และภาพใกล้ที่ลายกินพื้นที่ 60% ของความสูงจอ
	function S.wideCam(k) local far = kind == "tiger" and math.max(S.bu, S.up) or 0; local at = O * CF(0.7 - 2.6 * (k or 0), 2.75 + 0.95 * far, 0.2); local yaw = -0.16 + 0.05 * sin(S.t * 0.3); return CFrame.lookAt((at * ANG(0, yaw, 0) * CF(0, 1.9, -11.6 - 2.8 * far)).Position, at.Position), 38 end
	function S.closeCam() local cf = plate.CFrame.Rotation * ANG(0, 0, 0); local face = -cf.LookVector; local p = O * V3(0, 0, 0); p = V3(O.X, plate.Position.Y, plate.Position.Z); if not S.still or math.abs(S.still.Y - p.Y) > 0.3 then S.still = p end; p = S.still - V3(0, view * 0.14, 0); return CFrame.lookAt(p + V3(0, 0, -view * 3.05), p), 30 end
	return S
end
return M
