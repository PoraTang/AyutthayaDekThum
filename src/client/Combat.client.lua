-- ควบคุมการต่อสู้: คอมโบ ฟันหนัก หลบ ยิงปืน เล็งเป้า กล้องสั่น จังหวะค้าง หลอดเลือดบอส ปุ่มมือถือ
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local UIS = game:GetService("UserInputService")
local Tween = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local M = require(RS.Shared:WaitForChild("Moves"))
local F = require(script.Parent:WaitForChild("Fighter"))
local A = require(RS.Shared:WaitForChild("Arrow"))
local U = require(script.Parent:WaitForChild("UI"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me, cam = Players.LocalPlayer, workspace.CurrentCamera
local V3, C = Vector3.new, Color3.fromRGB
local touch = UIS.TouchEnabled and not UIS.MouseEnabled
local gui, root = U.gui("Combat", 3)
local foes = workspace:WaitForChild("Enemies")

-- เสียงและเอฟเฟกต์ที่ใช้ร่วมกับท่าอาชีพอยู่ใน Fx.lua
local Fx = require(script.Parent:WaitForChild("Fx"))
local sound, burst, part, fx, FLAT, ring, bolt = Fx.sound, Fx.burst, Fx.part, Fx.folder, Fx.FLAT, Fx.ring, Fx.bolt
---------------- กล้อง ----------------
local shake, fov, seed, tilt, tiltV = 0, 0, 0, 0, 0
local aiming, aimForce, aimTap, aimW, fightW, punch, recoil, bloom = false, false, false, 0, 0, 0, 0, 0 -- เล็งปืน, น้ำหนักกล้องเล็ง/กล้องสู้, พุ่งเข้าใกล้, ปืนถีบ, เป้าบาน (องศา)
local clean, dirty, lens = nil, nil, 70 -- กล้องก่อนใส่ผลสั่น (คืนก่อนกล้องหลักคิดเฟรมใหม่ มุมจึงไม่ไหล)
local view -- ฟังก์ชันจากข้างล่าง: คืนตัวละคร, อยู่ในโหมดสู้ไหม, เล็งอยู่ไหม
Run:BindToRenderStep("CombatCamPre", Enum.RenderPriority.Camera.Value - 1, function()
	if clean and cam.CFrame == dirty and cam.CameraType == Enum.CameraType.Custom then cam.CFrame = clean end
end)
local function near(a, b, k, dt) local v = a + (b - a) * (1 - math.exp(-dt * k)); return math.abs(v - b) < 0.002 and b or v end
local eye = RaycastParams.new(); eye.RespectCanCollide = true; eye.IgnoreWater = true
-- กล้องสู้: ใกล้ขึ้นและเยื้องไหล่ขวา  กล้องเล็ง: ซูมข้ามไหล่
local function shoulder(dt)
	if not view then return cam.CFrame end
	local char, fighting, aim = view()
	aimW, fightW = near(aimW, aim and 1 or 0, 13, dt), near(fightW, fighting and 1 or 0, 4.5, dt)
	punch = near(punch, 0, 6, dt)
	local cf = cam.CFrame; local focus = cam.Focus.Position; local dist = (cf.Position - focus).Magnitude
	if aim and clean then cf = clean.Rotation:Lerp(cf.Rotation, 0.65) + cf.Position end -- เล็งอยู่ กล้องหมุนช้าลง เล็งง่ายขึ้น
	if not char or dist < 1.2 then return cf end
	local far = math.min(dist, math.clamp(dist * 0.72, 8, 18)); local mounted = char:GetAttribute("Mount")
	local d = dist + (far - dist) * fightW; d = d + (math.min(dist, mounted and 9 or 5.6) - d) * aimW; d = d * (1 - punch)
	local x, y = 2.5 * fightW, 0; x, y = x + (2.4 - x) * aimW, 0.75 * aimW
	if fightW + aimW + punch < 0.01 then return cf end
	local want = focus - cf.LookVector * d + cf.RightVector * x + Vector3.yAxis * y
	eye.FilterDescendantsInstances = { char, workspace:FindFirstChild("Enemies"), fx }
	local side = workspace:Raycast(focus, want - focus, eye)
	if side then want = focus + (want - focus) * math.max(0.12, (side.Distance - 0.5) / math.max(0.6, (want - focus).Magnitude)) end
	return cf.Rotation + want
end
local function kick(n, f) shake = math.min(1.6, shake + n); fov = math.min(9, fov + (f or 0)) end
Fx.kick = kick
Run:BindToRenderStep("CombatCam", Enum.RenderPriority.Camera.Value + 2, function(dt)
	if cam.CameraType ~= Enum.CameraType.Custom then shake, punch, aimW, fightW, clean = 0, 0, 0, 0, nil; if lens ~= 70 then if cam.FieldOfView == lens then cam.FieldOfView = 70 end; fov, lens = 0, 70 end return end
	cam.CFrame = shoulder(dt); clean = cam.CFrame
	seed = seed + dt * 26
	if shake > 0.003 then
		local s = shake * shake * 0.05 + shake * 0.012
		cam.CFrame = cam.CFrame * CFrame.Angles(math.noise(seed, 1) * s, math.noise(seed, 7) * s, math.noise(seed, 13) * s * 1.4)
		shake = shake * math.exp(-dt * 9)
	end
	-- กล้องเอียงตามแรงเหวี่ยงแล้วเด้งกลับ
	if math.abs(tilt) + math.abs(tiltV) > 0.0004 then tiltV = tiltV + (-tilt * 190 - tiltV * 17) * dt; tilt = tilt + tiltV * dt; cam.CFrame = cam.CFrame * CFrame.Angles(0, tilt * 0.5 * (1 - aimW), tilt * (1 - aimW * 0.7)) end
	if recoil > 0.0005 then cam.CFrame = cam.CFrame * CFrame.Angles(recoil, 0, 0); recoil = recoil * math.exp(-dt * 9) end
	dirty = cam.CFrame
	if fov ~= 0 then fov = math.abs(fov) < 0.05 and 0 or fov * math.exp(-dt * 8) end
	local want = 70 + fov * (1 - aimW * 0.5) - (70 - M.aim.zoom) * aimW
	if want ~= lens then lens = want; cam.FieldOfView = want; lens = cam.FieldOfView end
end)
-- วงบอกพื้นที่อันตราย: ขอบคงที่ ไส้ค่อย ๆ เต็ม
-- วงและแถบเตือนลอยพ้นยอดหญ้า ไม่ให้หญ้าบัง
local soil = RaycastParams.new(); soil.FilterType, soil.FilterDescendantsInstances = Enum.RaycastFilterType.Include, { workspace.Terrain }
local function lawn(pos) local h = workspace:Raycast(pos + V3(0, 4, 0), V3(0, -9, 0), soil); return pos + V3(0, h and (h.Material == Enum.Material.Grass or h.Material == Enum.Material.LeafyGrass) and 0.95 or 0, 0) end
local function danger(pos, r, t)
	pos = lawn(pos)
	local a = part(V3(0.12, r * 2, r * 2), CFrame.new(pos + V3(0, 0.12, 0)) * FLAT, C(255, 50, 30), 0.88, nil, Enum.PartType.Cylinder)
	local b = part(V3(0.16, 0.4, 0.4), CFrame.new(pos + V3(0, 0.16, 0)) * FLAT, C(255, 90, 40), 0.76, nil, Enum.PartType.Cylinder)
	Tween:Create(b, TweenInfo.new(t, Enum.EasingStyle.Linear), { Size = V3(0.16, r * 2, r * 2) }):Play()
	task.delay(t, function() for _, p in ipairs({ a, b }) do Tween:Create(p, TweenInfo.new(0.22), { Transparency = 1 }):Play(); Debris:AddItem(p, 0.25) end end)
end
local function lane(pos, dir, far, wide, t)
	pos = lawn(pos)
	local cf = CFrame.lookAt(pos + V3(0, 0.12, 0), pos + V3(0, 0.12, 0) + dir)
	local a = part(V3(wide * 2, 0.12, far), cf * CFrame.new(0, 0, -far / 2), C(255, 50, 30), 0.88); local b = part(V3(wide * 2, 0.16, 0.4), cf, C(255, 90, 40), 0.76)
	Tween:Create(b, TweenInfo.new(t, Enum.EasingStyle.Linear), { Size = V3(wide * 2, 0.16, far), CFrame = cf * CFrame.new(0, 0.04, -far / 2) }):Play()
	task.delay(t, function() for _, p in ipairs({ a, b }) do Tween:Create(p, TweenInfo.new(0.22), { Transparency = 1 }):Play(); Debris:AddItem(p, 0.25) end end)
end
---------------- เป้าหมาย ----------------
local function body()
	local char = me.Character
	local r, h = char and char:FindFirstChild("HumanoidRootPart"), char and char:FindFirstChildOfClass("Humanoid")
	if r and h and h.Health > 0 and not me:GetAttribute("Dressing") then return char, r, h end
end
local function size(m) return math.max(1, m:GetAttribute("OwnModel") and m:GetExtentsSize().Y / 5 or m:GetScale()) end
local function each(fn)
	for _, m in ipairs(foes:GetChildren()) do
		local r, h = m:FindFirstChild("HumanoidRootPart"), m:FindFirstChildOfClass("Humanoid")
		if r and h and h.Health > 0 then fn(m, r, h) end
	end
	local id = me:GetAttribute("Duel"); local rival = id and game:GetService("Players"):GetPlayerByUserId(id); local m = rival and rival.Character -- คู่ดวล
	local r, h = m and m:FindFirstChild("HumanoidRootPart"), m and m:FindFirstChildOfClass("Humanoid"); if r and h and h.Health > 0 then fn(m, r, h) end
end
-- ศัตรูที่เหมาะที่สุดตามทิศที่ผู้เล่นตั้งใจ
local function pick(pos, dir, far, cone)
	local best, score, lim = nil, 1e9, math.cos(math.rad(cone))
	each(function(m, r)
		local d = r.Position - pos; local flat = V3(d.X, 0, d.Z); local dist = math.max(0, flat.Magnitude - (size(m) - 1) * 1.6)
		if dist < far and math.abs(d.Y) < 16 then
			local dot = flat.Magnitude > 0.5 and flat.Unit:Dot(dir) or 1
			if dot > lim or dist < 5 then local s = dist * (1.7 - dot); if s < score then best, score = { m = m, r = r, dist = dist, dir = flat.Magnitude > 0.5 and flat.Unit or dir }, s end end
		end
	end)
	return best
end
local mark = U.new("BillboardGui", { Size = UDim2.fromOffset(16, 16), AlwaysOnTop = true, Enabled = false, StudsOffsetWorldSpace = V3(0, 0, 0) }, gui)
local dia = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(8, 8), Rotation = 45, BackgroundColor3 = U.gold }, mark); U.new("UIStroke", { Thickness = 1.5, Color = C(30, 16, 10) }, dia)

