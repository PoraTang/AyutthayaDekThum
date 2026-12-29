-- หุ่นบอส: บอกแค่ตำแหน่งมือและเท้า แล้วคำนวณข้อศอกกับเข่าเอง (หน่วยเดียวกับภาพที่ออกแบบ)
-- ความลื่นมาจาก 1) ทุกส่วนวิ่งตามท่าด้วยสปริง หนักเบาไม่เท่ากัน  2) อกกับสะโพกบิดแยกกัน  3) เท้าเหยียบพื้นจริงตอนเดิน  4) ผ้าคลุม 4 ท่อนพลิ้วตามแรง
local Rig = {}; Rig.__index = Rig
local V, rad = Vector3.new, math.rad
local sin, cos, pi = math.sin, math.cos, math.pi
-- ท่ายืนซุ่มแบบเสือ: ย่อต่ำ เอียงตัว ขวานขวาจ่อหน้า ขวานซ้ายลากหลัง
Rig.BOSS = { R = V(2.35, 2.3, -1.6), L = V(-2.8, 2.2, .55), fr = V(1.25, 0, -.95), fl = V(-1.25, 0, 1.0), pr = V(-52, 0, -26), pl = V(108, 0, 20), lean = V(-15, 16, 0), hip = V(0, 6, 0), head = V(4, 0, 0), y = V(0, -.18, 0) }
Rig.CAT = { fR = V(1.176, .45, -3), fL = V(-1.176, .45, -1.4), bR = V(1.12, .45, 2.9), bL = V(-1.12, .45, 1.5), lean = V(), rump = V(), head = V(), tail = V(), y = V() }
-- ความเร็วสปริง และการหน่วง: อกนำ แขนตาม ขวานหนักตามทีหลัง หัวตามสุดท้าย
local SP = { lean = { 30, .58 }, hip = { 32, .62 }, y = { 26, .5 }, R = { 27, .6 }, L = { 27, .6 }, pr = { 19, .46 }, pl = { 19, .46 }, head = { 15, .5 }, rump = { 20, .45 }, tail = { 9, .32 }, fR = { 42, .85 }, fL = { 38, .85 }, bR = { 42, .85 }, bL = { 38, .85 } }
function Rig.new(name, scale, base, tint)
	local s = setmetatable({ k = scale, base = base, cur = table.clone(base), out = table.clone(base), sv = {}, root = CFrame.new(), g = {}, cat = name == "Cat", name = name, ph = 0, t = math.random() * 9, hidden = false, glow = {}, loco = false, m = 0, run = 0, vel = V(), yaw = 0, cape = { 12, 12, 12, 12 }, cv = { 0, 0, 0, 0 }, lk = V(), trails = {} }, Rig)
	for k in base do s.sv[k] = V() end
	s.model = Instance.new("Model"); s.model.Name = name
	for _, f in game.ReplicatedStorage.Rigs[name]:GetChildren() do
		local r = Instance.new("Part"); r.Name = f.Name; r.Size = V(.2, .2, .2); r.Transparency = 1; r.Anchored = true; r.CanCollide = false; r.CanQuery = false; r.CanTouch = false; r.CFrame = CFrame.new(0, -500, 0); r.Parent = s.model; s.g[f.Name] = r
		for _, o in f:GetChildren() do
			local p = o:Clone(); p.Anchored = false; p.Massless = true
			if tint then p.Color = tint:Lerp(p.Color, .12); p.Material = Enum.Material.SmoothPlastic; if o.Material == Enum.Material.Neon then p.Color = Color3.fromRGB(120, 50, 190); p.Material = Enum.Material.Neon end
			elseif p.Material == Enum.Material.Neon then p.Color = Color3.fromRGB(212, 122, 20); table.insert(s.glow, p) end
			p.CFrame = r.CFrame * o.CFrame; local w = Instance.new("Weld"); w.Part0 = r; w.Part1 = p; w.C0 = o.CFrame; w.Parent = p; p.Parent = r
		end
	end
	if not s.cat then
		local a = s.g.axR; local b = a:Clone(); b.Name = "axL"
		for _, p in b:GetChildren() do p.Weld.Part0 = b; p.Weld.Part1 = p end
		b.Parent = s.model; s.g.axL = b
		for _, n in { "R", "L" } do -- ริ้วแสงตามใบขวานจริง
			local g = s.g["ax" .. n]; local function at(y) local x = Instance.new("Attachment"); x.Position = V(0, y * scale, 0); x.Parent = g; return x end
			local ts = {}; for _, y in { 2.0, 2.75, 3.5 } do local t = Instance.new("Trail"); t.Attachment0 = at(y); t.Attachment1 = at(y + .26); t.Lifetime = .26; t.LightEmission = .9; t.LightInfluence = 0; t.FaceCamera = false; t.MinLength = .05
			local c = tint and Color3.fromRGB(150, 80, 230) or Color3.fromRGB(255, 176, 50); t.Color = ColorSequence.new(c); t.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(.6, .35), NumberSequenceKeypoint.new(1, 1) }); t.Enabled = false; t.Parent = g; table.insert(ts, t) end; s.trails[n] = ts -- รอยเล็บ 3 เส้น
		end
	end
	return s
