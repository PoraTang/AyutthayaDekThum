-- ลองสู้เสือคำ (เสือดำแห่งผา)  โหมดดูท่า / สู้จริง
local Players, UIS, RS = game:GetService("Players"), game:GetService("UserInputService"), game:GetService("RunService")
local Rig, Fx = require(script.Parent:WaitForChild("Rig")), require(script.Parent:WaitForChild("Fx"))
local Net, me, cam = game.ReplicatedStorage:WaitForChild("Net"), Players.LocalPlayer, workspace.CurrentCamera
local V, C, rad, wait_, anim = Vector3.new, Color3.fromRGB, math.rad, Fx.wait, Fx.anim
local TEST = workspace:GetAttribute("Test")
local st
local function snap(n) if TEST and (st == nil or st.show or n:find("^f") or n == "win") then print(("SHOT %s %d"):format(n, DateTime.now().UnixTimestampMillis)); Fx.frozen = 1.5; task.wait() end end
local HP, NORMAL, HARD = 20000, 42, 90 -- ตัวเลขชุดที่เลือกไว้
local SWORD = 1.0
local boss = Rig.new("Boss", 2.6, Rig.BOSS); boss.model.Parent = workspace
local cat = Rig.new("Cat", 2.3, Rig.CAT); cat.hidden = true; cat.model.Parent = workspace
local shadows = {}
for i = 1, 2 do shadows[i] = Rig.new("Boss", 2.6, Rig.BOSS, C(70, 40, 120)); shadows[i].hidden = true; shadows[i].model.Parent = workspace end
st = { hp = HP, pos = V(0, 0, -22), yaw = 180, busy = false, mode = "watch", weak = false, dead = false, phase = 1, safe = 0, show = false }
local function flatv(v) return V(v.X, 0, v.Z) end
local function hrp() local c = me.Character; local h = c and c:FindFirstChildOfClass("Humanoid"); return h and h.Health > 0 and c:FindFirstChild("HumanoidRootPart"), h end
local function ppos() local r = hrp(); return r and flatv(r.Position) or V(0, 0, 14) end
local function ph() local r = hrp(); return r and r.Position.Y or 3 end
local function cf(pos, dir) return CFrame.lookAt(pos, pos + dir) end
local function dirTo(a, b) local d = flatv(b - a); return d.Magnitude > .1 and d.Unit or V(0, 0, 1) end
local function turn(d, a) a = math.rad(a); return V(d.X * math.cos(a) - d.Z * math.sin(a), 0, d.X * math.sin(a) + d.Z * math.cos(a)) end
local function clamp(p) p = flatv(p); return p.Magnitude > 44 and p.Unit * 44 or p end
-- ---------------- โดนตี ----------------
local flash
local function hurt(n, from, push)
	local r, h = hrp(); if not r or st.show or os.clock() < st.safe then if r and not st.show and os.clock() < st.safe then Fx.text(r.Position + V(0, 4, 0), "หลบได้!", Fx.CY, 28) end return end
	st.safe = os.clock() + .5; Fx.text(r.Position + V(0, 4, 0), "-" .. n, C(255, 90, 70), 36); Fx.shake = math.max(Fx.shake, .9); Fx.frozen = math.max(Fx.frozen, .07); Fx.sound("ouch.ogg", .5)
	if flash then flash.BackgroundTransparency = .55; anim(.4, function(a) flash.BackgroundTransparency = .55 + .45 * a end) end
	if st.mode == "watch" and h.Health - n <= 1 then Net:FireServer("heal") else Net:FireServer("hurt", n) end
	if push then r.AssemblyLinearVelocity = dirTo(from, r.Position) * push + V(0, push * .55, 0) end
end
local function inCircle(p, r) return (ppos() - flatv(p)).Magnitude < r end
local function inStrip(a, d, L, w) local q = ppos() - flatv(a); local f = q:Dot(d); return f > -2 and f < L and math.abs(q:Dot(V(-d.Z, 0, d.X))) < w / 2 + .8 end
-- ---------------- ท่า ----------------
local function place(p, d) st.pos = p; st.dir = d; boss.root = cf(p, d) end
place(V(0, 0, -22), V(0, 0, 1))
local function face(t) local d0, d1 = st.dir, dirTo(st.pos, ppos()); local a = CFrame.lookAt(V(), d0); local b = CFrame.lookAt(V(), d1); anim(t or .2, function(k) place(st.pos, a:Lerp(b, k).LookVector) end) end
local function rock(p, h, s, t, life)
	local q = Fx.part(V(s, h, s * .9), CFrame.new(p), Fx.ROCK, Enum.Material.Slate); local r = CFrame.Angles(math.rad(math.random(-20, 20)), math.random() * 6, math.rad(math.random(-20, 20)))
	anim(.14, function(k) q.CFrame = CFrame.new(p + V(0, -h / 2 + h * .8 * k, 0)) * r end, nil, t); q.CFrame = CFrame.new(0, -90, 0); anim(.6, function(k) q.CFrame = CFrame.new(p + V(0, h * .3 - h * 1.1 * k, 0)) * r end, function() q:Destroy() end, t + (life or 1.6))
end
local M = {}
M[1] = { name = "ผ่าผา", tip = "ยืนในช่องระหว่างรอยแตก", phase = 1, run = function()
	face(.25); wait_(.25); local d = st.dir; local dist = math.clamp((ppos() - st.pos).Magnitude - 17, 4, 26); local a, b = st.pos, clamp(st.pos + d * dist); local hit = b + d * 9
	boss:to({ R = V(1.5, 5.2, .1), L = V(-1.5, 5.2, .1), pr = V(38, 0, -8), pl = V(38, 0, 8), lean = V(17, 0, 0), hip = V(-8, 0, 0), y = V(0, -.75, .2), fr = V(1.3, 0, -.7), fl = V(-1.3, 0, .8), head = V(4, 0, 0) }, .5, "back"); boss:shine(true)
	local D = {}; for i, g in { -26, 0, 26 } do D[i] = turn(d, g); Fx.strip(hit, D[i], 46, 6.5, 1.25) end
	wait_(.75); snap("k1a"); Fx.sound("action_jump.mp3", .9, .6)
	boss:to({ R = V(1.6, 5.1, -.4), L = V(-1.6, 5.1, -.4), pr = V(24, 0, -8), pl = V(24, 0, 8), lean = V(24, 0, 0), hip = V(-14, 0, 0), y = V(0, .15, 0), fr = V(1.1, 1.0, .5), fl = V(-1.1, .7, 1.3) }, .22, "o")
	anim(.5, function(k) place(a:Lerp(b, k) + V(0, math.sin(k * math.pi) * 13, 0), d) end); wait_(.32)
	boss:trail(true); boss:to({ R = V(1.35, 2.2, -2.3), L = V(-1.35, 2.2, -2.3), pr = V(-112, 0, -5), pl = V(-112, 0, 5), lean = V(-24, 0, 0), y = V(0, -.6, 0), fr = V(1.4, 0, -1.2), fl = V(-1.4, 0, 1.1), head = V(16, 0, 0) }, .17, "i"); wait_(.19)
	boss.dig = true; place(b, d); boss:trail(false); boss:kick("y", V(0, -7, 0)); boss:kick("lean", V(-160, 0, 0)); Fx.frozen = math.max(Fx.frozen, .06); boss:shine(false); Fx.shake = 1.6; Fx.boom(1, .6); Fx.sound("action_jump_land.mp3", 1, .5); Fx.burst(hit + V(0, 1, 0), 26, Fx.AMB, 52, 1.7); Fx.dust(hit, 14, 15, nil, 6); Fx.wave(hit, 3, 22, .5, Fx.AMB, 1.4)
	for _, e in D do
		local prev = hit; for j = 1, 11 do local p = hit + e * (j * 4.1) + V(e.Z, 0, -e.X) * (math.random() * 2.4 - 1.2); local t = j * .022; local s = Fx.part(V(1.5 - j * .08, .2, (p - prev).Magnitude + .5), CFrame.lookAt((p + prev) / 2 + V(0, .16, 0), p + V(0, .16, 0)), Fx.AMB, nil, nil, 1); prev = p; anim(.05, function(k) s.Transparency = 1 - k end, nil, t); anim(.7, function(k) s.Transparency = k end, function() s:Destroy() end, t + 1.5)
			for q = -1, 1, 2 do if j > 2 then rock(p + V(-e.Z, 0, e.X) * q * (2.2 + math.random()), 7.5 - j * .35 + math.random() * 1.5, 3.2 - j * .1, t) end end end
		if inStrip(hit, e, 46, 6.5) then hurt(HARD, hit, 46) end
	end
	if inCircle(hit, 9) then hurt(HARD, st.pos, 46) end
	wait_(.3); snap("k1b"); wait_(.35)
	for i = 1, 2 do boss:to({ R = V(1.3, 1.9, -2.2), L = V(-1.3, 1.9, -2.2), pr = V(-108, 0, -5), pl = V(-108, 0, 5), lean = V(-6 + i * 6, i == 1 and 7 or -7, 0), y = V(0, -.7, .4), fr = V(1.4, 0, -1.1), fl = V(-1.4, 0, 1.1), head = V(6, 0, 0) }, .16, "o"); wait_(.22) end -- ดึงขวานที่ฝังดินออก
	boss.dig = false; Fx.burst(hit, 8, Fx.ROCK, 24, 1.6, Enum.Material.Slate); boss:to({ R = V(2.3, 3.7, -.6), L = V(-2.3, 3.7, -.6), pr = V(20, 0, -14), pl = V(20, 0, 14), lean = V(12, 0, 0), y = V(0, 0, .3), fr = V(1.3, 0, -.6), fl = V(-1.3, 0, 1.0) }, .24, "o"); wait_(.26); boss:to({}, .45); wait_(.4) end }
