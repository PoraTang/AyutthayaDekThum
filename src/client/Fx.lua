-- เสียงและเอฟเฟกต์ที่ใช้ร่วมกัน (การต่อสู้ปกติ และท่าของอาชีพ)
local Tween = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local V3, cam = Vector3.new, workspace.CurrentCamera
---------------- เสียง ----------------
-- เปลี่ยนเสียงได้ที่นี่ (ใช้เฉพาะไฟล์ที่มากับ Roblox และเสียงคลาสสิกของ Roblox)
local SND = {
	swing = { "rbxassetid://12222216", 0.45 }, heavy = { "rbxassetid://12222225", 0.55 }, draw = { "rbxassetid://12222208", 0.35 },
	hit = { "rbxasset://sounds/impact_water.mp3", 0.5, 1.7 }, slam = { "rbxasset://sounds/impact_explosion_03.mp3", 0.4, 1.35 }, gun = { "rbxasset://sounds/impact_explosion_03.mp3", 0.75, 2.1 }, hurt = { "rbxasset://sounds/ouch.ogg", 0.35 },
	bow = { "rbxassetid://12222216", 0.6, 1.9 }, pull = { "rbxassetid://12222208", 0.16, 0.62 }, stick = { "rbxasset://sounds/action_jump_land.mp3", 0.5, 1.8 },
	punch = { "rbxasset://sounds/impact_explosion_03.mp3", 0.3, 2.6 },
	roll = { "rbxasset://sounds/action_jump.mp3", 0.35, 1.2 },
}
local function sound(name, at, pitch)
	local d = SND[name]
	local s = Instance.new("Sound")
	s.SoundId, s.Volume, s.PlaybackSpeed, s.RollOffMaxDistance, s.RollOffMinDistance = d[1], d[2], (d[3] or 1) * (pitch or 1) * (0.93 + math.random() * 0.14), 160, 12
	if typeof(at) == "Vector3" then local a = Instance.new("Attachment"); a.WorldPosition = at; a.Parent = workspace.Terrain; s.Parent = a; Debris:AddItem(a, 3) else s.Parent = at or cam; Debris:AddItem(s, 3) end
	s:Play()
end
---------------- เอฟเฟกต์ ----------------
local TEX = "rbxasset://textures/particles/"
local function burst(pos, n, color, o)
	o = o or {}
	local a = Instance.new("Attachment"); a.WorldPosition = pos; a.Parent = workspace.Terrain; Debris:AddItem(a, 2.5)
	local e = Instance.new("ParticleEmitter")
	e.Texture, e.Rate, e.Lifetime, e.Speed, e.SpreadAngle, e.Drag = TEX .. (o.tex or "sparkles_main") .. ".dds", 0, NumberRange.new(0.15, o.life or 0.5), NumberRange.new((o.speed or 20) * 0.35, o.speed or 20), Vector2.new(180, 180), o.drag or 5
	e.Size, e.Transparency, e.Color, e.LightEmission = NumberSequence.new(o.size or 0.8, o.size2 or 0), NumberSequence.new(o.tr or 0, 1), ColorSequence.new(color), o.glow or 1
	e.Acceleration = V3(0, o.g or -20, 0); e.Parent = a; e:Emit(n)
	return a
end
local fx = Instance.new("Folder"); fx.Name = "CombatFx"; fx.Parent = workspace
local function part(size, cf, color, tr, mat, shape)
	local p = Instance.new("Part")
	p.Size, p.CFrame, p.Color, p.Transparency, p.Material, p.Shape = size, cf, color, tr, mat or Enum.Material.Neon, shape or Enum.PartType.Block
	p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow, p.Parent = true, false, false, false, false, fx
	return p
end
local FLAT = CFrame.Angles(0, 0, math.pi / 2)
local function ring(pos, r, color, t)
	local p = part(V3(0.3, 2, 2), CFrame.new(pos + V3(0, 0.3, 0)) * FLAT, color, 0.6, Enum.Material.Neon, Enum.PartType.Cylinder)
	Tween:Create(p, TweenInfo.new(t or 0.35, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Size = V3(0.1, r * 2, r * 2), Transparency = 1 }):Play(); Debris:AddItem(p, (t or 0.35) + 0.05)
end
local function bolt(a, b, color, w)
	local last, n = a, math.max(2, math.floor((b - a).Magnitude / 4))
	for i = 1, n do
		local p = a:Lerp(b, i / n) + (i < n and V3(math.random() - 0.5, math.random() - 0.5, math.random() - 0.5) * 2.4 or V3())
		local s = part(V3(w or 0.22, w or 0.22, (p - last).Magnitude), CFrame.lookAt(last:Lerp(p, 0.5), p + V3(0, 0.001, 0)), color, 0.05); Tween:Create(s, TweenInfo.new(0.28), { Transparency = 1 }):Play(); Debris:AddItem(s, 0.3); last = p
	end
end

-- kick dash hold aim ถูกเติมโดย Combat.client.lua
return { sound = sound, burst = burst, part = part, folder = fx, FLAT = FLAT, ring = ring, bolt = bolt, kick = function() end }