end
function Rig:trail(on, which) for n, ts in self.trails do if not which or which:find(n) then for _, t in ts do t.Enabled = on end end end end
-- ควงขวานในมือ
function Rig:twirl(n, d, turns) self.tw = self.tw or {}; self.tw[n] = { 0, d, turns or 1 } end
local function ik(a, h, l1, l2, hint)
	local d = h - a; local L = d.Magnitude; if L > (l1 + l2) * .998 then d = d * ((l1 + l2) * .998 / L); h = a + d; L = (l1 + l2) * .998 end
	local u = d / L; local k = (l1 * l1 - l2 * l2 + L * L) / (2 * L); local n = hint - u * hint:Dot(u); n = n.Unit
	return a + u * k + n * math.sqrt(math.max(l1 * l1 - k * k, 0)), h, (h - a):Cross(hint)
end
local function fr(o, d, N) local y = d.Unit; local x = (N - y * N:Dot(y)).Unit; return CFrame.fromMatrix(o, x, y, x:Cross(y)) end
local function ang(v) return CFrame.fromEulerAnglesYXZ(rad(v.X), rad(v.Y), rad(v.Z)) end
local function lerp(a, b, t) return a + (b - a) * t end
Rig.ang = ang
function Rig:put(name, cf) local k = self.k; if self.g[name] then self.g[name].CFrame = self.root * (CFrame.new(cf.Position * k) * cf.Rotation) end end
-- ไปท่าใหม่ในเวลา d วินาที  ส่วนที่ไม่ได้บอก = กลับท่ายืน (keep = คงไว้)
function Rig:to(p, d, ease, keep)
	local b = {}; for k, v in self.base do b[k] = p[k] or (keep and self.cur[k]) or v end
	self.from = table.clone(self.cur); self.goal = b; self.t0 = 0; self.dur = math.max(d or .2, .01); self.ease = ease or "io"
end
-- แรงกระแทก: ดันส่วนนั้นแล้วสปริงดึงกลับเอง
function Rig:kick(k, v) if self.sv[k] then self.sv[k] += v end end
local E = { io = function(t) return t * t * (3 - 2 * t) end, i = function(t) return t * t * t end, o = function(t) return 1 - (1 - t) ^ 3 end, back = function(t) return 1 - (1 - t) ^ 2.4 end }
Rig.E = E
-- มือเหวี่ยงเป็นวงโค้งรอบหัวไหล่ ไม่ตัดตรงผ่านลำตัว
local function swingArm(q, a, b, t)
	local A = V(q * 1.84, 3.55, 0); local u, v = a - A, b - A; local lu, lv = u.Magnitude, v.Magnitude; if lu < .05 or lv < .05 then return a:Lerp(b, t) end
	u /= lu; v /= lv; local w = (1 - u:Dot(v)) / 2; if w < .02 then return a:Lerp(b, t) end
	local mid = u + v + V(q * .7, .75, -.45) * w * 1.5; mid = mid.Magnitude > .01 and mid.Unit or V(0, 1, 0)
	local d = u:Lerp(mid, t):Lerp(mid:Lerp(v, t), t); if d.Magnitude < .01 then return a:Lerp(b, t) end
	return A + d.Unit * lerp(lu, lv, t)
