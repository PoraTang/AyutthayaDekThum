-- พายุฝั่งผู้เล่น: ฝน ลม ฟ้าแลบ ฟ้าร้อง (ความมืดของฟ้าอยู่ใน Ambience.client.lua ซึ่งบอกความแรงผ่าน StormNow 0-1)
local Run = game:GetService("RunService")
local Tween = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local Lighting = game:GetService("Lighting")
local UIS = game:GetService("UserInputService")
local me = game:GetService("Players").LocalPlayer
local cam = workspace.CurrentCamera
local V3, CF, C = Vector3.new, CFrame.new, Color3.fromRGB
local N = UIS.TouchEnabled and not UIS.MouseEnabled and 80 or 190 -- จำนวนเม็ดฝน มือถือใช้น้อยกว่า
local SPEED, SLANT = 105, V3(0.14, -1, 0.05).Unit
local folder = Instance.new("Folder"); folder.Name = "StormFx"; folder.Parent = workspace
local rng, drops, parts, frames = Random.new(), {}, {}, {}
local HIDE = CF(0, -900, 0)
local ray = RaycastParams.new(); ray.FilterType = Enum.RaycastFilterType.Exclude
local function filter() local t = { folder, workspace:FindFirstChild("CombatFx"), workspace:FindFirstChild("AirFx") }; ray.FilterDescendantsInstances = t end

---------------- ฝน ----------------
local function build()
	filter()
	for i = 1, N do
		local far = i % 3 == 0; local p = Instance.new("Part"); p.Name = "Rain"
		p.Size, p.Material, p.Color, p.Transparency = V3(far and 0.09 or 0.045, far and 5 or 2.8, far and 0.09 or 0.045), Enum.Material.Neon, C(176, 196, 220), far and 0.72 or 0.6
		p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow, p.CFrame, p.Parent = true, false, false, false, false, HIDE, folder
		drops[i], parts[i], frames[i] = { far = far, y = -1, low = 0 }, p, HIDE
	end
end
local TILT = CFrame.fromMatrix(V3(), SLANT:Cross(V3(0, 0, 1)).Unit, -SLANT)
local splash = Instance.new("Attachment"); splash.Parent = workspace.Terrain
local pop = Instance.new("ParticleEmitter"); pop.Texture, pop.Rate, pop.Lifetime, pop.Speed, pop.SpreadAngle = "rbxasset://textures/particles/smoke_main.dds", 0, NumberRange.new(0.15, 0.3), NumberRange.new(2, 5), Vector2.new(70, 70)
pop.Size, pop.Transparency, pop.Color, pop.Acceleration, pop.LightEmission, pop.Parent = NumberSequence.new(0.12, 0.4), NumberSequence.new(0.35, 1), ColorSequence.new(C(206, 220, 236)), V3(0, -14, 0), 0.3, splash
-- เม็ดฝนใหม่: ยิงเส้นลงมาหาหลังคาหรือพื้นก่อน ในบ้านจึงไม่เปียก
local function fresh(d, c, first)
	local r = d.far and rng:NextNumber(22, 60) or 26 * math.sqrt(rng:NextNumber()); local a = rng:NextNumber(0, 6.283)
	local top = V3(c.X + math.cos(a) * r, c.Y + rng:NextNumber(26, 34), c.Z + math.sin(a) * r); d.o = top; d.s = first and rng:NextNumber(0, 40) or 0
	local hit = workspace:Raycast(top, SLANT * 90, ray); d.stop = hit and hit.Distance or 90
	if first and d.s > d.stop then d.s = 0 end
	return hit
end
---------------- ฟ้าแลบ ฟ้าร้อง ----------------
local flash = Instance.new("ColorCorrectionEffect"); flash.Name = "StormFlash"; flash.Parent = Lighting
local function play(id, vol, pitch, late) task.delay(late, function() local s = Instance.new("Sound"); s.SoundId, s.Volume, s.PlaybackSpeed, s.Parent = id, vol, pitch, folder; s:Play(); Debris:AddItem(s, 9) end) end
local function rod(a, b, w)
	local p = Instance.new("Part"); p.Material, p.Color, p.Size, p.CFrame = Enum.Material.Neon, C(214, 234, 255), V3(w, w, (b - a).Magnitude + w * 0.5), CFrame.lookAt(a:Lerp(b, 0.5), b)
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow, p.Parent = true, false, false, false, false, folder
	Tween:Create(p, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Transparency = 1 }):Play(); Debris:AddItem(p, 0.5)
