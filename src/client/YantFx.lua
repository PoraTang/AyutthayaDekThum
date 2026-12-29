-- ชุดภาพของยันต์: อ่านลายละเอียด วงยันต์เรืองแสงบนพื้น ร่างแสง ลำแสง คลื่น ละออง และริ้วแสง (ใช้โดย Yantra.client.lua)
local RS = game:GetService("ReplicatedStorage")
local Run = game:GetService("RunService")
local Tween = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local Assets = game:GetService("AssetService")
local L = require(RS:WaitForChild("Shared"):WaitForChild("Yantra"))
local U = require(script.Parent:WaitForChild("UI"))
local Fx = require(script.Parent:WaitForChild("Fx"))
local V3, V2, C, WHITE, BLACK = Vector3.new, Vector2.new, Color3.fromRGB, Color3.new(1, 1, 1), Color3.new(0, 0, 0)
local CF, ANG, rad, pi = CFrame.new, CFrame.Angles, math.rad, math.pi
local MID, FULL, HALF = V2(0.5, 0.5), UDim2.fromScale(1, 1), UDim2.fromScale(0.5, 0.5)
local OUT, IN, SINE, BACK = Enum.EasingDirection.Out, Enum.EasingDirection.In, Enum.EasingStyle.Sine, Enum.EasingStyle.Back
local LOW = U.touch -- เครื่องมือถือใช้ละอองน้อยลง
local M = { made = {}, failed = false }

