-- แต่งตัวละคร: หุ่นมาตรฐานของเกม ปรับรูปร่าง แล้วสวมชิ้นส่วนจาก Wardrobe
-- ใช้ได้ทั้งบนเซิร์ฟเวอร์ (ตัวจริง) และฝั่งผู้เล่น (ตัวอย่างในหน้าแต่งตัว)
local W = require(script.Parent.Wardrobe)
local Faces = require(script.Parent:WaitForChild("Faces"))
local L = {}
local V3 = Vector3.new
-- ขนาดของตัวละครมาตรฐาน ใช้เทียบเพื่อยืดชิ้นส่วนตามตัวจริง
local UNIT = { Head = V3(1.2, 1.2, 1.2), UpperTorso = V3(2, 1.6, 1), LowerTorso = V3(2, 0.4, 1), LeftUpperArm = V3(1, 1.17, 1), LeftLowerArm = V3(1, 1.05, 1), LeftUpperLeg = V3(1, 1.22, 1), LeftLowerLeg = V3(1, 1.19, 1) }
UNIT.LeftHand, UNIT.RightHand = V3(1, 0.3, 1), V3(1, 0.3, 1)
for _, n in ipairs({ "UpperArm", "LowerArm", "UpperLeg", "LowerLeg" }) do UNIT["Right" .. n] = UNIT["Left" .. n] end
-- ตัวละครแบบเก่า (R6) มีชิ้นเดียวต่อแขนขา จึงชี้ไปยังตำแหน่งในชิ้นนั้น
local R6 = { UpperTorso = { "Torso", 0.2 }, LowerTorso = { "Torso", -0.8 }, LeftUpperArm = { "Left Arm", 0.42 }, LeftLowerArm = { "Left Arm", -0.5 }, RightUpperArm = { "Right Arm", 0.42 }, RightLowerArm = { "Right Arm", -0.5 }, LeftUpperLeg = { "Left Leg", 0.4 }, LeftLowerLeg = { "Left Leg", -0.5 }, RightUpperLeg = { "Right Leg", 0.4 }, RightLowerLeg = { "Right Leg", -0.5 } }

-- รูปทรงจริงของหุ่นตัวสมส่วน (วัดจากโมเดล) ใช้ให้ผ้าเกาะตามผิว ไม่ลอย
-- front/back = ความนูนของอกและหลัง ไล่จากเอวขึ้นคอ (1 = จุดที่นูนที่สุด)
local SHAPE = { man = {
	front = { 0.85, 0.85, 0.85, 0.85, 0.87, 0.96, 1, 0.99, 0.95, 0.83, 0.68 },
	back = { 0.95, 0.95, 0.95, 0.95, 0.97, 1, 1, 1, 1, 0.98, 0.86 },
	-- แขนกางเฉียง: กลางแขน x/z, ความเอียงต่อความสูง x/z, ความหนา x/z (เทียบกับขนาดชิ้น; x บวก = เข้าหาตัว)
	UpperArm = { -0.02, 0.02, 0.517, -0.284, 0.68, 0.82 }, LowerArm = { 0.063, 0.03, 0.32, 0.378, 0.74, 0.66 },
} }
local function curve(t, y) -- y = -1 (เอว) ถึง 1 (คอ)
	local q = math.clamp((y + 0.98) / 0.196, 0, 9.999); local i = math.floor(q)
	return t[i + 1] + (t[i + 2] - t[i + 1]) * (q - i)
end

local function limb(model, name)
	local p = model:FindFirstChild(name)
	if p and p:IsA("BasePart") then
		if name == "Head" and not p:IsA("MeshPart") then return p, V3(1, 1, 1), CFrame.new() end
		return p, p.Size / UNIT[name], CFrame.new()
	end
	local r = R6[name]
	p = r and model:FindFirstChild(r[1])
	if p then return p, V3(1, 1, 1), CFrame.new(0, r[2], 0), true end
end

