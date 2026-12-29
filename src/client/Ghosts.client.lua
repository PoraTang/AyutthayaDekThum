-- ผี: วาดทับหุ่นของเซิร์ฟเวอร์ฝั่งเครื่องผู้เล่น  กระสือลอยไส้แกว่ง กระหังกระพือกระด้ง ตานี/ตะเคียนลอยเรี่ยพื้น เปรตเดินโย่ง
-- เซิร์ฟเวอร์ยังตัดสินตำแหน่งและความเสียหายเหมือนเดิม
local RS = game:GetService("ReplicatedStorage")
local Run = game:GetService("RunService")
local Players = game:GetService("Players")
local Debris = game:GetService("Debris")
local UIS = game:GetService("UserInputService")
local Art = require(RS:WaitForChild("Shared"):WaitForChild("FoeArt"))
local Parts = require(script.Parent:WaitForChild("FoeParts"))
local F = require(script.Parent:WaitForChild("Fighter"))
local cam = workspace.CurrentCamera
local V3, CF, ANG, rad, sin, cos, pi, clamp = Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.cos, math.pi, math.clamp
local CAP = UIS.TouchEnabled and not UIS.MouseEnabled and 4 or 9
local NEAR, FAR = 150, 190
local folder = Instance.new("Folder"); folder.Name = "Ghosts"; folder.Parent = workspace
local list, dead = {}, {}
local SPACE = { krasue = 6.5, krahang = 9, tani = 7.5, takian = 7.5, storm = 9, pret = 6 }
local function ease(t) t = clamp(t, 0, 1); return t * t * (3 - 2 * t) end
local function angle(a) return (a + pi) % (2 * pi) - pi end
local function veil(m, v) for _, p in ipairs(m:GetDescendants()) do if p:IsA("BasePart") then p.LocalTransparencyModifier = v end end end
local flash = Instance.new("Highlight"); flash.FillColor, flash.FillTransparency, flash.OutlineTransparency, flash.DepthMode, flash.Enabled, flash.Parent = Color3.fromRGB(220, 255, 236), 0.4, 1, Enum.HighlightDepthMode.Occluded, false, folder
local flashAt = 0

local function make(m)
	local art = Art[m:GetAttribute("Form") or ""]; local hum, root = m:FindFirstChildOfClass("Humanoid"), m:FindFirstChild("HumanoidRootPart")
	if not (art and art.kind and hum and root and hum.Health > 0 and F.foes[m]) then return end
	local g = Instance.new("Model"); g.Name = "Ghost"
	local u = { m = g, src = m, hum = hum, art = art, kind = art.kind, k = art.scale, bones = {}, solid = {}, foe = F.foes[m], t = math.random() * 20, p = math.random(), pos = root.Position, v = Vector3.zero, yaw = select(2, root.CFrame:ToOrientation()), stand = m:GetAttribute("Stand") or 3, jolt = 0, late = 0, born = 0, hp = hum.Health }
	for _, r in ipairs(art.p) do
		local b = u.bones[r[1]]
		if not b then b = { p = Parts.bone(g, r[1]), at = CF(table.unpack(art.pivot[r[1]] or r[1]:match("^g%d$") and art.pivot.g or { 0, 0, 0 })) }; u.bones[r[1]] = b end
		table.insert(u.solid, Parts.add(b.p, r))
	end
	for _, p in ipairs(u.solid) do p.LocalTransparencyModifier = 1 end
	g.Parent = folder
	u.watch = hum.HealthChanged:Connect(function(h) if h < u.hp - 0.5 then u.jolt = os.clock(); flash.Adornee, flash.Enabled, flashAt = g, true, u.jolt end; u.hp = h end)
	veil(m, 1); u.foe.skin = u; list[m] = u
end
local function drop(m, u) list[m] = nil; u.watch:Disconnect(); if u.foe.skin == u then u.foe.skin = nil end; u.m:Destroy() end

