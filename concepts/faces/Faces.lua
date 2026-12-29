-- หน้าตา: ตา คิ้ว จมูก ปาก ปั้นจากชิ้นเล็ก ๆ แปะบนหัวมาตรฐาน (ใช้แทนหน้ายิ้มเดิม)
-- หัวกว้าง 1.2 กลางหัว = 0,0,0 หน้าหันไป -z   k = ตัวสร้างชิ้นส่วนจาก Look, c = สีผิว/ผม
local F = {}
local rgb, sin, cos, abs, rad, deg, atan2 = Color3.fromRGB, math.sin, math.cos, math.abs, math.rad, math.deg, math.atan2
local INK, WHITE, LIP, TONGUE = rgb(30, 20, 17), rgb(255, 252, 244), rgb(96, 30, 28), rgb(206, 92, 88)
local BROWN, AMBER, BLACK = rgb(92, 52, 28), rgb(150, 92, 36), rgb(38, 26, 22)
local function fz(x) return -(0.62 ^ 2.3 - math.min(abs(x), 0.58) ^ 2.3) ^ (1 / 2.3) end
local function yaw(x) local x0 = math.min(abs(x), 0.5); return -deg(math.atan((x0 / -fz(x0)) ^ 1.3)) * (x < 0 and -1 or 1) end
-- วางหนึ่งชิ้นให้แนบผิวหน้า lift = ชั้นที่สูงขึ้นมา
local function put(k, form, x, y, w, h, rot, color, lift, d)
	if form == "C2" then return k.C("Head", x, y, fz(x) - (lift or 0), d, w, h, 0, yaw(x) + 90, 0, color) end
	k[form]("Head", x, y, fz(x) - (lift or 0), w, h, d or 0.06, 0, yaw(x), rot or 0, color) end