---------------- ความอึด ----------------
local stam, usedAt = G.STAMINA, -9
local function maxStam() return me:GetAttribute("MaxStamina") or G.STAMINA end
local function spend(n) if stam < n then kick(0.12); me:SetAttribute("StamLow", os.clock()); return false end; stam = stam - n; usedAt = os.clock(); return true end

---------------- โจมตี ----------------
local combo, comboAt, lockTill, queued, dodgeTill = 0, 0, 0, nil, 0
local ammo = {}
local glide -- พุ่งเข้าหาเป้า { dir, dist, t, dur }
local function weapon() local c = me.Character; local f = c and F.of(c); return f and f.w, f end
local function wish(r, h) -- ทิศที่ผู้เล่นตั้งใจ
	local d = h.MoveDirection
	if d.Magnitude < 0.2 then d = cam.CFrame.LookVector end
	d = V3(d.X, 0, d.Z); return d.Magnitude > 0.05 and d.Unit or r.CFrame.LookVector
end
local lastAim
local function predict(char, r, w, stepData, dir, heavy)
	local edge = CFrame.lookAt(Vector3.zero, cam.CFrame.LookVector) * CFrame.Angles(0, 0, math.rad(stepData.edge or 0))
	-- เดาผลทันทีเพื่อให้รู้สึกโดน (เซิร์ฟเวอร์เป็นคนคิดความเสียหายจริง)
	local reach, lim, any = w.range * stepData.reach + (char:GetAttribute("Mount") and 4 or 0), math.cos(math.rad(math.min(360, stepData.arc) / 2)), false
	each(function(m, er)
		local d = er.Position - r.Position; local flat = V3(d.X, 0, d.Z); local fat = (size(m) - 1) * 1.6
		if flat.Magnitude < reach + fat and math.abs(d.Y) < 16 + size(m) * 2 and (flat.Magnitude < 3 + fat or stepData.arc >= 360 or flat.Unit:Dot(dir) > lim) then
			any = true
			local at = er.Position - (flat.Magnitude > 0.1 and flat.Unit or dir) * (size(m) * 0.9) + V3(0, math.random() * 1.2, 0)
			if w.fist then -- หมัดเตะ: วงกระแทกกับฝุ่น ไม่มีรอยคม
				burst(at, heavy and 16 or 9, C(255, 236, 190), { speed = heavy and 40 or 26, size = 0.6, life = 0.28 }); burst(at, 5, C(214, 204, 188), { tex = "smoke_main", speed = 10, size = 0.6, size2 = 1.5, glow = 0, tr = 0.5, life = 0.35, g = 0 })
				local fl = part(V3(0.6, 0.6, 0.6), CFrame.new(at), C(255, 250, 232), 0.1, nil, Enum.PartType.Ball); Tween:Create(fl, TweenInfo.new(0.14, Enum.EasingStyle.Quint, Enum.EasingDirection.Out), { Size = V3(1, 1, 1) * (heavy and 4 or 2.4), Transparency = 1 }):Play(); Debris:AddItem(fl, 0.15)
				F.foeStop(m, heavy and 0.16 or 0.085); sound("punch", at, heavy and 0.78 or 1.05); return
			end
			burst(at, heavy and 22 or 12, w.fx or C(255, 226, 160), { speed = heavy and 46 or 30, size = 0.75, life = 0.35 }); burst(at, heavy and 9 or 5, C(150, 24, 20), { tex = "smoke_main", speed = 14, size = 0.5, size2 = 0.1, glow = 0, life = 0.45, tr = 0.15 })
			local cf = CFrame.new(at) * edge * CFrame.Angles(0, 0, (math.random() - 0.5) * 0.3)
			for n = 1, stepData.both and 2 or 1 do local c2 = n == 2 and cf * CFrame.Angles(0, 0, math.pi / 2) or cf; local fl = part(V3(heavy and 0.34 or 0.22, heavy and 4 or 2.4, 0.05), c2, C(255, 252, 238), 0, nil, Enum.PartType.Ball); fl.Shape = Enum.PartType.Block; local sm = Instance.new("SpecialMesh"); sm.MeshType = Enum.MeshType.Sphere; sm.Parent = fl; Tween:Create(fl, TweenInfo.new(0.17, Enum.EasingStyle.Quint, Enum.EasingDirection.Out), { Size = V3(0.02, heavy and 13 or 8.5, 0.02), Transparency = 0.6 }):Play(); Debris:AddItem(fl, 0.17) end
			F.foeStop(m, heavy and 0.16 or 0.085); sound("hit", at, heavy and 0.75 or 1)
		end
	end)
	if any then F.stop(char, heavy and 0.2 or 0.075); kick(heavy and 0.85 or 0.34, heavy and -6 or -2); punch = math.max(punch, heavy and 0.3 or 0.1) end
	return any
