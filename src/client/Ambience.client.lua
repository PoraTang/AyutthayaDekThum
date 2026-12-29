-- แสงตามเวลา โคมและหน้าต่างกลางคืน หิ่งห้อย กลีบดอกไม้ โคมลอย และเอฟเฟกต์ต่าง ๆ
local RS = game:GetService("ReplicatedStorage")
local CS = game:GetService("CollectionService")
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local Debris = game:GetService("Debris")
local Run = game:GetService("RunService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local cam = workspace.CurrentCamera
local atmos, tint, rays, bloom = Lighting:WaitForChild("Atmosphere"), Lighting:WaitForChild("Warm"), Lighting:WaitForChild("Rays"), Lighting:WaitForChild("Bloom")
local clouds = workspace.Terrain:WaitForChild("Clouds")
local C = Color3.fromRGB

---------------- แสงตามเวลา ----------------
-- ปรับบรรยากาศได้ที่นี่: แต่ละแถวคือหนึ่งช่วงเวลา ระบบจะไล่สีระหว่างแถวให้เอง
-- amb/out = แสงรอบตัว, sun = ความแรงแดด, exp = ความสว่างรวม, air/decay = สีหมอก, den/haze/glare = ความหนาหมอก
local NIGHT = { amb = C(92, 98, 136), out = C(124, 136, 186), sun = 2.6, exp = 1.15, air = C(70, 82, 122), decay = C(34, 36, 70), den = 0.27, haze = 0.9, glare = 0, tint = C(226, 230, 255), sat = 0.02, con = 0.1, rays = 0.02, bloom = 0.75, cloud = C(84, 92, 134) }
local DAY = { amb = C(96, 88, 80), out = C(142, 136, 126), sun = 3.2, exp = 0.08, air = C(239, 214, 176), decay = C(196, 164, 122), den = 0.29, haze = 1.7, glare = 0.25, tint = C(255, 243, 222), sat = 0.05, con = 0.1, rays = 0.1, bloom = 0.45, cloud = C(255, 240, 210) }
local GOLDEN = { amb = C(108, 78, 66), out = C(158, 122, 100), sun = 3.1, exp = 0.2, air = C(250, 190, 124), decay = C(214, 112, 70), den = 0.31, haze = 2, glare = 0.55, tint = C(255, 238, 214), sat = 0.16, con = 0.12, rays = 0.18, bloom = 0.6, cloud = C(255, 208, 160) }
local DUSK = { amb = C(112, 88, 112), out = C(158, 126, 152), sun = 2.4, exp = 0.75, air = C(232, 154, 124), decay = C(140, 84, 120), den = 0.24, haze = 1.1, glare = 0.3, tint = C(255, 228, 226), sat = 0.14, con = 0.1, rays = 0.08, bloom = 0.7, cloud = C(222, 138, 140) }
local MIST = { amb = C(112, 102, 106), out = C(160, 146, 146), sun = 2.8, exp = 0.55, air = C(246, 208, 184), decay = C(190, 140, 130), den = 0.33, haze = 2.2, glare = 0.35, tint = C(255, 242, 230), sat = 0.08, con = 0.08, rays = 0.14, bloom = 0.55, cloud = C(255, 220, 196) }
local CAVE = { amb = C(158, 132, 108), out = C(158, 132, 108), sun = 0.5, exp = 0.3, air = C(120, 96, 76), decay = C(40, 30, 26), den = 0.12, haze = 0, glare = 0, tint = C(255, 238, 216), sat = 0.06, con = 0.12, rays = 0, bloom = 0.45, cloud = C(255, 250, 240) }
local NAGA = { amb = C(92, 112, 132), out = C(92, 112, 132), sun = 0.4, exp = 0.3, air = C(70, 108, 124), decay = C(18, 28, 40), den = 0.16, haze = 0, glare = 0, tint = C(226, 244, 255), sat = 0.06, con = 0.12, rays = 0, bloom = 0.5, cloud = C(255, 250, 240) }
-- พายุ: ฟ้าหม่นทึบ หมอกหนา (กลางวัน / กลางคืน)
local GALE = { amb = C(104, 110, 122), out = C(142, 150, 168), sun = 1.2, exp = 0.55, air = C(150, 160, 176), decay = C(92, 102, 122), den = 0.38, haze = 2.2, glare = 0, tint = C(222, 232, 246), sat = -0.14, con = 0.08, rays = 0, bloom = 0.4, cloud = C(104, 110, 124) }
local GALE_N = { amb = C(74, 84, 118), out = C(98, 112, 156), sun = 1.3, exp = 0.85, air = C(52, 62, 92), decay = C(26, 30, 54), den = 0.36, haze = 1.8, glare = 0, tint = C(212, 224, 255), sat = -0.06, con = 0.12, rays = 0, bloom = 0.7, cloud = C(40, 44, 60) }
-- ห้องแต่งตัว: แสงคงที่ ไม่ขึ้นกับเวลาในเกม
local ROOM = { amb = C(178, 168, 158), out = C(178, 168, 158), sun = 0.4, exp = 0, air = C(255, 214, 160), decay = C(160, 110, 80), den = 0, haze = 0, glare = 0, tint = C(255, 250, 244), sat = -0.06, con = 0.06, rays = 0, bloom = 0.15, cloud = C(255, 220, 180) }
local KEYS = { { 0, NIGHT }, { 4.8, NIGHT }, { 6, MIST }, { 8, DAY }, { 14, DAY }, { 16.2, GOLDEN }, { 17.2, GOLDEN }, { 18.2, DUSK }, { 19.2, NIGHT }, { 24, NIGHT } }
local function mix(a, b, t) return typeof(a) == "Color3" and a:Lerp(b, t) or a + (b - a) * t end
local function blend(a, b, t) local o = {}; for k, v in pairs(a) do o[k] = mix(v, b[k], t) end; return o end
local function moodAt(h)
	for i = 2, #KEYS do
		if h <= KEYS[i][1] then
			local t = (h - KEYS[i - 1][1]) / (KEYS[i][1] - KEYS[i - 1][1])
			return blend(KEYS[i - 1][2], KEYS[i][2], t * t * (3 - 2 * t))
		end
	end
	return NIGHT
end
local function apply(m)
	Lighting.Ambient, Lighting.OutdoorAmbient, Lighting.Brightness, Lighting.ExposureCompensation = m.amb, m.out, m.sun, m.exp
	atmos.Color, atmos.Decay, atmos.Density, atmos.Haze, atmos.Glare = m.air, m.decay, m.den, m.haze, m.glare
	tint.TintColor, tint.Saturation, tint.Contrast = m.tint, m.sat, m.con
	rays.Intensity, bloom.Intensity, clouds.Color = m.rays, m.bloom, m.cloud
end

---------------- โคมและหน้าต่าง ----------------
local lit = false
local DAYLAMP = C(232, 216, 176)
local function lamp(l)
	l.Enabled = lit
	local p = l.Parent
	if not (p and p:IsA("BasePart")) then return end
	if not p:GetAttribute("Glow") then p:SetAttribute("Glow", p.Color) end
	p.Material, p.Color = lit and Enum.Material.Neon or Enum.Material.SmoothPlastic, lit and p:GetAttribute("Glow") or DAYLAMP
end
local function window(p)
	p.Material = lit and Enum.Material.Neon or Enum.Material.Wood
	p.Color = lit and C(255, 150 + math.floor(p.Position.X) % 4 * 8, 62) or C(47, 32, 21)
end
CS:GetInstanceAddedSignal("NightLight"):Connect(lamp)
CS:GetInstanceAddedSignal("NightWindow"):Connect(window)

---------------- ละอองรอบตัวผู้เล่น ----------------
local air = Instance.new("Part")
air.Name, air.Anchored, air.CanCollide, air.CanQuery, air.CanTouch, air.Transparency, air.Size = "AirFx", true, false, false, false, 1, Vector3.new(110, 26, 110)
air.Parent = workspace
local function emitter(props)
	local e = Instance.new("ParticleEmitter")
	e.Enabled, e.Shape, e.ShapeStyle = false, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
	for k, v in pairs(props) do e[k] = v end
	e.Parent = air
	return e
end
local fade = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.2, 0.1), NumberSequenceKeypoint.new(0.5, 0.6), NumberSequenceKeypoint.new(0.75, 0.1), NumberSequenceKeypoint.new(1, 1) })
local SPARK = "rbxasset://textures/particles/sparkles_main.dds"
local fireflies = emitter({ Texture = SPARK, Rate = 14, Lifetime = NumberRange.new(4, 7), Speed = NumberRange.new(0.6, 2), SpreadAngle = Vector2.new(180, 180), Size = NumberSequence.new(0.45), Color = ColorSequence.new(C(214, 255, 120)), LightEmission = 1, Brightness = 3, Transparency = fade })
local petals = emitter({ Texture = "rbxasset://textures/particles/smoke_main.dds", Rate = 5, Lifetime = NumberRange.new(7, 10), Speed = NumberRange.new(1, 2.4), SpreadAngle = Vector2.new(60, 60), EmissionDirection = Enum.NormalId.Bottom, Acceleration = Vector3.new(0.5, -0.25, 0.3), RotSpeed = NumberRange.new(-120, 120), Rotation = NumberRange.new(0, 360), Size = NumberSequence.new(0.34), Squash = NumberSequence.new(0.9), Color = ColorSequence.new(C(255, 214, 96), C(248, 170, 176)), Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.15, 0.15), NumberSequenceKeypoint.new(0.85, 0.15), NumberSequenceKeypoint.new(1, 1) }) })
local dust = emitter({ Texture = SPARK, Rate = 16, Lifetime = NumberRange.new(4, 8), Speed = NumberRange.new(0.2, 0.9), SpreadAngle = Vector2.new(180, 180), Size = NumberSequence.new(0.16), Color = ColorSequence.new(C(255, 206, 140)), LightEmission = 0.8, Transparency = fade })