end
function Rig:pose(dt)
	if self.goal then
		self.t0 += dt; local a = math.min(self.t0 / self.dur, 1); local e = E[self.ease](a)
		for k, v in self.goal do
			local f = self.from[k]
			if k == "R" or k == "L" then self.cur[k] = swingArm(k == "R" and 1 or -1, f, v, e)
			elseif k == "fr" or k == "fl" then local d = (V(v.X, 0, v.Z) - V(f.X, 0, f.Z)).Magnitude; self.cur[k] = f:Lerp(v, e) + V(0, d > .25 and sin(pi * e) * math.min(.5, d * .3) or 0, 0) -- ก้าว ไม่ใช่ไถล
			else self.cur[k] = f:Lerp(v, e) end
		end
		if a >= 1 then self.held = self.goal; self.src = self.from; self.goal = nil; self.th = 0 end
	elseif self.held and self.th < 1.5 then -- ค้างท่าแบบยังไหลต่อช้าๆ ไม่หยุดกึก
		self.th += dt; local c = .055 * (1 - math.exp(-self.th * 2.4)); for _, k in { "lean", "hip", "R", "L", "pr", "pl", "head", "rump" } do if self.held[k] then local d = self.held[k] - self.src[k]; if d.Magnitude > 25 then d = d.Unit * 25 end; self.cur[k] = self.held[k] + d * c end end
	end
	local n = math.max(1, math.ceil(dt * 120)); local h = dt / n
	for k, v in self.cur do
		local p = SP[k]
		if p then local w, z = p[1], p[2]; local x, u = self.out[k], self.sv[k]; for _ = 1, n do u += ((v - x) * w * w - u * 2 * z * w) * h; x += u * h end; self.out[k] = x; self.sv[k] = u
		else self.out[k] = v end
	end
end
-- เท้าหนึ่งข้างในรอบเดิน: คืน (ระยะหน้า-หลัง -1..1, ความสูง, มุมเท้า)
local function foot(p, sf, lift)
	if p < sf then local u = p / sf; local pitch = u < .16 and 20 * (1 - u / .16) or u > .68 and -38 * ((u - .68) / .32) ^ 1.5 or 0; return 1 - 2 * u, pitch < 0 and -pitch * .008 or 0, pitch end
	local u = (p - sf) / (1 - sf); local e = u * u * (3 - 2 * u); return -1 + 2 * e, lift * sin(pi * u ^ .8) + .3 * (1 - u) ^ 3, -38 + 58 * e