M[2] = { name = "กรงเล็บฟ้าฟาด", tip = "กลิ้งลอดช่อง หรือวนไปข้างหลังบอส", phase = 1, run = function()
	boss.backR = true; boss:shine(true)
	for s = 1, 2 do
		face(.2); local q = s == 1 and 1 or -1
		if s == 1 then boss:to({ R = V(2.7, 4.6, 1.0), L = V(-2.7, 2.4, -.6), lean = V(10, -44, -8), hip = V(0, -16, 0), y = V(0, -.4, .25), head = V(0, 28, 0), fr = V(1.3, 0, .6), fl = V(-1.2, 0, -.7) }, .4, "back")
		else boss:to({ R = V(-.6, 2.0, -1.6), L = V(-2.7, 2.4, -.6), lean = V(-8, 48, 10), hip = V(0, 16, 0), y = V(0, -.5, 0), fr = V(1.2, 0, -.9), fl = V(-1.3, 0, .8) }, .35, "back") end
		wait_(.22); local d = st.dir; local from = st.pos + d * 6; local D = {}
		for i = -2, 2 do D[i] = turn(d, i * 15 + (s == 2 and 7.5 or 0)); Fx.strip(from + D[i] * 4, D[i], 50, 2.6, .55) end
		wait_(.55); Fx.sound("action_jump.mp3", 1, 1.6)
		boss:to(s == 1 and { R = V(-.2, 1.7, -1.9), L = V(-2.8, 2.5, .3), lean = V(-22, 50, 9), hip = V(0, 20, 0), fr = V(1.3, 0, -1.4), fl = V(-1.2, 0, 1.1) } or { R = V(2.9, 5.0, -1.0), L = V(-2.8, 2.5, .3), lean = V(9, -46, -10), hip = V(0, -18, 0), y = V(0, .1, 0), fr = V(1.3, 0, .8), fl = V(-1.2, 0, -1.2) }, .16, "o")
		Fx.slash(boss.root * CFrame.new(0, 9, -3) * CFrame.Angles(0, 0, rad(-34 * q)), 8, -170, -10, 2.4, Fx.AMB, .3); Fx.shake = .7; Fx.boom(.5, 1.3); local done = false
		for i = -2, 2 do
			local e = D[i]; local w = Fx.arc(5.4, 105, 255, 2.2, i == 0 and C(255, 170, 50) or Fx.AMB, 12)
			anim(.62, function(k) local p = from + e * (4 + 50 * k); w.move(CFrame.lookAt(p + V(0, 4.6, 0), p + V(0, 4.6, 0) + e) * CFrame.new(0, 0, 4) * CFrame.Angles(0, rad(90), 0) * CFrame.Angles(rad(90), 0, 0) * CFrame.Angles(0, rad(180), 0)); w.fade(math.max(0, k * 4 - 3)); if not done and (ppos() - flatv(p)).Magnitude < 3.2 then done = true; hurt(60, st.pos, 30) end end, w.kill)
		end
		wait_(.25); if s == 1 then snap("k2") end; wait_(.4)
	end
	boss.backR = false; boss:shine(false); boss:to({}, .4); wait_(.5) end }
M[3] = { name = "สามเงาเสือดำ", tip = "ดูตัวจริง ยันต์กลางอกสว่าง แล้วกลิ้งหลบ", phase = 2, run = function()
	boss:to({ R = V(1.2, 3.2, -1.8), L = V(-1.2, 3.2, -1.8), pr = V(0, 0, 38), pl = V(0, 0, -38), y = V(0, -.4, 0), head = V(-12, 0, 0) }, .4); Fx.dust(st.pos, 16, 12, Fx.VI, 7); Fx.sound("action_falling.ogg", .5, 1.4); wait_(.55)
	for round = 1, 2 do
		local c = clamp(ppos()); if c.Magnitude > 30 then c = c.Unit * 30 end; local a0 = math.random(0, 359); if st.show then a0 = 90 end
		local all = { boss, shadows[1], shadows[2] }; local real = st.show and 1 or math.random(1, 3); all[1], all[real] = all[real], all[1]; local S = {}
		for i, r in all do local p = c + turn(V(0, 0, -1), a0 + (i - 1) * 120 - 90) * 27; if st.show then p = c + turn(V(0, 0, -1), ({ 0, 74, -74 })[i]) * 27 end; S[i] = { r, p, dirTo(p, c) }; r.hidden = false; if r == boss then place(p, S[i][3]) else r.root = cf(p, S[i][3]) end; Fx.dust(p + V(0, 5, 0), 8, 7, Fx.VI, 7); r.base = Rig.BOSS; r:to({ R = V(2.6, 3.6, .7), L = V(-2.6, 3.0, -1.0), pr = V(20, 0, -24), pl = V(-40, 0, 20), lean = V(-14, 0, 0), y = V(0, -.5, 0), head = V(14, 0, 0), fr = V(1.2, 0, -1.2), fl = V(-1.2, 0, 1.2) }, .35, "back") end
		boss:shine(true); for _, s in S do Fx.strip(s[2], s[3], 50, 7, 1.15) end
		wait_(.7); if round == 1 then snap("k3") end; wait_(.45); Fx.boom(.6, 1.5); Fx.sound("action_jump.mp3", 1, .8); local done = false
		for _, s in S do local r, p, d = s[1], s[2], s[3]; r:to({ R = V(1.6, 2.6, -2.0), L = V(-1.6, 2.6, -2.0), pr = V(-88, 0, 26), pl = V(-88, 0, -26), lean = V(-34, 0, 0), y = V(0, -.4, 0), head = V(28, 0, 0), fr = V(1.1, .5, -1.4), fl = V(-1.1, .3, 1.5) }, .12, "o"); r:trail(true); r:kick("lean", V(-120, 0, 0))
			anim(.42, function(k) local q = p + d * 48 * k; if r == boss then place(q, d) else r.root = cf(q, d) end; if not done and (ppos() - q).Magnitude < 7 then done = true; hurt(r == boss and HARD or 60, q, 44) end end, function() r:trail(false); r:kick("lean", V(150, 0, 0)); r:to({ R = V(2.7, 2.2, .4), L = V(-2.7, 2.2, .4), pr = V(40, 0, -34), pl = V(40, 0, 34), lean = V(7, 0, 0), y = V(0, -.5, .2), fr = V(1.3, 0, -1.3), fl = V(-1.2, 0, .6) }, .16, "o") end)
			for j = 1, 5 do local q = p + d * j * 8; anim(.01, function() end, function() Fx.dust(q, 3, 4, r == boss and Fx.AMB or Fx.VI, 3.4) end, j * .07) end end
		wait_(.62); for i = 1, 2 do Fx.dust(shadows[i].root.Position + V(0, 6, 0), 10, 7, Fx.VI, 6); shadows[i].hidden = true end; boss:to({}, .25); place(clamp(st.pos), st.dir); wait_(.35)
	end
	boss:shine(false); face(.3); wait_(.4) end }