local function shade(c, k) local h, s, v = c:ToHSV(); return Color3.fromHSV(h, s, math.clamp(v * k, 0, 1)) end
function L.colors(look)
	local c = {}
	for _, k in ipairs({ "hair", "shirt", "pant", "sash" }) do c[k .. "1"], c[k .. "2"] = Color3.fromHex(look[k .. "C"]), Color3.fromHex(look[k .. "C2"]); c[k .. "dark1"], c[k .. "fold1"] = shade(c[k .. "1"], 0.72), shade(c[k .. "1"], 0.86) end
	c.beard1 = Color3.fromHex(look.beardC or look.hairC); c.beard2 = look.beardC and shade(c.beard1, 1.25) or c.hair2
	c.skin = Color3.fromHex(look.skin)
	c.haircloth, c.hairclothdark = c.hair2, shade(c.hair2, 0.8) -- ผ้าโพกใช้สีรองเต็ม ๆ
	c.hair2 = c.hair1:Lerp(c.hair2, 0.62); if not look.beardC then c.beard2 = c.hair2 end
	c.hairscalp = c.skin:Lerp(c.hair1, 0.4)
	for i, v in ipairs({ 0.22, 0.42, 0.62 }) do c["hairfade" .. i] = c.skin:Lerp(c.hair1, v) end -- ไถข้างไล่ระดับ
	return c
end