local function line(k, pts, t0, t1, color, lift)
	for i = 1, #pts - 1 do
		local a, b = pts[i], pts[i + 1]; local dx, dy = b[1] - a[1], b[2] - a[2]; local n = #pts - 1
		local t = t0 + (t1 - t0) * (i - 1) / math.max(n - 1, 1)
		put(k, "B", (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, math.sqrt(dx * dx + dy * dy) + t * 0.32, t, deg(atan2(dy, dx)), color, (lift or 0) + 0.012, 0.03)
		if i == 1 or i == #pts - 1 then local e = i == 1 and a or b; put(k, "C2", e[1], e[2], t, t, 0, color, (lift or 0) + 0.012, 0.03) end
	end
end
-- เส้นโค้งจาก x0 ถึง x1: y ที่ปลาย, ความนูนตรงกลาง
local function arc(x0, x1, y0, y1, bow, n) local p = {}; n = math.max(n or 6, 3) + 2; for i = 0, n do local t = i / n; p[i + 1] = { x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + bow * 4 * t * (1 - t) } end; return p end
local function both(fn) fn(-1); fn(1) end
-- ตาแบบมีตาขาว: x y กว้าง สูง เอียง(ปลายนอกขึ้น) ม่านตา ขนาดม่านตา
local function eye(k, s, x, y, w, h, tilt, iris, r, o)
	o = o or {}; local lk = o.look or 0
	put(k, "E", s * x, y, w, h, s * tilt, WHITE, 0.004)
	local ix = s * x + lk
	put(k, "E", ix, y + (o.up or 0), r, math.min(r * 1.12, h * 0.96), 0, iris, 0.018)
	put(k, "E", ix, y + (o.up or 0), r * 0.56, math.min(r * 0.62, h * 0.7), 0, INK, 0.03)
	put(k, "E", ix + 0.028, y + (o.up or 0) + h * 0.2, r * 0.34, r * 0.34, 0, WHITE, 0.046)
	local a, b = x - w * 0.54, x + w * 0.56; local ty = sin(rad(tilt)) * w * 0.55
	local p = arc(s * a, s * b, y - ty - h * 0.02, y + ty + h * 0.06, h * (o.lid or 0.5), 5)
	line(k, p, o.t or 0.05, (o.t or 0.05) * 1.15, INK, 0.03)
	if o.lash then for i = 0, o.lash - 1 do put(k, "E", s * (b + 0.02 + i * -0.035), y + ty + h * (0.12 + i * 0.16), 0.1, 0.034, s * (28 + i * 14), INK, 0.03) end end
	if o.under then line(k, arc(s * (x - w * 0.3), s * (x + w * 0.42), y - h * 0.5, y - h * 0.4, -h * 0.08, 3), 0.022, 0.022, o.under, 0.012) end
end
-- ตาเรียบง่ายแบบ Roblox: วงรีดำมีประกาย
local function dot(k, s, x, y, w, h, rot) put(k, "E", s * x, y, w, h, s * (rot or 0), INK, 0.01); put(k, "E", s * x + 0.022, y + h * 0.24, w * 0.4, h * 0.26, 0, WHITE, 0.03) end
-- คิ้ว: หัวคิ้ว ปลายคิ้ว ความโค้ง หนา
local function brow(k, s, y0, y1, bow, t, color, x0, x1) line(k, arc(s * (x0 or 0.09), s * (x1 or 0.38), y0, y1, bow, 5), t, t * 0.6, color, 0.02) end
local function nose(k, c, w, h) k.E("Head", 0, -0.035, fz(0) + 0.0, w or 0.14, h or 0.15, 0.15, 0, 0, 0, c.nose); put(k, "E", 0, -0.095, (w or 0.14) * 0.9, 0.03, 0, c.shade, 0.03) end
local function smile(k, y, w, bow, t, color) line(k, arc(-w, w, y, y, -bow, 7), t or 0.045, t or 0.045, color or LIP, 0.012) end
local function blush(k, a) both(function(s) put(k, "E", s * 0.36, -0.12, 0.17, 0.09, 0, a, -0.018) end) end

F.list = {
	{ "kind", "ใจดี", function(k, c) both(function(s) dot(k, s, 0.19, 0.08, 0.115, 0.2); brow(k, s, 0.27, 0.27, 0.05, 0.05, c.brow) end); nose(k, c, 0.12, 0.12); smile(k, -0.22, 0.2, 0.09); both(function(s) put(k, "E", s * 0.215, -0.2, 0.05, 0.05, 0, LIP, 0.01) end) end },
	{ "sharp", "คมเข้ม", function(k, c) both(function(s) eye(k, s, 0.21, 0.08, 0.23, 0.15, 9, BROWN, 0.125, { t = 0.055 }); brow(k, s, 0.2, 0.31, 0.035, 0.085, c.brow, 0.08, 0.4) end); nose(k, c, 0.15, 0.17); line(k, arc(-0.13, 0.17, -0.275, -0.235, -0.025, 6), 0.045, 0.035, LIP, 0.012); put(k, "E", 0, -0.33, 0.13, 0.025, 0, c.shade, 0.008) end },
	{ "stern", "เคร่งขรึม", function(k, c) both(function(s) eye(k, s, 0.2, 0.07, 0.21, 0.11, 2, BLACK, 0.11, { t = 0.06, lid = 0.32, under = c.shade }); brow(k, s, 0.18, 0.25, 0.02, 0.1, c.brow, 0.07, 0.39) end); nose(k, c, 0.17, 0.18); line(k, arc(-0.16, 0.16, -0.27, -0.27, 0.02, 5), 0.05, 0.05, LIP, 0.012); both(function(s) line(k, arc(s * 0.13, s * 0.2, -0.11, -0.2, 0.004, 2), 0.022, 0.018, c.shade, 0.006) end) end },
	{ "cheer", "ร่าเริง", function(k, c) both(function(s) eye(k, s, 0.21, 0.09, 0.22, 0.24, 0, AMBER, 0.165, { t = 0.05 }); brow(k, s, 0.32, 0.31, 0.06, 0.055, c.brow) end); nose(k, c, 0.11, 0.11); put(k, "E", 0, -0.27, 0.36, 0.22, 0, LIP, 0.004); put(k, "E", 0, -0.335, 0.2, 0.09, 0, TONGUE, 0.02); put(k, "B", 0, -0.205, 0.27, 0.06, 0, WHITE, 0.012, 0.05); blush(k, c.blush) end },
	{ "calm", "สุขุม ตาชั้นเดียว", function(k, c) both(function(s) put(k, "E", s * 0.21, 0.062, 0.2, 0.07, s * 4, WHITE, 0.002); put(k, "E", s * 0.205, 0.065, 0.1, 0.085, 0, INK, 0.014); line(k, arc(s * 0.09, s * 0.33, 0.06, 0.1, 0.035, 5), 0.045, 0.035, INK, 0.026); brow(k, s, 0.225, 0.255, 0.03, 0.05, c.brow, 0.1, 0.36) end); nose(k, c, 0.13, 0.14); smile(k, -0.25, 0.1, 0.018, 0.04) end },
	{ "sly", "เจ้าเล่ห์", function(k, c) both(function(s) eye(k, s, 0.21, 0.07, 0.22, 0.13, 7, AMBER, 0.12, { t = 0.055, lid = 0.3, look = 0.03 }); brow(k, s, s > 0 and 0.27 or 0.19, s > 0 and 0.34 or 0.23, s > 0 and 0.06 or 0.02, 0.07, c.brow) end); nose(k, c, 0.13, 0.14); line(k, { { -0.12, -0.27 }, { -0.04, -0.285 }, { 0.05, -0.28 }, { 0.13, -0.245 }, { 0.2, -0.19 } }, 0.045, 0.04, LIP, 0.012) end },
	{ "scar", "นักรบแผลเป็น", function(k, c) both(function(s) eye(k, s, 0.21, 0.07, 0.22, 0.13, 8, s > 0 and rgb(176, 184, 190) or BROWN, 0.12, { t = 0.06, lid = 0.36, under = c.shade }); brow(k, s, 0.17, 0.3, 0.02, 0.095, c.brow, 0.08, 0.4) end); nose(k, c, 0.16, 0.18); line(k, { { 0.27, 0.42 }, { 0.245, 0.28 }, { 0.225, 0.14 }, { 0.235, 0 }, { 0.27, -0.16 } }, 0.036, 0.026, c.scar, 0.036); for i = 0, 2 do put(k, "E", 0.25 - i * 0.012 * (i > 1 and -1 or 1), 0.33 - i * 0.2, 0.1, 0.022, 12, c.scar, 0.05, 0.03) end; line(k, arc(-0.16, 0.16, -0.27, -0.255, 0.03, 5), 0.05, 0.045, LIP, 0.012) end },
	{ "fierce", "ดุดัน", function(k, c) both(function(s) eye(k, s, 0.21, 0.08, 0.24, 0.18, 12, rgb(120, 36, 24), 0.105, { t = 0.065, lid = 0.32 }); brow(k, s, 0.15, 0.34, 0.03, 0.12, c.brow, 0.06, 0.42) end); both(function(s) line(k, arc(s * 0.03, s * 0.045, 0.16, 0.27, 0, 2), 0.026, 0.02, c.shade, 0.012) end); nose(k, c, 0.18, 0.17); put(k, "B", 0, -0.27, 0.34, 0.12, 0, LIP, 0.0, 0.05); for i = -2, 2 do put(k, "B", i * 0.063, -0.245, 0.054, 0.055, 0, WHITE, 0.014, 0.05); put(k, "B", i * 0.063, -0.3, 0.054, 0.045, 0, WHITE, 0.014, 0.05) end end },
	{ "sleepy", "ง่วงนอน", function(k, c) both(function(s) eye(k, s, 0.2, 0.05, 0.21, 0.16, -4, BROWN, 0.12, { t = 0.001, up = -0.02 }); put(k, "E", s * 0.2, 0.115, 0.27, 0.12, s * -5, "skin", 0.03, 0.05); line(k, arc(s * 0.08, s * 0.32, 0.066, 0.05, 0, 4), 0.05, 0.05, INK, 0.05); put(k, "E", s * 0.2, -0.055, 0.19, 0.035, 0, c.shade, 0.004); brow(k, s, 0.27, 0.24, 0.03, 0.055, c.brow) end); nose(k, c, 0.13, 0.13); put(k, "E", 0.03, -0.26, 0.1, 0.085, 0, LIP, 0.006) end },
	{ "elder", "ผู้เฒ่ายิ้มแย้ม", function(k, c) both(function(s) line(k, arc(s * 0.09, s * 0.32, 0.03, 0.03, 0.075, 6), 0.05, 0.045, INK, 0.018); for i = 0, 3 do put(k, "E", s * (0.12 + i * 0.075), 0.235 - i * 0.012 + (i == 1 and 0.015 or 0), 0.13, 0.085, s * (14 - i * 14), c.brow, 0.03, 0.12) end; for i = 0, 1 do line(k, arc(s * 0.39, s * 0.47, 0.06 - i * 0.05, 0.09 - i * 0.09, 0, 2), 0.022, 0.014, c.shade, 0.008) end; line(k, arc(s * 0.12, s * 0.23, -0.1, -0.24, 0.02, 3), 0.024, 0.02, c.shade, 0.008) end); for i = 0, 1 do line(k, arc(-0.2, 0.2, 0.36 + i * 0.07, 0.36 + i * 0.07, 0.015, 5), 0.02, 0.02, c.shade, 0.004) end; nose(k, c, 0.18, 0.17); smile(k, -0.24, 0.17, 0.07) end },
	{ "betel", "ฟันดำกินหมาก", function(k, c) both(function(s) dot(k, s, 0.19, 0.08, 0.12, 0.17); line(k, arc(s * 0.11, s * 0.28, 0.15, 0.15, 0.04, 4), 0.035, 0.03, INK, 0.02); brow(k, s, 0.265, 0.25, 0.05, 0.06, c.brow) end); nose(k, c, 0.17, 0.15); put(k, "E", 0, -0.26, 0.38, 0.19, 0, rgb(168, 40, 34), 0.004); put(k, "E", 0, -0.255, 0.3, 0.12, 0, rgb(128, 34, 30), 0.018); for i = -2, 2 do put(k, "B", i * 0.05, -0.232, 0.044, 0.06, 0, rgb(22, 16, 18), 0.03, 0.05) end end },
	{ "sweet", "หน้าหวาน", function(k, c) both(function(s) eye(k, s, 0.215, 0.07, 0.22, 0.25, 5, rgb(110, 62, 34), 0.175, { t = 0.055, lash = 2 }); brow(k, s, 0.28, 0.29, 0.045, 0.036, c.brow, 0.11, 0.36) end); nose(k, c, 0.09, 0.09); put(k, "E", 0, -0.245, 0.15, 0.05, 0, rgb(198, 72, 78), 0.008); put(k, "E", 0, -0.27, 0.11, 0.05, 0, rgb(214, 96, 98), 0.012); blush(k, c.blush) end },
}
F.byId = {}; for _, v in ipairs(F.list) do F.byId[v[1]] = v end
function F.colors(look)
	local s = Color3.fromHex(look.skin); local h = Color3.fromHex(look.hairC)
	return { shade = s:Lerp(Color3.fromRGB(70, 28, 16), 0.42), nose = s:Lerp(Color3.fromRGB(120, 54, 30), 0.12), blush = s:Lerp(Color3.fromRGB(236, 96, 88), 0.4), scar = s:Lerp(Color3.fromRGB(226, 128, 116), 0.72), brow = h:Lerp(Color3.fromRGB(26, 18, 15), 0.25) }
end
function F.wear(model, look, id, Look)
	local face = model.LookParts:FindFirstChild("Face"); local d = face and face:FindFirstChild("Smile"); if d then d.Transparency = 1 end
	local c = F.colors(look); Look.extra(model, look, function(k) F.byId[id][3](k, c) end)
end
return F
