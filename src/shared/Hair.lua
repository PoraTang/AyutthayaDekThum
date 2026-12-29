-- ทรงผมโบราณชุดใหม่ 12 ทรง (แบบอยู่ใน concepts/hair/hair.py)  Wardrobe.lua ส่งคำสั่งวางเส้นผมมาให้ใน H
-- รหัสทรงผมที่ลงเกมแล้วห้ามเปลี่ยน เพราะบันทึกอยู่กับผู้เล่น
local rgb, rad, sin, cos, pi, abs = Color3.fromRGB, math.rad, math.sin, math.cos, math.pi, math.abs
local V3, CF, ANG = Vector3.new, CFrame.new, CFrame.Angles
return function(H)
	local CAP, TOP, cap, shaved, surf, lock, lay, mix, hi, fan, gather, comb, bun, hang = H.CAP, H.TOP, H.cap, H.shaved, H.surf, H.lock, H.lay, H.mix, H.hi, H.fan, H.gather, H.comb, H.bun, H.hang
	local GOLD, RED = rgb(226, 176, 74), rgb(176, 48, 40)
	local WING = { 0.64, 0.4, 0.64, 0, 0.32, 0.03, 3.2 }
	-- ก้อนผมทรงเดียวกับหัว
	local function mass(k, c, tone) k.shell("Head", { c[1] / 0.6, c[2] / 0.6, c[3] / 0.6 }, tone or 1, { c[4], c[5], c[6] }) end
	local function E(k, x, y, z, a, b, c, tone, rx, ry, rz) k.E("Head", x, y, z, a, b, c, rx or 0, ry or 0, rz or 0, tone or 1) end
	local function turned(k, p, a, b, c, x, y, z, tone) local rx, ry, rz = CFrame.fromMatrix(Vector3.zero, x, y, z):ToEulerAnglesXYZ(); k.E("Head", p.X, p.Y, p.Z, a, b, c, math.deg(rx), math.deg(ry), math.deg(rz), tone) end
	-- ห่วงรัดผม
	local function ring(k, x, y, z, r, th, tone, tilt, n)
		n = n or 18; local at = CF(x, y, z) * ANG(rad(tilt or 0), 0, 0)
		local function p(i) local a = i * 2 * pi / n; return at * V3(r * sin(a), 0, r * cos(a)) end
		for i = 0, n - 1 do lock(k, p(i), p(i + 1), at.UpVector, th, th, tone, 1.5) end
	end
	-- เส้นโค้งผ่านทุกจุด
	local function curve(P, n)
		local q = {}; for i, v in ipairs(P) do q[i + 1] = typeof(v) == "Vector3" and v or V3(v[1], v[2], v[3]) end
		q[1] = q[2] * 2 - q[3]; q[#q + 1] = q[#q] * 2 - q[#q - 1]
		local o = {}
		for i = 0, n - 1 do
			local u = i / (n - 1) * (#q - 3); local j = math.min(math.floor(u), #q - 4); local t = u - j
			local a, b, c, d = q[j + 1], q[j + 2], q[j + 3], q[j + 4]
			o[i + 1] = (b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ^ 3) * 0.5
		end
		return o
	end
	-- เปีย: ปอยสลับซ้ายขวาไปตามเส้น
	local function braid(k, P, n, w, nor, tie, taper)
		local Q = curve(P, n); local c38, s38 = cos(rad(38)), sin(rad(38))
		for i, p in ipairs(Q) do
			local y = (Q[math.min(i + 1, n)] - Q[math.max(i - 1, 1)]).Unit; local x = y:Cross(nor(p)).Unit
			local s = i % 2 == 0 and 1 or -1; local f = w * (1 - (taper or 0.35) * (i - 1) / n)
			local d = y * c38 + x * s * s38; local e = d:Cross(nor(p)).Unit
			turned(k, p + x * s * f * 0.2, f * 0.72, f * 1.12, f * 0.78, e, d, e:Cross(d), (i - 1) % 2 + 1)
		end
		if tie then local p = Q[n]; E(k, p.X, p.Y, p.Z, w * 0.62, w * 0.42, w * 0.62, tie); E(k, p.X, p.Y - w * 0.62, p.Z, w * 0.5, w * 1.05, w * 0.5) end
		return Q
	end
	local function flower(k, x, y, z, r, petal, heart, n, nx, ny, nz)
		local w, at = V3(nx, ny, nz).Unit, V3(x, y, z); local u = w:Cross(Vector3.yAxis).Unit; local v = u:Cross(w)
		for i = 0, n - 1 do local a = i * 2 * pi / n; local d = u * cos(a) + v * sin(a); lock(k, at + d * r * 0.15, at + d * r, w, r * 0.72, r * 0.26, petal, 1.1) end
		local m = at + w * r * 0.12; E(k, m.X, m.Y, m.Z, r * 0.42, r * 0.42, r * 0.42, heart)
	end
	local function sweep(k, s, x0, rows, y1, c, u0, u1, w)
		for i = 0, rows - 1 do local z = -0.86 + i * 1.7 / (rows - 1); lay(k, c or CAP, function(t) return { mix(x0, s, t), mix(1, y1, t * t), z + t * 0.12 } end, 3, w or 0.36, 0.12, hi(i), u0 or 0, u1 or 0) end
	end
	local function curtain(k, wave, low, c)
		mass(k, c); local n = wave > 0 and 6 or 4
		for i = 0, 8 do local x = i / 8 * 2 - 1; lay(k, c, function(t) return { x * 0.95 + sin(t * 9 + i) * wave, mix(0.75, low, t), abs(x) > 0.9 and 0.55 or 1 } end, n, 0.24, 0.12, hi(i)) end
		for s = -1, 1, 2 do for i = 0, 1 do lay(k, c, function(t) return { s, mix(0.8, low, t), (i == 0 and 0.15 or -0.6) + sin(t * 9 + i * 2) * wave } end, n, 0.26, 0.12, i + 1) end end
	end
	local function fringe(k, s, x1, u0, u1) for i = 0, 1 do lay(k, WING, function(t) return { s * mix(0.05 + i * 0.05, x1 - i * 0.1, t), 1, mix(-0.5 - i * 0.2, -1, t) } end, 3, 0.22, 0.13, i + 1, u0, u1) end end

	return {
		{ "wing", "ผมปีก", function(k)
			shaved(k); mass(k, TOP)
			for s = -1, 1, 2 do sweep(k, s, 0.03 * s, 6, 0.18, WING, 0, 0.15, 0.3); fringe(k, s, 0.92, 0.02, 0.13) end
			for i = 0, 4 do lay(k, WING, function(t) return { (i - 2) * 0.42, mix(1, 0.1, t * t), 1 } end, 2, 0.3, 0.12, hi(i), 0, 0.1) end
		end, "short" },
		{ "mahathigh", "มหาดไทยยอดสูง", function(k) shaved(k); local c = { 0.52, 0.5, 0.57, 0, 0.44, 0.06, 2.8 }; mass(k, c); comb(k, c, 7, 0.85, 18, 168, 5, 0.15, 0.15, 0.05) end, "short" },
		{ "redband", "นักรบคาดผ้าแดง", function(k)
			cap(k); comb(k, CAP, 9, 0.86, 48, 190, 5, 0.7, 0.13, 0.03); mass(k, { 0.69, 0.1, 0.69, 0, 0.3, 0.055 }, RED); E(k, 0, 0.3, 0.79, 0.26, 0.22, 0.2, RED)
			for s = -1, 1, 2 do lock(k, V3(s * 0.05, 0.28, 0.8), V3(s * 0.34, -0.42, 1), Vector3.zAxis, 0.17, 0.05, RED, 1.2); lay(k, CAP, function(t) return { s * mix(0.35, 0.86, t), mix(0.95, -0.05, t), -1 } end, 3, 0.15, 0.12, 2, 0.05, 0.1) end
			ring(k, 0, 0.52, 0.74, 0.13, 0.09, GOLD, 70, 12); hang(k, { { 0, 0.52, 0.74 }, { 0, 0.58, 0.98 }, { 0.02, 0.3, 1.16 }, { 0.03, -0.05, 1.18 } }, 0.2, 5); k.B("Head", 0, 0.3, -0.66, 0.2, 0.2, 0.1, 0, 0, 45, GOLD)
		end, "bun" },
		{ "hermit", "มวยฤๅษี", function(k)
			cap(k); gather(k, 14, 1, 0.02); ring(k, 0, 0.76, 0.09, 0.25, 0.11, GOLD, 0, 16)
			for i = 0, 4 do local r = 0.33 - i * 0.05; ring(k, 0, 0.9 + i * 0.17, 0.09, r * 0.62, r * 0.72, i % 2 + 1, i % 2 == 0 and 6 or -6, 12); E(k, 0, 0.9 + i * 0.17, 0.09, r * 1.4, 0.2, r * 1.4) end
			E(k, 0, 1.72, 0.09, 0.17, 0.3, 0.17, 2); k.B("Head", 0, 1.06, 0.09, 1, 0.07, 0.07, 0, 24, 10, GOLD)
			for q = -1, 1, 2 do E(k, q * 0.5 * cos(rad(24)), 1.06 + q * 0.09, 0.09 - q * 0.5 * sin(rad(24)), 0.13, 0.13, 0.13, GOLD) end
		end, "bun" },
		{ "sidebang", "หน้าม้าปัดข้าง", function(k)
			cap(k); sweep(k, 1, -0.25, 5, 0.25, CAP, 0.05, 0.05); sweep(k, -1, -0.3, 5, 0.25, CAP, 0.05, 0.05)
			for i = 0, 5 do local x = -0.8 + i * 0.32; lay(k, CAP, function(t) return { mix(x * 0.75 - 0.22, x + 0.14, t), mix(1, 0.2 + 0.05 * i, t), mix(-0.5, -1, math.min(1, t * 1.7)) } end, 4, 0.33, 0.15, hi(i), 0.08, 0.06) end
			for i = 0, 4 do lay(k, CAP, function(t) return { (i - 2) * 0.42, mix(0.9, -0.7, t), 1 } end, 3, 0.3, 0.13, hi(i), 0.03, 0.03) end
		end, "short" },
		{ "warlord", "ขุนศึกผมยาว", function(k)
			cap(k); curtain(k, 0.1, -0.8, H.BACK); gather(k, 11, 0.95, 0.6, true); ring(k, 0, 0.66, 0.5, 0.15, 0.1, GOLD, 40, 12)
			hang(k, { { 0, 0.66, 0.5 }, { 0, 0.98, 0.72 }, { 0, 0.82, 1.02 }, { 0, 0.3, 1.16 }, { 0, -0.1, 1.1 } }, 0.24, 6)
			for s = -1, 1, 2 do lay(k, CAP, function(t) return { s * mix(0.3, 1, t ^ 0.6), mix(1, -0.75, t * t), -1 + 0.25 * t } end, 5, 0.2, 0.14, 2, 0.06, 0.1); lay(k, CAP, function(t) return { s, mix(0.5, -1, t), -0.62 + sin(t * 7) * 0.1 } end, 4, 0.24, 0.13, 1, 0.05, 0.06) end
		end, "long" },
		{ "garland", "โซงโขดง", function(k)
			cap(k); gather(k, 16, 1, 0.35)
			for i = 0, 17 do local a = i * pi / 9; E(k, 0.29 * sin(a), 0.72 - 0.1 * cos(a), 0.3 + 0.27 * cos(a), 0.13, 0.13, 0.13, i % 4 ~= 0 and rgb(255, 246, 230) or rgb(242, 182, 50)) end
			ring(k, 0, 0.82, 0.33, 0.2, 0.1, GOLD, 20, 14); bun(k, 0, 1.08, 0.4, 0.3); k.B("Head", 0, 1.1, 0.4, 1, 0.06, 0.06, 0, 16, -12, GOLD); flower(k, -0.52, 1.23, 0.27, 0.15, GOLD, RED, 6, -1, 0.2, -0.6)
			for i = 0, 2 do E(k, -0.56, 1.05 - i * 0.1, 0.24, 0.06, 0.08, 0.06, GOLD) end
			for s = -1, 1, 2 do lay(k, CAP, function(t) return { s, mix(0.4, -0.55, t), -0.72 } end, 2, 0.1, 0.08, 2, 0.01, 0.04) end
		end, "bun" },
		{ "winglong", "ปีกประบ่า", function(k)
			cap(k); curtain(k, 0, -0.95, { 0.7, 0.74, 0.4, 0, -0.2, 0.4, 3.4 })
			for s = -1, 1, 2 do sweep(k, s, 0.03 * s, 6, 0.3, WING, 0.06, 0.19, 0.3); fringe(k, s, 0.95, 0.06, 0.16); for i = 0, 2 do lay(k, CAP, function(t) return { s, mix(0.2, -1.3, t), -0.62 + i * 0.3 } end, 3, 0.24, 0.12, i % 2 + 1, 0.03, 0.06) end end
			flower(k, -0.8, 0.14, -0.42, 0.2, rgb(240, 86, 122), rgb(242, 182, 50), 6, -1, 0.1, -0.55); flower(k, -0.82, -0.08, -0.26, 0.13, rgb(255, 243, 220), rgb(242, 182, 50), 5, -1, 0, -0.4)
		end, "long" },
		{ "champa", "มวยข้างจำปา", function(k)
			cap(k); sweep(k, 1, -0.4, 5, -0.1); sweep(k, -1, -0.44, 5, -0.1); lay(k, CAP, function(t) return { mix(-0.4, 1, t), mix(1, 0.35, t), -1 } end, 4, 0.34, 0.16, 2, 0.03, 0.06); lay(k, CAP, function(t) return { mix(-0.4, -1, t), mix(1, 0.4, t), -1 } end, 3, 0.28, 0.14, 1, 0.03, 0.05)
			for i = 0, 3 do lay(k, CAP, function(t) return { mix(1, -0.5, t), mix(0.5 - i * 0.3, -0.35, t), 1 } end, 4, 0.28, 0.12, hi(i), 0.02, 0.02) end
			bun(k, -0.58, -0.22, 0.58, 0.34, true); ring(k, -0.52, -0.16, 0.5, 0.3, 0.08, GOLD, 80, 16)
			for _, f in ipairs({ { -0.84, 0.1, 0.12, 0.19 }, { -0.92, -0.14, 0.26, 0.16 }, { -0.8, 0.3, -0.04, 0.14 } }) do flower(k, f[1], f[2], f[3], f[4], rgb(255, 200, 58), rgb(232, 138, 30), 6, -1, 0.2, -0.6) end
		end, "bun" },
		{ "twinbraid", "เปียคู่", function(k)
			cap(k)
			for s = -1, 1, 2 do
				sweep(k, s, 0.02 * s, 5, -0.2); lay(k, CAP, function(t) return { s * mix(0.04, 0.98, t ^ 0.7), mix(1, 0.1, t * t), -1 } end, 4, 0.24, 0.13, 2, 0.04, 0.06)
				for i = 0, 2 do lay(k, CAP, function(t) return { s * mix(0.05, 1, t), mix(0.7 - i * 0.4, -0.45, t), 1 } end, 3, 0.3, 0.12, i % 2 + 1, 0.02) end
				braid(k, { { s * 0.66, -0.12, 0.22 }, { s * 0.84, -0.46, 0.08 }, { s * 0.8, -0.82, -0.42 }, { s * 0.64, -1.25, -0.66 }, { s * 0.6, -1.72, -0.68 } }, 15, 0.3, function() return V3(s * 0.6, 0.1, -1) end, RED); ring(k, s * 0.7, -0.18, 0.2, 0.13, 0.08, RED, 0, 12)
			end
		end, "bun" },
		{ "crownbraid", "เปียมงกุฎ", function(k)
			cap(k); for s = -1, 1, 2 do sweep(k, s, 0.02 * s, 5, -0.1); lay(k, CAP, function(t) return { s * 0.98, mix(0.3, -0.75, t), -0.75 } end, 3, 0.11, 0.09, 2, 0.02, 0.06) end
			for i = 0, 6 do lay(k, CAP, function(t) return { (i - 3) * 0.3 * (1 - t * 0.6), mix(0.8, -0.4, t), 1 } end, 3, 0.28, 0.12, hi(i), 0.02) end
			bun(k, 0, -0.22, 0.78, 0.25, true)
			local P = {}; for i = 0, 14 do local a = i * 2 * pi / 14; P[i + 1] = surf({ 0.68, 0.5, 0.68, 0, 0.2, 0.07, 3.2 }, { sin(a), 0.62 + 0.22 * cos(a), -cos(a) }) end
			braid(k, P, 34, 0.29, function(p) return V3(p.X, 0.55, p.Z - 0.07) end, nil, 0)
			for q = -75, 75, 30 do local a = rad(q); local p = surf({ 0.77, 0.58, 0.77, 0, 0.2, 0.07, 3 }, { sin(a), 0.64 + 0.2 * cos(a), -cos(a) }); E(k, p.X, p.Y, p.Z, 0.12, 0.12, 0.12, GOLD) end
		end, "bun" },
		{ "goldbraid", "เปียข้างรัดทอง", function(k)
			cap(k); sweep(k, 1, -0.45, 5, -0.25); sweep(k, -1, -0.5, 5, -0.1); lay(k, CAP, function(t) return { mix(-0.45, 1, t), mix(1, 0.2, t * t), -1 } end, 4, 0.36, 0.16, 2, 0.04, 0.07); lay(k, CAP, function(t) return { mix(-0.45, -1, t), mix(1, 0.4, t), -1 } end, 3, 0.26, 0.14, 1, 0.03, 0.05)
			for i = 0, 3 do lay(k, CAP, function(t) return { mix(-1, 0.9, t), mix(0.6 - i * 0.3, -0.5, t), 1 } end, 4, 0.3, 0.13, hi(i), 0.02, 0.03) end
			local Q = braid(k, { { 0.55, -0.2, 0.55 }, { 0.86, -0.42, 0.3 }, { 0.86, -0.72, -0.3 }, { 0.62, -1.1, -0.7 }, { 0.52, -1.65, -0.74 }, { 0.5, -2.15, -0.7 } }, 22, 0.38, function() return V3(0.5, 0.1, -1) end, GOLD, 0.4)
			for j, i in ipairs({ 8, 12, 16 }) do ring(k, Q[i].X, Q[i].Y, Q[i].Z, 0.18 - 0.01 * j, 0.075, GOLD, 0, 12) end
			E(k, 0.8, 0.3, -0.3, 0.08, 0.22, 0.36, GOLD, 0, 0, -8); E(k, 0.85, 0.3, -0.3, 0.08, 0.12, 0.14, RED)
		end, "bun" },
	}
end