-- สร้างชิ้นส่วนของหมวดหนึ่งใส่ลงใน folder
local function builder(model, folder, kind, colors, body)
	local shape = SHAPE[body]
	local k, hubs = {}, {}
	-- สะโพกและขาของแต่ละอวาตาร์สั้นยาวไม่เท่ากัน จึงวัดผ้านุ่งและผ้าคาดเอวจากเป้ากางเกง: ขึ้นบนเทียบกับลำตัว ลงล่างเทียบกับขา
	local function tall(n) local p = model:FindFirstChild(n); return p and p.Size.Y end
	local hip = tall("LowerTorso"); local up = hip and (tall("UpperTorso") + hip) / 2 or 1; local down = hip and ((tall("LeftUpperLeg") or 1.22) + (tall("LeftLowerLeg") or 1.19)) / 2.41 or 1
	local function span(name, s, y, h) -- คืนตำแหน่งกลางและความสูงจริง
		if name ~= "LowerTorso" or not hip then return y * s.Y, h * s.Y end
		local function f(v) return -hip / 2 + (v + 0.2) * (v >= -0.2 and up or down) end
		local a, b = f(y - h / 2), f(y + h / 2)
		return (a + b) / 2, b - a
	end
	-- หัวและแขนขารุ่นใหม่มีกระดูก ถ้าเชื่อมสำเนาเข้ากับตัวจริงตรง ๆ มันจะถูกดูดไปทับของเดิม จึงต้องมีชิ้นคั่นกลาง
	local function hub(host)
		local h = hubs[host]
		if not h then
			h = Instance.new("Part")
			h.Name, h.Size, h.Transparency, h.Anchored, h.CanCollide, h.CanTouch, h.CanQuery, h.Massless, h.CastShadow, h.CFrame = "Hub", V3(0.05, 0.05, 0.05), 1, false, false, false, false, true, false, host.CFrame
			local w = Instance.new("Weld"); w.Part0, w.Part1, w.Parent = host, h, h
			h.Parent = folder; hubs[host] = h
		end
		return h
	end
	local function finish(p, host, cf, tone, shell)
		p.Name, p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.Massless = "Look", false, false, false, false, true
		if typeof(tone) == "Color3" then p.Color = tone
		else
			local key = tone == "skin" and "skin" or kind .. tostring(tone)
			p.Color = colors[key]; if kind ~= "armor" then p:SetAttribute("Tone", key) end
			local m = colors.metal and colors.metal[tone]; if m then p.Material, p.Reflectance = Enum.Material[m[1]], m[2] end
		end
		p.CFrame = host.CFrame * cf
		if shell then local w = Instance.new("WeldConstraint"); w.Part0, w.Part1, w.Parent = hub(host), p, p
		else local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = host, p, cf, p end
		p.Parent = folder
		return p
	end
	local function make(form, host, size, cf, tone)
		local p = Instance.new("Part")
		p.TopSurface, p.BottomSurface, p.Material = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth, Enum.Material.SmoothPlastic
		p.Size = V3(math.max(size.X, 0.05), math.max(size.Y, 0.05), math.max(size.Z, 0.05))
		if form == "E" then local m = Instance.new("SpecialMesh"); m.MeshType = Enum.MeshType.Sphere; m.Parent = p
		elseif form == "C" then p.Shape = Enum.PartType.Cylinder
		elseif form == "W" then p.Shape = Enum.PartType.Wedge end
		if kind == "hair" or kind == "beard" then p.Reflectance = 0.02 end
		return finish(p, host, cf, tone)
	end
	local function prim(form)
		return function(name, x, y, z, sx, sy, sz, rx, ry, rz, tone)
			local host, s, off = limb(model, name)
			if not host then return end
			local chest = shape and name == "UpperTorso"
			-- ผ้าเฉียงต้องเฉียงตามอกกว้างแคบ
			if form == "B" and name == "UpperTorso" and rx == 0 and ry == 0 and math.abs(rz) > 15 then local a = math.rad(rz); rz = math.deg(math.atan2(math.sin(a) * s.X, math.cos(a) * s.Y)) end
			local rot = CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))
			local cy, tallness = span(name, s, y, sy)
			s = V3(s.X, tallness / sy, s.Z)
			-- ยืดตามแกนของตัวละคร แม้ชิ้นส่วนจะหมุนอยู่
			local function along(v) v = rot:VectorToWorldSpace(v); return (v * s).Magnitude end
			local size = V3(sx * along(V3(1, 0, 0)), sy * along(V3(0, 1, 0)), sz * along(V3(0, 0, 1)))
			local pos = V3(x * s.X, cy, z * s.Z)
			if chest and math.abs(z) > 0.4 and sz < 0.5 then
				-- ของที่แปะบนอกหรือหลัง: วางตามความโค้ง ชิ้นยาวแบ่งเป็นท่อน
				local t, h = z < 0 and shape.front or shape.back, host.Size.Y / 2
				local rise0 = math.abs(rot.YVector.Y) * size.Y
				local function depth(v) return pos.Z * curve(t, v / h) end
				if form == "B" and math.abs(rz) > 15 and rise0 > 1 then -- ผ้าเฉียงพาดอก: ผืนเดียวเรียบ หนาเข้าหาตัวให้ชิดผิว
					local face, thick = pos.Z * 0.88, math.max(size.Z, 0.24)
					local c = pos + rot.YVector * size.Y * 0.06 -- ปลายล่างซ่อนหลังผ้าคาดเอว
					return make(form, host, V3(size.X, size.Y * 0.88, thick), off * CFrame.new(c.X, c.Y, face - math.sign(face) * (thick - size.Z) / 2) * rot, tone)
				end
				local dir = rot.YVector; local rise = math.abs(dir.Y) * size.Y
				local n = form == "B" and rx == 0 and ry == 0 and math.max(1, math.ceil(rise / 0.32)) or 1
				local last
				for i = 1, n do
					local c = pos + dir * size.Y * ((i - 0.5) / n - 0.5); c = V3(c.X, c.Y, depth(c.Y))
					local lean = CFrame.Angles(math.atan((depth(c.Y + 0.1) - depth(c.Y - 0.1)) / 0.2), 0, 0)
					last = make(form, host, V3(size.X, size.Y / n + (n > 1 and 0.05 or 0), size.Z), off * CFrame.new(c) * lean * rot, tone)
				end
				return last
			elseif chest and z == 0 and sz > 1 and y > 0.6 then -- ผ้าพาดข้ามบ่า
				local v = pos.Y / (host.Size.Y / 2); local f, b = curve(shape.front, v), curve(shape.back, v)
				size, pos = V3(size.X, size.Y, size.Z * (f + b) / 2), V3(pos.X, pos.Y - 0.03, (b - f) / 2 * host.Size.Z / 2)
			end
			return make(form, host, size, off * CFrame.new(pos) * rot, tone)
		end
	end
	-- ปลอกรัดแขนของหุ่นแขนกาง: ทรงกระบอกเอียงตามแนวแขน
	local function cuff(name, y, h, gx, gz, tone)
		local arm = shape[name:sub(name:sub(1, 4) == "Left" and 5 or 6)]
		if not arm then return end
		local host, s, off = limb(model, name); local q, side = host.Size / 2, name:sub(1, 4) == "Left" and 1 or -1
		local v = math.clamp(y * s.Y / q.Y * 0.74, -0.68, 0.62)
		local axis = V3(arm[3] * q.X * side / q.Y, 1, arm[4] * q.Z / q.Y).Unit
		local right = axis:Cross(V3(0, 0, 1)).Unit
		local c = V3((arm[1] + arm[3] * v) * q.X * side, v * q.Y, (arm[2] + arm[4] * v) * q.Z)
		local wide = (host.Size.Z * arm[6] * gz + host.Size.X * arm[5] * gx) / 2 * 1.04
		return make("C", host, V3(h * s.Y * 0.85, wide, wide), off * CFrame.fromMatrix(c, axis, right:Cross(axis).Unit, right), tone) or true
	end
	k.E, k.B, k.C, k.W = prim("E"), prim("B"), prim("C"), prim("W")
	-- ผมทั้งทรงเป็นโมเดลเดียว: สีชิ้น = โคนผม ลายโปร่งข้างใน (Tip) = ปลายผม
	function k.mesh(id, at)
		local host, s, off = limb(model, "Head"); local src = game:GetService("ReplicatedStorage"):WaitForChild("Assets"):WaitForChild("Hair"):FindFirstChild(id)
		if not (host and src) then return end
		local p = src:Clone(); p.Size = p.Size * s; p.Material = Enum.Material.SmoothPlastic; p.Tip.Color = colors[kind .. "2"]
		return finish(p, host, off * CFrame.new(at[1] * s.X, at[2] * s.Y, at[3] * s.Z) * CFrame.Angles(0, math.pi, 0), 1) -- ตอนนำเข้า Studio หมุนโมเดลกลับหลัง
	end
	-- ชิ้นจาก FoeArt: { ส่วน, ทรง, x, y, z, ขนาด 3 ค่า, มุม 3 ค่า, สี, เรืองแสง } วางตรงตามแบบ ไม่ปรับตามความโค้งของอก
	function k.raw(r)
		local host, s, off = limb(model, r[1]); if not host then return end
		local rot = CFrame.Angles(math.rad(r[9]), math.rad(r[10]), math.rad(r[11]))
		local function along(v) return (rot:VectorToWorldSpace(v) * s).Magnitude end
		local p = make(r[2], host, V3(r[6] * along(V3(1, 0, 0)), r[7] * along(V3(0, 1, 0)), r[8] * along(V3(0, 0, 1))), off * CFrame.new(r[3] * s.X, r[4] * s.Y, r[5] * s.Z) * rot, Color3.fromHex(r[12]))
		if r[13] then p.Material = Enum.Material.Neon end
		return p
	end
	-- เปลือก: ใช้รูปทรงเดียวกับร่างกายส่วนนั้นแล้วขยายออก จึงพอดีกับอวาตาร์ทุกแบบ
	function k.shell(name, grow, tone, at, band)
		local host, s, off, old = limb(model, name)
		if not host then return end
		local cy
		if shape and name:find("Arm") and (band or grow[2] < 0.85) then
			if band then return cuff(name, band[1], band[2], grow[1], grow[3], tone) end
			return cuff(name, at and at[2] or 0, UNIT[name].Y * grow[2], grow[1], grow[3], tone)
		end
		if band then local c, h = span(name, s, band[1], band[2]); cy = c; grow = { grow[1], h / (old and UNIT[name].Y or host.Size.Y), grow[3] } end
		local p
		if old then p = Instance.new("Part"); p.Size = UNIT[name] * V3(grow[1], grow[2], grow[3])
		else
			p = host:Clone()
			for _, c in ipairs(p:GetChildren()) do if not c:IsA("SpecialMesh") then c:Destroy() end end
			local m = p:FindFirstChildOfClass("SpecialMesh")
			if m then m.Scale = m.Scale * V3(grow[1], grow[2], grow[3]); m.TextureId = "" else p.Size = host.Size * V3(grow[1], grow[2], grow[3]) end
			if p:IsA("MeshPart") then p.TextureID = "" end
			for a in pairs(p:GetAttributes()) do p:SetAttribute(a, nil) end
		end
		p.Material, p.Transparency, p.Reflectance = Enum.Material.SmoothPlastic, 0, 0
		at = at or { 0, 0, 0 }
		return finish(p, host, off * CFrame.new(at[1] * s.X, cy or at[2] * s.Y, at[3] * s.Z) * CFrame.Angles(0, 0, math.rad(band and band[3] or 0)), tone, true)
	end
	-- แถบรัดรอบแขน ขา หรือเอว: สูง h ที่ระดับ y โค้งตามรูปร่างจริง
	function k.band(name, y, h, gx, gz, tone, tilt) return k.shell(name, { gx, 1, gz }, tone, nil, { y, h, tilt }) end
	return k