end
local function swing(heavy)
	local char, r, h = body()
	local w, f = weapon()
	if not (char and w and f.st) or w.gun or r.Anchored or h.SeatPart then return end
	if w.fist and (me:GetAttribute("Dressing") or char:GetAttribute("Mount") or char:GetAttribute("Cannon") or char:FindFirstChildOfClass("Tool")) then return end
	local now = os.clock()
	if now < lockTill then queued = { heavy and "heavy" or "hit", now }; return end
	if heavy and not spend(M.heavy.cost) then return end
	local steps = f.st.steps
	if heavy or now > comboAt + 0.55 then combo = 0 end
	combo = heavy and #steps or combo % #steps + 1
	local s, speed, wind = steps[combo], (w.speed or 1) * (char:GetAttribute("Haste") or 1), heavy and M.heavy.wind or 0
	local want = wish(r, h); local reach = w.range * s.reach
	local t = pick(r.Position, want, reach + 7, 75)
	local dir = t and t.dir or want
	lastAim = t and t.m
	Request:FireServer("swing", combo, heavy or false, dir)
	if heavy then local tip = F.tip(char); if tip then burst(tip.Position, 5, C(255, 246, 214), { speed = 3, size = 2.4, life = 0.22, g = 0 }) end end
	F.play(char, "step", { step = s, wind = wind, heavy = heavy })
	lockTill, comboAt = now + wind + s.next / speed, now + wind + s.next / speed
	local hitAt = wind + s.hit / speed
	if not char:GetAttribute("Mount") then
		local dist = t and math.clamp(t.dist - 3.6, 0, s.lunge * 0.55) or s.lunge * 0.2
		glide = { dir = dir, dist = dist, t = 0, dur = hitAt * 0.95 + 0.02, till = now + math.max(hitAt + 0.12, s.dur / speed * 0.6), face = true }
	else glide = nil end
	task.delay(math.max(0, wind + (s.trail and s.trail[1] or s.hit) / speed - 0.03), function() if r.Parent then sound((heavy or s.slam) and "heavy" or "swing", r, 1.12 - math.min(0.35, w.range * 0.016) + combo * 0.03) end end)
	task.delay(hitAt, function()
		if not (r.Parent and h.Health > 0 and f.act and f.act.step == s) then return end
		tiltV = tiltV + math.clamp(math.sin(math.rad(s.edge or 0)), -1, 1) * ((heavy or s.slam) and 0.95 or 0.42); if s.slam then fov = fov + 5 end
		if not s.slam and not s.air then burst(r.Position + dir * 1.5 - V3(0, 2.7, 0), 5, C(190, 168, 136), { tex = "smoke_main", speed = 7, size = 0.6, size2 = 1.6, glow = 0, tr = 0.6, life = 0.45, g = 0 }) end
		predict(char, r, w, s, dir, heavy or s.slam)
		if s.slam then
			local g = workspace:Raycast(r.Position + dir * 4, V3(0, -9, 0), (function() local p = RaycastParams.new(); p.FilterDescendantsInstances = { char, foes, fx }; return p end)())
			if g then ring(g.Position, 7, w.fx or C(230, 214, 180), 0.32); burst(g.Position, 10, C(168, 146, 116), { tex = "smoke_main", speed = 16, size = 1.6, size2 = 3, glow = 0, tr = 0.5, life = 0.7, g = 0 }); kick(0.25) end
			sound("slam", r.Position, 1.1)
		end
	end)
	if heavy then combo = 0 end
end
-- เล็งอยู่: ยิงตรงกลางเป้า  คืน จุดที่โดน, ศัตรูที่อยู่ในเป้า  (wide = บานตามเป้า ใช้ตอนยิงจริง)
local function scope(r, w, wide)
	local c = clean or cam.CFrame; local look = c
	if wide and bloom > 0.05 then look = c * CFrame.Angles(0, 0, math.random() * math.pi * 2) * CFrame.Angles(math.rad(bloom) * math.sqrt(math.random()), 0, 0) end
	local D = look.LookVector; local skip = math.max(0, (r.Position - c.Position):Dot(D)) + 1; local O = c.Position + D * skip
	local rp = RaycastParams.new(); rp.FilterDescendantsInstances = { me.Character, fx, foes }; rp.IgnoreWater = true
	local wall = workspace:Raycast(O, D * w.gun.range, rp); local far = wall and wall.Distance or w.gun.range
	local best, bt = nil, far + 1.5
	each(function(m, er)
		local d = er.Position - O; local t = d:Dot(D)
		if t > 0 and t < bt then local off = d - D * t; if V3(off.X, off.Y * 0.62, off.Z).Magnitude < (touch and 2.4 or 1.8) * size(m) then best, bt = er, t end end
	end)
	return O + D * (best and bt or far), best
end
local function aimAt(r, w) -- จุดเล็งของปืน: เมาส์บนคอม กลางจอบนมือถือ แล้วช่วยดูดเข้าหาศัตรูเล็กน้อย
	if aiming then return scope(r, w) end
	local p = touch and cam.ViewportSize / 2 or UIS:GetMouseLocation()
	local ray = cam:ViewportPointToRay(p.X, p.Y)
	local rp = RaycastParams.new(); rp.FilterDescendantsInstances = { me.Character, fx }
	local hit = workspace:Raycast(ray.Origin, ray.Direction * (w.gun.range + 40), rp)
	local at = hit and hit.Position or ray.Origin + ray.Direction * (w.gun.range + 20)
	local best, bs = nil, touch and 0.965 or 0.992
	each(function(m, er) local d = er.Position - ray.Origin; if d.Magnitude < w.gun.range + 30 then local dot = d.Unit:Dot(ray.Direction); if dot > bs then best, bs = er, dot end end end)
	return best and best.Position or at, best
end
local function reload(w, f, char, a)
	a.ready = os.clock() + w.gun.reload + (a.wait or 0); a.busy = true
	me:SetAttribute("Reload", w.gun.reload)
	task.delay(a.wait or 0, function() if f.w == w then F.play(char, "reload", { dur = w.gun.reload }) end end)
	task.delay(w.gun.reload + (a.wait or 0), function() a.n, a.busy = w.gun.shots, nil end)
end
---------------- ลูกธนูที่บินอยู่ ----------------
local flights, serial = {}, 0
local function arrowGone(a) a.m:Destroy(); for i, x in ipairs(flights) do if x == a then table.remove(flights, i) break end end end
local function flyArrow(plr, id, n, from, vel, q)
	local char, w = plr.Character, G.weapons[id]; local set = RS.Assets.Weapons:FindFirstChild(id)
	if not (char and w and set and set:FindFirstChild("Arrow")) then return end
	local m = Instance.new("Model"); local lead
	for _, p in ipairs(set.Arrow:GetChildren()) do if p:IsA("BasePart") then local c = p:Clone(); c.Anchored, c.CanCollide, c.CanTouch, c.CanQuery = true, false, false, false; c.Parent = m; lead = lead or c end end
	m.WorldPivot = CFrame.identity; m:ScaleTo(1.15)
	local t0, t1 = Instance.new("Attachment"), Instance.new("Attachment"); t0.Position, t1.Position = V3(0, 0.09, 0), V3(0, -0.09, 0)
	local t = Instance.new("Trail"); t.Attachment0, t.Attachment1, t.Lifetime, t.FaceCamera, t.LightEmission, t.MinLength = t0, t1, w.fx and 0.32 or 0.2, true, w.fx and 0.9 or 0.4, 0.05
	t.Color, t.Transparency, t.WidthScale = ColorSequence.new(w.fx or C(255, 248, 226)), NumberSequence.new(w.fx and 0.25 or 0.5, 1), NumberSequence.new(w.fx and 2.4 or 1, 0.2)
	t0.Parent, t1.Parent, t.Parent = lead, lead, lead
	if w.fx then local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Parent = w.fx, 9, 1.6, lead end
	local hand = char:FindFirstChild(w.bow.cross and "RightHand" or "LeftHand")
	local head = 2.4 / vel.Magnitude -- ลูกออกจากคันธนู ไม่ใช่จากกลางตัว
	local a = { m = m, plr = plr, n = n, from = from, vel = vel, t = head, w = w, q = q, off = hand and hand.Position + vel.Unit * 1.4 - A.at(from, vel, head) or V3(), far = A.range(w, q) * 1.3 }
	local rp = RaycastParams.new(); rp.FilterDescendantsInstances = { foes, fx, char }; rp.IgnoreWater = true; rp.RespectCanCollide = true; a.rp, a.p = rp, A.at(from, vel, head)
	m:PivotTo(CFrame.lookAt(a.p + a.off, a.p + a.off + vel)); m.Parent = fx; table.insert(flights, a)
	sound("bow", from, w.bow.cross and 0.8 or 1.15 - q * 0.25)