---------------- ท่า ----------------
-- คืน ยกแขน (0-1), พุ่ง (0-1) ตามจังหวะตีของเซิร์ฟเวอร์
local function strike(a)
	if a.t < a.wind then return ease(a.t / a.wind), 0 end
	local x = a.t - a.wind; return 1 - ease(x / 0.13), ease(x / 0.12) * (1 - ease((x - 0.2) / 0.3))
end
local function pose(u, at, dt)
	local t, speed = u.t, u.v.Magnitude
	local loc = CFrame.fromOrientation(0, u.yaw, 0):VectorToObjectSpace(u.v)
	local a = u.foe.act; local up, hit, dizzy = 0, 0, 0
	if a then
		a.t = a.t + ((u.foe.freeze or 0) > os.clock() and dt * 0.08 or dt)
		if a.t >= a.dur then u.foe.act = nil elseif a.name == "flinch" or a.name == "stun" then dizzy = sin(pi * clamp(a.t / a.dur, 0, 1)) else up, hit = strike(a) end
	end
	local j = (os.clock() - u.jolt) / 0.3; if j < 1 then dizzy = math.max(dizzy, sin(pi * j) * 0.6) end
	u.lean = (u.lean or 0) + (clamp(-loc.Z / 17, -1, 1) - (u.lean or 0)) * (1 - math.exp(-dt * 5))
	u.side = (u.side or 0) + (clamp(loc.X / 17, -1, 1) - (u.side or 0)) * (1 - math.exp(-dt * 5))
	local L, S = u.lean, u.side
	-- คอเอียงค้าง แล้วกระตุกเป็นพัก ๆ
	local q = (t + (u.p or 0) * 5) % 5.5; local tilt = (0.24 * sin(t * 0.35) + (q < 0.5 and 0.22 * sin(q * 38) * (1 - q * 2) or 0)) * (1 - up) * (1 - hit)
	local base, turn = at, {}
	if u.kind == "krasue" then
		base = at * CF(0, 0.35 * sin(t * 1.9) - 0.5 * up, -2.6 * hit + 0.8 * up) * ANG(0, 0, -S * 0.2)
		turn.head = ANG(-0.22 * L + 0.4 * up - 0.5 * hit + 0.5 * dizzy, 0.1 * sin(t * 0.9), 0.08 * sin(t * 1.3) + tilt + 0.4 * dizzy)
		for i = 0, 8 do turn["g" .. i] = ANG(-0.55 * L - 0.5 * hit + 0.14 * sin(t * 2.3 + i * 0.9), 0, 0.3 * S + 0.14 * sin(t * 2 + i * 1.7) + (up * 0.35 + dizzy * 0.3) * (i < 8 and sin(i * 2.4) or 0)) end
	elseif u.kind == "krahang" then
		local flap = sin(t * (5 + 3 * math.abs(L))); base = at * CF(0, 0.9 + 0.4 * sin(t * 2.1) + 1.4 * up - 1.4 * hit, 1.2 * up - 2 * hit)
		turn.body = ANG(-0.3 * L + 0.3 * up - 0.5 * hit + 0.4 * dizzy, 0, -S * 0.35)
		turn.head = turn.body * ANG(0.2 * L, 0, 0)
		for q, n in pairs({ [1] = "armR", [-1] = "armL" }) do turn[n] = ANG(0.3 * up, q * (0.5 * up - 0.9 * hit), q * (0.16 + 0.3 * flap + 0.5 * up)) end
	elseif u.kind == "pret" then
		local amp = clamp(speed / 9, 0, 1); u.p = (u.p + dt * speed / 13) % 1; local s = sin(u.p * 2 * pi)
		base = at * CF(0, 0.18 * u.k * math.abs(s) * amp - 0.35 * hit, -1.2 * hit)
		turn.body = ANG(-0.1 * L - 0.05 + 0.18 * up - 0.42 * hit + 0.2 * dizzy, 0.12 * s * amp, 0.05 * sin(t * 0.8) + 0.05 * s * amp + 0.12 * dizzy)
		turn.head = turn.body * ANG((u.k > 4 and -0.12 or 0.12) + 0.1 * sin(t * 0.7) + 0.25 * hit, 0.35 * sin(t * 0.45), 0.12 * sin(t * 0.6))
		turn.legR, turn.legL = ANG(0.5 * s * amp, 0, 0), ANG(-0.5 * s * amp, 0, 0)
		for q, n in pairs({ [1] = "armR", [-1] = "armL" }) do turn[n] = turn.body * ANG(-q * 0.35 * s * amp + 0.06 * sin(t * 1.1 + q) + 2.7 * up + 0.7 * hit, 0, q * (0.06 + 0.25 * up * (1 - hit))) end
	else
		local amp = clamp(speed / 12, 0, 1); u.p = (u.p + dt * speed / (6 * u.k)) % 1; local s = sin(u.p * 2 * pi)
		turn.legR, turn.legL = ANG(0.6 * s * amp, 0, 0), ANG(-0.6 * s * amp, 0, 0)
		base = at * CF(0, (u.art.hop and 1.6 * math.abs(s) * amp or u.art.walk and 0.12 * math.abs(s) * amp or 0.45 + 0.18 * sin(t * 1.5)) + 0.3 * up, 0.5 * up - 2.2 * hit) * ANG(-0.16 * L + 0.12 * up - 0.3 * hit + 0.35 * dizzy, 0, -S * 0.15 + 0.03 * sin(t * 1.1))
		turn.head = ANG(-0.15 * up + 0.2 * hit, 0.12 * sin(t * 0.6), tilt + 0.3 * dizzy)
		for q, n in pairs({ [1] = "armR", [-1] = "armL" }) do turn[n] = ANG((q == 1 and 0.05 or 0.3) + 0.08 * sin(t * 1.4 + q) + 1.5 * up + 0.5 * hit, 0, q * (0.25 * up)) end
	end
	-- แขนและหัวตามลำตัวเอียงของเปรต/กระหัง: หมุนรอบสะโพก
	local hub = u.kind == "pret" and CF(0, 3.7 * u.k, 0) or u.kind == "krahang" and CF(0, 3.6, 0) or nil
	for n, b in pairs(u.bones) do
		local r = turn[n] or CFrame.identity
		if n == "orbit" then b.p.CFrame = at * CF(0, u.kind == "pret" and 0 or 0.25 * sin(t), 0) * ANG(0, t * (u.kind == "pret" and 0.25 or 0.7), 0)
		elseif hub and turn.body and n ~= "legR" and n ~= "legL" then
			local w = hub * turn.body * hub:Inverse()
			b.p.CFrame = n == "body" and base * w or base * w * b.at * turn.body:Inverse() * r
		else b.p.CFrame = base * b.at * r end
	end