end

---------------- ตัวละครมาตรฐานของเกม ----------------
-- ทุกคนใช้หุ่นแบบเดียวกัน (เลือกได้จาก W.bodies) ไม่ใช้อวาตาร์ส่วนตัว ชุดจึงพอดีเสมอ
function L.desc(look)
	local d, c = Instance.new("HumanoidDescription"), Color3.fromHex(look.skin)
	for _, n in ipairs({ "HeadColor", "TorsoColor", "LeftArmColor", "RightArmColor", "LeftLegColor", "RightLegColor" }) do d[n] = c end
	for k, v in pairs(W.byId.body[look.body][3]) do d[k] = v end
	d.HeightScale, d.WidthScale, d.DepthScale, d.HeadScale, d.BodyTypeScale, d.ProportionScale = 1, 1, 1, 1, 0, 0
	return d
end
-- ปรับความสูงและรูปร่าง
function L.scale(model, look)
	local hum = model:FindFirstChildOfClass("Humanoid")
	for n, v in pairs({ BodyHeightScale = look.h, BodyWidthScale = look.w, BodyDepthScale = look.d or 1 + (look.w - 1) * (look.w > 1 and 1.4 or 1), HeadScale = look.hd }) do local o = hum:FindFirstChild(n); if o then o.Value = v end end
