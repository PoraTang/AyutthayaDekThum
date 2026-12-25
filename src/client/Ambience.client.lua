-- แสงโคมกลางคืน บรรยากาศในถ้ำ และภาพลูกปืนใหญ่
local RS = game:GetService("ReplicatedStorage")
local CS = game:GetService("CollectionService")
local Lighting = game:GetService("Lighting")
local Tween = game:GetService("TweenService")
local Run = game:GetService("RunService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local cam = workspace.CurrentCamera
local atmos, tint = Lighting:WaitForChild("Atmosphere"), Lighting:WaitForChild("Warm")
local mood
local MOODS = {
	day = { l = { Ambient = Color3.fromRGB(90, 80, 72), OutdoorAmbient = Color3.fromRGB(138, 127, 112), Brightness = 3, ExposureCompensation = 0.25 }, a = { Density = 0.28, Haze = 1.4 }, t = { TintColor = Color3.fromRGB(255, 244, 224), Brightness = 0 } },
	night = { l = { Ambient = Color3.fromRGB(150, 156, 190), OutdoorAmbient = Color3.fromRGB(176, 184, 222), Brightness = 3, ExposureCompensation = 1.5 }, a = { Density = 0.36, Haze = 1.8 }, t = { TintColor = Color3.fromRGB(214, 224, 255), Brightness = 0.02 } },
	cave = { l = { Ambient = Color3.fromRGB(172, 150, 128), OutdoorAmbient = Color3.fromRGB(172, 150, 128), Brightness = 0.6, ExposureCompensation = 0.6 }, a = { Density = 0.1, Haze = 0 }, t = { TintColor = Color3.fromRGB(255, 242, 226), Brightness = 0.02 } },
}
local function set(m)
	if m == mood then return end
	mood = m
	local i, d = TweenInfo.new(1.6), MOODS[m]
	Tween:Create(Lighting, i, d.l):Play(); Tween:Create(atmos, i, d.a):Play(); Tween:Create(tint, i, d.t):Play()
end
local function lamps(on) for _, l in ipairs(CS:GetTagged("NightLight")) do l.Enabled = on end end
CS:GetInstanceAddedSignal("NightLight"):Connect(function(l) l.Enabled = G.isNight(Lighting.ClockTime) end)
local params = RaycastParams.new(); params.FilterType = Enum.RaycastFilterType.Include; params.FilterDescendantsInstances = { workspace.Terrain }
task.spawn(function()
	local was
	while true do
		task.wait(0.5)
		local night = G.isNight(Lighting.ClockTime)
		if night ~= was then was = night; lamps(night) end
		local p = cam.CFrame.Position
		local roof = workspace:Raycast(p, Vector3.new(0, 90, 0), params)
		set(roof and "cave" or night and "night" or "day")
	end
end)

local function sound(id, pos, vol, pitch)
	local a = Instance.new("Attachment"); a.WorldPosition = pos; a.Parent = workspace.Terrain
	local s = Instance.new("Sound"); s.SoundId, s.Volume, s.PlaybackSpeed, s.RollOffMaxDistance, s.Parent = id, vol, pitch or 1, 700, a
	s:Play(); task.delay(4, function() a:Destroy() end)
	return a
end
local balls = {}
local function smoke(a, n, size)
	local e = Instance.new("ParticleEmitter")
	e.Texture, e.Rate, e.Lifetime, e.Speed, e.SpreadAngle = "rbxasset://textures/particles/smoke_main.dds", 0, NumberRange.new(0.8, 1.8), NumberRange.new(4, 16), Vector2.new(180, 180)
	e.Size, e.Transparency, e.Color = NumberSequence.new(size, size * 2.4), NumberSequence.new(0.35, 1), ColorSequence.new(Color3.fromRGB(230, 220, 205), Color3.fromRGB(120, 112, 104))
	e.Parent = a; e:Emit(n)
end
RS:WaitForChild("Event").OnClientEvent:Connect(function(kind, pos, vel)
	if kind == "shot" then
		local b = Instance.new("Part"); b.Shape, b.Size, b.Color, b.Material, b.Anchored, b.CanCollide, b.CanQuery, b.Position = Enum.PartType.Ball, Vector3.new(1.8, 1.8, 1.8), Color3.fromRGB(40, 38, 36), Enum.Material.Metal, true, false, false, pos
		b.Parent = workspace
		table.insert(balls, { part = b, pos = pos, vel = vel, t = 0 })
		smoke(sound("rbxasset://sounds/collide.wav", pos, 1.6, 0.45), 26, 3)
	elseif kind == "boom" then
		smoke(sound("rbxasset://sounds/collide.wav", pos, 1.8, 0.3), 40, 6)
		local x = Instance.new("Explosion"); x.BlastPressure, x.DestroyJointRadiusPercent, x.BlastRadius, x.Position, x.Parent = 0, 0, 12, pos, workspace
		for i, b in ipairs(balls) do if (b.pos - pos).Magnitude < 60 then b.part:Destroy(); table.remove(balls, i); break end end
	end
end)
Run.Heartbeat:Connect(function(dt)
	for i = #balls, 1, -1 do
		local b = balls[i]
		b.t = b.t + dt; b.pos = b.pos + b.vel * dt; b.vel = b.vel - Vector3.new(0, 70 * dt, 0); b.part.Position = b.pos
		if b.t > 8 then b.part:Destroy(); table.remove(balls, i) end
	end
end)