end
local function animate(u, dt)
	local root = u.src:FindFirstChild("HumanoidRootPart"); if not root then return end
	u.t = u.t + dt
	local v = (root.Position - u.pos) / dt; v = V3(v.X, 0, v.Z); if v.Magnitude > 60 then v = Vector3.zero end
	u.pos, u.v = root.Position, u.v:Lerp(v, 1 - math.exp(-dt * 8))
	local _, ry = root.CFrame:ToOrientation(); u.yaw = u.yaw + angle(ry - u.yaw) * (1 - math.exp(-dt * 9))
	-- เว้นระยะในภาพ ไม่ให้ลอยทับตัวผู้เล่น
	local gap, push = SPACE[u.kind] or 5, Vector3.zero
	for _, plr in ipairs(Players:GetPlayers()) do
		local r = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart")
		if r then local g = u.pos + (u.off or push) - r.Position; g = V3(g.X, 0, g.Z); local m = g.Magnitude; if m < gap and math.abs(r.Position.Y - u.pos.Y) < 9 then push = push + (m > 0.05 and g / m or V3(0, 0, 1)) * (gap - m) end end
	end
	u.off = (u.off or Vector3.zero) * math.exp(-dt * 1.5) + push * (1 - math.exp(-dt * 10)); if u.off.Magnitude > 5 then u.off = u.off.Unit * 5 end
	u.at = CF(u.pos + u.off - V3(0, u.stand, 0)) * ANG(0, u.yaw, 0)
	pose(u, u.at, dt)
	if u.born < 1 then u.born = math.min(1, u.born + dt / 0.6); for _, p in ipairs(u.solid) do p.LocalTransparencyModifier = 1 - u.born end end