M[4] = { name = "ขวานพายุ", tip = "เข้าวงเหลืองชิดตัวบอส หรือออกนอกวงแดง", phase = 2, run = function()
	face(.2); boss:to({ R = V(1.0, 3.4, -1.7), L = V(-1.0, 3.4, -1.7), pr = V(0, 0, 60), pl = V(0, 0, -60), lean = V(-20, 0, 0), hip = V(8, 0, 0), y = V(0, -.8, 0), fr = V(1.4, 0, -.3), fl = V(-1.4, 0, .3) }, .6, "back"); boss:shine(true); local c = st.pos; Fx.zone(c, 34, 1.1); local safe = Fx.ring(c, 12, C(240, 170, 50), .7, 40)
	wait_(1.1); boss:to({ R = V(3.5, 3.7, -.3), L = V(-3.5, 3.7, -.3), lean = V(16, 0, 0), hip = V(-6, 0, 0), y = V(0, .1, 0), fr = V(1.5, 0, -.3), fl = V(-1.5, 0, .3) }, .18, "o"); boss:trail(true); Fx.sound("action_jump.mp3", 1, .7); local T, last = 3.0, 0; local a0 = math.rad(200)
	local shot = false
	anim(T, function(k)
		local r = 23 * math.min(1, math.min(k, 1 - k) * 7); local w = a0 + k * math.pi * 2 * 2.5
		for i, n in { "R", "L" } do
			local a = w + (i - 1) * math.pi; local p = c + V(math.cos(a) * r, 5, math.sin(a) * r); boss["far" .. n] = CFrame.new(p) * CFrame.Angles(0, -a, 0) * CFrame.Angles(0, -Fx.now * 22, 0) * CFrame.Angles(0, 0, rad(90)) * CFrame.new(0, -4, 0)
			if (ppos() - flatv(p)).Magnitude < 8 and r > 15 then hurt(HARD, c, 40) end
			if Fx.now - last > .02 then local t = Fx.part(V(3.2, .35, 5), CFrame.new(p) * CFrame.Angles(0, -a, 0), Fx.AMB, nil, nil, .35); anim(.42, function(e) t.Transparency = .35 + .65 * e; t.Size = V(3.2 * (1 - e), .35, 5) end, function() t:Destroy() end) end
		end
		if Fx.now - last > .02 then last = Fx.now end
		Fx.shake = math.max(Fx.shake, .25)
	end, function() boss.farR = nil; boss.farL = nil; boss:trail(false); boss:kick("lean", V(130, 0, 0)); boss:kick("R", V(8, 4, 6)); boss:kick("L", V(-8, 4, 6)); Fx.sound("action_jump_land.mp3", 1, 1.2) end)
	for i = 1, 6 do Fx.sound("action_jump.mp3", .5, 1.9); boss:to({ R = V(3.4, 3.4 + i % 2 * .5, -.5), L = V(-3.4, 3.4 + (i + 1) % 2 * .5, -.5), lean = V(8, i % 2 == 0 and 16 or -16, 0), y = V(0, -.2, 0), fr = V(1.5, 0, -.3), fl = V(-1.5, 0, .3) }, .26); wait_(.25); if i == 5 then snap("k4") end end; wait_(1.5); Fx.kill(safe); boss:shine(false); boss:to({}, .3); wait_(.7) end }
M[5] = { name = "คำรามถล่มผา", tip = "ออกจากวงแดงก่อนหินลง", phase = 3, run = function()
	face(.2); boss:to({ R = V(2.4, 2.2, -1.0), L = V(-2.4, 2.2, -1.0), lean = V(-30, 0, 0), hip = V(10, 0, 0), y = V(0, -.85, 0), head = V(-14, 0, 0), fr = V(1.4, 0, -.7), fl = V(-1.4, 0, .6), pr = V(-30, 0, -10), pl = V(-30, 0, 10) }, .6); boss:shine(true); wait_(.7)
	boss:to({ R = V(3.0, 2.9, 1.0), L = V(-3.0, 2.9, 1.0), pr = V(24, 0, -34), pl = V(24, 0, 34), lean = V(22, 0, 0), hip = V(-10, 0, 0), head = V(30, 0, 0), y = V(0, .05, -.2), fr = V(1.5, 0, -.8), fl = V(-1.5, 0, .7) }, .16, "o"); boss.quake = true; Fx.boom(1, .32); Fx.sound("action_falling.ogg", .9, .4)
	local mouth = boss.root * V(0, 13, -5)
	for i = 0, 5 do anim(.01, function() end, function() Fx.shake = 1.3; Fx.wave(st.pos, 5, 62, .9, Fx.AMB, 1.6); for q = -1, 1, 2 do for e = -1, 1 do local l = Fx.part(V(.6, .6, 6), CFrame.new(), Fx.AMB); anim(.35, function(k) l.CFrame = boss.root * CFrame.new(0, 13, -5) * CFrame.Angles(rad(e * 22), rad(q * -28), 0) * CFrame.new(0, 0, -5 - 12 * k); l.Transparency = k end, function() l:Destroy() end) end end end, i * .17) end
	local _, h = hrp(); if h and not st.show then local w = h.WalkSpeed; h.WalkSpeed = 5; Fx.text(ph() and hrp().Position + V(0, 4, 0), "มึน!", Fx.AMB, 30); task.delay(.9, function() if h then h.WalkSpeed = 18 end end) end
	wait_(.8); boss.quake = false
	for wave = 1, 2 do
		local P = { ppos() }; for i = 1, 10 do local p; for _ = 1, 20 do p = V(math.random(-46, 46), 0, math.random(-46, 46)); if st.show then p = V(math.random(-34, 34), 0, math.random(-16, 30)) end; local ok = (p - st.pos).Magnitude > 13; for _, q in P do if (p - q).Magnitude < 13 then ok = false end end; if ok then break end end; table.insert(P, p) end
		for i, p in P do
			local t = 1.35 + (i % 4) * .13; Fx.zone(p, 6.2, t); local s = 8 + math.random() * 2; local a, b = Fx.part(V(s, s * .85, s), CFrame.new(0, -90, 0), Fx.ROCK, Enum.Material.Slate), Fx.part(V(s * .6, s * .5, s * .6), CFrame.new(0, -90, 0), C(108, 98, 110), Enum.Material.Slate); local sp = math.random() * 4 + 1
			local tr = {}; for j = 1, 3 do tr[j] = Fx.part(V(.35, 9, .35), CFrame.new(0, -90, 0), C(240, 235, 225), nil, nil, .35) end
			anim(.85, function(k) local y = 74 * (1 - k * k) + 3; local r = CFrame.new(p + V(0, y, 0)) * CFrame.Angles(sp * k, sp, sp * k * .6); a.CFrame = r; b.CFrame = r * CFrame.new(s * .25, s * .4, s * .15); for j = 1, 3 do tr[j].CFrame = CFrame.new(p + V((j - 2) * 2.6, y + 10 + j, 0)) end end, function()
				a:Destroy(); b:Destroy(); for _, q in tr do q:Destroy() end; Fx.shake = math.max(Fx.shake, .8); Fx.boom(.35, 1.1 + math.random() * .4); Fx.burst(p + V(0, 1.5, 0), 9, Fx.ROCK, 34, 2.6, Enum.Material.Slate, .9); Fx.dust(p, 7, 8, nil, 5); if inCircle(p, 6.6) then hurt(HARD, p, 30) end end, t - .85)
		end
		wait_(1.3); if wave == 1 then snap("k5") end; wait_(.47)
	end
	boss:shine(false); boss:to({}, .4); wait_(.7) end }