---------------- โคมลอยเหนือเมือง ----------------
local rng, lanterns = Random.new(), {}
local lanternFolder = Instance.new("Folder"); lanternFolder.Name = "SkyLanterns"; lanternFolder.Parent = workspace
local function placeLantern(l, low)
	local p, a, r = cam.CFrame.Position, rng:NextNumber(0, math.pi * 2), rng:NextNumber(110, 480)
	l.x, l.z, l.y = p.X + math.cos(a) * r, p.Z + math.sin(a) * r, low and rng:NextNumber(35, 60) or rng:NextNumber(40, 260)
	l.top, l.speed, l.seed = rng:NextNumber(260, 340), rng:NextNumber(3, 6), rng:NextNumber(0, 10)
end
local function setLanterns(on)
	if on and #lanterns == 0 then
		for i = 1, 60 do
			local p = Instance.new("Part")
			p.Shape, p.Size, p.Material, p.Color = Enum.PartType.Cylinder, Vector3.new(4.4, 3.2, 3.2), Enum.Material.Neon, C(255, 122 + i % 4 * 12, 40)
			p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
			p.Parent = lanternFolder
			local l = { part = p }
			placeLantern(l, false); table.insert(lanterns, l)
		end
	elseif not on and #lanterns > 0 then lanternFolder:ClearAllChildren(); table.clear(lanterns) end