end
local function stickArrow(a, pos, dir, model)
	if a.stuck then return end
	a.stuck = os.clock() + (model and 2.5 or 6)
	local cf = CFrame.lookAt(pos, pos + dir) * CFrame.new(0, 0, 2.9)
	a.host = model and model:FindFirstChild("HumanoidRootPart"); a.rel = a.host and a.host.CFrame:ToObjectSpace(cf); a.m:PivotTo(cf)
	local col = a.w.fx or C(255, 232, 180)
	if model then burst(pos, 9, col, { speed = 22, size = 0.6 }); burst(pos, 5, C(150, 24, 20), { tex = "smoke_main", speed = 12, size = 0.5, size2 = 0.1, glow = 0, life = 0.35 }); F.foeStop(model, 0.07); sound("hit", pos, 1.25)
	else burst(pos, 6, C(196, 176, 142), { tex = "smoke_main", speed = 8, size = 0.4, size2 = 1.2, glow = 0, tr = 0.4, life = 0.5, g = 0 }); if a.w.fx then burst(pos, 8, col, { speed = 16, size = 0.6 }) end; sound("stick", pos) end
end
Run.Heartbeat:Connect(function(dt)
	for i = #flights, 1, -1 do
		local a = flights[i]
		if a.stuck then
			if os.clock() > a.stuck or a.rel and not a.host.Parent then arrowGone(a) elseif a.rel then a.m:PivotTo(a.host.CFrame * a.rel) end
		else
			a.t = a.t + dt
			local p0, p1 = a.p, A.at(a.from, a.vel, a.t); local v = p1 - p0; a.p = p1
			if v.Magnitude > 1e-3 then
				local dir = v.Unit; local wall = workspace:Raycast(p0, v, a.rp); local far, who = wall and wall.Distance or v.Magnitude, nil
				each(function(m, er) local o = er.Position - p0; local t = math.clamp(o:Dot(dir), 0, far); local off = o - dir * t; if V3(off.X, off.Y * 0.62, off.Z).Magnitude < 1.7 * math.max(1, size(m)) then far, who = t, m end end)
				if who then stickArrow(a, p0 + dir * far, dir, who) elseif wall then stickArrow(a, wall.Position, dir)
				elseif a.t > 6 or (V3(p1.X, 0, p1.Z) - V3(a.from.X, 0, a.from.Z)).Magnitude > a.far then arrowGone(a)
				else local at = p1 + a.off * math.max(0, 1 - a.t / 0.16); a.m:PivotTo(CFrame.lookAt(at, at + dir)) end
			end
		end
	end
end)
local function myArrow(w, id, r, at, q) -- ลูกของเราออกทันที ไม่รอเซิร์ฟเวอร์
	serial = serial + 1; local from = A.from(r); local d = at - from; local far = A.range(w, q); if d.Magnitude > far then at = from + d.Unit * far end
	flyArrow(me, id, serial, from, A.launch(from, at, A.speed(w, q)), q); return serial
end
---------------- ง้างธนู: กดค้าง = ง้าง ปล่อย = ยิง ----------------
local pull -- { t เริ่มง้าง, w, f, min = ปล่อยเองเมื่อง้างถึงเท่านี้ }
local function pulled() return pull and math.clamp((os.clock() - pull.t) / pull.w.bow.draw, 0, 1) or 0 end
local function unpull() if pull then pull.f.pull0, pull.f.aimP = nil, nil; pull = nil end end
local function startPull(auto)
	local char, r, h = body(); local w, f = weapon()
	if pull or not (char and w and w.bow and f.st) or r.Anchored or h.SeatPart then return end
	local now = os.clock(); if now < lockTill then return end
	if f.act and f.act.kind ~= "roll" then f.act = nil end
	pull = { t = now, w = w, f = f, id = f.id, min = auto }; f.pull0 = now; f.fight = now + 4.5; glide = nil
	Request:FireServer("draw"); sound("pull", r)
end
local function loose()
	local char, r = body(); local p, q = pull, pulled(); unpull(); if not (p and char) then return end
	local at; if aiming then at = scope(r, p.w, true); bloom = bloom + 1.4; recoil = recoil + 0.012 else at = aimAt(r, p.w) end
	local s, now, d = p.f.st.steps[1], os.clock(), at - r.Position
	Request:FireServer("shoot", at, q, myArrow(p.w, p.id, r, at, q))
	F.play(char, "step", { step = s, pitch = math.clamp(math.deg(math.atan2(d.Y, V3(d.X, 0, d.Z).Magnitude)), -38, 48) })
	lockTill = now + A.LATE; kick(0.12 + 0.22 * q, 1 + 2 * q)
end
local function letGo() if pull then if pulled() >= A.MIN then loose() else pull.min = pull.min or A.MIN end end end
Run.Heartbeat:Connect(function()
	if not pull then return end
	local char, r, h = body(); local w, f = weapon()
	if not char or w ~= pull.w or f ~= pull.f or r.Anchored or h.SeatPart then unpull(); return end
	if pull.min and pulled() >= pull.min then loose(); return end
	local at = aimAt(r, w); local d = at - r.Position; pull.at = at; local flat = V3(d.X, 0, d.Z)
	f.aimP = math.deg(math.atan2(d.Y, math.max(1, flat.Magnitude))) + math.min(8, flat.Magnitude * 0.03)
end)
local function shoot()
	local char, r, h = body()
	local w, f = weapon()
	if not (char and w and w.gun and f.st) or r.Anchored or h.SeatPart then return end
	local now = os.clock()
	local a = ammo[f.id]; if not a then a = { n = w.gun.shots, ready = 0 }; ammo[f.id] = a end
	if now < lockTill or a.busy or now < a.ready then if now >= lockTill - 0.25 and not a.busy then queued = { "hit", now } end return end
	local at; if aiming then at = scope(r, w, true); bloom = bloom + (w.gun.shots == 1 and 2.2 or 1.1); recoil = recoil + (w.gun.shots == 1 and 0.05 or 0.02) else at = aimAt(r, w) end
	local i = (w.gun.shots - a.n) % #f.st.steps + 1
	local s = f.st.steps[i]
	if w.bow then f.slack = now + s.next + 0.4; Request:FireServer("shoot", at, 1, myArrow(w, f.id, r, at, 1)) else Request:FireServer("shoot", at) end
	a.n = a.n - 1; lockTill = now + s.next
	F.play(char, "step", { step = s })
	local d = at - r.Position; d = V3(d.X, 0, d.Z)
	glide = { dir = d.Magnitude > 0.5 and d.Unit or r.CFrame.LookVector, dist = 0, t = 0, dur = 0.2, till = now + s.dur * 0.8, face = true, snap = true }
	kick(w.gun.shots == 1 and 0.8 or 0.4, w.gun.shots == 1 and 4 or 1.5)
	if a.n <= 0 then a.wait = s.next + 0.08; reload(w, f, char, a) end
end
-- ให้ท่าอาชีพใช้: พุ่ง (look = หันไปอีกทางขณะเคลื่อน), ห้ามฟันระหว่างออกท่า, จุดเล็ง
function Fx.dash(dir, dist, dur, look) glide = { dir = dir, dist = dist, t = 0, dur = dur, till = os.clock() + dur + 0.08, face = true, look = look, even = true, snap = true } end
function Fx.hold(t) lockTill = math.max(lockTill, os.clock() + t); queued = nil; combo = 0 end
function Fx.aim()
	local char, r, h = body(); if not r then return end
	local w = weapon(); if w and w.gun then return (aimAt(r, w)) end
	local dir = wish(r, h); local t = pick(r.Position, dir, 45, 75)
	return t and t.r.Position or r.Position + dir * 20
end
local function attack(heavy)
	local w = weapon()
	if w and w.bow and not w.bow.cross then startPull(heavy and 1 or nil) elseif w and w.gun then shoot() elseif w then swing(heavy) end