M[6] = { name = "ร่างเสือดำยักษ์", tip = "กลิ้งตอนบอสลอยตัว ครบ 3 ครั้งบอสหอบ ตีแรงขึ้น 2 เท่า", phase = 3, run = function()
	face(.2); boss:to({ R = V(1.0, 1.9, -1.5), L = V(-1.0, 1.9, -1.5), lean = V(-46, 0, 0), y = V(0, -.9, 0), head = V(-20, 0, 0), pr = V(-100, 0, 0), pl = V(-100, 0, 0) }, .6); boss:shine(true)
	for i = 1, 5 do Fx.dust(st.pos + V(0, 3 + i, 0), 10, 11, i % 2 == 0 and Fx.AMB or C(30, 26, 36), 7); wait_(.13) end
	Fx.boom(1, .4); Fx.burst(st.pos + V(0, 8, 0), 34, Fx.AMB, 56, 2); Fx.wave(st.pos, 4, 40, .7, Fx.AMB, 2); Fx.shake = 1.6; boss.hidden = true; cat.hidden = false; st.form = cat; cat.cur = table.clone(Rig.CAT); local d = st.dir; cat.root = cf(st.pos, d)
	cat:kick("y", V(0, -9, 0)); cat:to({ head = V(28, 0, 0), lean = V(12, 0, 0), rump = V(12, 0, 0), y = V(0, -.25, .2), tail = V(24, 0, 0) }, .22, "o"); cat.pant = true; wait_(.45); cat.pant = false; snap("k6a"); wait_(.5)
	for j = 1, 3 do
		local a = st.pos; local to = ppos(); d = dirTo(a, to); local b = clamp(to); local d0 = st.dir; anim(.22, function(k) local q = CFrame.lookAt(V(), d0):Lerp(CFrame.lookAt(V(), d), k).LookVector; st.dir = q; cat.root = cf(a, q) end)
		cat:to({ y = V(0, -1.45, .8), lean = V(-9, 0, 0), rump = V(-13, 0, 0), head = V(14, 0, 0), tail = V(10, 0, 0), fR = V(1.2, .45, -3.4), fL = V(-1.2, .45, -3.1), bR = V(1.3, .45, 2.0), bL = V(-1.3, .45, 1.8) }, .35); Fx.zone(b, 13, 1.12); wait_(.27); for i = 1, 4 do cat:kick("rump", V(0, i % 2 == 0 and 260 or -260, 0)); wait_(.07) end; Fx.sound("action_jump.mp3", 1, .45); Fx.dust(a, 9, 9, nil, 5)
		cat:kick("rump", V(-150, 0, 0)); cat:to({ lean = V(24, 0, 0), rump = V(-14, 0, 0), y = V(0, .1, -.3), head = V(-14, 0, 0), fR = V(1.2, 4.6, -5.4), fL = V(-1.2, 4.0, -5.2), bR = V(1.1, 1.0, 4.9), bL = V(-1.1, .6, 4.6), tail = V(-24, 0, 0) }, .2, "o")
		anim(.56, function(k) local p = a:Lerp(b, k) + V(0, math.sin(k * math.pi) * 10, 0); st.pos = flatv(p); cat.root = cf(p, d); if k > .1 and k < .95 then local t = Fx.part(V(1.2, 1.2, 1.2), CFrame.new(p + V(math.random() * 6 - 3, 8 + math.random() * 5, math.random() * 6 - 3)), Fx.AMB); anim(.4, function(e) t.Size = Vector3.one * 1.2 * (1 - e) + V(.05, .05, .05) end, function() t:Destroy() end) end end)
		wait_(.3); if j == 1 then snap("k6b") end; cat:to({ lean = V(-17, 0, 0), rump = V(15, 0, 0), head = V(18, 0, 0), y = V(0, -.4, 0), tail = V(20, 0, 0), fR = V(1.4, .45, -3.9), fL = V(-1.4, .45, -3.7), bR = V(1.1, .9, 2.8), bL = V(-1.1, .9, 2.4) }, .24, "i"); wait_(.27)
		st.pos = b; cat.root = cf(b, d); cat:kick("y", V(0, -13, -3)); cat:kick("rump", V(170, 0, 0)); cat:kick("head", V(-160, 0, 0)); Fx.frozen = math.max(Fx.frozen, .06); Fx.shake = 1.7; Fx.boom(1, .65); Fx.burst(b + V(0, 1, 0), 20, Fx.AMB, 48, 1.6); Fx.burst(b + V(0, 1, 0), 8, Fx.ROCK, 34, 2, Enum.Material.Slate); Fx.dust(b, 14, 16, nil, 6); Fx.wave(b, 4, 17, .4, Fx.AMB, 1.5); for i = -1, 1 do Fx.slash(cf(b + d * 4 + V(0, 4, 0), d) * CFrame.new(i * 3, 0, 0) * CFrame.Angles(0, 0, rad(80)), 5, -150, -30, 1.5, Fx.AMB, .4) end
		if inCircle(b, 13.4) then hurt(HARD, b - d * 4, 48) end; wait_(.2); cat:to({ y = V(0, -.3, 0), rump = V(3, 0, 0) }, .3); wait_(.26)
	end
	st.weak = true; cat.pant = true; cat:to({ y = V(0, -1.5, 0), lean = V(-7, 0, 0), head = V(-20, 0, 0), fR = V(1.6, .45, -3.8), fL = V(-1.6, .45, -3.5), bR = V(1.6, .45, 1.6), bL = V(-1.6, .45, 1.5), tail = V(-50, 0, 0) }, .5); Fx.text(st.pos + V(0, 16, 0), "หอบ! ตีเลย", Fx.CY, 40)
	wait_(.8); snap("k6c"); for i = 1, st.show and 2 or 6 do cat:to({ head = V(i % 2 == 0 and -20 or -10, 0, 0) }, .3, "io", true); wait_(.5) end
	st.weak = false; cat.pant = false; for i = 1, 3 do Fx.dust(st.pos + V(0, 3 + i, 0), 10, 10, C(30, 26, 36), 7); wait_(.1) end; cat.hidden = true; st.form = nil; boss.hidden = false; boss.cur = table.clone(Rig.BOSS); place(st.pos, st.dir); boss:to({}, .1); boss:shine(false); wait_(.5) end }