end
-- ย่างสามขุม: ยกเข่าสูง ค้าง แล้ววาง
local function footDance(p) if p < .46 then return 1 - 2 * p / .46, 0, 0 end; local u = (p - .46) / .54; local e = u < .3 and 0 or (u - .3) / .7; e = e * e * (3 - 2 * e); return -1 + 2 * e, math.clamp(sin(pi * u) * 1.7, 0, 1) * 1.05, -30 * (1 - u) end
function Rig:update(dt)
	if dt <= 0 then return end
	self.t += dt; self:pose(dt)
	if self.hidden then for _, g in self.g do g.CFrame = CFrame.new(0, -500, 0) end; self.last = nil; return end
	-- ความเร็วจริงของตัว ใช้กับจังหวะก้าว ผ้าคลุม และการเอนตัว
	local r = self.root; local L = self.last or r; self.last = r; local v = r:VectorToObjectSpace(r.Position - L.Position) / (dt * self.k); local _, dy = L:ToObjectSpace(r):ToOrientation(); local yr = dy / dt
	if v.Magnitude > 60 then v = v.Unit * 60 end
	local a = 1 - math.exp(-dt * 10); self.vel = self.vel:Lerp(v, a); self.yaw = lerp(self.yaw, math.clamp(yr, -9, 9), a)
	local lk = V(); if self.look then local d = r:PointToObjectSpace(self.look) / self.k - V(0, 4.4, 0); lk = V(math.clamp(math.deg(math.atan2(d.Y, math.sqrt(d.X ^ 2 + d.Z ^ 2))), -30, 12), math.clamp(math.deg(math.atan2(-d.X, -d.Z)), -75, 75), 0) end; self.lk = self.lk:Lerp(lk, 1 - math.exp(-dt * 7))
	if self.cat then return self:cats(self.out, dt) end
	local c = self.out; local hv = V(self.vel.X, 0, self.vel.Z); local sp = hv.Magnitude; local turn = math.clamp(math.abs(self.yaw) / 2.2, 0, 1)
	local want = (self.loco and math.max(math.clamp(sp / 1.6, 0, 1), turn) or turn * .85); self.m = lerp(self.m, want, 1 - math.exp(-dt * 9)); self.run = lerp(self.run, self.loco and sp > 6.6 and 1 or 0, 1 - math.exp(-dt * 5)); local m, rn = self.m, self.run
	self.dn = lerp(self.dn or 0, self.dance and self.loco and 1 or 0, 1 - math.exp(-dt * 5)); local dn = self.dn; local sf = lerp(lerp(.62, .46, dn), .36, rn); local cyc = lerp(lerp(.98, 1.35, dn), .56, rn); if not self.loco or sp < .6 then cyc = .62 end
	local p0 = self.ph; self.ph = (self.ph + dt / cyc) % 1; local st = math.min(sp * cyc * sf / 2, 1.2); local dir = sp > .3 and hv / sp or V(0, 0, -1)
	local lift = lerp(.5, .7, rn); local pL = (self.ph + lerp(.5, .13, rn)) % 1; local aR, hR, tR = foot(self.ph, sf, lift); local aL, hL, tL = foot(pL, sf, lift)
	if dn > .01 then local a, h, t = footDance(self.ph); aR, hR, tR = lerp(aR, a, dn), lerp(hR, h, dn), lerp(tR, t, dn); a, h, t = footDance(pL); aL, hL, tL = lerp(aL, a, dn), lerp(hL, h, dn), lerp(tL, t, dn) end
	local bound = sin(2 * pi * self.ph) * rn * m -- วิ่งสี่ขา: หลังโก่งและเหยียด
	if m > .5 and self.onstep then for i, o in { 0, .5 } do local x, y = (p0 + o) % 1, (self.ph + o) % 1; if y < x and self.loco then self.onstep(i == 1 and "ftR" or "ftL", rn) end end end
	local drv = (aR - aL) / 2 * math.clamp(st / .8, .25, 1); local sway = cos(2 * pi * (self.ph - sf / 2)); local fw = -dir.Z * math.clamp(sp / 4, 0, 1)
	local fR = c.fr:Lerp(V(lerp(lerp(.5, .95, dn), .75, rn), hR, .35 * rn) + dir * aR * st, m); local fL = c.fl:Lerp(V(-lerp(lerp(.5, .95, dn), .75, rn), hL, .35 * rn) + dir * aL * st, m)
	local br = sin(self.t * 1.9); local idle = 1 - m; local ws = sin(self.t * .85)
	-- สะโพก: ถ่ายน้ำหนัก และย่อเองเมื่อขากางกว้าง
	local mid = (c.fr + c.fl) / 2; local off = V(mid.X * .35 + ws * .09 * idle + sway * .15 * m, br * .028 * idle, mid.Z * .3 * idle + -c.lean.X * .009) + c.y + V(0, (-.22 * (1 - rn) * (1 - dn) + rn * (-.42 + math.max(0, bound) * .6)) * m, 0)
	local hr = V(c.lean.X * .28 - (4 + 24 * rn) * m * fw + bound * 18, c.lean.Y * .42 + drv * lerp(11, 16, rn) * m, c.lean.Z * .4 + ws * 2 * idle - sway * 4.5 * m) + c.hip
	local base = CFrame.new(off) * CFrame.new(0, 2.05, 0) * ang(hr); local low = 0
	for q, f in { [1] = fR, [-1] = fL } do local j = (base * CFrame.new(q * .5, 0, 0)).Position; local d = V(f.X - j.X, 0, f.Z - j.Z).Magnitude; local top = f.Y + .22 + math.sqrt(math.max(.35, 1.86 * 1.86 - d * d)); low = math.max(low, j.Y - top) end
	self.low = lerp(self.low or 0, low, 1 - math.exp(-dt * 30)); base = CFrame.new(0, -self.low, 0) * base; off -= V(0, self.low, 0)
	self:put("hips", base * CFrame.new(0, .15, 0))
	-- อก: บิดสวนสะโพก หายใจ เอนเข้าโค้ง
	local cl = c.lean + V(br * 1.1 * idle - (9 * (1 - dn) + 48 * rn) * m * fw - bound * 15 + math.abs(drv) * 3 * m, -c.lean.Y * m * .8 - drv * lerp(lerp(20, 13, dn), 5, rn) * m, -ws * 1.6 * idle + sway * lerp(lerp(8, 9, dn), 1, rn) * m + math.clamp(self.yaw * 4, -10, 10) * m - dir.X * math.clamp(sp / 3, 0, 1) * 5 * m)
	local T = CFrame.new(off) * CFrame.new(0, 2.05, 0) * ang(V(hr.X, hr.Y, hr.Z) * .3) * CFrame.new(0, .15, 0) * ang(cl - V(hr.X, hr.Y, hr.Z) * .3) * CFrame.new(0, -2.2, 0)
	self:put("torso", T)
	local hd = self.look and V(c.head.X + self.lk.X * .5, math.clamp(self.lk.Y - cl.Y, -58, 58), c.head.Z - cl.Z * .6) or c.head
	self:put("head", T * CFrame.new(0, 3.95, 0) * ang(hd + V(-br * 1.5 * idle - 13 + math.abs(drv) * 3 * m - math.min(0, cl.X + 8) * lerp(.5, .78, rn) * math.max(m, .55), 0, 0)))
	-- ผ้าคลุม
	local lean = -cl.X; local drag = math.clamp(-self.vel.Z * 4.6, -14, 80) + math.clamp(-self.vel.Y * 3.5, -10, 85); local pv, par = 9 + lean, nil; local pj = T * CFrame.new(0, 3.95, .72); local jy, jz = -.971 * cos(rad(9)), .971 * sin(rad(9)); local ns = math.max(1, math.ceil(dt * 120)); local h = dt / ns
	for i = 1, 4 do
		local tg = math.max(i <= 2 and lean + 7 or 9, 9 + drag * (.75 + .16 * i) + sin(self.t * lerp(2.1, 11, math.clamp(sp / 9, 0, 1)) - i * .9) * (2.2 + sp * .75) * (.5 + .22 * i)); local w = 15 - 2 * i; local x, u = self.cape[i], self.cv[i]
		for _ = 1, ns do u += ((tg - x) * w * w - u * .72 * w) * h; x += u * h end
		if x < tg - 14 or x < lean + 3 and i < 3 then x = math.max(tg - 14, i < 3 and lean + 3 or -99); u = math.max(u, 0) end; x = math.min(x, 118); self.cape[i], self.cv[i] = x, u
		pj = (i == 1 and pj or pj * CFrame.new(0, jy, jz)) * CFrame.Angles(-rad(x - pv), 0, i > 1 and rad(self.yaw * 1.6) or 0); pv = x; self:put("cape" .. i, pj)
	end
	-- ขาและแขน
	for q, n in { [1] = "R", [-1] = "L" } do
		local f, tp = q == 1 and fR or fL, (q == 1 and tR or tL) * m; if m < .5 then tp -= math.clamp((q == 1 and c.fr or c.fl).Y * 40, 0, 40) end
		local ax = (base * CFrame.new(q * .5, 0, 0)).Position; local kn, an, N = ik(ax, f + V(0, .22, 0), .95, .95, V(q * .16, 0, -1))
		self:put("ul" .. n, fr(ax, kn - ax, N)); self:put("ll" .. n, fr(kn, an - kn, N)); self:put("ft" .. n, CFrame.new(an) * CFrame.Angles(0, rad(-q * 7), 0) * CFrame.Angles(rad(tp), 0, 0))
		local A = V(q * 1.84, 3.55, 0); local g = c[n]; local pa = c[n == "R" and "pr" or "pl"]
		-- เดิน: ถือขวานต่ำ แขนแกว่งสวนขา   วิ่ง: ลากขวานไปข้างหลัง
		local wk = V(q * 2.55, 1.85, -.75 + q * drv * .8) + V(0, math.abs(drv) * .16, 0); local rnp = V(q * 2.7, 2.15, .75 + q * drv * .55); local wa = V(-66 + q * drv * -12, 0, q * -24); local ra = V(98 + q * drv * 10, 0, q * -16)
		-- ย่อง: ขวานขวาจ่อหน้า ขวานซ้ายลากดิน  ย่างสามขุม: มือวนหน้าอกแบบมวยไทย  วิ่ง: มือยันพื้นสี่ขา
		wk = q == 1 and V(2.35, 2.35, -1.45 + drv * .45) or V(-2.65, 1.85, .7 - drv * .45); wa = q == 1 and V(-60 - drv * 9, 0, -22) or V(132 + drv * 8, 0, 14)
		local dp = 2 * pi * self.ph + (q == 1 and 0 or pi); local dg = V(q * (1.75 + .45 * cos(dp)), 3.35 + .75 * sin(dp), -1.45 - .3 * cos(dp)); local da = V(-8 + 26 * sin(dp), 0, q * (-14 - 16 * cos(dp)))
		if self.loco then g = g:Lerp(wk:Lerp(dg, dn), m); pa = pa:Lerp(wa:Lerp(da, dn), m) end
		if rn * m > .01 then local ah, hh = foot((self.ph + .5 + (q == 1 and 0 or .1)) % 1, .4, .75); local w = V(q * 1.45, .35 + hh, -1.75) + dir * ah * 1.3; g = g:Lerp(T:PointToObjectSpace(w), rn * m) end
		g += V(0, (br * .05 + sin(self.t * 1.9 - .7) * .03) * idle, 0)
		local el, hn, M = ik(A, g, .85, .85, V(q, -.4, .4))
		self:put("ua" .. n, T * fr(A, el - A, M)); self:put("la" .. n, T * fr(el, hn - el, M))
		local far = self["far" .. n]
		if far then self.g["ax" .. n].CFrame = far
		elseif self["back" .. n] then self:put("ax" .. n, T * CFrame.new(q * .3, 3.4, 1.15) * ang(V(0, 90, q * -140)))
		else -- ขวานไม่จมดิน (ยกเว้นตอนฟาดฝังพื้น ใช้ self.dig)
			local x = T * CFrame.new(hn + (hn - el).Unit * .2) * ang(pa + V(sin(self.t * 1.9 - 1) * 1.6 * idle, 0, 0)); 
			if rn * m > .01 then x = x:Lerp(CFrame.new(x.Position) * ang(V(97 - bound * 8, 0, q * -9)), rn * m) end
			local tw = self.tw and self.tw[n]; if tw then tw[1] += dt; local k = math.min(tw[1] / tw[2], 1); x = x * CFrame.Angles(-2 * pi * tw[3] * k * k * (3 - 2 * k), 0, 0); if k >= 1 then self.tw[n] = nil end end
			local u = x.UpVector; local lo = self.dig and -.7 or .75
			if not tw and x.Y + u.Y * 3.5 < lo and self.root.Y < 2 then local ny = math.clamp((lo - x.Y) / 3.5, -.98, .98); local f = V(u.X, 0, u.Z); f = f.Magnitude > .05 and f.Unit or V(0, 0, -1); local w = f * math.sqrt(1 - ny * ny) + V(0, ny, 0); local ax = u:Cross(w); if ax.Magnitude > 1e-4 then x = CFrame.new(x.Position) * CFrame.fromAxisAngle(ax.Unit, math.acos(math.clamp(u:Dot(w), -1, 1))) * x.Rotation end end
			self:put("ax" .. n, x)
		end
	end