end
local function roll()
	local char, r, h = body()
	if not char or char:GetAttribute("Mount") or r.Anchored or h.SeatPart or h.FloorMaterial == Enum.Material.Air then return end
	local now = os.clock()
	if now < dodgeTill then return end
	if not spend(M.dodge.cost) then return end
	unpull(); dodgeTill = now + M.dodge.wait; lockTill = now + M.dodge.dur * 0.8; queued = nil; combo = 0
	local flat = function(v) v = V3(v.X, 0, v.Z); return v.Magnitude > 0.05 and v.Unit or nil end
	local still = h.MoveDirection.Magnitude < 0.2
	local look = not still and flat(cam.CFrame.LookVector) or flat(r.CFrame.LookVector) or V3(0, 0, -1)
	local dir = still and -look or flat(h.MoveDirection) or -look
	local way = M.dodgeWay(dir, look)
	Request:FireServer("dodge", dir, way)
	F.play(char, "roll", { way = way })
	glide = { dir = dir, dist = M.dodge.speed * M.dodge.dur * M.dodge.far[way], t = 0, dur = M.dodge.dur * 0.86, till = now + M.dodge.dur * 0.9, face = true, look = way == "back" and -dir or way ~= "front" and look or nil, even = true, snap = true }
	if way == "right" or way == "left" then tiltV = tiltV + (way == "right" and -0.5 or 0.5) end
	task.delay(M.dodge.dur * 0.74, function() if r.Parent then burst(r.Position - V3(0, 2.6, 0), 6, C(190, 168, 136), { tex = "smoke_main", speed = 8, size = 0.8, size2 = 2, glow = 0, tr = 0.6, life = 0.5, g = 0 }) end end)
	sound("roll", r); burst(r.Position - V3(0, 2.6, 0), 7, C(190, 168, 136), { tex = "smoke_main", speed = 9, size = 1, size2 = 2.4, glow = 0, tr = 0.55, life = 0.6, g = 0 }); fov = fov + 6
end

---------------- เล็งปืน ----------------
local held2 = false -- เมาส์ขวาหรือ L2 ค้างอยู่
local ag = U.new("ScreenGui", { Name = "Aim", ResetOnSpawn = false, ScreenInsets = Enum.ScreenInsets.None, DisplayOrder = 4, Enabled = false }, me:WaitForChild("PlayerGui"))
local cross = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(0, 0), BackgroundTransparency = 1 }, ag)
local grow = U.new("UIScale", {}, cross)
local WHITE, HOT = C(255, 255, 255), C(255, 74, 58)
local function tick(w, h, rot, z) local b = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(w, h), Rotation = rot or 0, BackgroundColor3 = WHITE, BorderSizePixel = 0, ZIndex = z or 2 }, cross); U.new("UIStroke", { Thickness = 1.5, Color = C(0, 0, 0), Transparency = 0.45 }, b); return b end
local ticks = { { tick(12, 3), 1, 0 }, { tick(12, 3), -1, 0 }, { tick(3, 12), 0, 1 }, { tick(3, 12), 0, -1 } }
local dot = tick(4, 4); U.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, dot)
local hits, hitAt, hitHead = {}, -9, false
for i, s in ipairs({ { 1, 1, 45 }, { -1, 1, -45 }, { 1, -1, -45 }, { -1, -1, 45 } }) do local b = tick(13, 3, s[3], 3); b.Position = UDim2.fromOffset(s[1] * 19, s[2] * 19); b.Visible = false; hits[i] = b end
-- วงบรรจุกระสุน: ครึ่งขวาแล้วครึ่งซ้าย
local ring2 = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(72, 72), BackgroundTransparency = 1, Visible = false }, cross)
local halves, arcs = {}, {}
for i = 1, 2 do
	local clip = U.new("Frame", { Position = UDim2.fromScale(i == 1 and 0.5 or 0, 0), Size = UDim2.fromScale(0.5, 1), BackgroundTransparency = 1, ClipsDescendants = true }, ring2)
	for n = 1, 2 do
		local c = U.new("Frame", { Position = UDim2.new(0, i == 1 and -32 or 4, 0, 4), Size = UDim2.fromOffset(64, 64), BackgroundTransparency = 1, ZIndex = n }, clip); U.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, c)
		local st = U.new("UIStroke", { Thickness = 4, Color = n == 1 and C(0, 0, 0) or C(255, 200, 69), Transparency = n == 1 and 0.6 or 0 }, c); if n == 2 then arcs[i] = st end
		if n == 2 then halves[i] = U.new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.499, 0), NumberSequenceKeypoint.new(0.5, 1), NumberSequenceKeypoint.new(1, 1) }) }, st) end
	end
end
local function canAim()
	local char, r, h = body(); local w, f = weapon()
	if not (char and w and w.gun and f.st) or r.Anchored or h.SeatPart or char:GetAttribute("Cannon") or cam.CameraType ~= Enum.CameraType.Custom then return end
	return char, r, h, w, f
end
function view()
	local char, r, h = body(); local w, f = weapon()
	return char, char ~= nil and w ~= nil and f.fight > os.clock() and not f.stowed and not char:GetAttribute("Mount") and not h.SeatPart and not r.Anchored, aiming
end
local turned = false
Run:BindToRenderStep("CombatAim", Enum.RenderPriority.Camera.Value + 3, function(dt)
	if held2 and not (UIS:IsMouseButtonPressed(Enum.UserInputType.MouseButton2) or UIS:IsGamepadButtonDown(Enum.UserInputType.Gamepad1, Enum.KeyCode.ButtonL2)) then held2 = false end
	local char, r, h, w, f = canAim(); if not char then aimTap = false end
	local on = char ~= nil and (held2 or aimTap or aimForce)
	if on ~= aiming then
		aiming = on
		if on then bloom = M.aim.raise elseif not touch then UIS.MouseBehavior = Enum.MouseBehavior.Default end
		if not touch then UIS.MouseIconEnabled = not on end
		if not on then local c = me.Character; local g = c and F.of(c); if g then g.aim = nil end end
	end
	local q = pulled(); ag.Enabled = on or pull ~= nil
	if pull then ring2.Visible = true; local a = q * 360; halves[1].Rotation = math.min(180, a); halves[2].Rotation = math.max(180, a) end
	for _, s in ipairs(arcs) do s.Color = pull and q >= 1 and HOT or C(255, 200, 69) end
	for _, t in ipairs(ticks) do t[1].Visible = on end
	if not on and pull then local m = UIS:GetMouseLocation(); cross.Position = touch and UDim2.fromScale(0.5, 0.5) or UDim2.fromOffset(m.X, m.Y); grow.Scale = 0.75 else cross.Position = UDim2.fromScale(0.5, 0.5) end
	if not on then return end
	if not touch then UIS.MouseBehavior = Enum.MouseBehavior.LockCenter end
	f.fight = math.max(f.fight, os.clock() + 1.5); f.aim = math.deg(math.asin(math.clamp((clean or cam.CFrame).LookVector.Y, -1, 1)))
	bloom = near(bloom, h.MoveDirection.Magnitude > 0.2 and M.aim.walk or 0, M.aim.settle, dt)
	local _, foe = scope(r, w); local a = ammo[f.id]; local busy = a and a.busy
	local col = busy and C(185, 185, 185) or foe and HOT or WHITE
	grow.Scale = math.max(1, cam.ViewportSize.Y / 700)
	local gap = 8 + math.tan(math.rad(bloom)) / math.tan(math.rad(cam.FieldOfView / 2)) * cam.ViewportSize.Y / 2 / grow.Scale
	for _, t in ipairs(ticks) do t[1].Position = UDim2.fromOffset(t[2] * (gap + 6), t[3] * (gap + 6)); t[1].BackgroundColor3 = col end; dot.BackgroundColor3 = col
	local show = os.clock() - hitAt < 0.22; for _, b in ipairs(hits) do b.Visible = show; b.BackgroundColor3 = hitHead and C(255, 210, 80) or HOT end
	ring2.Visible = busy == true or pull ~= nil
	if busy then local p = math.clamp(1 - (a.ready - os.clock()) / w.gun.reload, 0, 1) * 360; halves[1].Rotation = math.min(180, p); halves[2].Rotation = math.max(180, p) end
end)
-- ตัวหันตามเป้าเล็ง
Run.PreSimulation:Connect(function(dt)
	local char, r, h = body()
	if (aiming or pull) and char and not glide and not char:GetAttribute("Mount") then
		h.AutoRotate = false; turned = true
		local l = aiming and cam.CFrame.LookVector or pull.at and pull.at - r.Position or r.CFrame.LookVector; l = V3(l.X, 0, l.Z); if l.Magnitude > 0.05 then r.CFrame = r.CFrame:Lerp(CFrame.lookAt(r.Position, r.Position + l), 1 - math.exp(-dt * 26)) end
	elseif turned and not glide then turned = false; if h then h.AutoRotate = true end end
end)

---------------- ปุ่ม ----------------
local holding = false
local function press(name, down)
	if name == "hit" then holding = down; if not down then letGo() end end
	if not down or me:GetAttribute("Trial") == "hawk" and name ~= "roll" then return end -- ด่านยิงเป้า: คลิก = ยิงเป้า
	if name == "aim" then aimTap = not aimTap elseif name == "hit" then attack(false) elseif name == "heavy" then attack(true) elseif name == "roll" then roll() end