end
-- หัวยิ้มแบบดั้งเดิม ซ้อนแทนหัวรุ่นใหม่ที่หน้าเฉย
local function face(model, f, colors, look)
	local h = model:FindFirstChild("Head")
	if not h or not h:IsA("MeshPart") then return end
	h.Transparency = 1
	local p = Instance.new("Part")
	p.Name, p.Size, p.Color, p.Material = "Face", V3(2, 1, 1) * (h.Size.Y / 1.2), colors.skin, Enum.Material.SmoothPlastic
	p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.Massless, p.CFrame = false, false, false, false, true, h.CFrame
	p:SetAttribute("Tone", "skin")
	local m = Instance.new("SpecialMesh"); m.MeshType, m.Scale, m.Parent = Enum.MeshType.Head, V3(1.25, 1.25, 1.25), p
	if look.eye and look.eye ~= "classic" then Faces.put(p, look) -- หน้าที่เลือกเอง
	else local d = Instance.new("Decal"); d.Name, d.Texture, d.Face, d.Parent = "Smile", "rbxasset://textures/face.png", Enum.NormalId.Front, p end
	local w = Instance.new("Weld"); w.Part0, w.Part1, w.Parent = h, p, p
	p.Parent = f
end
-- armor = ชุดพิเศษจาก Armors.lua ใส่ทับแทนเสื้อ ผ้านุ่ง ผ้าคาด และเครื่องประดับ
function L.wear(model, look, kinds, armor)
	local old = model:FindFirstChild("LookParts")
	if old then old:Destroy() end
	local f = Instance.new("Folder"); f.Name = "LookParts"
	local colors = L.colors(look)
	face(model, f, colors, look)
	local suit = armor and require(script.Parent.Armors)[armor]
	if suit then
		local own = {}; for n, hex in pairs(suit.colors) do own["armor" .. n] = Color3.fromHex(hex) end
		own.skin, own.metal = colors.skin, suit.metal
		suit.make(builder(model, f, "armor", own, look.body))
	end
	for _, kind in ipairs(kinds or W.kinds) do if not (suit and (kind == "shirt" or kind == "pant" or kind == "sash" or kind == "acc" or kind == "hair" and suit.helmet)) then
		for _, id in ipairs(kind == "acc" and look.acc or { look[kind] }) do local v = W.byId[kind][id]; if v then v[3](builder(model, f, kind, colors, look.body)) end end
	end end
	f.Parent = model
	return f
end
-- เพิ่มชิ้นส่วนเฉพาะตัวทับชุดเดิม (สีส่งเป็น Color3 หรือ "skin")
function L.extra(model, look, fn) fn(builder(model, model.LookParts, "armor", { skin = Color3.fromHex(look.skin) }, look.body)) end
function L.recolor(model, look)
	local c = L.colors(look)
	for _, p in ipairs(model:GetDescendants()) do local t = p:IsA("BasePart") and p:GetAttribute("Tone"); if t then p.Color = c[t]; local tip = p:FindFirstChild("Tip"); if tip then tip.Color = c.hair2 end end end
	local p = model:FindFirstChild("LookParts"); p = p and p:FindFirstChild("Face"); if p and Faces.custom(p) then Faces.paint(p, look) end
end
function L.skin(model, look)
	local c = Color3.fromHex(look.skin)
	for _, p in ipairs(model:GetChildren()) do if p:IsA("BasePart") then p.Color = c end end
	local b = model:FindFirstChildOfClass("BodyColors")
	if b then for _, n in ipairs({ "HeadColor3", "TorsoColor3", "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3" }) do b[n] = c end end
end
-- แต่งครบทั้งตัว (ตัวละครต้องเป็นหุ่นจาก L.desc แล้ว)
function L.apply(model, look, keepScale, armor)
	L.skin(model, look)
	if not keepScale then L.scale(model, look) end
	L.wear(model, look, nil, armor)
end
return L