-- ฟันธรรมดา: ท่าจบของครั้งก่อนคือท่าง้างของครั้งต่อไป จึงไหลต่อกัน
local HIT = {
	{ name = "ตะปบ", -- ยืนขาเดียวเงื้อแบบเสือตะปบ แล้วพุ่งฉีกเฉียงลง
		w = { R = V(2.2, 5.1, .1), pr = V(62, 0, -20), L = V(-2.0, 3.0, -1.7), pl = V(-40, 0, 20), lean = V(14, -40, -8), hip = V(4, -14, 0), y = V(0, .1, .35), fr = V(1.0, 0, .75), fl = V(-.75, 1.0, -.55), head = V(10, 0, 0) }, wt = .46, hold = .1,
		s = { R = V(-.7, 1.8, -2.1), pr = V(-96, 40, 0), L = V(-2.7, 3.0, 1.2), pl = V(60, 0, 34), lean = V(-34, 46, 9), hip = V(-4, 18, 0), y = V(0, -.5, -.6), fr = V(1.25, 0, 1.25), fl = V(-1.1, 0, -1.6) }, h = "R", step = 8 },
	{ name = "ฉีก", -- งัดขวานซ้ายจากพื้นขึ้นฟ้า
		w = { L = V(-2.6, 1.6, 1.3), pl = V(140, 0, 24), R = V(1.3, 2.2, -1.9), pr = V(-80, 20, -10), lean = V(-36, 54, 10), hip = V(0, 20, 0), y = V(0, -.8, .1), fr = V(1.25, 0, 1.1), fl = V(-1.1, 0, -1.3) }, wt = .24, hold = .03,
		s = { L = V(-.7, 5.0, -1.7), pl = V(-16, -30, -14), R = V(2.8, 2.5, 1.0), pr = V(70, 0, -30), lean = V(14, -44, -9), hip = V(0, -18, 0), y = V(0, .14, -.3), fr = V(1.2, 0, -1.3), fl = V(-1.2, 0, 1.0), head = V(14, 0, 0) }, h = "L", step = 6 },
	{ name = "เสือลากหาง", -- ย่อติดดิน หมุนกวาดขวานระดับข้อเท้า
		w = { R = V(3.0, 2.4, 1.0), pr = V(60, 0, -84), L = V(-1.5, 2.0, -2.0), pl = V(-20, 0, 60), lean = V(-46, -50, 0), hip = V(-8, -20, 0), y = V(0, -.95, .1), fr = V(1.5, 0, .9), fl = V(-1.1, 0, -.7) }, wt = .48, hold = .1,
		s = { R = V(3.4, 2.7, -.6), pr = V(-30, 0, -98), L = V(-1.9, 1.9, -1.4), pl = V(30, 0, 70), lean = V(-44, 14, -12), hip = V(-8, 0, 0), y = V(0, -1.0, 0), fr = V(1.7, 0, -.2), fl = V(-.8, 0, .3) }, h = "R", step = 7, spin = true },
	{ name = "เสือขย้ำ", -- หมอบสี่ขา นิ่ง แล้วโผขย้ำด้วยขวานคู่เหมือนปิดกราม
		w = { R = V(2.0, 2.2, -1.7), L = V(-2.0, 2.2, -1.7), pr = V(150, 0, -14), pl = V(150, 0, 14), lean = V(-66, 0, 0), hip = V(-16, 0, 0), y = V(0, -.75, .5), fr = V(1.2, 0, .7), fl = V(-1.2, 0, 1.0), head = V(34, 0, 0) }, wt = .5, hold = .2,
		s = { R = V(.75, 2.3, -2.4), L = V(-.75, 2.3, -2.4), pr = V(-88, 34, 0), pl = V(-88, -34, 0), lean = V(-38, 0, 0), hip = V(-6, 0, 0), y = V(0, -.8, -.3), fr = V(1.4, 0, -1.2), fl = V(-1.4, 0, .9), head = V(18, 0, 0) }, h = "RL", step = 22, leap = true },
	{ name = "เข่าลอย", -- เข่าลอยมวยไทย
		w = { R = V(2.2, 3.4, -1.5), L = V(-2.2, 3.4, -1.5), pr = V(20, 0, -20), pl = V(20, 0, 20), lean = V(-20, 14, 0), y = V(0, -.6, .2), fr = V(1.0, 0, .9), fl = V(-1.0, 0, -.6) }, wt = .32, hold = .04,
		s = { R = V(2.5, 2.4, .9), L = V(-2.0, 4.6, -1.0), pr = V(70, 0, -30), pl = V(30, 0, 16), lean = V(20, -16, 0), hip = V(18, -12, 0), y = V(0, .15, -.3), fr = V(.5, 1.45, -.5), fl = V(-.6, .5, 1.2), head = V(-8, 0, 0) }, h = "", step = 14, knee = true },
}
local COMBO = { { 1, 2 }, { 1, 2, 3 }, { 4 }, { 5, 1, 2 }, { 3 }, { 1, 2, 4 }, { 5, 3 } }
local cap, tip
local function swing(list)
	face(.18); boss.loco = false; boss.dance = false
	for n, i in list or COMBO[math.random(#COMBO)] do
		local H = HIT[i]; if n > 1 then face(H.wt * .8) end; if cap then cap.Text = H.name end
		boss:to(H.w, H.wt, "back"); if H.leap or H.spin then boss:shine(true) end; if i == 1 and n == 1 then boss:twirl("L", .5, 1) end; wait_(H.wt + H.hold) -- เงื้อแล้วนิ่ง ก่อนระเบิดแรง
		local d, a = st.dir, st.pos; local go = math.clamp((ppos() - a).Magnitude - 11, 0, H.step); boss:trail(true, H.h); Fx.sound("action_jump.mp3", .8, 1.1)
		local function hit(r, all) local v = ppos() - st.pos; if v.Magnitude < r and (all or v.Magnitude < 5 or v.Unit:Dot(st.dir) > .25) then hurt(NORMAL, st.pos, 26) end end
		if H.spin then
			boss:to(H.s, .09, "o"); anim(.46, function(k) local e = 1 - (1 - k) ^ 1.7; place(a + d * go * e, turn(d, -400 * e)) end, function() place(st.pos, d) end)
			for j = 1, 4 do wait_(.09); Fx.dust(st.pos, 4, 9, nil, 3); if j == 2 then hit(22, true); Fx.shake = .7 end end; wait_(.1); boss:trail(false); boss:kick("lean", V(0, 160, 0)); wait_(.12)
		elseif H.leap then
			go = math.clamp((ppos() - a).Magnitude - 9, 4, H.step); boss:to({ R = V(3.1, 4.4, -1.3), L = V(-3.1, 4.4, -1.3), pr = V(-20, 0, -58), pl = V(-20, 0, 58), lean = V(8, 0, 0), hip = V(-24, 0, 0), y = V(), fr = V(.9, .5, 1.5), fl = V(-.9, .3, 1.7), head = V(20, 0, 0) }, .14, "o"); Fx.dust(a, 7, 7, nil, 4)
			anim(.42, function(k) place(a + d * go * k + V(0, math.sin(k * math.pi) * 7, 0), d) end); wait_(.3); boss:to(H.s, .12, "i"); wait_(.13); place(a + d * go, d); hit(20); boss:kick("y", V(0, -9, 0)); Fx.shake = 1.3; Fx.boom(.8, .8); Fx.dust(st.pos + d * 8, 12, 10, nil, 5); Fx.wave(st.pos + d * 8, 2, 12, .35, Fx.AMB, 1); wait_(.14); boss:trail(false); wait_(.3)
		elseif H.knee then
			boss:to(H.s, .12, "o"); anim(.34, function(k) place(a + d * go * k + V(0, math.sin(k * math.pi) * 4.2, 0), d) end); wait_(.2); hit(15); Fx.shake = .6; wait_(.15); place(a + d * go, d); boss:kick("y", V(0, -5, 0)); Fx.dust(st.pos, 5, 6, nil, 3); wait_(.03)
		else boss:to(H.s, .1, "o"); anim(.18, function(k) place(a + d * go * Rig.E.o(k), d) end); wait_(.1); Fx.shake = math.max(Fx.shake, .5); hit(21); wait_(.12); boss:trail(false); wait_(.05) end
		boss:shine(false)
	end
	if cap then cap.Text = "" end; boss:to({}, .45); wait_(.3)
end
-- ไหว้ครู: คุกเข่า ไขว้ขวานเหนือหัว ลุกขึ้นย่ำเท้า ควงขวาน แล้วคำราม
local function waikru()
	if cap then cap.Text = "ไหว้ครู" end; boss.loco = false; face(.2); boss:shine(true)
	local kn = { fr = V(.95, 0, -.95), fl = V(-.75, .05, 1.35), y = V(0, -.75, .1) }
	local function k(p, d, e) for i, v in kn do p[i] = p[i] or v end; boss:to(p, d, e) end
	k({ R = V(.9, 2.6, -2.0), L = V(-.9, 2.6, -2.0), pr = V(-30, 0, 34), pl = V(-30, 0, -34), lean = V(-14, 0, 0), head = V(-10, 0, 0) }, .55); wait_(.75)
	k({ R = V(.7, 3.2, -1.9), L = V(-.7, 3.2, -1.9), pr = V(-54, 0, 30), pl = V(-54, 0, -30), lean = V(-44, 0, 0), head = V(-24, 0, 0) }, .5); wait_(.75)
	k({ R = V(1.0, 5.1, -.7), L = V(-1.0, 5.1, -.7), pr = V(4, 0, 40), pl = V(4, 0, -40), lean = V(12, 0, 0), head = V(20, 0, 0) }, .55, "o"); wait_(.5); Fx.burst(st.pos + V(0, 17, 0), 12, Fx.AMB, 22, 1); Fx.sound("action_jump_land.mp3", 1, 1.6); wait_(.35)
	for i = 1, 2 do local q = i == 1 and 1 or -1 -- ย่ำเท้าตามจังหวะกลอง
		boss:to({ R = V(2.2, q == 1 and 4.6 or 2.8, -1.2), L = V(-2.2, q == 1 and 2.8 or 4.6, -1.2), pr = V(-10, 0, -20), pl = V(-10, 0, 20), lean = V(4, 0, q * 9), y = V(-q * .3, 0, 0), [q == 1 and "fr" or "fl"] = V(q * 1.0, 1.25, -.7), [q == 1 and "fl" or "fr"] = V(-q * .75, 0, 0) }, .24, "o"); boss:twirl(q == 1 and "R" or "L", .5, 1); wait_(.36)
		boss:to({ R = V(2.5, 2.6, -1.3), L = V(-2.5, 2.6, -1.3), pr = V(-30, 0, -24), pl = V(-30, 0, 24), lean = V(-14, 0, 0), y = V(0, -.4, 0), fr = V(1.3, 0, -.6), fl = V(-1.3, 0, .5) }, .12, "i"); wait_(.13); boss:kick("y", V(0, -5, 0)); Fx.shake = .8; Fx.boom(.5, .8); Fx.dust(st.pos + st.dir * 2, 7, 8, nil, 3.5); wait_(.14)
	end
	boss:to({ R = V(3.1, 3.0, .8), L = V(-3.1, 3.0, .8), pr = V(24, 0, -50), pl = V(24, 0, 50), lean = V(24, 0, 0), hip = V(-10, 0, 0), head = V(28, 0, 0), y = V(0, 0, -.1), fr = V(1.5, 0, -.8), fl = V(-1.5, 0, .7) }, .16, "o"); boss.quake = true; Fx.boom(.8, .34); for i = 0, 2 do Fx.wave(st.pos, 4, 34, .7, Fx.AMB, 1.2); wait_(.2) end
	boss.quake = false; boss:shine(false); if cap then cap.Text = "" end; boss:to({}, .5); wait_(.4)
end
-- ขู่ตอนเข้าช่วงใหม่: ฝนขวานคู่เป็นประกายไฟ
local function taunt()
	boss.loco = false; face(.2); boss:shine(true); boss:to({ R = V(1.0, 2.9, -1.9), L = V(-1.0, 2.9, -1.9), pr = V(-24, 0, 46), pl = V(-24, 0, -46), lean = V(-24, 0, 0), y = V(0, -.6, 0), head = V(10, 0, 0) }, .3, "back"); wait_(.4)
	for i = 1, 3 do local q = i % 2 == 0 and 1 or -1; boss:to({ R = V(1.0 + q * .5, 2.9 + q * .5, -1.9), L = V(-1.0 + q * .5, 2.9 - q * .5, -1.9), pr = V(-24, 0, 46), pl = V(-24, 0, -46), lean = V(-24, q * 14, 0), y = V(0, -.6, 0), head = V(10, 0, 0) }, .12, "o"); Fx.burst((boss.root * CFrame.new(0, 13, -8)).Position, 10, Fx.AMB, 34, .9); Fx.sound("action_jump_land.mp3", .9, 2.4); wait_(.18) end
	boss:shine(false); boss:to({}, .35); wait_(.3)
end
-- เดิน: เร่งและเบรกแบบมีน้ำหนัก หันตัวช้ากว่าสายตา
st.v = V()
local function move(want, dt, facing) st.v = st.v:Lerp(want, 1 - math.exp(-dt * 4.5)); local d = CFrame.lookAt(V(), st.dir):Lerp(CFrame.lookAt(V(), facing), 1 - math.exp(-dt * 5)).LookVector; boss.loco = true; place(clamp(st.pos + st.v * dt), d)
	st.sp = (st.sp or 0) - dt; if st.sp <= 0 and st.v.Magnitude > 3 and boss.run < .4 and not boss.dance then st.sp = .035; local p = (boss.g.axL.CFrame * CFrame.new(0, 3.4 * 2.6, 0)).Position; if p.Y < 5 then p = V(p.X, .3, p.Z); Fx.burst(p, 2, Fx.AMB, 15, .6, nil, .35); local m = Fx.part(V(.35, .08, 1.2), CFrame.lookAt(p, p + st.v), Fx.AMB); anim(.9, function(k) m.Transparency = k end, function() m:Destroy() end) end end -- ขวานลากดินเป็นประกายไฟ
end
boss.onstep = function(ft, run) local g = boss.g[ft]; if g then Fx.dust(flatv(g.Position), 2 + math.floor(run * 2), 2.5, nil, 1.6 + run); Fx.sound("action_jump_land.mp3", .35 + run * .25, .55); Fx.shake = math.max(Fx.shake, .1 + run * .14) end end
-- ---------------- หน้าจอ ----------------
local gui = Instance.new("ScreenGui"); gui.IgnoreGuiInset = true; gui.ResetOnSpawn = false; gui.Parent = me:WaitForChild("PlayerGui")
local function font(w) return Font.new("rbxasset://fonts/families/Sarabun.json", w or Enum.FontWeight.Bold) end
local function mk(cls, parent, props) local o = Instance.new(cls); for k, v in props do o[k] = v end; if cls ~= "UICorner" and cls ~= "UIStroke" and not cls:find("Layout") then o.BorderSizePixel = 0 end; o.Parent = parent; return o end
flash = mk("Frame", gui, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = C(200, 20, 10), BackgroundTransparency = 1 })
local bar = mk("Frame", gui, { AnchorPoint = Vector2.new(.5, 0), Position = UDim2.new(.5, 0, 0, 56), Size = UDim2.fromOffset(620, 20), BackgroundColor3 = C(30, 20, 18) }); mk("UIStroke", bar, { Color = C(217, 162, 51), Thickness = 2 })
local fill = mk("Frame", bar, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = C(196, 40, 30) }); for _, x in { .4, .7 } do mk("Frame", bar, { Position = UDim2.fromScale(x, 0), Size = UDim2.new(0, 2, 1, 0), BackgroundColor3 = C(255, 220, 140) }) end
local nm = mk("TextLabel", gui, { AnchorPoint = Vector2.new(.5, 0), Position = UDim2.new(.5, 0, 0, 24), Size = UDim2.fromOffset(620, 30), BackgroundTransparency = 1, Text = "เสือคำ  เสือดำแห่งผา   เลเวล 8", TextColor3 = C(255, 226, 150), TextStrokeTransparency = .3, TextSize = 24, FontFace = font() })
local hpt = mk("TextLabel", bar, { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, TextColor3 = Color3.new(1, 1, 1), TextStrokeTransparency = .4, TextSize = 15, FontFace = font() })
cap = mk("TextLabel", gui, { AnchorPoint = Vector2.new(.5, 0), Position = UDim2.new(.5, 0, 0, 86), Size = UDim2.fromOffset(700, 46), BackgroundTransparency = 1, Text = "", TextColor3 = C(255, 196, 80), TextStrokeTransparency = .1, TextSize = 38, FontFace = font() })
tip = mk("TextLabel", gui, { AnchorPoint = Vector2.new(.5, 0), Position = UDim2.new(.5, 0, 0, 130), Size = UDim2.fromOffset(760, 28), BackgroundTransparency = 1, Text = "", TextColor3 = C(255, 255, 255), TextStrokeTransparency = .2, TextSize = 21, FontFace = font(Enum.FontWeight.Medium) })
local mine = mk("Frame", gui, { AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 24, 1, -24), Size = UDim2.fromOffset(260, 22), BackgroundColor3 = C(30, 20, 18) }); mk("UIStroke", mine, { Color = C(217, 162, 51), Thickness = 2 }); local mf = mk("Frame", mine, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = C(70, 170, 80) }); local mt = mk("TextLabel", mine, { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, TextColor3 = Color3.new(1, 1, 1), TextStrokeTransparency = .4, TextSize = 15, FontFace = font() })
mk("TextLabel", gui, { AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 24, 1, -52), Size = UDim2.fromOffset(420, 24), BackgroundTransparency = 1, TextXAlignment = Enum.TextXAlignment.Left, Text = "คลิกซ้าย = ฟัน     Q = กลิ้งหลบ     1-6 = สั่งท่าบอส", TextColor3 = C(255, 240, 210), TextStrokeTransparency = .3, TextSize = 17, FontFace = font(Enum.FontWeight.Medium) })
local row = mk("Frame", gui, { AnchorPoint = Vector2.new(.5, 1), Position = UDim2.new(.5, 0, 1, -90), Size = UDim2.fromOffset(1100, 44), BackgroundTransparency = 1 }); mk("UIListLayout", row, { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Center, Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder })
local function button(i, text, w, col, fn) local b = mk("TextButton", row, { LayoutOrder = i, Size = UDim2.fromOffset(w, 42), BackgroundColor3 = col, Text = text, TextColor3 = C(255, 240, 210), TextSize = 17, FontFace = font(), AutoButtonColor = true }); mk("UICorner", b, { CornerRadius = UDim.new(0, 8) }); mk("UIStroke", b, { Color = C(217, 162, 51), Thickness = 1.5, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }); b.Activated:Connect(fn); return b end
local function say(m) cap.Text = m and m.name or ""; tip.Text = m and (m.run and "หลบ: " or "") .. m.tip or "" end
local function cast(i) if st.busy or st.dead then return end; st.busy = true; say(M[i]); local ok, e = pcall(M[i].run); if not ok then warn("DEMO error " .. e) end; say(); st.busy = false end
local function goto_(p) local r = hrp(); if r then r.CFrame = CFrame.lookAt(p + V(0, 3.2, 0), V(st.pos.X, 3.2, st.pos.Z)); r.AssemblyLinearVelocity = V() end end
local function show(list)
	if st.busy or st.show then return end; st.show = true; st.mode = "watch"; row.Visible = false; cam.CameraType = Enum.CameraType.Scriptable
	for _, i in list or { 1, 2, 3, 4, 5, 6 } do place(V(0, 0, -20), V(0, 0, 1)); goto_(({ V(3, 0, 17), V(2, 0, 20), V(0, 0, 8), V(4, 0, -11), V(0, 0, 6), V(0, 0, 14) })[i]); st.view = i; wait_(.7); cast(i) end
	st.show = false; row.Visible = true; cam.CameraType = Enum.CameraType.Custom