end
UIS.InputBegan:Connect(function(i, busy)
	if busy or UIS:GetFocusedTextBox() then return end
	local k = i.KeyCode
	if (i.UserInputType == Enum.UserInputType.MouseButton2 or k == Enum.KeyCode.ButtonL2) and canAim() then held2 = true
	elseif i.UserInputType == Enum.UserInputType.MouseButton1 or k == Enum.KeyCode.ButtonR2 or k == Enum.KeyCode.ButtonX then press("hit", true)
	elseif k == Enum.KeyCode.F or k == Enum.KeyCode.ButtonY then press("heavy", true)
	elseif k == Enum.KeyCode.Q or k == Enum.KeyCode.ButtonB then press("roll", true)
	elseif k == Enum.KeyCode.R then local w, f = weapon(); local a = w and w.gun and ammo[f.id]; if a and not a.busy and a.n < w.gun.shots then a.wait = 0; a.n = 0; reload(w, f, me.Character, a) end end
end)
UIS.InputEnded:Connect(function(i) if i.UserInputType == Enum.UserInputType.MouseButton1 or i.KeyCode == Enum.KeyCode.ButtonR2 or i.KeyCode == Enum.KeyCode.ButtonX then press("hit", false) end end)
-- ปุ่มมือถือ: วงกลมใหญ่ = ตี (กดค้างได้), วงเล็ก = ฟันหนัก และหลบ
local pad = U.new("Frame", { AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -178, 1, -14), Size = UDim2.fromOffset(150, 170), BackgroundTransparency = 1, Visible = false }, root)
local function round(text, x, y, s, name, color)
	local b = U.button({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(x, y), Size = UDim2.fromOffset(s, s), Text = text, TextSize = s > 80 and 24 or 17, BackgroundTransparency = 0.25, BackgroundColor3 = color }, pad)
	for _, c in ipairs(b:GetChildren()) do if c:IsA("UICorner") then c.CornerRadius = UDim.new(0.5, 0) end end
	b.InputBegan:Connect(function(i) if i.UserInputType == Enum.UserInputType.Touch or i.UserInputType == Enum.UserInputType.MouseButton1 then press(name, true) end end)
	b.InputEnded:Connect(function(i) if i.UserInputType == Enum.UserInputType.Touch or i.UserInputType == Enum.UserInputType.MouseButton1 then press(name, false) end end)
	return b
end
local aimBtn
if touch then round("ตี", 92, 112, 96, "hit", U.red); round("หนัก", 26, 54, 62, "heavy", U.bg); round("หลบ", 14, 134, 62, "roll", U.bg); aimBtn = round("เล็ง", 98, 30, 62, "aim", U.bg) end

---------------- ขยับตัวตอนโจมตี ----------------
-- ลดการเดินด้วยปุ่มระหว่างออกท่า (ไม่แตะ WalkSpeed เพราะระบบขี่สัตว์ใช้อยู่)
Run:BindToRenderStep("CombatMove", Enum.RenderPriority.Input.Value + 5, function()
	local _, _, h = body()
	if h and glide and os.clock() < glide.till and not h.SeatPart then h:Move(V3()) end
end)
Run.PreSimulation:Connect(function(dt)
	local char, r, h = body()
	local now = os.clock()
	if now - usedAt > 0.6 then stam = math.min(maxStam(), stam + (me:GetAttribute("StamRegen") or 24) * dt) end
	if glide and (not char or now > glide.till) then if h then h.AutoRotate = true end; glide = nil end
	if glide and char and not char:GetAttribute("Mount") then
		h.AutoRotate = false
		local f = F.of(char); local frozen = f and (f.freeze or 0) > now
		if glide.face then
			local want = CFrame.lookAt(r.Position, r.Position + (glide.look or glide.dir))
			r.CFrame = r.CFrame:Lerp(want, 1 - math.exp(-dt * (glide.snap and 40 or 24)))
		end
		glide.t = glide.t + (frozen and 0 or dt)
		local u, v = glide.t / glide.dur, r.AssemblyLinearVelocity
		local sp = 0
		if u < 1 and not frozen then sp = glide.dist / glide.dur * (glide.even and 1.35 - 0.7 * u or 2 * math.sin(math.pi * u) ^ 2) end
		r.AssemblyLinearVelocity = V3(glide.dir.X * sp, v.Y, glide.dir.Z * sp)
	end
	-- กดค้าง = ตีต่อเนื่อง และจำปุ่มที่กดล่วงหน้าไว้สั้น ๆ
	if char and now >= lockTill then
		if queued and now - queued[2] < 0.38 then local q = queued[1]; queued = nil; attack(q == "heavy") elseif holding then attack(false) end
	end
end)
-- เครื่องหมายเป้าหมาย และค่าให้หน้าจอหลักวาดหลอดความอึด
task.spawn(function()
	while true do
		task.wait(0.07)
		me:SetAttribute("Stam", math.floor(stam * 4) / 4)
		local char, r, h = body(); local w, f = weapon()
		if aimBtn then aimBtn.Visible = w ~= nil and w.gun ~= nil; aimBtn.BackgroundColor3 = aiming and U.gold or U.bg end
		pad.Visible = touch and char ~= nil and w ~= nil and not r.Anchored
		local t = char and w and not w.gun and pick(r.Position, wish(r, h), w.range + 14, 80) or nil
		mark.Enabled = t ~= nil
		if char and w and f.fight > os.clock() and pick(r.Position, wish(r, h), w.gun and 60 or 24, 180) then f.fight = math.max(f.fight, os.clock() + 1.5) end -- ศัตรูยังอยู่ใกล้ ไม่เก็บอาวุธ
		if t then mark.Adornee = t.r; mark.StudsOffsetWorldSpace = V3(0, 4.4 * size(t.m), 0) end
		local a = w and w.gun and (ammo[f.id] or { n = w.gun.shots }); me:SetAttribute("Ammo", a and (not w.bow and (a.busy and "กำลังบรรจุ..." or "กระสุน " .. a.n .. "/" .. w.gun.shots) or a.busy and "กำลังขึ้นสาย..." or nil) or nil)
	end
end)
-- ใช้ตอนทดสอบ และให้อุปกรณ์อื่นสั่งได้
local function hook(char)
	local function on(t) if t:IsA("Tool") and t:GetAttribute("WeaponId") then sound("draw", char:FindFirstChild("Head"), 1.1); if not t:GetAttribute("Hooked") then t:SetAttribute("Hooked", true); t.Activated:Connect(function() local w = weapon(); if not (w and w.bow and not w.bow.cross) then attack(false) end end) end end end
	char.ChildAdded:Connect(on); for _, t in ipairs(char:GetChildren()) do on(t) end
	combo, lockTill, glide, queued, holding, stam = 0, 0, nil, nil, false, maxStam()
end
if me.Character then hook(me.Character) end
me.CharacterAdded:Connect(hook)
workspace:GetAttributeChangedSignal("CombatTest"):Connect(function() local v = workspace:GetAttribute("CombatTest"); if v and Run:IsStudio() then if v:find("aim") then aimForce = v == "aim1" elseif v:find("hold") then press("hit", v == "hold1") else press((v:gsub("%d", "")), true); if v:find("hit") then holding = false end end end end)

---------------- หลอดเลือดบอส ----------------
local bar = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 2), Size = UDim2.fromOffset(touch and 380 or 520, 52), BackgroundTransparency = 1, Visible = false }, root)
local bName = U.label({ Size = UDim2.new(1, 0, 0, 24), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 20, TextColor3 = U.gold, TextStrokeTransparency = 0.3, RichText = true, Text = "" }, bar)
local bBack = U.round(U.new("Frame", { Position = UDim2.fromOffset(0, 28), Size = UDim2.new(1, 0, 0, 9), BackgroundColor3 = C(0, 0, 0), BackgroundTransparency = 0.45 }, bar), 4)
local bSlow = U.round(U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = C(255, 214, 140) }, bBack), 4)
local bFill = U.round(U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = U.red }, bBack), 4)
local shown, slow = nil, 1
local red = {}
local hurtGui = Instance.new("ScreenGui"); hurtGui.Name, hurtGui.IgnoreGuiInset, hurtGui.ResetOnSpawn, hurtGui.DisplayOrder, hurtGui.Parent = "Hurt", true, false, 0, me:WaitForChild("PlayerGui")
for i, s in ipairs({ { 0, 0, 1, 0.22, 90 }, { 0, 0.78, 1, 0.22, 270 }, { 0, 0, 0.16, 1, 0 }, { 0.84, 0, 0.16, 1, 180 } }) do
	red[i] = U.new("Frame", { Position = UDim2.fromScale(s[1], s[2]), Size = UDim2.fromScale(s[3], s[4]), BackgroundColor3 = C(150, 10, 8), BackgroundTransparency = 1, ZIndex = 0 }, hurtGui)
	U.new("UIGradient", { Rotation = s[5], Transparency = NumberSequence.new(0, 1) }, red[i])
