-- เวลา เอฟเฟกต์ และเสียง ใช้นาฬิกาเดียวกันทั้งหมด (หยุดภาพหรือทำสโลว์ได้)
local Fx = { now = 0, speed = 1, frozen = 0, shake = 0 }
local V, C = Vector3.new, Color3.fromRGB
local jobs, folder = {}, Instance.new("Folder"); folder.Name = "Fx"; folder.Parent = workspace
Fx.AMB, Fx.RED, Fx.CY, Fx.VI, Fx.ROCK = C(228, 138, 28), C(214, 34, 22), C(90, 220, 255), C(150, 80, 230), C(92, 82, 94)
function Fx.step(dt)
	if Fx.frozen > 0 then Fx.frozen -= dt; return 0 end
	dt *= Fx.speed; Fx.now += dt; Fx.shake = math.max(0, Fx.shake - dt * 2.6)
	for i = #jobs, 1, -1 do
		local j = jobs[i]; j.t += dt
		if j.t >= 0 then local a = math.min(j.t / j.d, 1); j.f(a); if a >= 1 then table.remove(jobs, i); if j.e then j.e() end end end
	end
	return dt
end
function Fx.wait(t) local e = Fx.now + t; while Fx.now < e do task.wait() end end
function Fx.anim(d, f, e, delay) table.insert(jobs, 1, { t = -(delay or 0), d = d, f = f, e = e }) end
function Fx.part(size, cf, color, mat, shape, tr)
	local p = Instance.new("Part"); p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.CanTouch = false; p.CastShadow = mat ~= Enum.Material.Neon; p.Size = size; p.CFrame = cf; p.Color = color; p.Material = mat or Enum.Material.Neon; p.Transparency = tr or 0
	if shape then p.Shape = shape end
	p.Parent = folder; return p
end
local P_ = Enum.Material.SmoothPlastic
local N, S, Cyl = Enum.Material.Neon, Enum.Material.Slate, Enum.PartType.Cylinder
local flat = CFrame.Angles(0, 0, math.rad(90))
-- เส้นวงบนพื้น
function Fx.ring(pos, r, color, w, n, h)
	local t = {}; n = n or 40
	for i = 1, n do local a = i * 2 * math.pi / n; t[i] = Fx.part(V(w or .6, h or .25, 2 * math.pi * r / n * .92), CFrame.new(pos + V(math.cos(a) * r, .2, math.sin(a) * r)) * CFrame.Angles(0, -a, 0), color) end
	return t
end
function Fx.kill(t, d) Fx.anim(d or .25, function(a) for _, p in t do p.Transparency = math.max(p.Transparency, a) end end, function() for _, p in t do p:Destroy() end end) end
-- วงเตือนสีแดง: วงในโตจนเต็มพอดีจังหวะโดน
function Fx.zone(pos, r, t, color)
	color = color or Fx.RED; local g = Fx.ring(pos, r, color, .55, math.clamp(math.floor(r * 4), 20, 64))
	local d = Fx.part(V(.12, r * 2, r * 2), CFrame.new(pos + V(0, .12, 0)) * flat, color, P_, Cyl, .72); local f = Fx.part(V(.14, .2, .2), CFrame.new(pos + V(0, .16, 0)) * flat, color, P_, Cyl, .5); table.insert(g, d); table.insert(g, f)
	Fx.anim(t, function(a) f.Size = V(.14, r * 2 * a + .1, r * 2 * a + .1) end, function() Fx.kill(g, .18) end)
end
-- แถบเตือน
function Fx.strip(a, dir, L, w, t, color)
	color = color or Fx.RED; local cf = CFrame.lookAt(a, a + dir) * CFrame.new(0, .12, -L / 2); local g = { Fx.part(V(w, .12, L), cf, color, P_, nil, .72), Fx.part(V(.35, .2, L), cf * CFrame.new(w / 2, 0, 0), color), Fx.part(V(.35, .2, L), cf * CFrame.new(-w / 2, 0, 0), color) }
	local f = Fx.part(V(w, .14, .1), cf, color, P_, nil, .45); table.insert(g, f)
	Fx.anim(t, function(k) f.Size = V(w, .14, L * k + .1); f.CFrame = CFrame.lookAt(a, a + dir) * CFrame.new(0, .16, -L * k / 2) end, function() Fx.kill(g, .15) end)