end
-- ดูท่าประจำตัวทั้งหมด
local function style(started)
	if st.busy or st.show then return end; st.show = true; st.busy = true; st.mode = "watch"; st.reel = true; row.Visible = false; cam.CameraType = Enum.CameraType.Scriptable; place(V(0, 0, -30), V(0, 0, 1)); goto_(V(0, 0, 40)); st.view = 1
	local ox, oh, oz = 14, 9, 29; local on = true; local cn = RS.RenderStepped:Connect(function() if on then local c = V(st.pos.X, 0, st.pos.Z); st.lc = st.lc and st.lc:Lerp(c, .2) or c; st.look = { st.lc + V(ox, oh, oz), st.lc + V(0, 7, 0) } end end); wait_(.4); if started then started() end
	local function go(v, t, name, dance) cap.Text = name; boss.dance = dance; local e = Fx.now + t; while Fx.now < e do local d = Fx.last or 0; if d > 0 then move(v, d, V(0, 0, 1)) end; task.wait() end; st.v = V(); cap.Text = "" end
	waikru(); ox, oz = 28, 14; go(V(0, 0, 9), 2.1, "ย่องลากขวาน"); go(V(-6, 0, 0), 2.7, "ย่างสามขุม", true); boss.dance = false; ox, oz = 22, 24; swing({ 1, 2, 3 }); ox, oz = 30, 8; place(V(0, 0, -43), V(0, 0, 1)); st.lc = nil; go(V(0, 0, 26), 2.2, "วิ่งสี่ขา"); boss.loco = false; place(V(0, 0, -26), V(0, 0, 1)); st.lc = nil; boss:to({}, .1); wait_(.3); swing({ 5 }); swing({ 4 }); wait_(.3)
	on = false; cn:Disconnect(); st.look = nil; st.lc = nil; st.reel = false; st.show = false; st.busy = false; row.Visible = true; cam.CameraType = Enum.CameraType.Custom