---------------- อ่านลาย 512x512 ----------------
local BIG, SMALL, PER = 512, 256, 4
local RINGS = { ring_white = 31, ring_dark = 32 }
local function slot(id) if RINGS[id] then return RINGS[id] end; local y = L.list[id]; return y.n + (y.path == "dark" and 15 or 0) end
local function raw(id)
	local n = slot(id) - 1; local s = require(script.Parent:WaitForChild("YantArt" .. (n // PER + 1)))[n % PER + 1]
	local E = game:GetService("EncodingService")
	return E:DecompressBuffer(E:Base64Decode(buffer.fromstring(s)), Enum.CompressionAlgorithm.Zstd)
end
local function image(N, b) local im = Assets:CreateEditableImage({ Size = V2(N, N) }); im:WritePixelsBuffer(V2(), V2(N, N), b); return im end
local STEP = {}; for i = 0, 7 do STEP[i] = math.floor(i * 255 / 7 + 0.5) end
local function fine(id)
	local s, b = raw(id), buffer.create(BIG * BIG * 4); buffer.fill(b, 0, 255)
	local r8, w8, r32 = buffer.readu8, buffer.writeu8, buffer.readu32
	for i = 0, buffer.len(s) - 1 do local v, o = r8(s, i), i * 8; w8(b, o + 3, STEP[v // 16]); w8(b, o + 7, STEP[v % 16]) end
	return image(BIG, b)
end
local function coarse(id) -- ย่อครึ่งหนึ่งสำหรับปุ่มและหน้าต่าง
	local s, b, r8, w8 = raw(id), buffer.create(SMALL * SMALL * 4), buffer.readu8, buffer.writeu8; buffer.fill(b, 0, 255)
	for y = 0, SMALL - 1 do for x = 0, SMALL - 1 do local p, q = r8(s, y * 512 + x), r8(s, y * 512 + 256 + x); w8(b, (y * SMALL + x) * 4 + 3, math.min(255, (p // 16 + p % 16 + q // 16 + q % 16) * 10)) end end
	return image(SMALL, b)
end
local function try(fn, ...) local ok, r = pcall(fn, ...); if ok then return r end; if not M.failed then M.failed = true; warn("วาดลายยันต์ในเกมไม่ได้ ใช้ไอคอนแทน: " .. tostring(r)) end; return nil end
function M.art(id) if not M.made[id] and not M.failed then M.made[id] = try(coarse, id) end; return M.made[id] end
-- ลายเต็มความละเอียด เก็บไว้ไม่เกิน 6 รูป ถ้าไม่มีที่ว่างใช้รูปย่อ
local big = {}
local function sharp(id, hold)
	local now = os.clock(); local x = big[id]
	if x then x.till = math.max(x.till, now + hold); return x.im end
	local n, old = 0, nil; for k, v in pairs(big) do n = n + 1; if v.till < now and (not old or v.till < big[old].till) then old = k end end
	if n >= (LOW and 4 or 6) then if not old then return M.art(id) end; big[old].im:Destroy(); big[old] = nil end
	local ok, im = pcall(fine, id); if not ok then return M.art(id) end
	big[id] = { im = im, till = now + hold }; return im
end

---------------- ภาพแสงที่คำนวณเอง ----------------
local soft = {}
local SHAPE = {
	glow = function(r) return math.max(0, 1 - r) ^ 2 end,
	shade = function(r) return math.clamp((1 - r) / 0.3, 0, 1) end,
	wave = function(r) return r > 0.985 and 0 or r > 0.93 and (0.985 - r) / 0.055 or math.max(0, (r - 0.45) / 0.48) ^ 3 * 0.75 end,
	rays = function(r, a) local k = math.max(0, math.sin(a * 9 + 0.6)) ^ 3 * 0.7 + math.max(0, math.sin(a * 5 - 1)) ^ 5 * 0.6 + math.max(0, math.sin(a * 16)) ^ 6 * 0.35; return math.min(1, k) * math.max(0, 1 - r) ^ 1.3 * math.min(1, r * 6) end,
}
local function tex(name)
	if soft[name] == nil then
		local ok, im = pcall(function()
			local N, b, f = 192, buffer.create(192 * 192 * 4), SHAPE[name]; buffer.fill(b, 0, 255)
			for y = 0, N - 1 do for x = 0, N - 1 do local u, v = (x + 0.5) / N * 2 - 1, (y + 0.5) / N * 2 - 1; buffer.writeu8(b, (y * N + x) * 4 + 3, math.clamp(math.floor(f(math.sqrt(u * u + v * v), math.atan2(v, u)) * 255), 0, 255)) end end
			return image(N, b)
		end); soft[name] = ok and im or false
	end
	return soft[name]
end
local function lay(parent, im, size, color, tr, z)
	local l = U.new("ImageLabel", { BackgroundTransparency = 1, AnchorPoint = MID, Position = HALF, Size = UDim2.fromScale(size, size), ImageColor3 = color, ImageTransparency = tr, ZIndex = z or 1 }, nil)
	if type(im) == "number" then l.Image = "rbxassetid://" .. im elseif im then l.ImageContent = Content.fromObject(im) else l.Visible = false end
	l.Parent = parent; return l
end
local function yant(id, t) local y = L.list[id]; if y and y.image ~= 0 then return y.image end; return sharp(id, t) end
local function go(o, t, p, style, dir) local w = Tween:Create(o, TweenInfo.new(t, style or SINE, dir or OUT), p); w:Play(); return w end
-- เส้นแสงกวาดเขียนลายจากบนลงล่าง หัวเส้นขาวสว่าง
local function write(l, t)
	local g = Instance.new("UIGradient"); g.Rotation = 90
	g.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.46, 0), NumberSequenceKeypoint.new(0.54, 1), NumberSequenceKeypoint.new(1, 1) })
	g.Offset = V2(0, -0.6); g.Parent = l; go(g, t, { Offset = V2(0, 0.6) }, Enum.EasingStyle.Quad); task.delay(t + 0.05, function() g:Destroy() end)
end
local function tint(c, k) return c:Lerp(WHITE, k) end

---------------- วงยันต์บนพื้น ----------------
function M.seal(at, r, id, color, t)
	local dark = L.list[id].path == "dark"; local look = workspace.CurrentCamera.CFrame.LookVector * V3(1, 0, 1); if look.Magnitude < 0.05 then look = V3(0, 0, -1) end
	local here = at + V3(0, 0.4, 0)
	local p = Fx.part(V3(r * 2, 0.05, r * 2), CFrame.lookAt(here, here - look) * ANG(0, pi / 2, 0), color, 1)
	local px = LOW and 640 or 1024
	local sg = U.new("SurfaceGui", { Face = Enum.NormalId.Top, SizingMode = Enum.SurfaceGuiSizingMode.FixedSize, CanvasSize = V2(px, px), LightInfluence = 0, Brightness = 1.5, MaxDistance = 260 }, p)
	local ground = lay(sg, tex("shade"), 1.02, color:Lerp(BLACK, 0.9), 1, 1); local glow = lay(sg, tex("glow"), 1.1, color, 1, 2)
	local ring = lay(sg, sharp(dark and "ring_dark" or "ring_white", t + 1), 0.3, color, 0, 3)
	local a = yant(id, t + 1); local halo, line = lay(sg, a, 0.745, color, 0.45, 4), lay(sg, a, 0.73, tint(color, 0.45), 0, 5)
	go(ground, 0.3, { ImageTransparency = 0.35 }); go(glow, 0.3, { ImageTransparency = 0.45 }); go(ring, 0.45, { Size = FULL }, BACK); go(ring, t + 0.5, { Rotation = (dark and -1 or 1) * (40 + 26 * t) }, Enum.EasingStyle.Linear)
	line.ImageColor3 = WHITE; go(line, 0.9, { ImageColor3 = tint(color, 0.3) }); write(line, 0.55); write(halo, 0.6)
	if t > 1.2 then task.delay(0.7, function() if glow.Parent then Tween:Create(glow, TweenInfo.new(0.55, SINE, Enum.EasingDirection.InOut, math.max(0, math.floor((t - 0.9) / 1.1)), true), { ImageTransparency = 0.1 }):Play() end end) end
	task.delay(t, function()
		for _, l in ipairs({ ground, glow }) do go(l, 0.45, { ImageTransparency = 1 }) end
		go(line, 0.45, { ImageTransparency = 1, Size = UDim2.fromScale(0.8, 0.8), ImageColor3 = WHITE }); go(halo, 0.45, { ImageTransparency = 1, Size = UDim2.fromScale(0.95, 0.95) }); go(ring, 0.45, { ImageTransparency = 1, Size = UDim2.fromScale(0.7, 0.7) }, Enum.EasingStyle.Quad, IN)
	end)
	Debris:AddItem(p, t + 0.5)
end

---------------- ร่างแสงลอย ----------------
function M.spirit(at, size, id, color, t, rise, gui)
	local a = Instance.new("Attachment"); a.WorldPosition = at; a.Parent = workspace.Terrain; Debris:AddItem(a, t + 0.6)
	local bb = U.new("BillboardGui", { Size = UDim2.fromScale(size * 1.5, size * 1.5), LightInfluence = 0, Brightness = 1.25, Adornee = a, MaxDistance = 260 }, gui)
	local shade = lay(bb, tex("glow"), 0.95, color:Lerp(BLACK, 0.92), 1, 1); local rays = lay(bb, tex("rays"), 0.4, color, 0.35, 2); local glow = lay(bb, tex("glow"), 0.9, color, 1, 3)
	local im = yant(id, t + 1); local halo, line = lay(bb, im, 0.63, color, 0.5, 4), lay(bb, im, 0.61, WHITE, 0, 5)
	go(shade, 0.25, { ImageTransparency = 0.15 }); go(rays, 0.45, { Size = FULL }, BACK); go(rays, t + 0.4, { Rotation = 50 }, Enum.EasingStyle.Linear); go(glow, 0.25, { ImageTransparency = 0.5 })
	go(line, 0.7, { ImageColor3 = tint(color, 0.22) }); write(line, 0.35); write(halo, 0.4)
	go(a, t, { WorldPosition = at + V3(0, rise or 3, 0) }, Enum.EasingStyle.Quad)
	task.delay(math.max(0.3, t - 0.35), function() for _, l in ipairs({ shade, rays, glow }) do go(l, 0.35, { ImageTransparency = 1 }) end; go(line, 0.35, { ImageTransparency = 1, Size = UDim2.fromScale(0.74, 0.74) }); go(halo, 0.35, { ImageTransparency = 1, Size = UDim2.fromScale(0.9, 0.9) }) end)
	Debris:AddItem(bb, t + 0.6)
end
-- ดวงแสงนุ่มกลางอากาศ
function M.orb(at, size, color, t, gui, rays)
	local a = Instance.new("Attachment"); a.WorldPosition = at; a.Parent = workspace.Terrain; Debris:AddItem(a, t + 0.5)
	local bb = U.new("BillboardGui", { Size = UDim2.fromScale(size, size), LightInfluence = 0, Brightness = 2, Adornee = a, MaxDistance = 260 }, gui)
	local l = lay(bb, tex("glow"), 0.2, color, 0.05, 1); go(l, 0.35, { Size = FULL }, BACK)
	local k = rays and lay(bb, tex("rays"), 0.2, tint(color, 0.4), 0.1, 2); if k then go(k, 0.5, { Size = FULL }, BACK); go(k, t + 0.4, { Rotation = 60 }, Enum.EasingStyle.Linear) end
	task.delay(t, function() go(l, 0.4, { ImageTransparency = 1 }); if k then go(k, 0.4, { ImageTransparency = 1 }) end end); Debris:AddItem(bb, t + 0.5)
end

---------------- คลื่นบนพื้น ----------------
function M.wave(at, r, color, t)
	t = (t or 0.35) * 1.25; local im = tex("wave"); if not im then return Fx.ring(at, r, color, t) end
	local p = Fx.part(V3(2, 0.05, 2), CF(at + V3(0, 0.55, 0)), color, 1); local sg = U.new("SurfaceGui", { Face = Enum.NormalId.Top, SizingMode = Enum.SurfaceGuiSizingMode.FixedSize, CanvasSize = V2(256, 256), LightInfluence = 0, Brightness = 2 }, p)
	local l = lay(sg, im, 1, tint(color, 0.25), 0, 1); go(p, t, { Size = V3(r * 2, 0.05, r * 2) }, Enum.EasingStyle.Quart); go(l, t, { ImageTransparency = 1 }, Enum.EasingStyle.Quad, IN); Debris:AddItem(p, t + 0.05)
end

---------------- ลำแสงตั้ง ขอบนุ่ม จางขึ้นบน ----------------
local FADE = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.72), NumberSequenceKeypoint.new(0.15, 0.78), NumberSequenceKeypoint.new(0.6, 0.91), NumberSequenceKeypoint.new(1, 1) })
function M.pillar(at, w, color, t, h, layers)
	h = h or 34; local a, b = Instance.new("Attachment"), Instance.new("Attachment"); a.WorldPosition, b.WorldPosition = at, at + V3(0, h * 0.2, 0); a.Parent, b.Parent = workspace.Terrain, workspace.Terrain
	local n = layers or 5
	for i = 1, n do
		local k = i == n and 0.14 or 1 - (i - 1) / n * 0.75
		local e = U.new("Beam", { Attachment0 = a, Attachment1 = b, FaceCamera = true, LightEmission = 0.45, LightInfluence = 0, Segments = 12, CurveSize0 = 0, CurveSize1 = 0, Brightness = 1.2, Transparency = FADE, Color = ColorSequence.new(tint(color, i == n and 0.7 or (i - 1) / n * 0.2)), Width0 = 0, Width1 = 0, ZOffset = i * 0.02 }, a)
		go(e, 0.25 + i * 0.03, { Width0 = w * k, Width1 = w * k * 0.8 }, BACK); task.delay(t, function() go(e, 0.4, { Width0 = 0, Width1 = 0 }, Enum.EasingStyle.Quad, IN) end)
	end
	go(b, 0.3, { WorldPosition = at + V3(0, h, 0) }, Enum.EasingStyle.Quart); Debris:AddItem(a, t + 0.45); Debris:AddItem(b, t + 0.45)
end

---------------- ละอองและริ้วแสง ----------------
local function mist(at, r, color, t, o)
	local p = Fx.part(V3(r * 2, o.h or 1, r * 2), CF(at + V3(0, (o.h or 1) / 2, 0)), color, 1)
	local e = Instance.new("ParticleEmitter"); e.Texture = "rbxasset://textures/particles/" .. (o.tex or "sparkles_main") .. ".dds"; e.Shape, e.ShapeStyle = Enum.ParticleEmitterShape.Cylinder, o.edge and Enum.ParticleEmitterShapeStyle.Surface or Enum.ParticleEmitterShapeStyle.Volume
	e.ShapeInOut = o.inward and Enum.ParticleEmitterShapeInOut.Inward or Enum.ParticleEmitterShapeInOut.Outward
	e.Lifetime, e.Speed, e.Rate, e.Acceleration, e.Drag = NumberRange.new(o.life * 0.6, o.life), NumberRange.new(o.speed * 0.6, o.speed), o.rate * (LOW and 0.5 or 1), V3(0, o.up or 0, 0), o.drag or 0
	e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.25, o.size), NumberSequenceKeypoint.new(1, o.size2 or 0) }); e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.2, o.tr or 0), NumberSequenceKeypoint.new(1, 1) })
	e.Color, e.LightEmission, e.LightInfluence, e.Rotation, e.RotSpeed = ColorSequence.new(tint(color, 0.5), color), o.glow or 1, 0, NumberRange.new(0, 360), NumberRange.new(-90, 90); e.Parent = p
	task.delay(t, function() e.Enabled = false end); Debris:AddItem(p, t + o.life + 0.1)
