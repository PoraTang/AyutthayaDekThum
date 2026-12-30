-- ฉากเปิดเรื่อง (ไม่เกิน 60 วินาที): ทัพออกจากกรุง > สนามรบ > ถูกฟันตกม้า > กรงเชลย > หนีเข้าป่า > โดดหน้าผา > ตื่นที่บ้านสีทา
-- เซิร์ฟเวอร์ (Intro.lua) สั่ง "intro" พร้อมหน้าตาผู้เล่น จบหรือกดข้ามแล้วส่ง introDone กลับไป   ฉากกับนักแสดงอยู่ใน IntroCast.lua
-- แก้คำบรรยายที่ sub ของแต่ละช็อต { เริ่มวินาทีที่, นานกี่วินาที, ใครพูด, ข้อความ, เสียงพากย์ (rbxassetid://... ใส่ทีหลังได้) }
local RS, Players, Run, Lighting = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("RunService"), game:GetService("Lighting")
local Debris = game:GetService("Debris")
local Shared = RS:WaitForChild("Shared")
local W, Moves = require(Shared:WaitForChild("Wardrobe")), require(Shared:WaitForChild("Moves"))
local Faces = require(Shared:WaitForChild("Faces"))
local U, Fx = require(script.Parent:WaitForChild("UI")), require(script.Parent:WaitForChild("Fx"))
local A, P, Folk = require(script.Parent:WaitForChild("IntroCast")), require(script.Parent:WaitForChild("Poses")), require(script.Parent:WaitForChild("Folk"))
local me, cam, K = Players.LocalPlayer, workspace.CurrentCamera, A.keys
local V3, V2, CF, ANG, rad, sin, cos, pi, clamp, abs, C = Vector3.new, Vector2.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.cos, math.pi, math.clamp, math.abs, Color3.fromRGB
local HALF = ANG(0, pi, 0)
local controls; task.spawn(function() pcall(function() controls = require(me:WaitForChild("PlayerScripts"):WaitForChild("PlayerModule", 20)):GetControls() end) end)
local function ease(u) u = clamp(u, 0, 1); return u * u * (3 - 2 * u) end
local function out(u) u = clamp(u, 0, 1); return 1 - (1 - u) ^ 3 end
local function part(t, a, b) return clamp((t - a) / (b - a), 0, 1) end -- t เดินจาก a ถึง b -> 0 ถึง 1
local function lerp(a, b, u) return a + (b - a) * u end

---------------- แสงของแต่ละฉาก (ค่าเดียวกับ Ambience.client.lua + clock เวลา, rain ฝน, front องศาที่แสงเยื้องมาทาง -Z ให้ส่องหน้าตัวละคร) ----------------
local MOOD = {
	dawn = { front = 40, clock = 6.75, amb = C(118, 92, 84), out = C(168, 136, 118), sun = 3.1, exp = 0.3, air = C(255, 202, 142), decay = C(214, 122, 80), den = 0.3, haze = 2, glare = 0.6, tint = C(255, 238, 214), sat = 0.14, con = 0.14, rays = 0.2, bloom = 0.7, cloud = C(255, 212, 170), rain = 0 },
	war = { front = 45, clock = 8.3, amb = C(104, 80, 66), out = C(150, 118, 94), sun = 3, exp = 0.15, air = C(226, 168, 112), decay = C(176, 98, 62), den = 0.36, haze = 2.4, glare = 0.4, tint = C(255, 228, 196), sat = 0.02, con = 0.2, rays = 0.12, bloom = 0.55, cloud = C(214, 168, 132), rain = 0 },
	storm = { front = 40, clock = 15.2, amb = C(76, 86, 108), out = C(104, 116, 142), sun = 1.2, exp = 0.4, air = C(92, 106, 132), decay = C(54, 64, 88), den = 0.4, haze = 2.2, glare = 0, tint = C(206, 222, 250), sat = -0.28, con = 0.2, rays = 0, bloom = 0.5, cloud = C(66, 74, 92), rain = 1 },
	camp = { front = -35, clock = 22, amb = C(66, 72, 100), out = C(86, 96, 138), sun = 1.6, exp = 0.75, air = C(44, 52, 80), decay = C(24, 28, 50), den = 0.36, haze = 1.6, glare = 0, tint = C(226, 226, 250), sat = -0.05, con = 0.18, rays = 0, bloom = 0.9, cloud = C(40, 44, 60), rain = 0.7 },
	wood = { front = 50, clock = 23, amb = C(62, 76, 106), out = C(88, 106, 150), sun = 2.2, exp = 0.95, air = C(46, 62, 92), decay = C(22, 30, 52), den = 0.38, haze = 1.8, glare = 0, tint = C(210, 226, 255), sat = -0.1, con = 0.18, rays = 0, bloom = 0.9, cloud = C(40, 48, 66), rain = 0.85 },
	cliff = { front = 50, clock = 23.6, amb = C(72, 86, 120), out = C(98, 116, 164), sun = 2.4, exp = 0.95, air = C(56, 74, 110), decay = C(26, 36, 62), den = 0.3, haze = 1.4, glare = 0, tint = C(208, 224, 255), sat = -0.14, con = 0.2, rays = 0, bloom = 0.9, cloud = C(46, 54, 74), rain = 1 },
	morn = { front = 9, clock = 8.2, amb = C(112, 104, 96), out = C(156, 148, 134), sun = 3.1, exp = 0.22, air = C(246, 224, 184), decay = C(204, 170, 128), den = 0.27, haze = 1.6, glare = 0.3, tint = C(255, 246, 228), sat = 0.08, con = 0.08, rays = 0.14, bloom = 0.6, cloud = C(255, 244, 220), rain = 0 },
}
local function blend(a, b, t) local o = {}; for k, v in pairs(a) do o[k] = typeof(v) == "Color3" and v:Lerp(b[k], t) or v + (b[k] - v) * t end; o.clock = t < 0.5 and a.clock or b.clock; return o end
local atmos, tint, rays, bloom, clouds
local aim, latitude = { 1, 1 }, nil
-- ทิศดวงอาทิตย์กับดวงจันทร์เลื่อนตามละติจูด ลองดูก่อนว่าต้องเลื่อนทางไหนแสงจึงมาทาง -Z
local function probe()
	latitude = Lighting.GeographicLatitude; Lighting.GeographicLatitude = -20
	Lighting.ClockTime = 12; aim[1] = Lighting:GetSunDirection().Z < 0 and 1 or -1
	Lighting.ClockTime = 0; aim[2] = Lighting:GetMoonDirection().Z < 0 and 1 or -1
end
local function light(m)
	Lighting.GeographicLatitude = 23.5 - m.front * aim[(m.clock > 18 or m.clock < 6) and 2 or 1]
	Lighting.ClockTime, Lighting.Ambient, Lighting.OutdoorAmbient, Lighting.Brightness, Lighting.ExposureCompensation = m.clock, m.amb, m.out, m.sun, m.exp
	atmos.Color, atmos.Decay, atmos.Density, atmos.Haze, atmos.Glare = m.air, m.decay, m.den, m.haze, m.glare
	tint.TintColor, tint.Saturation, tint.Contrast = m.tint, m.sat, m.con
	rays.Intensity, bloom.Intensity, clouds.Color, clouds.Cover, clouds.Density = m.rays, m.bloom, m.cloud, lerp(0.55, 0.95, m.rain), lerp(0.5, 0.9, m.rain)
	workspace:SetAttribute("StormNow", m.rain)
end

---------------- จอ: แถบดำแบบโรงหนัง เปลือกตา คำบรรยาย ปุ่มข้าม ----------------
local gui = U.new("ScreenGui", { Name = "Intro", ResetOnSpawn = false, IgnoreGuiInset = true, DisplayOrder = 60, Enabled = false }, me:WaitForChild("PlayerGui"))
local BLACK, MID = Color3.new(), Enum.TextXAlignment.Center
local veil = U.new("Frame", { Name = "Veil", Size = UDim2.fromScale(1, 1), BackgroundColor3 = BLACK, ZIndex = 2 }, gui)
local top = U.new("Frame", { Name = "Top", Size = UDim2.fromScale(1, 0.1), BackgroundColor3 = BLACK, ZIndex = 3 }, gui)
local bottom = U.new("Frame", { Name = "Bottom", AnchorPoint = V2(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.fromScale(1, 0.1), BackgroundColor3 = BLACK, ZIndex = 3 }, gui)
local who = U.float({ Name = "Who", AnchorPoint = V2(0.5, 1), Position = UDim2.new(0.5, 0, 0.9, -36), Size = UDim2.new(0.9, 0, 0, 24), TextXAlignment = MID, FontFace = U.font, TextSize = U.touch and 17 or 20, TextColor3 = U.gold, Text = "", ZIndex = 5 }, gui)
local line = U.float({ Name = "Line", AnchorPoint = V2(0.5, 1), Position = UDim2.new(0.5, 0, 0.9, -4), Size = UDim2.new(0.9, 0, 0, 34), TextXAlignment = MID, FontFace = U.font, TextSize = U.touch and 22 or 28, Text = "", ZIndex = 5 }, gui)
line.TextStrokeTransparency, who.TextStrokeTransparency = 0.25, 0.25
local title = U.float({ Name = "Title", AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.46), Size = UDim2.new(0.9, 0, 0, 80), TextXAlignment = MID, FontFace = U.font, TextSize = U.touch and 44 or 62, TextColor3 = U.gold, Text = "", TextTransparency = 1, TextStrokeTransparency = 1, ZIndex = 5 }, gui)
local skip = U.new("TextButton", { Name = "Skip", AnchorPoint = V2(1, 0.5), Position = UDim2.new(1, -22, 0.05, 0), Size = UDim2.fromOffset(110, 40), BackgroundTransparency = 1, FontFace = U.font, TextSize = 18, TextColor3 = U.text, Text = "ข้าม »", TextTransparency = 0.25, ZIndex = 6 }, gui)

---------------- เสียง (ใช้เฉพาะเสียงที่มากับ Roblox) ----------------
local BOOM, WIND, WATER, STEP, STEEL, SWISH = "rbxasset://sounds/impact_explosion_03.mp3", "rbxasset://sounds/action_falling.ogg", "rbxasset://sounds/impact_water.mp3", "rbxasset://sounds/action_jump_land.mp3", "rbxassetid://12222225", "rbxassetid://12222216"
local box
local function play(id, vol, pitch, late) task.delay(late or 0, function() if not box then return end; local s = Instance.new("Sound"); s.SoundId, s.Volume, s.PlaybackSpeed, s.Parent = id, vol, pitch or 1, box; s:Play(); Debris:AddItem(s, 8) end) end
local function clang(late) play(STEEL, 0.75, 1.15, late); play(STEEL, 0.4, 1.9, (late or 0) + 0.03) end
local function thunder() play(BOOM, 1.1, 0.4); play(BOOM, 0.6, 0.26, 0.3) end
-- จังหวะที่ตีซ้ำ: กลองศึก กีบม้า เท้า หัวใจ   { เสียง, ดัง, เสียงสูงต่ำ, ห่างกี่วินาที, ตีตอนไหนในหนึ่งรอบ }
local BEAT = {
	drum = { BOOM, 0.42, 0.62, 1.2, { 0, 0.3, 0.6 } }, hoof = { STEP, 0.4, 0.75, 0.42, { 0, 0.1, 0.2 } }, walk = { STEP, 0.2, 0.6, 0.62, { 0, 0.31 } },
	feet = { STEP, 0.32, 1.1, 0.42, { 0, 0.21 } }, heart = { BOOM, 0.5, 0.34, 1.05, { 0, 0.26 } }, fast = { BOOM, 0.4, 0.4, 0.62, { 0, 0.18 } },
}

---------------- เอฟเฟกต์ ----------------
local fx = { trauma = 0, flash = 0, bolts = {}, arrows = {}, torn = {} }
local blur, colour, focus
local function smoke(p, n, size, col, speed, life) Fx.burst(p, n, col or C(150, 128, 104), { tex = "smoke_main", speed = speed or 14, size = size, size2 = size * 2.2, tr = 0.35, glow = 0, g = 3, life = life or 1.6, drag = 3 }) end
local function sparks(p, n) Fx.burst(p, n or 26, C(255, 206, 110), { speed = 44, size = 0.6, life = 0.45, g = -50 }) end
local function boom(p, k)
	k = k or 1; smoke(p + V3(0, 2, 0), 26, 4 * k, C(96, 78, 60), 30 * k, 2.2); Fx.burst(p + V3(0, 2, 0), 34, C(255, 150, 60), { tex = "fire_main", speed = 46 * k, size = 3 * k, size2 = 0.4, life = 0.6, g = 8 }); sparks(p + V3(0, 2, 0), 30)
	play(BOOM, 1, 0.75); fx.trauma = math.min(1, fx.trauma + 0.6 * k)
end
local function bolt(a, b, w)
	local p, side = a, V3(1, 0, 0); local rng = Random.new()
	for i = 1, 9 do
		local q = a:Lerp(b, i / 9) + (i < 9 and V3(rng:NextNumber(-9, 9), 0, rng:NextNumber(-4, 4)) or V3())
		local function rod(x, y, k) local d = (y - x).Magnitude; table.insert(fx.bolts, { p = A.block(V3(k, k, d + k * 0.5), C(220, 236, 255), { Material = Enum.Material.Neon, CastShadow = false, CFrame = CFrame.lookAt(x:Lerp(y, 0.5), y) }), t = 0.42 }) end
		rod(p, q, (w or 2) * (1 - i * 0.07)); if i % 3 == 0 then rod(q, q + side * rng:NextNumber(-30, 30) + V3(0, -22, 0), (w or 2) * 0.4) end
		p = q
	end
	fx.flash = 0.42; thunder()
end
-- ธนูหนึ่งชุด from กระจาย wide ไปทาง dir
local function volley(n, from, wide, dir, speed)
	for _ = 1, n do
		local r = V3(math.random() - 0.5, math.random() - 0.5, math.random() - 0.5) * wide
		table.insert(fx.arrows, { p = A.block(V3(0.12, 0.12, 3.4), C(110, 70, 40), { CastShadow = false }), f = A.block(V3(0.4, 0.4, 0.7), C(240, 234, 220), { CastShadow = false }), at = from + r, v = dir.Unit * speed * (0.9 + math.random() * 0.2), t = 0 })
	end
	play(SWISH, 0.35, 1.9); play(SWISH, 0.3, 1.6, 0.1)
end
local function tickFx(dt, wdt)
	for i = #fx.bolts, 1, -1 do local b = fx.bolts[i]; b.t = b.t - dt; b.p.Transparency = 1 - clamp(b.t / 0.42, 0, 1); if b.t <= 0 then b.p:Destroy(); table.remove(fx.bolts, i) end end
	for i = #fx.arrows, 1, -1 do
		local a = fx.arrows[i]; a.t = a.t + wdt; a.at = a.at + a.v * wdt; a.v = a.v + V3(0, -26 * wdt, 0)
		if a.t > 1.9 then a.p:Destroy(); a.f:Destroy(); table.remove(fx.arrows, i) else local cf = CFrame.lookAt(a.at, a.at + a.v); a.p.CFrame, a.f.CFrame = cf, cf * CF(0, 0, 1.6) end
	end
	fx.flash = math.max(0, fx.flash - dt * 1.3); fx.trauma = math.max(0, fx.trauma - dt * 1.5)
end
local function wipe() for _, b in ipairs(fx.bolts) do b.p:Destroy() end; for _, a in ipairs(fx.arrows) do a.p:Destroy(); a.f:Destroy() end; fx.bolts, fx.arrows, fx.trauma, fx.flash = {}, {}, 0, 0 end

---------------- นักแสดง ----------------
local X = {} -- hero cap black lord foes[] mates[] horses[] ally[] enemy[] ...
local SPOT = { city = CF(12000, 0, 0), field = CF(13400, 0, 0), camp = CF(14800, 0, 0), wood = CF(16200, 0, 0), cliff = CF(17600, 0, 0) }
local lite = U.touch
local function build(look)
	A.open(); X = { foes = {}, mates = {}, horses = {}, ally = {}, enemy = {}, jail = {} }
	for name, at in pairs(SPOT) do A.set(name, at, lite) end
	X.hero, X.cap = A.man("hero", look), A.man("cap", look); X.black, X.lord = A.man("black"), A.man("lord")
	for i = 1, lite and 5 or 7 do X.foes[i] = A.man(({ "s1", "s3", "s2", "s3", "s1", "s3", "s2" })[i]) end
	for i = 1, 2 do X.mates[i] = A.man(Folk.list[({ "g13", "g16" })[i]]) end
	for i = 1, 2 do local l = table.clone(W.default); l.skin, l.hair, l.eye, l.brow, l.mouth = ({ "A9714A", "B98058" })[i], ({ "crew", "messy" })[i], "oval", "sad", "frown"; X.jail[i] = A.man("cap", l) end
	X.bua = A.man(Folk.list.bua)
	X.white, X.dark, X.tusk, X.tuskFoe = A.beast("HorseHero"), A.beast("Horse8"), A.beast("Elephant2"), A.beast("ElephantFoe")
	for i = 1, lite and 3 or 6 do X.horses[i] = A.beast(({ "Horse4", "Horse6", "Horse5", "Horse7", "Horse3", "Horse4" })[i]); Run.Heartbeat:Wait() end
	for i = 1, lite and 18 or 36 do X.ally[i] = A.mob(({ "a1", "a3", "a2" })[i % 3 + 1]); if i % 4 == 0 then Run.Heartbeat:Wait() end end
	for i = 1, lite and 14 or 28 do X.enemy[i] = A.mob(({ "f1", "f2", "f3" })[i % 3 + 1]); if i % 4 == 0 then Run.Heartbeat:Wait() end end
	for _, f in ipairs({ "sad", "yell", "hurt", "fight" }) do X.hero:mood(f); X.cap:mood(f) end; for _ = 1, 40 do if not Faces.waiting() then break end; task.wait(0.1) end -- เตรียมภาพสีหน้าไว้ก่อน
	X.bars = {}; for i = 1, 3 do X.bars[i] = A.block(V3(10.8, 0.55, 0.55), C(138, 112, 56), { Shape = Enum.PartType.Cylinder }) end
	X.links = {}; for i = 1, 5 do X.links[i] = A.block(V3(i % 2 == 0 and 0.13 or 0.26, 0.32, i % 2 == 0 and 0.26 or 0.13), C(138, 144, 150), { Material = Enum.Material.Metal }) end
	X.blade = A.block(V3(0.12, 0.42, 3.6), C(228, 233, 238), { Material = Enum.Material.Metal }); X.hilt = A.block(V3(0.26, 0.26, 1.2), C(122, 31, 28))
	X.stones = {}; for i = 1, 6 do X.stones[i] = A.block(V3(0.7, 0.5, 0.6), C(86, 80, 96)) end
	X.lamps = {}; for i = 1, 5 do local p = A.block(V3(0.2, 0.2, 0.2), BLACK, { Transparency = 1, CastShadow = false }); local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Enabled, l.Parent = C(255, 150, 70), 26, 2.2, false, p; X.lamps[i] = { p = p, l = l } end; X.lamps[5].l.Color = C(170, 194, 255) -- ดวงที่ 5 แสงจันทร์ส่องหน้าตัวเอก
end
local function clear()
	for _, n in ipairs({ "hero", "cap", "black", "lord", "bua", "white", "dark", "tusk", "tuskFoe" }) do if X[n] then X[n]:hide() end end
	for _, n in ipairs({ "foes", "mates", "horses", "ally", "enemy", "jail" }) do for _, u in pairs(X[n]) do u:hide() end end
	for _, n in ipairs({ "bars", "links", "stones" }) do for _, p in ipairs(X[n]) do p.CFrame = A.far end end
	X.blade.CFrame, X.hilt.CFrame = A.far, A.far; for _, l in ipairs(X.lamps) do l.l.Enabled = false end
end
local function lamp(i, pos, bright, range) local l = X.lamps[i]; l.p.CFrame = CF(pos); l.l.Enabled, l.l.Range, l.l.Brightness = true, range or 28, bright * (0.85 + 0.15 * math.noise(os.clock() * 7, i)) end

-- ท่าแขนที่ใช้บ่อย
local CARRY = { r = { 0.95, -0.68, -0.5 }, b = { -10, 62, 0 } }
local RAISE = { r = { 1.0, 1.2, -0.5 }, b = { 0, 72, 0 }, body = { 0, -4, 0 } }
local POINT = { r = { 0.72, 0.6, -1.55 }, b = { 0, 10, 0 }, body = { -16, 6, 0 } }
local GUARD = Moves.styles.blade.guard
local CUT = { Moves.styles.blade.steps[1].keys, Moves.styles.blade.steps[2].keys }
local function cut(i, u) return P.sample(CUT[i], clamp(u, 0, 1), { dur = 0.5 }) end
local function hands(k) return { r = k.r, b = k.b, body = { k.body[1] * 0.7, k.body[2] * 0.5, (k.body[3] or 0) * 0.6 }, left = nil } end -- ใช้ท่าฟันบนหลังม้า
local function fell(ground, u, push) u = clamp(u, 0, 1); local e = u ^ 1.5; return ground * CF(0, 3 - 2.3 * e + 1.1 * sin(u * pi), (push or 5) * out(u)) * ANG(rad(86 * e), 0, 0) end -- หงายหลังล้ม
-- ทหารม้าฝ่ายเราและข้าศึก ตามหลังตัวนำ
local OFFS = { { -8, 10 }, { 8, 12 }, { -4, 21 }, { 14, 22 }, { -14, 20 }, { 5, 31 } }
local function riders(base, z, x, speed, dt, mobs, flip, wide)
	for i, h in ipairs(X.horses) do
		local o = OFFS[i]; h:go(base * CF(x + o[1] * (wide or 1), 0, z + o[2] * (flip and -1 or 1)) * (flip and HALF or CF()), speed * (0.96 + 0.02 * (i % 4)), dt)
		local u = not flip and X.mates[i]
		if u then h:carry(u, { r = { 1, -0.35, -0.6 }, b = { -6, 78, 0 } }) else mobs[i]:go(h.frame * CF(0, 4.85, 0.2), 0, 0, 0, true) end
	end
end
-- แถวทหารเดินหรือวิ่ง
local function column(list, base, z, x0, gapX, gapZ, cols, w, speed, from)
	local step = speed / (speed > 12 and 7 or 4.6)
	for i = from or 1, #list do
		local n = i - (from or 1); local side = n % 2 == 0 and -1 or 1; local c = math.floor(n / 2) % cols; local row = math.floor(n / (2 * cols))
		list[i]:go(base * CF(side * (x0 + c * gapX) + sin(i * 7.3) * 0.5, 0, z + row * gapZ + cos(i * 5.1) * 0.9), w * step + i * 0.37, speed > 12 and 0.85 or 0.45, speed > 12 and 14 or 3)
	end
end
-- คู่ต่อสู้ชุลมุน
local function melee(base, w, spots, gap)
	for i, s in ipairs(spots) do
		local a, e = X.ally[i], X.enemy[i]; if not (a and e) then return end
		local yaw, k = i * 2.4, sin(w * 5 + i * 1.7); local at = base * CF(s[1] + (s[1] < 0 and -1 or 1) * (gap or 0), 0, s[2]) * ANG(0, yaw, 0)
		a:go(at * CF(0, 0, 2.6 - 0.8 * k) * ANG(0, 0.2 * k, 0), w * 0.8 + i, 0.4, 10 * k + 4); e:go(at * CF(0, 0, -2.6 + 0.6 * sin(w * 4 + i)) * HALF * ANG(0, -0.2 * k, 0), w * 0.9 + i * 0.6, 0.4, 8 * sin(w * 4 + i) + 2)
	end
end
local MESS = {}; do local r = Random.new(5); for i = 1, 28 do local a, d = r:NextNumber(0, 2 * pi), r:NextNumber(24, 74); MESS[i] = { cos(a) * d, sin(a) * d * 0.9 } end end

-- ซ่อนตัวจริงของผู้เล่นตอนมองจากตาตัวเอง
local function ghost(v) for _, p in ipairs(me.Character and me.Character:GetDescendants() or {}) do if p:IsA("BasePart") or p:IsA("Decal") then p.LocalTransparencyModifier = v end end end

---------------- ช็อตทั้งหมด ----------------
-- go(t, w, dw, L) t = วินาทีของช็อต, w = เวลาในฉาก (ช้าลงได้ด้วย rate), L = แปลงตำแหน่งในฉากเป็นตำแหน่งจริง   คืน กล้อง จุดมอง องศา เอียง
-- hand = มือถือกล้องสั่น, cue = สิ่งที่เกิดครั้งเดียว { วินาที, ฟังก์ชัน }, lid = เปลือกตา 0 เปิด 1 ปิด, near = ระยะโฟกัส
local function bez(a, b, c, d, u) return a:Lerp(b, u):Lerp(b:Lerp(c, u), u):Lerp(b:Lerp(c, u):Lerp(c:Lerp(d, u), u), u) end
local S = {}
local function shot(t) table.insert(S, t) end

-- 1 ทัพออกจากกรุง: ลอยข้ามกำแพงเมืองลงมาหาตัวเราในช็อตเดียว
local function army(w, dw, base, hk, lk)
	local z = 12 - 8 * w
	X.white:go(base * CF(0, 0, z), 8, dw); X.white:carry(X.hero, hk)
	X.tusk:go(base * CF(0, 0, z + 34), 8, dw); X.tusk:carry(X.lord, lk or { r = { 1.15, -0.1, -0.75 }, b = { -10, 74, 0 } })
	riders(base, z, 0, 8, dw, X.ally); column(X.ally, base, z + 2, 14, 4.4, 8, 3, w, 8, #X.horses + 1)
	return z
end
shot({ set = "city", dur = 6.4, mood = "dawn", hand = 0.12, beat = { "drum", "walk" }, wind = 0.25, fade = 0.9,
	sub = { { 0.7, 2.7, nil, "เช้าวันนั้น… ทัพกรุงศรีอยุธยาเคลื่อนออกจากเมือง" }, { 3.7, 2.5, nil, "ข้าศึกยกมาถึงชายแดน ไม่มีใครถอยได้อีกแล้ว" } },
	go = function(t, w, dw, L)
		local z = army(w, dw, SPOT.city, CARRY); local u = ease(t / 6.4) * 0.9 + 0.1 * t / 6.4
		local at = L(V3(0, 6, -70)):Lerp(L(V3(0, 9.4, z)), ease(part(t, 0.4, 4.6)))
		return bez(L(V3(-36, 92, 178)), L(V3(-30, 66, 60)), L(V3(30, 34, -34)), L(V3(7.5, 5.4, z - 15)), u), at, lerp(60, 46, u), -5 * sin(u * pi)
	end })
shot({ set = "city", dur = 3.1, mood = "dawn", hand = 0.2, beat = { "drum", "walk" }, wind = 0.2, near = 11, keep = true,
	sub = { { 0.2, 2.6, nil, "ข้าคือทหารเอก คนที่แม่ทัพไว้ใจที่สุด" } }, cue = { { 1.75, function() play(SWISH, 0.5, 0.8); play(STEEL, 0.35, 1.7, 0.05) end } },
	go = function(t, w, dw, L)
		local z = army(w, dw, SPOT.city, K.mix(CARRY, RAISE, ease(part(t, 1.6, 2.3))))
		return L(V3(9.4 - 1.8 * t / 3.1, 4.4 + 0.9 * t / 3.1, z - 7.4)), L(V3(0.2, 9.3, z + 1.6)), lerp(46, 39, ease(t / 3.1)), -3
	end })

-- 2 สนามรบ
local function charge(w, dw, base, z, key, speed) X.white:go(base * CF(0, 0, z), speed, dw); X.white:carry(X.hero, key); riders(base, z, 0, speed, dw, X.ally); return z end
shot({ set = "field", dur = 2.5, mood = "war", hand = 0.55, beat = { "drum", "hoof" }, wind = 0.3, near = 17,
	sub = { { 0.15, 2.2, "แม่ทัพ", "ทหารเอก! นำทัพหน้าบุกเข้าไป!" } }, cue = { { 0.9, function(L) boom(L(V3(-26, 0, 56)), 1.3) end }, { 1.9, function(L) boom(L(V3(-20, 0, 12)), 1.2) end } },
	go = function(t, w, dw, L)
		local z = charge(w, dw, SPOT.field, 110 - 36 * w, K.mix(RAISE, POINT, ease(part(t, 0.5, 1.1))), 36); column(X.ally, SPOT.field, z + 26, 5, 5, 9, 3, w, 20, #X.horses + 1)
		smoke(L(V3(math.random(-8, 8), 0.6, z + 8 + math.random() * 20)), 1, 2.6, C(170, 140, 104), 7, 1.1)
		return L(V3(17 - 3 * t, 2.6 + 0.8 * t, z - 9 + 3.4 * t)), L(V3(0, 7.4, z + 1.5)), lerp(44, 38, t / 2.5), 2
	end })
shot({ set = "field", dur = 1.25, mood = "war", hand = 0.5, beat = { "hoof" }, wind = 0.3,
	go = function(t, w, dw, L) -- กล้องติดพื้น ม้าวิ่งข้ามไป
		local z = charge(w, dw, SPOT.field, 4 - 38 * w, POINT, 38); fx.trauma = math.max(fx.trauma, 0.45 * (1 - abs(t - 0.75) / 0.75))
		return L(V3(2.7, 0.75, -26)), L(V3(1.2 - 1.2 * t, 5 + 3 * t, z < -20 and -10 or z)), 62, -11
	end })
local FOE = { { x = 3.7, at = 0.86, k = 1 }, { x = 3.9, at = 1.95, k = 2 } }
shot({ set = "field", dur = 3.6, mood = "war", hand = 0.45, beat = { "hoof", "drum" }, wind = 0.25, near = 13, rate = function(t) return (t > 0.78 and t < 1.28 or t > 2.2 and t < 2.78) and 0.2 or 1 end,
	sub = { { 0.3, 2.9, nil, "ล้มไปหนึ่ง ก็มาอีกสิบ…" } },
	cue = { { 0.86, function(L) clang(); sparks(L(V3(3.1, 6, 40 - 30 * 0.8 - 4))); fx.trauma = 0.7 end }, { 2.32, function(L) clang(); sparks(L(V3(3.1, 6, 40 - 30 * 1.9 - 4))); fx.trauma = 0.7 end }, { 3.0, function(L) boom(L(V3(-14, 0, -46)), 1.3) end } },
	go = function(t, w, dw, L)
		local z = 40 - 30 * w; local key = CARRY
		for i, f in ipairs(FOE) do
			local fz, hit = 40 - 30 * f.at - 3.6, w - f.at; local g = SPOT.field * CF(f.x, 0, fz - (hit < 0 and 9 * -hit or 0)) * HALF
			local u = X.foes[i * 2 - 1]
			if hit < 0 then u:pose(g, K.run(w * 2.2 + i, 16, { r = { 0.9, 0.9 + 0.3 * sin(w * 6), -0.6 }, b = { -10, 60, 0 } })) else u:put(fell(g, hit / 0.6, 7), K.fly(hit)) end
			if hit > -0.34 and hit < 0.42 then key = hands(cut(f.k, 0.36 + hit / (hit < 0 and 0.6 or 0.7))) end
		end
		for i = 6, #X.foes do X.foes[i]:pose(SPOT.field * CF(i * 5 - 40, 0, z - 6) * ANG(0, -2, 0), GUARD) end
		X.white:go(SPOT.field * CF(0, 0, z), 30, dw); X.white:carry(X.hero, key); riders(SPOT.field, z + 10, 0, 30, dw, X.ally, false, 1.9)
		melee(SPOT.field * CF(0, 0, -22), w, MESS, 15)
		local u = ease(part(t, 1.0, 2.5)); return L(V3(lerp(9.5, 13.5, u), lerp(3.6, 6.6, u), z + lerp(-13, 3.5, u))), L(V3(0.6, 7.2, z - 2.2)), lerp(50, 46, u), lerp(7, -6, u)
	end })
shot({ set = "field", dur = 2.1, mood = "war", hand = 0.3, beat = { "drum" }, wind = 0.3,
	cue = { { 0.05, function(L) volley(lite and 12 or 26, L(V3(-50, 26, 60)), 34, V3(0.75, 0.12, -0.6), 74) end }, { 0.6, function(L) boom(L(V3(30, 0, -22)), 1.5) end }, { 1.0, function() play(BOOM, 0.9, 0.5) end }, { 1.5, function(L) boom(L(V3(-34, 0, 6)), 1.6) end } },
	go = function(t, w, dw, L) -- ยุทธหัตถี: ยกกล้องขึ้นจากพื้น
		local d = lerp(23, 11.8, out(part(t, 0, 1.15))); local v = t < 1.1 and 12 or 1.5; local hit = ease(part(t, 0.7, 1.15)); local sw = cut(1, part(t, 0.55, 1.4))
		X.tusk:go(SPOT.field * CF(0, 0, d), v, dw, ANG(rad(4 * hit), 0, 0)); X.tusk:carry(X.lord, { r = { sw.r[1], sw.r[2] + 0.25, sw.r[3] }, b = sw.b, body = { sw.body[1] * 0.6, sw.body[2] * 0.5, 0 } })
		X.tuskFoe:go(SPOT.field * CF(0, 0, -d) * HALF, v, dw, ANG(rad(6 * hit), 0, 0)); X.tuskFoe:carry(X.black, { r = { 1.2, 0.7 - 0.5 * hit, -0.9 }, b = { 10, 50 - 40 * hit, 0 } })
		melee(SPOT.field, w, MESS)
		return bez(L(V3(27, 2.2, 14)), L(V3(31, 5, 4)), L(V3(36, 14, -8)), L(V3(38, 22, -16)), ease(t / 2.1)), L(V3(0, lerp(11, 12, t / 2.1), 0)), lerp(54, 58, t / 2.1), -3
	end })
shot({ set = "field", dur = 1.6, mood = "war", to = "storm", hand = 0.25, beat = { "heart" }, wind = 0.35, near = 6.5,
	sub = { { 0.25, 1.3, nil, "แล้วฝน… ก็เริ่มตก" } }, cue = { { 0.1, function() play(BOOM, 0.5, 0.3) end } },
	go = function(t, w, dw, L)
		X.white:go(SPOT.field * CF(0, 0, 60), 0, dw); local k = table.clone(CARRY); k.nod, k.turn = lerp(16, -4, ease(t / 1.2)), lerp(24, 0, ease(t / 1.2)); X.white:carry(X.hero, k); melee(SPOT.field * CF(0, 0, 86), w, MESS)
		return L(V3(lerp(-5.8, -4.4, ease(t / 1.6)), 10.6, 60 - lerp(6.6, 4.8, ease(t / 1.6)))), L(V3(0, 10.35, 60)), 40, -2
	end })

-- 3 พลาดท่า
shot({ set = "field", dur = 2.2, mood = "storm", hand = 0.2, beat = { "walk", "heart" }, wind = 0.5, near = 30,
	sub = { { 0.15, 2, nil, "ขุนศึกหน้ากากเหล็ก… ไม่เคยมีใครรอดจากดาบของมัน" } }, cue = { { 0.75, function(L) bolt(L(V3(-20, 130, -190)), L(V3(-34, 4, -190)), 2.6) end } },
	go = function(t, w, dw, L)
		X.dark:go(SPOT.field * CF(0, 0, -44 + 9 * w) * HALF, 9, dw); X.dark:carry(X.black, { r = { 1.45, -0.9, -0.35 }, b = { -24, -20, 50 } }); X.black.r.j.Neck.Transform = X.black.r.j.Neck.Transform * ANG(rad(-6), 0, 0)
		for i = 1, #X.enemy do local e = X.enemy[i]; e:go(SPOT.field * CF((i % 2 == 0 and 1 or -1) * (9 + math.floor(i / 2) * 3.4), 0, -58 + 7 * w - i % 3 * 4) * HALF, w * 1.4 + i * 0.3, 0.4, 3) end
		if math.random() < 0.3 then smoke(L(V3(math.random(-16, 16), 1, -50)), 1, 5, C(92, 100, 118), 4, 2) end
		return L(V3(-9.5 + t, 1.4, -18 + 1.4 * t)), L(V3(-0.4, 8, -43 + 9 * w)), lerp(36, 29, t / 2.2), 4
	end })
shot({ set = "field", dur = 2.3, mood = "storm", hand = 0.3, beat = { "hoof" }, wind = 0.4, rate = function(t) return t > 1.12 and 0.14 or 1 end,
	cue = { { 0.95, function() play(SWISH, 0.8, 0.5) end }, { 1.5, function(L) clang(); sparks(L(V3(0, 8.6, 0)), 40); fx.trauma = 1 end }, { 1.95, function(L) bolt(L(V3(70, 130, -40)), L(V3(80, 0, -30)), 2.4); fx.white = 1 end } },
	go = function(t, w, dw, L) -- ควบเข้าหากัน แล้วเวลาช้าลงตอนดาบปะทะ
		local d = 28 - 24 * w; X.white:go(SPOT.field * CF(-2.3, 0, d), 33, dw); X.white:carry(X.hero, hands(cut(1, 0.12 + 0.24 * part(w, 0.7, 1.2))))
		X.dark:go(SPOT.field * CF(2.3, 0, -d) * HALF, 33, dw); X.dark:carry(X.black, hands(cut(1, 0.1 + 0.36 * part(w, 0.66, 1.22))))
		melee(SPOT.field * CF(50, 0, 0), w, MESS)
		return L(V3(-23 + 7 * ease(part(t, 0.9, 2.3)), 3.2 + 2.4 * ease(part(t, 0.9, 2.3)), 5 - 5 * t / 2.3)), L(V3(0, 7.2, 0)), lerp(58, 38, ease(t / 1.6)), -4
	end })
local function dropSword(at) X.hilt.CFrame = at * CF(0, 0, 0.6); X.blade.CFrame = at * CF(0, 0, -1.8) end
shot({ bare = true, face = "hurt", set = "field", dur = 2.0, mood = "storm", hand = 0.1, beat = { "heart" }, wind = 0.6, rate = function() return 0.4 end,
	sub = { { 0.5, 2.4, nil, "ข้า… พลาดแล้ว" } }, cue = { { 1.75, function() play(WATER, 0.7, 0.7); play(BOOM, 0.6, 0.5) end } },
	go = function(t, w, dw, L) -- มองจากฟ้า ร่างร่วงจากหลังม้า กล้องหมุน
		local u = w / 0.8; X.white:go(SPOT.field * CF(-3.5, 0, -4 - 16 * w), 24, dw, ANG(rad(16 * (1 - u)), 0, 0))
		local y = lerp(9.4, 0.9, u ^ 1.6) + 1.2 * sin(u * pi); X.hero:put(SPOT.field * CF(1.4 * u, y, 1 + 4 * u) * ANG(rad(20 + 66 * u), rad(26 * u), rad(-12 * u)), K.fly(w * 1.2, 1.1))
		dropSword(SPOT.field * CF(4 + 2.4 * u, 10 - 8 * u * u + 3 * sin(u * pi), -1.5 - 2 * u) * ANG(w * 9, 0.6, w * 3))
		return L(V3(0.6, lerp(21, 13, ease(t / 2)), lerp(3.4, 5.4, t / 2))), L(V3(0.6, 2, 3 + 1.4 * t)), 52, lerp(-24, 26, ease(t / 2))
	end })
shot({ bare = true, face = "hurt", set = "field", dur = 2.0, mood = "storm", hand = 0.08, beat = { "heart", "walk" }, wind = 0.35, near = 5, lid = function(t) return t < 0.9 and 0 or t < 1.2 and 0.72 * ease(part(t, 0.9, 1.15)) or t < 1.45 and lerp(0.72, 0.2, ease(part(t, 1.2, 1.4))) or lerp(0.2, 1, ease(part(t, 1.45, 1.95))) end, blur = function(t) return 4 + 16 * part(t, 0.6, 1.9) end,
	go = function(t, w, dw, L) -- ติดพื้นโคลน เห็นม้าดำเดินเข้ามา
		X.hero:put(SPOT.field * CF(0, 0.75, 6) * ANG(rad(88), rad(24), 0), { body = { 0, -4, 0 }, hip = { 0, 0, 0, 0 }, right = { 1.6, 0.35, 0.2 }, left = { -1.5, -0.5, 0.2 }, feet = { l = { -0.7, 0.2, 14 }, r = { 0.6, -0.3, -16, 0.3 } }, turn = 26 })
		dropSword(SPOT.field * CF(-4.6, 0.2, 3.4) * ANG(0, rad(64), rad(90))); X.dark:go(SPOT.field * CF(1.5, 0, -21 + 5 * math.min(w, 1.5)) * HALF, w < 1.5 and 5 or 0, dw); X.dark:carry(X.black, { r = { 1.45, -0.95, -0.35 }, b = { -20, -30, 50 }, nod = -18 })
		for i = 1, 8 do X.enemy[i]:go(SPOT.field * CF((i % 2 == 0 and 1 or -1) * (6 + i * 2), 0, -26 - i % 3 * 3) * HALF, i, 0, 0) end
		return L(V3(-5.6, 1.0, 10.6)), L(V3(0.4, 3.4, -6)), 48, 9
	end })

-- 4 กรงเชลย
local function jail(t, w, escaped)
	for i, u in ipairs(X.jail) do local s = i == 1 and -1 or 1; local k = K.sit(t + i * 3, u.c, u.m); k.body = { 0, 20, 0 }; k.nod = -14; u:pose(SPOT.camp * CF(s * 5.8, 0.8, 0.6 + i) * ANG(0, rad(180 - s * 40), 0), k) end
	if not escaped then for i, b in ipairs(X.bars) do b.CFrame = SPOT.camp * CF(i * 2.2 - 4.4, 6.2, 5) * ANG(0, 0, pi / 2) end end
	lamp(1, (SPOT.camp * CF(4, 4, 33)).Position, 3, 50); lamp(2, (SPOT.camp * CF(-10, 4, 39)).Position, 3, 50)
end
local function guards(w)
	X.foes[2]:pose(SPOT.camp * CF(-11 + 5.2 * w, 0, 11.5) * ANG(0, -pi / 2, 0), (function() local k = Folk.walk(K.stand(w), w * 1.4, X.foes[2].c); k.right, k.r, k.b = nil, { 1.2, -1.05, -0.4 }, { -10, -30, 50 }; k.left = { -0.9, 0.35, -0.95 }; return k end)()); lamp(3, (SPOT.camp * CF(-11 + 5.2 * w, 6.4, 12.6)).Position, 2.6, 24)
	for i = 1, 6 do X.enemy[i]:go(SPOT.camp * CF(-20 + i * 7, 0, 30 + i % 2 * 9) * ANG(0, i * 1.3, 0), 0, 0, 0) end
end
shot({ set = "camp", dur = 3.6, mood = "camp", hand = 0.18, beat = { "heart" }, wind = 0.12, lid = function(t) return t < 0.35 and 1 or t < 1.0 and lerp(1, 0.35, ease(part(t, 0.35, 0.9))) or t < 1.35 and lerp(0.35, 1, ease(part(t, 1.0, 1.25))) or lerp(1, 0, ease(part(t, 1.4, 2.0))) end, blur = function(t) return 26 * (1 - ease(part(t, 0.6, 2.7))) end,
	sub = { { 0.9, 2.4, nil, "ที่นี่… ที่ไหน" } }, cue = { { 2.05, function() play(STEEL, 0.3, 2.3); play(STEEL, 0.22, 2.7, 0.12) end } },
	go = function(t, w, dw, L) -- จากตาเรา: มือถูกล่ามโซ่ แล้วเงยมองลูกกรง
		jail(t, w); guards(w); local k = K.sit(t, X.cap.c, X.cap.m); local lift = 0.35 * ease(part(t, 1.9, 2.6)); k.body = { 0, 6, 0 }; k.right, k.left = { 0.42, -0.35 + lift, -1.35 }, { -0.42, -0.35 + lift, -1.35 }
		X.cap:pose(SPOT.camp * CF(0, 0.8, -1.8) * HALF, k)
		for i, p in ipairs(X.links) do p.CFrame = SPOT.camp * CF((i - 3) * 0.2, 0.8 + 2.15 + lift - 0.12 * (1 - abs(i - 3) / 2), -1.8 + 1.62) end
		local up = ease(part(t, 2.2, 3.2)); return L(V3(0.05, 4.85, -1.0)), L(V3(lerp(0, 1.5, up), lerp(2.0, 5.4, up), lerp(0.7, 14, up))), 68, lerp(9, 0, up)
	end })
shot({ face = "sad", set = "camp", dur = 2.1, mood = "camp", hand = 0.15, beat = { "heart" }, wind = 0.12, near = 11,
	sub = { { 0.1, 1.9, nil, "ค่ายเชลยของข้าศึก… ข้าต้องหนี" } },
	go = function(t, w, dw, L) -- หน้าเราหลังลูกกรง กล้องเลื่อนผ่านซี่กรง
		jail(t, w); guards(w + 2.6); local k = K.sit(t, X.cap.c, X.cap.m); k.body = { 0, lerp(22, 4, ease(t / 1.2)), 0 }; k.nod, k.turn = lerp(-22, 6, ease(t / 1.2)), lerp(-14, 10, ease(part(t, 1, 1.9))); k.right, k.left = { 0.5, -0.45, -1.1 }, { -0.5, -0.45, -1.1 }
		X.cap:pose(SPOT.camp * CF(0, 0.8, -1.8) * HALF, k); lamp(4, L(V3(3, 6, 3)), 1.1, 14)
		return L(V3(lerp(3.6, 0.8, ease(t / 2.1)), 4.3, 10.6)), L(V3(0, 4.2, -1.8)), lerp(30, 25, t / 2.1), 0
	end })
shot({ face = "yell", set = "camp", dur = 2.2, mood = "camp", hand = 0.6, beat = { "fast", "feet" }, wind = 0.2,
	sub = { { 0.75, 1.4, "ทหารข้าศึก", "เชลยหนี! จับมันไว้!" } }, cue = { { 0.42, function(L) play(BOOM, 0.7, 1.5); play(STEP, 0.8, 0.5); fx.trauma = 0.9; smoke(L(V3(0, 4, 5)), 12, 1.4, C(140, 116, 80), 16, 0.8) end } },
	go = function(t, w, dw, L) -- พังกรง วิ่งสวนกล้องออกมา
		jail(t, w, true); local a = part(t, 0.42, 1.5); local z = -1.8 + math.max(0, t - 0.2) * 14.5
		for i, b in ipairs(X.bars) do b.CFrame = SPOT.camp * CF((i * 2.2 - 4.4) * (1 + 1.6 * a), math.max(0.4, 6.2 + 4 * a - 13 * a * a), 5 + 11 * a) * ANG(a * 5 + i * a, a * 2, pi / 2) end
		X.cap:pose(SPOT.camp * CF(lerp(0, 1.4, a), 0.8 * (1 - a), z) * HALF, K.run(w * 2.4, 26))
		for i = 1, 3 do local u = X.foes[i * 2 - 1] or X.foes[2]; local s = i == 2 and 1 or -1; u:pose(SPOT.camp * CF(s * (19 - 4 * t), 0, 1 + i * 3 + 4 * t) * ANG(0, s * 1.9, 0), K.run(w * 2.2 + i * 0.3, 14, { r = { 0.95, 0.6, -0.7 }, b = { 0, 50, 0 } })) end
		return L(V3(5.4, 1.6, 25 + 7 * part(t, 0.8, 2.2))), L(V3(lerp(0, 1.4, a), 4, math.min(z, 24))), 46, lerp(-7, 5, t / 2.2)
	end })

-- 5 หนีเข้าป่า
local function hunt(w, dw, z, gap)
	lamp(5, (SPOT.wood * CF(3, 7, z - 9)).Position, 1.6, 22)
	X.cap:pose(SPOT.wood * CF(0.5 * sin(w * 1.6), 0, z), K.run(w * 2.5, 24))
	for i = 1, math.min(#X.foes, 5) do local x = ({ -4.6, 3.8, 5.8, -2, 1 })[i]; local zz = z + gap + ({ 1, 0, 6, 8, 13 })[i]; X.foes[i]:pose(SPOT.wood * CF(x, 0, zz), K.run(w * 2.3 + i * 0.27, 18, X.foes[i].id == "s3" and { r = { 1, 0.7, -0.7 }, b = { 0, 55, 0 }, left = { -0.95, 0.75, -0.9 } } or { r = { 1, 0.7, -0.6 }, b = { 0, 58, 0 } })); if X.foes[i].id == "s3" then lamp(i == 2 and 1 or 2, (SPOT.wood * CF(x - 1, 6.6, zz - 1.4)).Position, 2.8, 30) end end
	X.dark:go(SPOT.wood * CF(-3.4, 0, z + gap + 15), 21, dw); X.dark:carry(X.black, { r = { 1.1, 0.95, -0.5 }, b = { 0, 64, 0 } })
	for i = 1, 3 do local h = X.horses[i]; h:go(SPOT.wood * CF(({ 4, -6.4, 1 })[i], 0, z + gap + 22 + i * 7), 21, dw); X.enemy[i]:go(h.frame * CF(0, 4.85, 0.2), 0, 0, 0, true) end
end
shot({ face = "yell", set = "wood", dur = 3.0, mood = "wood", hand = 0.85, beat = { "feet", "fast", "hoof" }, wind = 0.35, near = 9,
	sub = { { 0.2, 2.4, nil, "วิ่ง! อย่าหันกลับไปมอง!" } }, cue = { { 0.9, function(L) volley(5, L(V3(0, 7, 44)), 6, V3(0, 0.02, -1), 92) end }, { 1.9, function(L) bolt(L(V3(-16, 120, 120)), L(V3(-22, 10, 120)), 1.6) end } },
	go = function(t, w, dw, L) -- กล้องถอยนำหน้า
		local z = 40 - 20 * w; hunt(w, dw, z, 13 - 1.2 * w)
		return L(V3(1.4 - 1.1 * t, 2.6 + 0.5 * sin(t * 2), z - 9.5 + 0.8 * t)), L(V3(0.3, 4.2, z + 2)), 50, 5 * sin(t * 1.7)
	end })
shot({ set = "wood", dur = 1.75, mood = "wood", hand = 0.5, beat = { "feet", "fast", "hoof" }, wind = 0.35, cue = { { 0.35, function(L) volley(7, L(V3(6, 6, 8)), 5, V3(-0.12, 0.02, -1), 100) end }, { 0.75, function() play(STEP, 0.7, 1.7) end } },
	go = function(t, w, dw, L) -- มองข้างผ่านลำต้นไม้
		local z = -22 - 21 * w; hunt(w, dw, z, 10); return L(V3(11.5, 4.2, z - 5 + 2.4 * t)), L(V3(0, 4, z + 2.4)), 54, -2
	end })
shot({ face = "yell", set = "wood", dur = 1.45, mood = "wood", hand = 0.35, beat = { "fast" }, wind = 0.4, rate = function(t) return t > 0.5 and t < 1.05 and 0.34 or 1 end, cue = { { 1.15, function() play(STEP, 0.7, 0.8); fx.trauma = 0.5 end } },
	go = function(t, w, dw, L) -- กระโดดข้ามขอนไม้ เหนือกล้อง
		local z = -87 - 21 * w; hunt(w, dw, z, 11); local a = part(z, -92, -106); local y = 3.6 * sin(a * pi)
		if a > 0 and a < 1 then X.cap:pose(SPOT.wood * CF(0.4, y, z), K.mix(K.run(w * 2.5, 24), K.fly(w * 0.5, 0.5), math.min(1, a * 5, (1 - a) * 5))) end
		return L(V3(1.7, 0.7, -106.5)), L(V3(0.3, 4.4 + y * 0.8, math.max(z, -101))), 66, 6
	end })
shot({ set = "wood", dur = 1.2, mood = "wood", hand = 0.8, beat = { "feet", "hoof", "fast" }, wind = 0.45, cue = { { 0.3, function(L) volley(6, L(V3(-3, 9, -108)), 5, V3(0, -0.02, -1), 100) end } },
	go = function(t, w, dw, L) -- จากหลังคนไล่
		local z = -132 - 20 * w; hunt(w, dw, z, 9); return L(V3(2.6 - 1.2 * t, 8.4, z + 21 - 2 * t)), L(V3(0, 3.6, z - 6)), 52, -6
	end })

-- 6 หน้าผา
local function siege(w, dw, near) -- วงคบไฟล้อมเข้ามา
	for i, u in ipairs(X.foes) do local x = ({ -8, -3.6, 3.4, 7.8, 12, -12, 0 })[i]; local z = near + abs(x) * -0.16 + 1.5; u:pose(SPOT.cliff * CF(x, 0, z) * ANG(0, math.atan2(x, z - 2), 0), (function() local k = table.clone(GUARD); if u.id == "s3" then k.left = { -0.95, 0.75, -0.9 } end; return k end)()); if u.id == "s3" then lamp(i % 4 + 1, (SPOT.cliff * CF(x + 0.8, 6.6, z - 1.2)).Position, 2.6, 28) end end
	for i = 1, #X.enemy do local a = (i / #X.enemy - 0.5) * 2.5; local r = near + 8 + i % 3 * 3; local x, z = sin(a) * r, cos(a) * r; if z > 4 then X.enemy[i]:go(SPOT.cliff * CF(x, 0, z) * ANG(0, a, 0), i, 0, 2) end end
	X.dark:go(SPOT.cliff * CF(0.6, 0, near + 7), 5, dw); X.dark:carry(X.black, { r = { 1.1, 0.2, -1.1 }, b = { 0, 12, 0 }, nod = -8 })
end
shot({ face = "yell", set = "cliff", dur = 1.8, mood = "cliff", hand = 0.4, beat = { "feet" }, wind = 0.6, cue = { { 0.95, function(L) play(STEP, 0.8, 0.5); smoke(L(V3(0, 0.4, 1)), 8, 1, C(90, 88, 96), 8, 0.7) end } },
	sub = { { 0.8, 1.5, nil, "สุดทาง…" } },
	go = function(t, w, dw, L) -- กล้องลอยอยู่นอกหน้าผา
		local u = part(t, 0, 1.05); local z = 1.7 + 23 * (1 - u) ^ 1.7; lamp(5, L(V3(-3, 6, z - 8)), 1.5, 22); local stop = ease(part(t, 0.7, 1.1))
		X.cap:pose(SPOT.cliff * CF(0, 0, z), K.mix(K.run(w * 2.4 * (1 - 0.4 * stop), 22), { body = { 0, -16 + 6 * sin(t * 9) * (1 - part(t, 1.1, 1.8)), 0 }, hip = { 0, -0.35, 0.3, 0 }, right = { 1.6, 0.5, -0.4 }, left = { -1.6, 0.4, -0.5 }, feet = { l = { -0.6, -0.9, 6 }, r = { 0.6, 0.5, -10, 0.1 } }, nod = -14 }, stop))
		for i, p in ipairs(X.stones) do local s = math.max(0, t - 0.95 - i * 0.05); p.CFrame = SPOT.cliff * CF((i - 3.5) * 0.7, -0.2 - 30 * s * s, -0.4 - 5 * s) * ANG(s * 8, i, s * 5) end
		return L(V3(-4.5 + 1.6 * t, 2.4, -9.4 + 0.8 * t)), L(V3(0, 4, 3)), 46, -5
	end })
shot({ set = "cliff", dur = 1.5, mood = "cliff", hand = 0.25, beat = { "heart" }, wind = 0.8, 
	go = function(t, w, dw, L) -- มองลงเหว ภาพยืดแบบเวียนหัว
		X.cap:pose(SPOT.cliff * CF(0, 0, 1.6), { body = { 0, 16, 0 }, hip = { 0, -0.1, 0, 0 }, right = { 1.5, 0.1, -0.5 }, left = { -1.5, 0.1, -0.5 }, feet = { l = { -0.6, -0.4, 6 }, r = { 0.6, 0.4, -10 } }, nod = -20 })
		local u = ease(t / 1.5); return L(V3(1.8, lerp(26, 10.5, u), lerp(8, 4.6, u))), L(V3(0.4, -60, -13)), lerp(26, 74, u), lerp(-8, 6, u)
	end })
shot({ set = "cliff", dur = 2.4, mood = "cliff", hand = 0.22, beat = { "heart", "walk" }, wind = 0.5, near = 9,
	sub = { { 0.3, 2, "ขุนศึกหน้ากากเหล็ก", "จนมุมแล้ว ยอมแพ้เสียเถอะ" } }, cue = { { 1.5, function(L) bolt(L(V3(-60, 130, 130)), L(V3(-70, 10, 130)), 2) end } },
	go = function(t, w, dw, L) -- อ้อมหลังเรา เห็นคบไฟทั้งแนว
		siege(w, dw, lerp(19, 14, t / 2.4)); X.cap:pose(SPOT.cliff * CF(0, 0, 1.8) * HALF, { body = { 6, 8, 0 }, hip = { 0, -0.3, 0, 0 }, right = { 1.15, -0.45, -0.75 }, left = { -1.15, -0.4, -0.75 }, feet = { l = { -0.75, -0.7, 8 }, r = { 0.75, 0.6, -22 } } })
		return bez(L(V3(-7, 3.2, -6)), L(V3(-4, 4, -9)), L(V3(1, 5, -9)), L(V3(5, 5.8, -7)), ease(t / 2.4)), L(V3(0.4, 5.2, 9)), 50, lerp(-5, 4, t / 2.4)
	end })
shot({ face = "yell", set = "cliff", dur = 1.1, mood = "cliff", hand = 0.12, beat = { "heart" }, wind = 0.35, near = 5,
	sub = { { 0.2, 0.95, nil, "ไม่มีวัน!" } },
	go = function(t, w, dw, L)
		X.cap:pose(SPOT.cliff * CF(0, 0, 1.8) * HALF, { body = { 0, 6, 0 }, hip = { 0, -0.2, 0, 0 }, right = { 1.15, -0.6, -0.6 }, left = { -1.15, -0.6, -0.6 }, feet = { l = { -0.7, -0.5, 8 }, r = { 0.7, 0.5, -20 } }, nod = lerp(-16, 2, ease(t / 0.7)) }); lamp(1, L(V3(4, 6, 8)), 2.2, 20)
		return L(V3(-0.5, 4.7, lerp(8.4, 6.8, ease(t / 1.1)))), L(V3(0, 4.55, 1.8)), 28, 2
	end })
shot({ face = "yell", set = "cliff", dur = 2.4, mood = "cliff", hand = 0.2, beat = {}, wind = 1, rate = function(t) return t < 0.55 and 1 or t < 1.55 and 0.26 or 1.25 end,
	cue = { { 0.62, function(L) bolt(L(V3(120, 150, -30)), L(V3(108, -60, -44)), 3) end }, { 1.0, function(L) bolt(L(V3(130, 150, -4)), L(V3(140, -40, -16)), 2) end } },
	go = function(t, w, dw, L) -- ภาพกว้างด้านข้าง กระโดดกลางสายฟ้า
		siege(w, dw, 13); local a = w - 0.4; local y, z = 0, 1.8 + (0.4 - w) * 13; local key = K.run(w * 2.4, 22)
		if a > 0 then y = 17 * a - 30 * a * a; key = K.mix(key, K.fly(a * 1.4, 0.7), a / 0.12) end
		local spin = a > 0.55 and (a - 0.55) * 1.4 or 0; X.cap:put(SPOT.cliff * CF(0, y - X.cap.c.floor, z) * ANG(-spin, 0, 0), key)
		local see = clamp(y, -52, 6); return L(V3(-25 + 3 * t, -2 + see * 0.12, -9)), L(V3(0, 4 + see * 0.92, z * 0.55 - 3.4)), lerp(52, 46, ease(t / 1.6)), 4
	end })

-- 7 ตื่นที่บ้านสีทา
shot({ set = "sita", dur = 0.9, mood = "morn", black = true, wind = 0, beat = {}, cue = { { 0.02, function() play(WATER, 1, 0.55); play(BOOM, 0.35, 0.3) end } }, go = function() local at = X.wake; return (at * CF(0, 6, 0)).Position, (at * CF(0, 6, -9)).Position, 60, 0 end })
shot({ set = "sita", dur = 2.8, mood = "morn", hand = 0.1, beat = {}, wind = 0, lid = function(t) return t < 0.3 and 1 or t < 0.8 and lerp(1, 0.4, ease(part(t, 0.3, 0.75))) or t < 1.05 and lerp(0.4, 1, ease(part(t, 0.8, 1.0))) or lerp(1, 0, ease(part(t, 1.1, 1.7))) end, blur = function(t) return 24 * (1 - ease(part(t, 0.5, 2.1))) end,
	sub = { { 0.45, 2.3, "ยายบัว", "ฟื้นแล้วรึลูก… แม่น้ำพัดเจ้ามาถึงบ้านสีทา" } },
	go = function(t) -- จากตาเรา ยายบัวก้มมอง
		local at = X.wake; ghost(1); local k = Folk.poses[X.bua.spec.pose](t, X.bua.c, X.bua.m); k.body = { 0, 30, 0 }; k.nod, k.turn = -12 + 3 * sin(t * 2.2), 4; X.bua:pose(at * CF(0.7, 0, -5.4) * HALF, k)
		return (at * CF(-0.3 + 0.1 * t, 1.5, 0.4)).Position, (at * CF(0.35, 4.6, -5)).Position, 58, lerp(10, 2, ease(t / 2.4))
	end })
shot({ set = "sita", dur = 2.1, mood = "morn", hand = 0.06, beat = {}, wind = 0, last = true, sub = { { 0.1, 1.7, nil, "ข้า… เป็นใครกัน" } }, title = "บ้านสีทา",
	go = function(t) -- ลอยจากหน้าเราไปอยู่หลังตัว ต่อกับกล้องเล่นเกมพอดี
		local at = X.wake; ghost(0); X.bua:hide(); local a = lerp(-0.5, pi, ease(t / 2.1)); local d, y = lerp(6.5, 12.5, ease(t / 2.1)), lerp(4.4, 8, ease(t / 2.1))
		return (at * CF(sin(a) * d, y, -cos(a) * d)).Position, (at * CF(0, lerp(4.3, 4.6, t / 2.1), 0)).Position, lerp(44, 70, ease(t / 2.1)), 0
	end })
local TOTAL = 0; for _, s in ipairs(S) do s.t0 = TOTAL; TOTAL = TOTAL + s.dur end

---------------- เล่น ----------------
local now, hidden = nil, {}
local function finish()
	if not now then return end
	now = nil; Run:UnbindFromRenderStep("Intro")
	for _, e in ipairs({ blur, colour, focus }) do e:Destroy() end; if box then box:Destroy(); box = nil end
	wipe(); A.close(); X = {}; ghost(0); if latitude then Lighting.GeographicLatitude = latitude end
	for g in pairs(hidden) do g.Enabled = true end; table.clear(hidden)
	me:SetAttribute("Film", nil); workspace:SetAttribute("StormNow", 0)
	cam.CameraType, cam.FieldOfView = Enum.CameraType.Custom, 70
	local h = me.Character and me.Character:FindFirstChildOfClass("Humanoid"); if h then cam.CameraSubject = h end
	if controls then controls:Enable() end
	who.Text, line.Text, title.TextTransparency, title.TextStrokeTransparency = "", "", 1, 1; veil.BackgroundTransparency = 1; top.Size, bottom.Size = UDim2.fromScale(1, 0), UDim2.fromScale(1, 0); skip.Visible = false
	RS:WaitForChild("Request"):FireServer("introDone"); gui.Enabled = false
end
local function hideOthers() for _, g in ipairs(me.PlayerGui:GetChildren()) do if g:IsA("ScreenGui") and g.Enabled and g ~= gui then g.Enabled = false; hidden[g] = true end end end
local function step(dt)
	local s = now; dt = math.min(dt, 0.1); s.t = s.t + dt
	if s.t >= TOTAL or not me.Character then finish(); return end
	while s.i < #S and s.t >= S[s.i + 1].t0 do s.i = s.i + 1 end
	local d = S[s.i]; local t = s.t - d.t0
	if s.shown ~= s.i then
		if not (s.shown and d.keep and S[s.shown].set == d.set) then clear(); s.w = 0 end -- keep = ต่อเนื่องจากช็อตก่อน
		s.shown, s.cue, s.beat = s.i, 1, {}; fx.trauma = 0; wipe(); hideOthers()
	end
	local dw = dt * (d.rate and d.rate(t) or 1); s.w = s.w + dw
	local base = SPOT[d.set] or CFrame.identity; local function L(v) return base * v end
	while d.cue and d.cue[s.cue] and t >= d.cue[s.cue][1] do local f = d.cue[s.cue][2]; s.cue = s.cue + 1; f(L) end
	X.hero:mood(d.face or "fight"); X.cap:mood(d.face); X.hero:arm(not d.bare)
	local from, to, fov, roll = d.go(t, s.w, dw, L); tickFx(dt, dw)
	-- แสง: ฟ้าแลบทำให้ทั้งฉากสว่างวาบ
	local m = MOOD[d.mood]; if d.to then m = blend(m, MOOD[d.to], ease(t / d.dur)) end; light(m)
	colour.Brightness, colour.Contrast = fx.flash * 0.45, fx.flash * 0.3
	-- กล้อง: มือถือกล้องสั่นเบา ๆ กับแรงกระแทก
	local h, q, n = d.hand or 0, fx.trauma * fx.trauma, s.t
	local wob = ANG(rad(h * 1.1 * math.noise(n * 1.3, 1) * 2 + q * 4 * math.noise(n * 14, 2) * 2), rad(h * 1.2 * math.noise(n * 1.1, 3) * 2 + q * 4 * math.noise(n * 13, 4) * 2), rad((roll or 0) + h * 1.2 * math.noise(n * 0.9, 5) * 2 + q * 5 * math.noise(n * 12, 6) * 2))
	cam.CameraType, cam.FieldOfView, cam.CFrame = Enum.CameraType.Scriptable, fov or 50, CFrame.lookAt(from, to) * wob; cam.Focus = CF(to)
	blur.Size = d.blur and d.blur(t) or 0; focus.Enabled = d.near ~= nil; if d.near then focus.FocusDistance, focus.InFocusRadius = d.near, d.near * 0.45 end
	-- จอ
	local v = cam.ViewportSize; local bar = clamp((1 - v.X / 2.39 / math.max(v.Y, 1)) / 2, 0.075, 0.2); if d.last then bar = bar * (1 - ease(part(t, d.dur - 0.7, d.dur))) end
	local lid = d.lid and d.lid(t) or 0; local size = bar + (0.5 - bar) * lid; top.Size, bottom.Size = UDim2.fromScale(1, size), UDim2.fromScale(1, size)
	fx.white = math.max(0, (fx.white or 0) - dt * 2.4); local dark = d.black and 1 or d.fade and 1 - ease(t / d.fade) or 0
	if d.last then dark = 0; fx.white = math.max(fx.white, ease(part(t, d.dur - 0.3, d.dur)) * 0.85) end
	veil.BackgroundColor3 = fx.white > dark and Color3.new(1, 1, 1) or BLACK; veil.BackgroundTransparency = 1 - math.max(dark, fx.white)
	local sub; for _, l in ipairs(d.sub or {}) do if t >= l[1] and t < l[1] + l[2] then sub = l end end
	if sub ~= s.sub then s.sub = sub; who.Text, line.Text = sub and sub[3] or "", sub and sub[4] or ""; if sub and sub[5] then play(sub[5], 1) end end
	local y = 1 - bar; who.Position, line.Position = UDim2.new(0.5, 0, y, -44), UDim2.new(0.5, 0, y, -10); skip.Position = UDim2.new(1, -14, math.max(bar / 2, 0.05), 0)
	title.Text = d.title or ""; title.TextTransparency = d.title and 1 - ease(part(t, 0.3, 0.8)) * (1 - ease(part(t, d.dur - 0.4, d.dur))) or 1; title.TextStrokeTransparency = 0.4 + 0.6 * title.TextTransparency
	-- เสียงจังหวะและลม
	for _, id in ipairs(d.beat) do local b = BEAT[id]; for i, o in ipairs(b[5]) do local c = math.floor((s.t - o) / b[4]); local key = id .. i; if s.beat[key] == nil then s.beat[key] = c elseif c ~= s.beat[key] then s.beat[key] = c; play(b[1], b[2], b[3] * (0.94 + math.random() * 0.12)) end end end
	s.wind.Volume = s.wind.Volume + ((d.wind or 0) * 0.5 - s.wind.Volume) * math.min(1, dt * 5)
end
local function start(look)
	if now then return end
	local s = { t = 0, i = 1, w = 0, beat = {} }; now = s
	gui.Enabled = true; veil.BackgroundColor3, veil.BackgroundTransparency = BLACK, 0; top.Size, bottom.Size = UDim2.fromScale(1, 0.1), UDim2.fromScale(1, 0.1); skip.Visible = true
	title.Text, title.TextTransparency, title.TextStrokeTransparency = "กรุงศรีอยุธยา", 0, 1
	local ok, err = pcall(function()
		for _ = 1, 100 do if not me:GetAttribute("DressRoom") then break end; task.wait(0.1) end -- รอห้องแต่งตัวปิด
		if now ~= s then return end
		if controls then controls:Disable() end; hideOthers(); me:SetAttribute("Film", true)
		atmos, tint, rays, bloom, clouds = Lighting:WaitForChild("Atmosphere"), Lighting:WaitForChild("Warm"), Lighting:WaitForChild("Rays"), Lighting:WaitForChild("Bloom"), workspace.Terrain:WaitForChild("Clouds")
		blur, colour, focus = Instance.new("BlurEffect"), Instance.new("ColorCorrectionEffect"), Instance.new("DepthOfFieldEffect"); blur.Size = 0; focus.Enabled, focus.FarIntensity, focus.NearIntensity = false, 0.28, 0.35
		for _, e in ipairs({ blur, colour, focus }) do e.Name = "IntroFx"; e.Parent = Lighting end
		box = Instance.new("Folder"); box.Name = "IntroSound"; box.Parent = workspace
		s.wind = Instance.new("Sound"); s.wind.SoundId, s.wind.Looped, s.wind.Volume, s.wind.PlaybackSpeed, s.wind.Parent = WIND, true, 0, 0.6, box; s.wind:Play()
		cam.CameraType = Enum.CameraType.Scriptable; probe()
		look = table.clone(W.clean(look or W.default)); if look.eye == "classic" then look.eye = "oval" end -- หน้าดั้งเดิมเป็นภาพเดียว ใช้ตากลมแบบเดียวกันแทนเพื่อให้เปลี่ยนสีหน้าได้
		build(look); s.ready = true; if s.skip then finish(); return end
		local c = me.Character; local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid"); assert(r and h, "ไม่มีตัวละคร")
		X.wake = CF(r.Position - V3(0, h.HipHeight + r.Size.Y / 2, 0)) * r.CFrame.Rotation
	end)
	if now ~= s then return end
	if not ok then warn("ฉากเปิดเรื่อง: " .. tostring(err)); if not blur then blur, colour, focus = Instance.new("BlurEffect"), Instance.new("ColorCorrectionEffect"), Instance.new("DepthOfFieldEffect") end; finish(); return end
	title.TextTransparency = 1
	Run:BindToRenderStep("Intro", Enum.RenderPriority.Camera.Value + 7, function(dt)
		local good, why = pcall(step, dt); if not good then warn("ฉากเปิดเรื่อง: " .. tostring(why)); finish() end -- พลาดตรงไหนก็เข้าเกมได้เสมอ
	end)
end
skip.Activated:Connect(function() if now then if now.ready then finish() else now.skip = true end end end) -- กดระหว่างโหลด = ข้ามทันทีที่โหลดเสร็จ
RS:WaitForChild("Event").OnClientEvent:Connect(function(kind, look) if kind == "intro" then task.spawn(start, look) end end)
RS:WaitForChild("Request"):FireServer("introReady") -- เครื่องโหลดช้ากว่าคำสั่ง ให้เซิร์ฟเวอร์ส่งมาใหม่