end
button(-1, "ดูท่าประจำตัว", 118, C(150, 100, 30), function() task.spawn(style) end)
local fb; for i, m in M do button(i, i .. " " .. m.name, 128, C(90, 40, 32), function() task.spawn(cast, i) end) end
button(0, "ดูครบ 6 ท่า", 118, C(150, 100, 30), function() task.spawn(show) end)
fb = button(9, "สู้จริง", 100, C(40, 100, 60), function() if st.show then return end; st.mode = st.mode == "fight" and "watch" or "fight"; st.hp = HP; st.fresh = st.mode == "fight"; Net:FireServer("heal"); fb.Text = st.mode == "fight" and "หยุดสู้" or "สู้จริง" end)
-- ---------------- ผู้เล่นตีและกลิ้ง ----------------
local nextHit, nextRoll, combo = 0, 0, 0
local function attack()
	if os.clock() < nextHit or st.show then return end; local r, h = hrp(); if not r then return end; nextHit = os.clock() + .42; combo = combo % 3 + 1
	local d = r.CFrame.LookVector; Fx.sound("action_jump.mp3", .3, 2.2); Fx.slash(cf(r.Position + V(0, .4, 0), d) * CFrame.Angles(0, 0, rad(({ 30, -30, 0 })[combo])), 5.4, -165, -15, 1.1, C(235, 245, 255), .2)
	local sh = r.Parent:FindFirstChild("RightUpperArm") and r.Parent.RightUpperArm:FindFirstChild("RightShoulder"); if sh then st.arm = { sh, os.clock() } end
	local b = st.form and cat or boss; local v = flatv(b.root.Position) - flatv(r.Position)
	if not st.dead and v.Magnitude < 15 and v.Unit:Dot(d) > .1 then local w = (st.form or boss); w:kick("lean", V(combo == 3 and 75 or 40, combo == 1 and 70 or combo == 2 and -70 or 0, 0)); w:kick("head", V(90, combo == 1 and 110 or -110, 0)); local n = math.floor((combo == 3 and 190 or 100) * SWORD * (.9 + math.random() * .2) * (st.weak and 2 or 1)); st.hp = math.max(st.mode == "fight" and 0 or HP * .05, st.hp - n); Fx.text(flatv(r.Position):Lerp(flatv(b.root.Position), .5) + V(0, 7, 0), tostring(n), st.weak and Fx.CY or C(255, 240, 200), st.weak and 40 or 30); Fx.burst(r.Position + d * 5 + V(0, 1, 0), 5, C(255, 236, 190), 26, .9) end
end
local function roll()
	if os.clock() < nextRoll or st.show then return end; local r, h = hrp(); if not r then return end; nextRoll = os.clock() + .8; st.safe = math.max(st.safe, os.clock() + .42); local d = h.MoveDirection.Magnitude > .1 and h.MoveDirection or r.CFrame.LookVector; local t0 = os.clock(); Fx.dust(flatv(r.Position), 5, 3, nil, 2)
	while os.clock() - t0 < .28 do r.AssemblyLinearVelocity = V(d.X * 78, r.AssemblyLinearVelocity.Y, d.Z * 78); task.wait() end
end
UIS.InputBegan:Connect(function(i, used) if used then return end
	if i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch then attack() elseif i.KeyCode == Enum.KeyCode.Q then task.spawn(roll) else local n = i.KeyCode.Value - Enum.KeyCode.One.Value + 1; if M[n] then task.spawn(cast, n) end end end)
-- ---------------- ทุกเฟรม ----------------
local VIEW = { { V(37, 15, 3), V(0, 6, 0) }, { V(24, 20, 34), V(0, 5, 0) }, { V(9, 21, 49), V(0, 5, -2) }, { V(24, 24, 18), V(0, 4, -17) }, { V(14, 17, 33), V(0, 9, -8) }, { V(44, 15, 12), V(0, 9, -1) } }
RS.RenderStepped:Connect(function(dt)
	local d = Fx.step(math.min(dt, .1)); Fx.last = d; local eye = V(ppos().X, ph() + 1, ppos().Z); boss.look = eye; cat.look = eye; for _, s in shadows do s.look = eye end; boss:update(d); cat:update(d); for _, s in shadows do s:update(d) end
	if boss.quake and d > 0 then boss:kick("head", V(math.random(-90, 90), math.random(-60, 60), 0)); boss:kick("R", V(0, math.random() * 6 - 3, 0)); boss:kick("L", V(0, math.random() * 6 - 3, 0)) end
	local k = Fx.shake; local o = k > 0 and Fx.frozen <= 0 and V(math.random() - .5, math.random() - .5, math.random() - .5) * k or V(); local _, h = hrp()
	if st.show and st.view then local v = VIEW[st.view]; if st.look then v = st.look end; cam.CFrame = CFrame.lookAt(v[1] + o, v[2] + o * .6); if h then h.CameraOffset = V() end elseif h then h.CameraOffset = o end
	local r = hrp()
	if r and not st.show then
		local b = st.form and cat or boss; local bp = b.root.Position; local v = flatv(r.Position - bp); local R = st.form and 8 or 5.5 -- เดินทะลุตัวบอสไม่ได้
		if v.Magnitude < R and bp.Y < 3 and not st.dead then local q = dirTo(bp, r.Position) * (R - v.Magnitude); r.CFrame += q end
		if st.mode == "fight" then -- กล้องล็อกเป้า เห็นทั้งผู้เล่นและบอส
			cam.CameraType = Enum.CameraType.Scriptable; local away = dirTo(st.pos, r.Position); st.away = st.away and st.away:Lerp(away, math.min(1, dt * 4)) or away; if st.away.Magnitude < .05 then st.away = away end; local a = flatv(st.away).Unit
			local e = r.Position + a * 21; if flatv(e).Magnitude > 70 then local u = flatv(e).Unit * 70; e = V(u.X, e.Y, u.Z) end; local want = CFrame.lookAt(e + V(0, 12, 0), (r.Position * 1.1 + (st.pos + V(0, 7, 0)) * .9) / 2); cam.CFrame = cam.CFrame:Lerp(want, math.min(1, dt * 9)) + o * .5
		elseif cam.CameraType == Enum.CameraType.Scriptable then cam.CameraType = Enum.CameraType.Custom end
	end
	if st.arm then local a = (os.clock() - st.arm[2]) / .32; if a < 1 then st.arm[1].Transform = CFrame.Angles(rad(150 - 190 * math.min(1, a * 1.6)), 0, rad(-20)) else st.arm = nil end end
	fill.Size = UDim2.fromScale(st.hp / HP, 1); hpt.Text = ("%d / %d"):format(st.hp, HP); if h then mf.Size = UDim2.fromScale(h.Health / h.MaxHealth, 1); mt.Text = ("เลือดคุณ %d / %d"):format(h.Health, h.MaxHealth) end
end)
-- กล้องถอยห่างให้เห็นบอสทั้งตัว  และแพ้ = บอสเลือดเต็ม
local function spawned(ch)
	local h = ch:WaitForChild("Humanoid"); me.CameraMinZoomDistance = 30; task.delay(.6, function() me.CameraMinZoomDistance = 8 end)
	task.wait(.1); local r = ch:WaitForChild("HumanoidRootPart"); local a = flatv(r.Position); if cam.CameraType == Enum.CameraType.Custom then cam.CFrame = CFrame.lookAt(a + dirTo(st.pos, a) * 30 + V(0, 17, 0), a + V(0, 4, 0)) end
	h.Died:Connect(function() if st.mode == "fight" then st.mode = "watch"; fb.Text = "สู้จริง"; st.hp = HP; cap.Text = "คุณแพ้แล้ว"; tip.Text = "บอสเลือดเต็ม กด สู้จริง เพื่อลองใหม่"; task.delay(4, function() if cap.Text == "คุณแพ้แล้ว" then say() end end) end end)