end
function Rig:cats(c, dt)
	local br = sin(self.t * (self.pant and 11 or 2.4)) * (self.pant and .09 or .05); local turn = math.clamp(math.abs(self.yaw) / 2, 0, 1); self.m = lerp(self.m, turn, 1 - math.exp(-dt * 9)); self.ph = (self.ph + dt / .42) % 1; local m = self.m
	local s = sin(2 * pi * self.ph); local T = CFrame.new(c.y + V(0, br - math.abs(s) * .1 * m, 0)) * CFrame.new(0, 3.4, 0) * ang(c.lean + V(br * 12, self.yaw * 2.5, 0)) * CFrame.new(0, -3.4, 0)
	local P = T * CFrame.new(0, 3.6, .2) * ang(c.rump + V(-br * 14, math.clamp(-self.yaw * 5, -16, 16), 0)); self:put("torso", T); self:put("rump", P)
	self:put("head", T * CFrame.new(0, 4.4, -3.3) * ang(c.head + V(self.lk.X * .4 + br * 40, self.look and math.clamp(self.lk.Y, -35, 35) or 0, 0)))
	self:put("tail", P * CFrame.new(0, .6, 2.5) * ang(c.tail + V(sin(self.t * 2.3) * 7, sin(self.t * 2.9) * 18 - self.yaw * 9, 0)))
	for n, p in { fR = V(1.05, 3.3, -2.2), fL = V(-1.05, 3.3, -2.2), bR = V(1, -.3, 1.8), bL = V(-1, -.3, 1.8) } do
		local ba = n:sub(1, 1) == "b"; local a = ((ba and P or T) * CFrame.new(p)).Position; local up = math.max(0, (n == "fR" or n == "bL") and s or -s) * m; local kn, ft = ik(a, c[n] + V(0, up * .7, 0), 1.75, 1.7, V(0, 0, ba and -1 or 1)); local N = V(1, 0, 0)
		self:put("u" .. n, fr(a, kn - a, N)); self:put("l" .. n, fr(kn, ft - kn, N)); self:put("p" .. n, CFrame.new(ft) * CFrame.Angles(rad(c.lean.X * .6 - up * 30), 0, 0))
	end
end
function Rig:shine(on) for _, p in self.glow do p.Color = on and Color3.fromRGB(255, 178, 48) or Color3.fromRGB(212, 122, 20) end end
return Rig