end
local function kill(m, u)
	list[m] = nil; u.watch:Disconnect(); u.gone, u.foe.act, u.v = 0, nil, Vector3.zero; table.insert(dead, u)
	local a = Instance.new("Attachment"); a.WorldPosition, a.Parent = u.pos + V3(0, u.kind == "pret" and 4 or 1, 0), workspace.Terrain
	local e = Instance.new("ParticleEmitter"); e.Texture, e.Rate, e.Lifetime, e.Speed, e.SpreadAngle = "rbxasset://textures/particles/sparkles_main.dds", 0, NumberRange.new(0.8, 1.6), NumberRange.new(3, 9), Vector2.new(180, 180)
	e.Size, e.Transparency, e.Color, e.LightEmission, e.Acceleration, e.Parent = NumberSequence.new(0.7, 0.1), NumberSequence.new(0.1, 1), ColorSequence.new(u.kind == "krasue" and Color3.fromRGB(255, 150, 70) or Color3.fromRGB(140, 255, 190)), 0.9, V3(0, 6, 0), a
	e:Emit(26); Debris:AddItem(a, 2)
end
-- สลายเป็นควันลอยขึ้น
local function fade(u, dt)
	u.gone = u.gone + dt / 1.1; if u.gone >= 1 then u.m:Destroy(); return true end
	u.t = u.t + dt; pose(u, (u.at or CF(u.pos)) * CF(0, 2.5 * u.gone * u.gone, 0) * ANG(0.25 * u.gone, 0, 0), dt)
	for _, p in ipairs(u.solid) do p.LocalTransparencyModifier = u.gone end
end

---------------- วนทำงาน ----------------
local function fits(m) local a = Art[m:GetAttribute("Form") or ""]; return a ~= nil and a.kind ~= nil and not m:GetAttribute("OwnModel") end
task.spawn(function()
	local n = 0
	while true do
		task.wait(0.15); n = n + 1
		local c, count, best, bd, last, ld = cam.CFrame.Position, 0, nil, NEAR, nil, 0
		for m, u in pairs(list) do
			if m.Parent and F.foes[m] then
				count = count + 1; local d = (u.pos - c).Magnitude; if n % 8 == 0 then veil(m, 1) end
				if d > FAR then drop(m, u); veil(m, 0); count = count - 1 elseif d > ld then last, ld = m, d end
			end
		end
		for m in pairs(F.foes) do
			local r = not list[m] and m.Parent and fits(m) and m:FindFirstChild("HumanoidRootPart"); local h = r and m:FindFirstChildOfClass("Humanoid")
			if h and h.Health > 0 then local d = (r.Position - c).Magnitude; if d < bd then best, bd = m, d end end
		end
		if best and count >= CAP then if last and ld > bd + 25 then local u = list[last]; drop(last, u); veil(last, 0) else best = nil end end
		if best then local ok, e = pcall(make, best); if not ok then warn("สร้างผีไม่สำเร็จ: " .. tostring(e)); task.wait(2) end end
	end
end)
local bad = {}
local function safe(f, ...) local ok, r = pcall(f, ...); if not ok and not bad[r] then bad[r] = true; warn("ผี: " .. tostring(r)) end; return ok and r end
Run.PreSimulation:Connect(function(dt)
	dt = clamp(dt, 0.001, 0.05); local c = cam.CFrame
	for m, u in pairs(list) do
		if not m.Parent or u.hum.Health <= 0 then safe(kill, m, u) else
			u.late = u.late + dt; local v = u.pos - c.Position; local d = v.Magnitude
			if u.late >= ((d > 30 and v.Unit:Dot(c.LookVector) < 0.3) and 0.2 or d > 100 and 0.05 or 0) then local l = u.late; u.late = 0; safe(animate, u, l) end
		end
	end
	for i = #dead, 1, -1 do if safe(fade, dead[i], dt) then table.remove(dead, i) end end
	if flash.Enabled and os.clock() - flashAt > 0.09 then flash.Enabled = false end
end)