end
function Fx.burst(pos, n, color, v, size, mat, life)
	for _ = 1, n do
		local d = V(math.random() * 2 - 1, math.random() * .9 + .2, math.random() * 2 - 1).Unit * v * (.5 + math.random() * .6); local s = size * (.5 + math.random()); local p = Fx.part(mat and V(s, s * .8, s) or V(s * .35, s * .35, s * 2.2), CFrame.new(pos), color, mat or N); local sp = math.random() * 9; local L = (life or .7) * (.7 + math.random() * .6)
		Fx.anim(L, function(a) local t = a * L; local at = pos + d * t - V(0, 42 * t * t, 0); at = V(at.X, math.max(at.Y, .3), at.Z); p.CFrame = mat and CFrame.new(at) * CFrame.Angles(sp * t, sp * t * .7, 0) or CFrame.lookAt(at, at + d - V(0, 84 * t, 0)); p.Transparency = math.max(0, a * 2 - 1) end, function() p:Destroy() end)
	end
end
function Fx.dust(pos, n, r, color, big)
	n *= 2; big = (big or 4) * .55; for i = 1, n do local a = i / n * 6.28 + math.random(); local p = Fx.part(V(1, 1, 1), CFrame.new(pos), color or C(176, 158, 130), P_, nil, .25); local L = .7 + math.random() * .5; local s = (big or 4) * (.6 + math.random() * .7)
		Fx.anim(L, function(k) local e = 1 - (1 - k) ^ 3; p.Size = Vector3.one * s * (.4 + e * .8); p.CFrame = CFrame.new(pos + V(math.cos(a) * r * e, s * .3 + e * 3 * (i % 3), math.sin(a) * r * e)) * CFrame.Angles(a + k, a * 2 + k * 2, 0); p.Transparency = .3 + .7 * k end, function() p:Destroy() end) end
end
function Fx.wave(pos, r0, r1, t, color, w)
	local n = 44; local g = Fx.ring(pos, r0, color, w or 1, n, .6)
	Fx.anim(t, function(k) local r = r0 + (r1 - r0) * (1 - (1 - k) ^ 2); for i, p in g do local a = i * 2 * math.pi / n; p.Size = V((w or 1) * (1 - k * .6), .6, 2 * math.pi * r / n); p.CFrame = CFrame.new(pos + V(math.cos(a) * r, .3, math.sin(a) * r)) * CFrame.Angles(0, -a, 0); p.Transparency = k * k end end, function() for _, p in g do p:Destroy() end end)
end
-- รอยฟันโค้งหนากลาง ปลายแหลม
function Fx.arc(r, a0, a1, w, color, n)
	local m = {}; n = n or 14
	for i = 1, n do local t = (i - .5) / n; local a = math.rad(a0 + (a1 - a0) * t); local k = math.sin(math.pi * t) ^ .7; m[i] = { Fx.part(V(w * k + .1, .22, r * math.abs(math.rad(a1 - a0)) / n * 1.15), CFrame.new(0, -400, 0), color), CFrame.new(math.cos(a) * r, 0, math.sin(a) * r) * CFrame.Angles(0, -a, 0) } end
	return { move = function(cf) for _, q in m do q[1].CFrame = cf * q[2] end end, fade = function(x) for _, q in m do q[1].Transparency = x end end, kill = function() for _, q in m do q[1]:Destroy() end end }
end
function Fx.slash(cf, r, a0, a1, w, color, t) local s = Fx.arc(r, a0, a1, w, color, 16); s.move(cf); Fx.anim(t or .3, function(k) s.fade(k * k); s.move(cf * CFrame.new(0, 0, -k * 2)) end, s.kill) end
function Fx.sound(name, vol, speed) local s = Instance.new("Sound"); s.SoundId = "rbxasset://sounds/" .. name; s.Volume = vol or .6; s.PlaybackSpeed = (speed or 1) * (.95 + math.random() * .1); s.Parent = workspace.CurrentCamera; s:Play(); task.delay(6, function() s:Destroy() end) end
function Fx.boom(v, p) Fx.sound("impact_explosion_03.mp3", v or .8, p or .7) end
function Fx.text(pos, str, color, size)
	local p = Fx.part(V(.1, .1, .1), CFrame.new(pos), color, N, nil, 1); local g = Instance.new("BillboardGui"); g.Size = UDim2.fromOffset(260, 60); g.AlwaysOnTop = true; g.Parent = p; local l = Instance.new("TextLabel"); l.Size = UDim2.fromScale(1, 1); l.BackgroundTransparency = 1; l.Text = str; l.TextColor3 = color; l.TextStrokeTransparency = .2; l.TextSize = size or 30; l.FontFace = Font.new("rbxasset://fonts/families/Sarabun.json", Enum.FontWeight.Bold); l.Parent = g
	local dx = math.random() * 4 - 2; Fx.anim(.9, function(a) p.CFrame = CFrame.new(pos + V(dx, a * 5, 0)); l.TextTransparency = math.max(0, a * 2 - 1); l.TextStrokeTransparency = .2 + .8 * math.max(0, a * 2 - 1) end, function() p:Destroy() end)
end
return Fx