end
local pain = 0
Run.RenderStepped:Connect(function(dt)
	pain = pain * math.exp(-dt * 3.2)
	local _, r, h = body()
	local low = h and h.Health / h.MaxHealth < 0.25 and 0.35 + math.sin(os.clock() * 4) * 0.1 or 0
	for _, f in ipairs(red) do f.BackgroundTransparency = 1 - math.min(0.75, math.max(pain, low)) end
	local best, bd = nil, 95
	if r then each(function(m, er) if m:GetAttribute("Boss") then local d = (er.Position - r.Position).Magnitude; if d < bd then best, bd = m, d end end end) end
	bar.Visible = best ~= nil
	if best then
		local e, hum = G.enemies[best:GetAttribute("Enemy")], best:FindFirstChildOfClass("Humanoid")
		local v = math.clamp(hum.Health / hum.MaxHealth, 0, 1)
		if shown ~= best then shown, slow = best, v; bName.Text = e.name .. '  <font size="14" color="#E8D0A8">' .. (e.title or "") .. "  ·  แนะนำเลเวล " .. (e.level or 1) .. "</font>" end
		slow = math.max(v, slow - dt * 0.22)
		bFill.Size, bSlow.Size = UDim2.fromScale(v, 1), UDim2.fromScale(slow, 1)
	else shown = nil end
end)
local function word(text, color)
	local l = U.label({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.6), Size = UDim2.fromOffset(300, 36), Text = text, TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 26, TextColor3 = color, TextStrokeTransparency = 0.2 }, root)
	Tween:Create(l, TweenInfo.new(0.8), { Position = UDim2.fromScale(0.5, 0.54), TextTransparency = 1, TextStrokeTransparency = 1 }):Play(); Debris:AddItem(l, 0.85)
end

-- เสียงหวีดของเปรต (วงแผ่ออก) และผมพรายที่ฉุดเข้า (วงหุบเข้า)
local function howl(r, what, t, far)
	task.spawn(function()
		for i = 0, 2 do
			task.wait(i == 0 and t * 0.35 or t * 0.25); if not r.Parent then return end
			local y = r.Parent:GetAttribute("Stand") or 3; local at = CFrame.new(r.Position - V3(0, y - 1 - i, 0)) * FLAT; local pull = what == "pull"
			local p = part(pull and V3(0.2, far * 2, far * 2) or V3(0.2, 4, 4), at, pull and C(60, 210, 190) or C(200, 214, 206), 0.8, nil, Enum.PartType.Cylinder)
			Tween:Create(p, TweenInfo.new(0.55), { Size = pull and V3(0.2, 3, 3) or V3(0.2, far * 2, far * 2), Transparency = 1 }):Play(); Debris:AddItem(p, 0.6)
			sound(pull and "roll" or "hurt", r, pull and 0.6 or 0.5)
		end
	end)
end
-- ขวานฟ้าของรามสูร หมุนออกไปแล้ววกกลับ
local function flyAxe(from, dir, far, T)
	if (from - cam.CFrame.Position).Magnitude > 220 then return end
	local bits = { { V3(0.5, 7, 0.5), CFrame.new(), C(120, 84, 50), Enum.Material.Wood }, { V3(0.5, 3.2, 3), CFrame.new(0, 2.4, 1.7), C(110, 200, 235) }, { V3(0.5, 3.2, 3), CFrame.new(0, 2.4, -1.7), C(110, 200, 235) }, { V3(0.7, 1.2, 1.2), CFrame.new(0, 2.4, 0), C(255, 190, 80) } }
	for i, b in ipairs(bits) do bits[i] = { part(b[1], CFrame.new(from), b[3], 0, b[4]), b[2] } end
	task.spawn(function()
		local t0, n = os.clock(), 0; local side = CFrame.lookAt(V3(), dir)
		while os.clock() - t0 < T do
			local u = (os.clock() - t0) / T; local at = from + dir * far * math.sin(math.pi * u) + V3(0, 1, 0); local cf = CFrame.new(at) * side * CFrame.Angles(-u * 34, 0, 0)
			for _, b in ipairs(bits) do b[1].CFrame = cf * b[2] end
			n = n + 1; if n % 9 == 0 then Fx.bolt(at, at + V3(math.random(-6, 6), -2.5, math.random(-6, 6)), C(170, 226, 255), 0.18); if n % 18 == 0 then sound("heavy", at, 0.8) end end
			Run.Heartbeat:Wait()
		end
		for _, b in ipairs(bits) do b[1]:Destroy() end
	end)
end