end
function M.embers(at, r, color, t, rate) mist(at, r, color, t, { rate = rate or 40, life = 1.5, speed = 1, up = 7, size = 0.55 }) end
function M.gather(at, r, color, t) mist(at, r, color, t, { rate = 90, life = 0.45, speed = r * 2.2, size = 0.8, inward = true, edge = true, h = 5 }) end
function M.smoke(at, r, color, t, rate) mist(at, r, color, t, { rate = rate or 26, life = 1.4, speed = 2, up = 2, size = 3.4, size2 = 5, tex = "smoke_main", tr = 0.55, glow = 0 }) end
function M.trail(p, w, color, life)
	local a, b = Instance.new("Attachment"), Instance.new("Attachment"); a.Position, b.Position = V3(0, w / 2, 0), V3(0, -w / 2, 0); a.Parent, b.Parent = p, p
	return U.new("Trail", { Attachment0 = a, Attachment1 = b, FaceCamera = true, Lifetime = life or 0.4, LightEmission = 0.6, LightInfluence = 0, Brightness = 1.2, MinLength = 0.05, Color = ColorSequence.new(tint(color, 0.3), color), Transparency = NumberSequence.new(0.2, 1), WidthScale = NumberSequence.new(1, 0) }, p)
end
-- ริ้วแสงพันเกลียวขึ้นรอบตัว: root = ชิ้นส่วนที่ตาม หรือจุดบนพื้น
function M.swirl(root, r, color, t, h, n)
	n = n or 3; local ps = {}; for i = 1, n do local p = Fx.part(V3(0.1, 0.1, 0.1), CF(0, -500, 0), color, 1); ps[i] = p end
	local t0, on = os.clock(), false; local conn
	conn = Run.Heartbeat:Connect(function()
		local u = (os.clock() - t0) / t; local base = typeof(root) == "Vector3" and root or (root.Parent and root.Position - V3(0, 2.9, 0))
		if u >= 1 or not base then conn:Disconnect(); for _, p in ipairs(ps) do Debris:AddItem(p, 0.6) end; return end
		for i, p in ipairs(ps) do if p.Parent then local a = i * 2 * pi / n + u * 9; local k = r * (1 - u * 0.45); p.CFrame = CF(base + V3(math.cos(a) * k, 0.3 + (h or 9) * u * u, math.sin(a) * k)) end end
		if not on then on = true; for _, p in ipairs(ps) do M.trail(p, 0.55, color, 0.45) end end
	end)
end
function M.flash(at, color, range, t)
	local a = Instance.new("Attachment"); a.WorldPosition = at + V3(0, 3, 0); a.Parent = workspace.Terrain
	local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Shadows = color, math.min(60, range), 0, false; l.Parent = a
	go(l, 0.12, { Brightness = 5 }); task.delay(0.15, function() go(l, t, { Brightness = 0 }) end); Debris:AddItem(a, t + 0.3)
end
-- เตรียมภาพของลายที่สวมไว้ก่อน จะได้ไม่สะดุดตอนร่ายครั้งแรก
function M.warm(id) if id then for _, n in ipairs({ "glow", "shade", "wave", "rays" }) do tex(n); task.wait() end; sharp(L.list[id].path == "dark" and "ring_dark" or "ring_white", 0); task.wait(); if L.list[id].image == 0 then sharp(id, 0) end end end
return M