end
me.CharacterAdded:Connect(spawned); if me.Character then task.spawn(spawned, me.Character) end
-- ---------------- บอสคิดเอง (โหมดสู้จริง) ----------------
task.spawn(function()
	local last, since = 0, 0
	while true do
		task.wait()
		if st.mode == "fight" and not st.busy and not st.dead and hrp() then
			if st.hp <= 0 then
				st.dead = true; say({ name = "ชนะเสือคำแล้ว!", tip = "อีก 5 วินาทีบอสเกิดใหม่" }); boss.loco = false; boss:trail(false); boss:to({ lean = V(20, 24, 10), hip = V(0, 10, 0), y = V(0, -.2, .5), R = V(2.9, 3.6, .6), L = V(-2.6, 2.0, .9), pr = V(30, 0, -50), pl = V(20, 0, 30), fr = V(1.3, 0, -.2), fl = V(-1.2, 0, 1.4), head = V(24, 0, 10) }, .26, "o"); wait_(.62)
				boss:to({ lean = V(-16, -8, -4), y = V(0, -1.05, .1), R = V(2.5, 1.7, -.7), L = V(-2.5, 1.7, -.7), pr = V(-70, 0, -40), pl = V(-70, 0, 40), fr = V(.9, .1, 1.2), fl = V(-.9, .1, 1.3), head = V(-24, 0, 0) }, .42, "i"); wait_(.45); boss:kick("y", V(0, -4, 0)); Fx.boom(.5, .7); Fx.dust(st.pos, 8, 9, nil, 4); Fx.shake = .8; wait_(.75)
				boss:to({ lean = V(-78, 6, 0), y = V(0, -1.35, -.5), R = V(2.6, 3.4, -1.4), L = V(-2.6, 3.2, -1.4), pr = V(-20, 0, -80), pl = V(-20, 0, 80), fr = V(.9, .15, 1.5), fl = V(-.9, .15, 1.6), head = V(6, 0, 0) }, .5, "i"); wait_(.5); boss:kick("lean", V(120, 0, 0)); Fx.shake = 1.4; Fx.boom(.9, .5); Fx.dust(st.pos + st.dir * 8, 14, 14, nil, 6); wait_(5); say(); st.hp = HP; st.dead = false; boss:to({}, .6); st.mode = "watch"; fb.Text = "สู้จริง"; Net:FireServer("heal")
			else
				local f = st.hp / HP; local ph_ = f > .7 and 1 or f > .4 and 2 or 3
				local v = ppos() - st.pos
				if st.fresh then st.fresh = false; st.ph = 1; st.busy = true; waikru(); st.busy = false; since = Fx.now - 3
				elseif ph_ ~= (st.ph or 1) then st.ph = ph_; st.busy = true; taunt(); st.busy = false
				elseif Fx.now - since > (ph_ == 3 and 3.2 or 4.6) then
					local pick = {}; for i, m in M do if m.phase <= ph_ and i ~= last then table.insert(pick, i); if m.phase == ph_ then table.insert(pick, i) end end end
					last = pick[math.random(#pick)]; cast(last); since = Fx.now
				elseif v.Magnitude > 17 then
					local dt = Fx.last or 0; local far = v.Magnitude > 34 or st.charge and v.Magnitude > 20; st.charge = far; boss.dance = false; if dt > 0 then move(v.Unit * (far and 26 or 12), dt, v.Unit) end; st.near = 0
				else
					st.charge = false; st.near = (st.near or 0) - (Fx.last or 0)
					if st.near <= 0 then st.v = V(); st.busy = true; swing(); st.busy = false; st.near = (ph_ == 3 and .7 or 1.35) + math.random() * .6; st.side = math.random() < .5 and 1 or -1
					elseif (Fx.last or 0) > 0 then boss.dance = true; move((V(-v.Unit.Z, 0, v.Unit.X) * st.side + v.Unit * (v.Magnitude > 14 and .5 or v.Magnitude < 10 and -.8 or 0)) * 6.5, Fx.last, v.Unit) end -- เดินวนดูเชิงระหว่างรอจังหวะ
				end
			end
		end
		if not st.reel and (st.mode ~= "fight" or st.busy) then boss.loco = false; st.v = V() end
	end
end)
_G.Demo = { style = style, st = st, show = show, cast = cast, boss = boss, cat = cat, place = place, goto_ = goto_, snap = snap, swing = swing, attack = attack, Fx = Fx, hrp = hrp }
if TEST then
	repeat task.wait() until hrp(); task.wait(3)
	if TEST == "look" then
		st.show = true; st.view = 1; row.Visible = false; cam.CameraType = Enum.CameraType.Scriptable; place(V(0, 0, 0), V(0, 0, 1)); goto_(V(-13, 0, 6))
		for n, v in { front = { V(-12, 11, 30), V(-1, 8, 0) }, back = { V(12, 13, -30), V(0, 8, 0) }, side = { V(34, 10, 4), V(0, 8, 0) }, face = { V(-4, 13, 15), V(0, 12.5, 0) } } do st.look = v; task.wait(.3); snap(n); task.wait(1.7) end
		boss.loco = true; for _ = 1, 60 do place(st.pos + V(0, 0, 12 * (Fx.last or 0)), V(0, 0, 1)); task.wait() end; st.look = { V(26, 10, 18), V(0, 8, 0) }; task.wait(.1); snap("walk"); task.wait(1.7); boss.loco = false; boss.hidden = true; cat.hidden = false; cat.root = cf(V(), V(0, 0, 1)); st.look = { V(-20, 11, 24), V(0, 8, 0) }; task.wait(.3); snap("cat"); task.wait(1.7)
		Net:FireServer("end", "look")
	elseif TEST == "reel" then Fx.speed = .4; task.wait(.5); _G.Demo.style(function() print(("SHOT reel %d"):format(DateTime.now().UnixTimestampMillis)) end); Net:FireServer("end", "reel")
	elseif TEST == "strip" then
		st.show = true; row.Visible = false; cam.CameraType = Enum.CameraType.Scriptable; goto_(V(0, 0, 40)); st.view = 1
		local function strip(name, fn, n, step, yaw, rig)
			rig = rig or boss; local g = {}; place(V(0, 0, 0), V(0, 0, 1)); boss.cur = table.clone(Rig.BOSS); boss.ph = 0; if rig == cat then boss.hidden = true; cat.hidden = false; cat.root = boss.root end; wait_(.5); local run = true; task.spawn(function() fn(function() return run end) end)
			for i = 1, n do wait_(step); local c = rig.model:Clone(); local col, rw = (i - 1) % 6, math.floor((i - 1) / 6); local y0 = rig.root.Position; local to = CFrame.new(-50 + col * 20, 130 - rw * 24 + y0.Y, 0) * CFrame.Angles(0, math.rad(yaw or 60), 0) * rig.root.Rotation; for _, l in c:GetChildren() do l.CFrame = to * rig.root:ToObjectSpace(l.CFrame) end; c.Parent = workspace; g[i] = c end
			run = false; st.look = { V(0, 126, 92), V(0, 126, 0) }; Fx.frozen = 9; task.wait(.4); snap(name); task.wait(1.3); Fx.frozen = 0; for _, c in g do c:Destroy() end; boss.loco = false; boss.hidden = false; cat.hidden = true; st.look = nil; wait_(.6)
		end
		local function go(sp, side) return function(on) while on() do local dt = Fx.last or 0; boss.loco = true; place(st.pos + (side and V(1, 0, 0) or V(0, 0, 1)) * sp * dt, V(0, 0, 1)); task.wait() end end end
		strip("s_walk", function(on) go(12)(on) end, 12, .14); strip("s_run", go(26), 12, .1); strip("s_side", function(on) boss.dance = true; go(6.5, true)(on); boss.dance = false end, 12, .15, 25)
		strip("s_combo", function() swing({ 1, 2 }) end, 12, .115); strip("s_spin", function() swing({ 3 }) end, 12, .1, 20); strip("s_pounce", function() swing({ 4 }) end, 12, .12); strip("s_knee", function() swing({ 5 }) end, 6, .13)
		strip("s_cat", function() local d = V(0, 0, 1); cat:to({ y = V(0, -1.45, .8), lean = V(-9, 0, 0), rump = V(-13, 0, 0), head = V(14, 0, 0), fR = V(1.2, .45, -3.4), fL = V(-1.2, .45, -3.1), bR = V(1.3, .45, 2.0), bL = V(-1.3, .45, 1.8) }, .35); wait_(.45); cat:to({ lean = V(24, 0, 0), rump = V(-14, 0, 0), head = V(-14, 0, 0), fR = V(1.2, 4.6, -5.4), fL = V(-1.2, 4.0, -5.2), bR = V(1.1, 1.0, 4.9), bL = V(-1.1, .6, 4.6) }, .2, "o"); wait_(.35); cat:to({ lean = V(-17, 0, 0), rump = V(15, 0, 0), head = V(18, 0, 0), y = V(0, -.4, 0), fR = V(1.4, .45, -3.9), fL = V(-1.4, .45, -3.7), bR = V(1.1, .9, 2.8), bL = V(-1.1, .9, 2.4) }, .24, "i") end, 12, .12, 60, cat)
		Net:FireServer("end", "strip")
	elseif TEST == "fight" then
		place(V(0, 0, -20), V(0, 0, 1)); st.mode = "fight"; local t = os.clock(); st.fresh = true; SWORD = 2.6; local n, seen = 0, {}
		while os.clock() - t < 62 and st.hp > 0 do task.wait(.1); local r = hrp(); if r then local v = flatv(st.pos - r.Position); if n >= 2 then st.safe = os.clock() + 9 end; if v.Magnitude > 11 then r.Parent.Humanoid:MoveTo(st.pos) else r.CFrame = CFrame.lookAt(r.Position, V(st.pos.X, r.Position.Y, st.pos.Z)); attack() end end; if cap.Text ~= "" then seen[cap.Text] = true end; if r and r.Parent.Humanoid.Health < 100 then Net:FireServer("heal") end; if n < 3 and os.clock() - t > 7 + n * 11 then n += 1; snap("fight" .. n) end end
		local s = ""; for k in seen do s ..= k .. " " end; local t2 = os.clock(); repeat task.wait() until st.dead or os.clock() - t2 > 25; s ..= tostring(st.dead); task.wait(1.6); snap("win"); task.wait(1.8); Net:FireServer("end", ("fight hp=%d sec=%d %s"):format(st.hp, os.clock() - t, s))
	else local l = {}; for c in TEST:gmatch("%d") do table.insert(l, tonumber(c)) end; show(l); Net:FireServer("end", "show " .. TEST) end
end