---------------- เหตุการณ์จากเซิร์ฟเวอร์ ----------------
local EFFECT = { slow = C(150, 226, 255), burn = C(255, 130, 50), chain = C(200, 160, 255), drain = C(110, 255, 190), veil = C(214, 230, 240) }
Event.OnClientEvent:Connect(function(kind, a, b, c, d, e, f)
	if kind == "swing" then
		local char = a.Character; local w = b == "fist" and G.fist or G.weapons[b]
		if char and w then local s = M.of(w).steps[c]; F.play(char, "step", { step = s, wind = d and M.heavy.wind or 0 }); local r = char:FindFirstChild("HumanoidRootPart"); if r then sound("swing", r) end end
	elseif kind == "blocked" then word(a and "กันได้ทั้งหมด!" or "กันได้!", C(255, 224, 130)); local _, r = body(); if r then burst(r.Position + r.CFrame.LookVector * 2.4 + V3(0, 0.6, 0), 12, C(255, 226, 140), { speed = 22, size = 0.7 }); sound("draw", r, 1.5) end
	elseif kind == "roll" then if a.Character then F.play(a.Character, "roll", { way = M.dodge.far[c] and c or "front" }) end
	elseif kind == "draw" then local f = a.Character and F.of(a.Character); if f and f.st and f.st.pull then f.act = nil; f.pull0 = os.clock(); f.fight = os.clock() + 4.5 end
	elseif kind == "arrowFly" then
		if a == me or not a.Character then return end
		local g, w = F.of(a.Character), G.weapons[b]; if g then g.pull0 = nil; if w.bow.cross then g.slack = os.clock() + w.gun.reload + 0.5 end; if g.st then F.play(a.Character, "step", { step = M.of(w).steps[1] }) end end
		flyArrow(a, b, c, d, e, f)
	elseif kind == "arrowHit" then
		for _, x in ipairs(flights) do if x.plr == a and x.n == b then stickArrow(x, c, A.dir(x.vel, x.t), d); break end end
		if a == me and d then hitAt, hitHead = os.clock(), e == true; if e then word("เข้าหัว!", C(255, 210, 80)) end end
	elseif kind == "gun" then
		local char, w = a.Character, G.weapons[b]
		if not char then return end
		local s = M.of(w).steps[c]
		if a ~= me then F.play(char, "step", { step = s }) elseif e then hitAt, hitHead = os.clock(), f == true; if f then word("เข้าหัว!", C(255, 210, 80)) end end
		task.delay(a == me and 0 or s.hit, function()
			local tip = F.tip(char, s.left) or char:GetPivot() * CFrame.new(0, 1, -3)
			burst(tip.Position, 10, C(255, 200, 110), { speed = 26, size = 1.1, life = 0.18 }); burst(tip.Position, 9, C(214, 208, 198), { tex = "smoke_main", speed = 9, size = 0.8, size2 = 3, glow = 0, tr = 0.45, life = 1.1, g = 3 })
			local l = Instance.new("PointLight"); l.Range, l.Brightness, l.Color = 18, 5, C(255, 190, 100); local at = burst(tip.Position, 0, C(255, 255, 255)); l.Parent = at; Tween:Create(l, TweenInfo.new(0.12), { Brightness = 0 }):Play()
			local t = part(V3(0.09, 0.09, (d - tip.Position).Magnitude), CFrame.lookAt(tip.Position:Lerp(d, 0.5), d), C(255, 226, 170), 0.35); Tween:Create(t, TweenInfo.new(0.16), { Transparency = 1 }):Play(); Debris:AddItem(t, 0.18)
			burst(d, 10, e and C(255, 90, 60) or C(210, 190, 160), { speed = 18, size = 0.6 }); sound("gun", tip.Position, w.gun.shots == 1 and 0.85 or 1.2)
		end)
	elseif kind == "eact" then
		if not a or not a.Parent then return end
		F.foeAct(a, b, c, d)
		local r = a:FindFirstChild("HumanoidRootPart"); local hum = a:FindFirstChildOfClass("Humanoid")
		if not r or (r.Position - cam.CFrame.Position).Magnitude > 160 then return end
		local ground = r.Position - V3(0, a:GetAttribute("Stand") or 3 * a:GetScale(), 0)
		if e and e.r then danger(e.at or ground, e.r, c); if b == "wail" or b == "pull" then howl(r, b, c, e.r) end elseif e and e.dir then lane(ground, e.dir, e.far, e.wide, c)
		elseif b == "swing" then task.delay(math.max(0, c - 0.22), function() local h2 = a:FindFirstChild("Right Arm"); if h2 then burst(F.foeTip(a) or (h2.CFrame * CFrame.new(0, -1, -1)).Position, 3, C(255, 80, 60), { speed = 2, size = 2.2, life = 0.2, g = 0 }) end; task.wait(0.2); if r.Parent then sound("swing", r, 0.8) end end)
		elseif b == "blink" then burst(r.Position, 26, C(150, 116, 255), { tex = "smoke_main", speed = 12, size = 2, size2 = 4, life = 0.8, g = 0, tr = 0.3 })
		elseif b == "stun" then word("เสียหลัก! ตีเลย", C(255, 226, 120)) end
	elseif kind == "hit" then if d then word("คริติคอล!", C(255, 170, 70)) end
	elseif kind == "fx" then local r = b and b:FindFirstChild("HumanoidRootPart"); if r then burst(r.Position, 10, EFFECT[a], { tex = a == "burn" and "fire_main" or a == "chain" and "sparkles_main" or "smoke_main", speed = 9, size = 1.2, life = 0.6, tr = 0.3, g = 6 }) end
	elseif kind == "clang" then burst(a, 8, C(255, 226, 150), { speed = 18, size = 0.6 }); sound("draw", a, 1.7)
	elseif kind == "arrow" then
		local p = d and part(V3(0.7, 0.7, 0.7), CFrame.new(a), C(120, 112, 102), 0, Enum.Material.Slate) or part(V3(0.16, 0.16, 2.6), CFrame.lookAt(a, b), C(90, 240, 180), 0, Enum.Material.Neon); sound("swing", a, 1.6) -- d = ก้อนหินจากหนังสติ๊ก
		task.spawn(function() local t0 = os.clock(); while os.clock() - t0 < c do p.CFrame = CFrame.lookAt(a:Lerp(b, (os.clock() - t0) / c), b + (b - a).Unit); Run.Heartbeat:Wait() end; p:Destroy(); burst(b, 7, d and C(150, 142, 130) or C(120, 255, 200), { speed = 12, size = 0.5 }) end)
	elseif kind == "arc" then bolt(a, b, C(206, 170, 255))
	elseif kind == "quake" then
		ring(a, b, C(255, 180, 110), 0.45); burst(a, 30, C(150, 126, 100), { tex = "smoke_main", speed = 40, size = 3, size2 = 6, glow = 0, tr = 0.4, life = 1, g = 0 }); sound("slam", a, 0.7)
		local d0 = (a - cam.CFrame.Position).Magnitude; if d0 < 90 then kick(1.3 * (1 - d0 / 90)) end
	elseif kind == "yank" then
		local _, r, h = body(); if r then h:ChangeState(Enum.HumanoidStateType.Freefall); r.AssemblyLinearVelocity = a end
	elseif kind == "axe" then flyAxe(a, b, c, d)
	elseif kind == "fall" and a == "zap" then
		danger(c, d, e)
		task.delay(e, function()
			local far = (c - cam.CFrame.Position).Magnitude; if far > 240 then return end
			local p, q = c + V3(math.random(-8, 8), 46, math.random(-8, 8)), nil; Fx.bolt(p, c, C(196, 232, 255), 0.7); Fx.bolt(p + V3(3, 0, 2), c, C(120, 200, 255), 0.3)
			ring(c, d, C(150, 220, 255), 0.3); burst(c, 14, C(190, 232, 255), { speed = 30, size = 0.8, life = 0.4 }); sound("slam", c, 1.7)
			if far < 60 then kick(0.4) end
		end)
	elseif kind == "fall" and a == "loot" then -- จ่าฝูงลิงปาของจากถุง: มะพร้าว กล้วย หม้อดิน สลับกัน
		danger(c, d, e)
		local w = math.random(3); local p = part(w == 2 and V3(1.1, 1, 3) or V3(2.4, 2.4, 2.4), CFrame.new(b), w == 1 and C(110, 72, 42) or w == 2 and C(242, 198, 50) or C(168, 96, 62), 0, Enum.Material.SmoothPlastic, w ~= 2 and Enum.PartType.Ball or nil)
		task.spawn(function()
			local t0 = os.clock()
			while os.clock() - t0 < e do local u = (os.clock() - t0) / e; p.CFrame = CFrame.new(b:Lerp(c, u) + V3(0, math.sin(math.pi * u) * 18, 0)) * CFrame.Angles(u * 9, u * 6, 0); Run.Heartbeat:Wait() end
			local tone = p.Color; p:Destroy(); ring(c, d, C(240, 214, 160), 0.3); burst(c, 12, tone, { speed = 22, size = 0.8, life = 0.5 }); sound("slam", c, 1.5)
			if (c - cam.CFrame.Position).Magnitude < 60 then kick(0.25) end
		end)
	elseif kind == "fall" then
		danger(c, d, e)
		local rock = a == "rocks"; local tone = a == "pool" and C(90, 220, 230) or C(170, 140, 255); local p = part(rock and V3(4, 3.6, 4.2) or V3(2, 2, 2), CFrame.new(b), rock and C(96, 88, 80) or (a == "pool" and tone or C(150, 116, 255)), 0, rock and Enum.Material.Slate or Enum.Material.Neon, rock and Enum.PartType.Block or Enum.PartType.Ball)
		task.spawn(function()
			local t0 = os.clock()
			while os.clock() - t0 < e do local u = (os.clock() - t0) / e; p.CFrame = CFrame.new(b:Lerp(c, u) + V3(0, math.sin(math.pi * u) * 26, 0)) * CFrame.Angles(u * 7, u * 5, 0); Run.Heartbeat:Wait() end
			p:Destroy(); ring(c, d, rock and C(220, 190, 150) or tone, 0.3); burst(c, 14, rock and C(130, 116, 100) or tone, { tex = "smoke_main", speed = 24, size = 2, size2 = 4, glow = rock and 0 or 0.8, tr = 0.35, life = 0.7, g = 0 }); sound("slam", c, 1.2)
			if (c - cam.CFrame.Position).Magnitude < 60 then kick(0.35) end
		end)
	elseif kind == "hurt" then
		local _, _, hh = body(); pain = math.min(0.8, pain + 0.12 + 1.6 * a / (hh and hh.MaxHealth or 100)); kick((c and 1 or 0.45) * (me:GetAttribute("Steady") and 0.25 or 1)); if me.Character then if not me:GetAttribute("Steady") then F.flinch(me.Character, math.random() < 0.5 and 1 or -1) end; sound("hurt", me.Character:FindFirstChild("Head")) end
	elseif kind == "dodged" then stam = math.min(maxStam(), stam + 12); word("หลบสวย!", C(150, 226, 255)); fov = fov - 3
	elseif kind == "mount" then glide = nil; local _, _, h = body(); if h then h.AutoRotate = true end end
end)