end
Run.Heartbeat:Connect(function(dt)
	air.CFrame = CFrame.new(cam.CFrame.Position + cam.CFrame.LookVector * 25)
	local now = os.clock()
	for _, l in ipairs(lanterns) do
		l.y = l.y + l.speed * dt; l.x = l.x + dt * 1.5
		if l.y > l.top then placeLantern(l, true) end
		l.part.CFrame = CFrame.new(l.x + math.sin(now * 0.4 + l.seed) * 3, l.y, l.z) * CFrame.Angles(0, 0, math.pi / 2 + math.sin(now + l.seed) * 0.06)
		l.part.Transparency = math.clamp((l.y - l.top + 50) / 50, 0.12, 1)
	end
end)

---------------- วนอัปเดต ----------------
local params = RaycastParams.new(); params.FilterType = Enum.RaycastFilterType.Include; params.FilterDescendantsInstances = { workspace.Terrain }
task.spawn(function()
	local was, inside, shown = nil, 0, nil
	local storm, cover, thick = 0, clouds.Cover, clouds.Density
	while true do
		-- ระหว่างฉากเปิดเรื่อง Intro.client.lua คุมแสงเองทั้งหมด
		if Players.LocalPlayer:GetAttribute("Film") then
			if shown ~= "film" then shown = "film"; fireflies.Enabled, petals.Enabled, dust.Enabled = false, false, false; setLanterns(false) end
			task.wait(0.1); continue
		end
		local h = Lighting.ClockTime
		-- โคมติดตั้งแต่พลบค่ำจนฟ้าสาง
		local on = h >= 17.9 or h < 6
		if on ~= was then
			was, lit = on, on
			for _, l in ipairs(CS:GetTagged("NightLight")) do lamp(l) end
			for _, w in ipairs(CS:GetTagged("NightWindow")) do window(w) end
		end
		local roof = workspace:Raycast(cam.CFrame.Position, Vector3.new(0, 90, 0), params) ~= nil
		inside = math.clamp(inside + (roof and 0.12 or -0.12), 0, 1)
		local gale = workspace:GetAttribute("Storm") and 1 or 0; storm = math.clamp(storm + math.sign(gale - storm) * 0.0125, 0, 1); if math.abs(gale - storm) < 0.013 then storm = gale end -- ค่อย ๆ มืดราว 12 วินาที
		local m = moodAt(h); if storm > 0 then m = blend(m, G.isNight(h) and GALE_N or GALE, storm) end
		clouds.Cover, clouds.Density = cover + (0.95 - cover) * storm, thick + (0.9 - thick) * storm; workspace:SetAttribute("StormNow", storm)
		local room = Players.LocalPlayer:GetAttribute("DressRoom")
		apply(room and ROOM or inside > 0 and blend(m, (cam.CFrame.Position - Vector3.new(1130, 0, 1560)).Magnitude < 420 and NAGA or CAVE, inside) or m)
		local night = G.isNight(h)
		local mode = room and "room" or roof and "cave" or storm > 0.4 and "storm" or night and "night" or "day"
		if mode ~= shown then
			shown = mode
			fireflies.Enabled, petals.Enabled, dust.Enabled = mode == "night", mode == "day", mode == "cave"
			setLanterns(mode == "night")
		end
		task.wait(0.15)
	end
end)