end
local function strike(force)
	local c = cam.CFrame.Position; local look = cam.CFrame.LookVector; local a = math.atan2(look.Z, look.X) + rng:NextNumber(-1.5, 1.5); local d = rng:NextNumber(230, 480)
	local p = V3(c.X + math.cos(a) * d, c.Y + 230, c.Z + math.sin(a) * d); local side = V3(-math.sin(a), 0, math.cos(a))
	for i = 1, 9 do
		local q = p + side * rng:NextNumber(-20, 20) + V3(0, -rng:NextNumber(24, 32), 0); rod(p, q, 2.6 - i * 0.16)
		if i % 3 == 0 then local g = q + side * rng:NextNumber(-34, 34) + V3(0, -26, 0); rod(p, g, 0.9) end
		p = q
	end
	flash.Brightness = force; Tween:Create(flash, TweenInfo.new(0.5), { Brightness = 0 }):Play()
	play("rbxasset://sounds/impact_explosion_03.mp3", 0.5 * force / 0.16, rng:NextNumber(0.32, 0.46), d / 340); play("rbxasset://sounds/impact_explosion_03.mp3", 0.25, 0.24, d / 340 + 0.35)
end
local function loop(id, pitch) local s = Instance.new("Sound"); s.SoundId, s.Looped, s.PlaybackSpeed, s.Volume, s.Parent = id, true, pitch, 0, folder; return s end
local wind, hiss = loop("rbxasset://sounds/action_falling.ogg", 0.55), loop("rbxasset://sounds/action_falling.ogg", 1.5)

---------------- วนทำงาน ----------------
local live, nextBolt, under, checkAt = false, 0, 0, 0
local params = RaycastParams.new(); params.FilterType = Enum.RaycastFilterType.Exclude
Run.PreRender:Connect(function(dt)
	local k = workspace:GetAttribute("StormNow") or 0; if me:GetAttribute("DressRoom") then k = 0 end
	local on = k > 0.25
	if on ~= live then
		live = on
		if on then if #parts == 0 then build() end; filter(); for _, d in ipairs(drops) do fresh(d, cam.CFrame.Position, true) end; wind:Play(); hiss:Play(); nextBolt = os.clock() + 4
		else for i = 1, #parts do frames[i] = HIDE end; workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged); wind:Stop(); hiss:Stop() end
	end
	if not on then return end
	local c, now = cam.CFrame.Position, os.clock(); local power = math.clamp((k - 0.25) / 0.6, 0, 1); local n = math.floor(#parts * power)
	if now > checkAt then checkAt = now + 0.4; local h = workspace:Raycast(c, V3(0, 80, 0), ray); under = h and (h.Instance == workspace.Terrain and 2 or 1) or 0 end
	local popped = false
	for i, d in ipairs(drops) do
		if i > n or under == 2 then frames[i] = HIDE
		else
			d.s = d.s + SPEED * math.min(dt, 0.05)
			if d.s >= d.stop then
				if not popped and not d.far and d.stop < 89 then popped = true; splash.WorldPosition = d.o + SLANT * d.stop; pop:Emit(2) end
				fresh(d, c)
			end
			frames[i] = CF(d.o + SLANT * d.s) * TILT
		end
	end
	workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
	local mute = under == 2 and 0.1 or under == 1 and 0.55 or 1
	wind.Volume = wind.Volume + (0.3 * k * mute - wind.Volume) * math.min(1, dt * 3); hiss.Volume = hiss.Volume + (0.16 * power * mute - hiss.Volume) * math.min(1, dt * 3)
	if now > nextBolt and k > 0.7 and not me:GetAttribute("Film") then nextBolt = now + rng:NextNumber(5, 13); if under ~= 2 then strike(rng:NextNumber(0.1, 0.16)) end end
end)