---------------- เสียงและเอฟเฟกต์ ----------------
local function sound(id, pos, vol, pitch)
	local a = Instance.new("Attachment"); a.WorldPosition = pos; a.Parent = workspace.Terrain
	local s = Instance.new("Sound"); s.SoundId, s.Volume, s.PlaybackSpeed, s.RollOffMaxDistance, s.Parent = id, vol, pitch or 1, 700, a
	s:Play(); Debris:AddItem(a, 4)
	return a
end
local function smoke(a, n, size)
	local e = Instance.new("ParticleEmitter")
	e.Texture, e.Rate, e.Lifetime, e.Speed, e.SpreadAngle = "rbxasset://textures/particles/smoke_main.dds", 0, NumberRange.new(0.8, 1.8), NumberRange.new(4, 16), Vector2.new(180, 180)
	e.Size, e.Transparency, e.Color = NumberSequence.new(size, size * 2.4), NumberSequence.new(0.35, 1), ColorSequence.new(C(230, 220, 205), C(120, 112, 104))
	e.Parent = a; e:Emit(n)
end
local function sparks(a, n, color, speed, size)
	local e = Instance.new("ParticleEmitter")
	e.Texture, e.Rate, e.Lifetime, e.Speed, e.SpreadAngle, e.Drag = SPARK, 0, NumberRange.new(0.3, 0.9), NumberRange.new(speed * 0.4, speed), Vector2.new(180, 180), 3
	e.Size, e.Transparency, e.Color, e.LightEmission = NumberSequence.new(size, 0), NumberSequence.new(0, 1), ColorSequence.new(color), 1
	e.Parent = a; e:Emit(n)
end
local function at(pos) local a = Instance.new("Attachment"); a.WorldPosition = pos; a.Parent = workspace.Terrain; Debris:AddItem(a, 3); return a end
local function celebrate(color, n)
	local char = Players.LocalPlayer.Character
	local r = char and char:FindFirstChild("HumanoidRootPart")
	if not r then return end
	local a = Instance.new("Attachment"); a.Parent = r; Debris:AddItem(a, 3)
	sparks(a, n, color, 22, 1.1)
	local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Parent = color, 26, 4, a
	game:GetService("TweenService"):Create(l, TweenInfo.new(1.6), { Brightness = 0 }):Play()
end
local balls = {}
RS:WaitForChild("Event").OnClientEvent:Connect(function(kind, pos, vel)
	if kind == "shot" then
		local b = Instance.new("Part"); b.Shape, b.Size, b.Color, b.Material, b.Anchored, b.CanCollide, b.CanQuery, b.Position = Enum.PartType.Ball, Vector3.new(1.8, 1.8, 1.8), C(40, 38, 36), Enum.Material.Metal, true, false, false, pos
		b.Parent = workspace
		table.insert(balls, { part = b, pos = pos, vel = vel, t = 0 })
		local a = sound("rbxasset://sounds/impact_explosion_03.mp3", pos, 1.2, 0.9)
		smoke(a, 26, 3); sparks(a, 20, C(255, 170, 70), 40, 1.4)
	elseif kind == "boom" then
		local a = sound("rbxasset://sounds/impact_explosion_03.mp3", pos, 1.4, 0.7)
		smoke(a, 40, 6); sparks(a, 40, C(255, 150, 60), 60, 2)
		local x = Instance.new("Explosion"); x.BlastPressure, x.DestroyJointRadiusPercent, x.BlastRadius, x.Position, x.Parent = 0, 0, 12, pos, workspace
		for i, b in ipairs(balls) do if (b.pos - pos).Magnitude < 60 then b.part:Destroy(); table.remove(balls, i); break end end
	elseif kind == "mined" then sparks(at(pos + Vector3.new(0, 1.5, 0)), 16, vel, 16, 0.6)
	elseif kind == "level" then celebrate(C(255, 214, 90), 70)
	elseif kind == "quest" and pos == "done" or kind == "daily" then celebrate(C(170, 240, 120), 40) end
end)
Run.Heartbeat:Connect(function(dt)
	for i = #balls, 1, -1 do
		local b = balls[i]
		b.t = b.t + dt; b.pos = b.pos + b.vel * dt; b.vel = b.vel - Vector3.new(0, 70 * dt, 0); b.part.Position = b.pos
		if b.t > 8 then b.part:Destroy(); table.remove(balls, i) end
	end
end)
