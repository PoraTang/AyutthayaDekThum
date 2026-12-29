-- หน้าแต่งตัว: บังคับตอนเข้าเกมครั้งแรก และเปิดเองได้จากปุ่ม "แต่งตัว"
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local UIS = game:GetService("UserInputService")
local Run = game:GetService("RunService")
local StarterGui = game:GetService("StarterGui")
local W = require(RS:WaitForChild("Shared"):WaitForChild("Wardrobe"))
local Look = require(RS.Shared:WaitForChild("Look"))
local U = require(script.Parent:WaitForChild("UI"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me, cam = Players.LocalPlayer, workspace.CurrentCamera
local C = Color3.fromRGB
local PANEL = 560
local O = CFrame.new(0, 3000, 0) -- ห้องแต่งตัวอยู่สูงเหนือแผนที่ เห็นเฉพาะผู้เล่นคนนั้น

local gui, root, scaler = U.gui("Dresser", 20)
gui.Enabled = false
local look, saved = W.clean(W.default), nil
local avatar, preview, room, idle
local isOpen, forced, tab, slot, yaw, thumbs, mixing = false, false, "body", 1, 0, {}, false
local refresh

---------------- ห้อง ----------------
local function buildRoom()
	local f = Instance.new("Folder"); f.Name = "DressRoom"
	local function part(x, y, z, sx, sy, sz, color, mat, r, shape)
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery = true, false, false, false
		p.TopSurface, p.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
		if shape then p.Shape = shape end
		p.Size, p.Color, p.Material = Vector3.new(sx, sy, sz), color, mat or Enum.Material.SmoothPlastic
		p.CFrame = O * CFrame.new(x, y, z) * (r or CFrame.new())
		p.Parent = f
		return p
	end
	local UP = CFrame.Angles(0, 0, math.pi / 2)
	local function cyl(x, y, z, d, h, color, mat) return part(x, y, z, h, d, d, color, mat, UP, Enum.PartType.Cylinder) end
	local WOOD, PLANK = Enum.Material.Wood, Enum.Material.WoodPlanks
	local dark, mid, light = C(74, 48, 34), C(122, 82, 56), C(150, 108, 74)
	for i = -9, 9 do part(i * 2, -0.75, 0, 1.94, 0.5, 26, i % 3 == 0 and light or i % 3 == 1 and C(136, 94, 64) or C(142, 100, 70), WOOD) end
	part(0, -1.1, 0, 40, 0.3, 26, dark, WOOD); part(0, 14, 0, 40, 0.5, 26, dark, PLANK)
	-- ฝาปะกนพร้อมช่องหน้าต่าง
	local function wall(x0, x1, y0, y1)
		part((x0 + x1) / 2, (y0 + y1) / 2, 9.2, x1 - x0, y1 - y0, 0.4, mid, WOOD)
		local nx, ny = math.max(1, math.floor((x1 - x0) / 2.6 + 0.5)), math.max(1, math.floor((y1 - y0) / 3 + 0.5))
		for i = 0, nx do part(x0 + (x1 - x0) * i / nx, (y0 + y1) / 2, 8.95, 0.26, y1 - y0, 0.24, dark, WOOD) end
		for j = 0, ny do part((x0 + x1) / 2, y0 + (y1 - y0) * j / ny, 8.93, x1 - x0, 0.26, 0.24, dark, WOOD) end
	end
	wall(-19, -2.4, -0.5, 13.8); wall(-2.4, 14, -0.5, 2.6); wall(-2.4, 14, 11.4, 13.8); wall(14, 19, -0.5, 13.8)
	for _, x in ipairs({ -2.4, 14 }) do part(x, 6.6, 8.6, 0.9, 14.4, 0.9, dark, WOOD) end
	part(5.8, 2.7, 8.5, 16.6, 0.36, 1.1, dark, WOOD)
	-- ท้องฟ้ายามเย็นนอกหน้าต่าง
	local sky = part(6, 14, 70, 150, 80, 1, C(240, 190, 130))
	local sg = Instance.new("SurfaceGui"); sg.Face, sg.LightInfluence, sg.SizingMode, sg.PixelsPerStud, sg.Brightness = Enum.NormalId.Front, 0, Enum.SurfaceGuiSizingMode.PixelsPerStud, 6, 1.1; sg.Parent = sky
	local g = U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(1, 1, 1) }, sg)
	U.new("UIGradient", { Rotation = 90, Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, C(92, 146, 176)), ColorSequenceKeypoint.new(0.4, C(206, 196, 164)), ColorSequenceKeypoint.new(0.62, C(248, 196, 122)), ColorSequenceKeypoint.new(1, C(240, 146, 84)) }) }, g)
	for i, s in ipairs({ { 0.62, 0.6, 190, 0.86 }, { 0.62, 0.6, 120, 0.7 }, { 0.62, 0.6, 62, 0 } }) do U.round(U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(s[1], s[2]), Size = UDim2.fromOffset(s[3], s[3]), BackgroundColor3 = C(255, 240, 200), BackgroundTransparency = s[4], ZIndex = i + 1 }, g), 200) end
	for i = 1, 12 do U.round(U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale((i * 0.37) % 1, 0.18 + (i * 0.23) % 0.42), Size = UDim2.fromOffset(120 + i * 41 % 150, 5 + i % 4 * 3), BackgroundColor3 = C(255, 232, 200), BackgroundTransparency = 0.55, ZIndex = 5 }, g), 20) end
	local far, near = C(176, 112, 78), C(112, 66, 48)
	for _, c in ipairs({ { 26, 1.2 }, { 12, 0.9 }, { -4, 1.05 } }) do
		local x, s = c[1], c[2]
		part(x, 0.5, 60, 9 * s, 5, 4, far); part(x, 3.5 * s, 60, 7 * s, 8 * s, 7 * s, far, nil, nil, Enum.PartType.Ball)
		for i = 0, 7 do cyl(x, 6.6 * s + i * 1.5 * s, 60, (3 - i * 0.36) * s, 1.55 * s, far) end
	end
	for i = 0, 6 do
		local x, s, c = 38 - i * 8.6, 1 + i % 3 * 0.16, i % 2 == 0 and near or C(126, 74, 52)
		part(x, -1, 46 - i % 2 * 3, 6 * s, 5, 3, c)
		for _, d in ipairs({ -1, 1 }) do part(x + d * 1.9 * s, 3.6 * s, 46 - i % 2 * 3, 3.4, 4.6 * s, 3.8 * s, c, nil, CFrame.Angles(0, d * math.pi / 2, 0), Enum.PartType.Wedge) end
	end
	for _, q in ipairs({ { 21, 40, 15 }, { 33, 42, 18 }, { 5, 41, 13 } }) do
		cyl(q[1], q[3] / 2 - 4, q[2], 0.7, q[3] + 6, near)
		for i = 0, 8 do local a = i / 9 * math.pi * 2; part(q[1] + math.cos(a) * 2.6, q[3] - 0.5 + math.sin(a) * 1.3, q[2], 5.6, 0.55, 1.2, C(84, 74, 44), nil, CFrame.Angles(0, 0, a) * CFrame.Angles(0, 0, math.cos(a) > 0 and -0.35 or 0.35)) end
	end
	-- แท่นยืน
	cyl(0, -0.36, 0, 9, 0.36, dark, WOOD); cyl(0, -0.2, 0, 9.06, 0.12, C(214, 164, 74)); cyl(0, -0.1, 0, 7.8, 0.2, C(132, 90, 62), WOOD)
	-- ราวผ้า หีบ และตุ่ม
	for _, x in ipairs({ 13, 6.6 }) do cyl(x, 4, 6.6, 0.3, 9, dark, WOOD) end
	part(9.8, 8.2, 6.6, 7, 0.24, 0.24, dark, WOOD)
	for i, c in ipairs({ C(150, 42, 38), C(40, 74, 112), C(206, 158, 62), C(74, 108, 78), C(118, 66, 110), C(226, 212, 180) }) do part(12.9 - i * 0.98, 5.6 + i % 3 * 0.35, 6.6, 0.84, 5.2 - i % 3 * 0.7, 0.36, c) end
	part(-6.2, 0.7, 6.2, 4.4, 2.4, 2.4, C(112, 70, 46), WOOD); part(-6.2, 1.95, 6.2, 4.6, 0.24, 2.6, C(196, 148, 66))
	for i, c in ipairs({ C(206, 158, 62), C(150, 42, 38), C(230, 218, 188), C(40, 74, 112) }) do part(-6.4 + i % 2 * 0.14, 1.95 + i * 0.32, 6.2, 2.6 - i * 0.14, 0.3, 1.7, c) end
	local function jar(x, z, s) part(x, 1.1 * s - 0.5, z, 2.6 * s, 2.6 * s, 2.6 * s, C(150, 88, 58), nil, nil, Enum.PartType.Ball); cyl(x, 2.35 * s - 0.5, z, 1.3 * s, 0.6 * s, C(136, 78, 52)); cyl(x, 2.65 * s - 0.5, z, 1.7 * s, 0.2 * s, C(160, 98, 66)) end
	jar(5, 6.4, 1.1); jar(3, 6.9, 0.75)
	-- โคมและไฟส่องตัว
	for _, x in ipairs({ 4, -5.5 }) do
		cyl(x, 12.4, 5.5, 0.08, 3, dark); part(x, 10.4, 5.5, 1, 1.3, 1, C(255, 196, 110), Enum.Material.Neon)
		local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Parent = C(255, 210, 166), 20, 0.25, f:GetChildren()[#f:GetChildren()]
	end
	local key = part(-7, 9, -13, 0.2, 0.2, 0.2, C(255, 255, 255)); key.Transparency = 1; key.CFrame = CFrame.lookAt(key.Position, O.Position + Vector3.new(0, 3, 0))
	local s = Instance.new("SpotLight"); s.Face, s.Angle, s.Range, s.Brightness, s.Color, s.Shadows, s.Parent = Enum.NormalId.Front, 70, 40, 0.6, C(255, 246, 234), true, key
	local rim = part(9, 7, 7, 0.2, 0.2, 0.2, C(255, 255, 255)); rim.Transparency = 1; rim.CFrame = CFrame.lookAt(rim.Position, O.Position + Vector3.new(0, 4, 0))
	s = s:Clone(); s.Color, s.Brightness, s.Shadows, s.Range, s.Parent = C(255, 206, 160), 0.45, false, 24, rim
	f.Parent = workspace
	return f
end

---------------- ตัวอย่างตัวละคร ----------------
-- หุ่นเปล่าของแต่ละแบบ โหลดครั้งเดียวแล้วเก็บไว้
local bodies = {}
local function loadAvatar()
	local id = look.body
	local m = bodies[id]
	if not m then
		local ok; ok, m = pcall(Players.CreateHumanoidModelFromDescription, Players, Look.desc(look), Enum.HumanoidRigType.R15)
		if not ok then warn("โหลดหุ่นไม่สำเร็จ: " .. tostring(m)); return bodies.block ~= nil end
		for _, d in ipairs(m:GetDescendants()) do if d:IsA("LuaSourceContainer") then d:Destroy() elseif d:IsA("BasePart") then d.CanCollide, d.CanTouch, d.CanQuery = false, false, false end end
		m.Name = "DressPreview"
		m:FindFirstChildOfClass("Humanoid").DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		-- วางในห้องครู่หนึ่งให้ข้อต่อจัดท่าให้เรียบร้อยก่อนนำไปทำรูปย่อ
		m.HumanoidRootPart.Anchored = true; m:PivotTo(O * CFrame.new(0, 0, 60)); m.Parent = room; task.wait(0.15)
		if not isOpen then m:Destroy(); return false end
		m.Parent = nil
		bodies[id] = m
	end
	avatar = m
	return true
end
local function place()
	local hum, r = preview:FindFirstChildOfClass("Humanoid"), preview:FindFirstChild("HumanoidRootPart")
	local low = hum.RigType == Enum.HumanoidRigType.R6 and 3 or hum.HipHeight + r.Size.Y / 2
	r.CFrame = O * CFrame.new(0, low, 0) * CFrame.Angles(0, yaw, 0)
end
local function buildPreview()
	if preview then preview:Destroy() end
	preview = avatar:Clone()
	preview.HumanoidRootPart.Anchored = true
	preview.Parent = room
	place()
	local hum = preview:FindFirstChildOfClass("Humanoid")
	local a = Instance.new("Animation"); a.AnimationId = hum.RigType == Enum.HumanoidRigType.R15 and "rbxassetid://507766666" or "rbxassetid://180435571"
	local ok, t = pcall(function() return (hum:FindFirstChildOfClass("Animator") or Instance.new("Animator", hum)):LoadAnimation(a) end)
	if ok then idle = t; t.Looped = true; t:Play() end
end
local dirty = false
local function redraw() dirty = true end

---------------- แผงด้านขวา ----------------
-- ลากที่ว่างเพื่อหมุนตัว
local drag = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, Text = "", AutoButtonColor = false }, root)
local shade = U.new("Frame", { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(0, PANEL + 260, 1, 0), BackgroundColor3 = U.bg }, root)
U.new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(1, 0.45) }) }, shade)
local panel = U.panel({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -14, 0, 8), Size = UDim2.new(0, PANEL, 1, -20), BackgroundTransparency = 0.05, Active = true }, root)
local title = U.label({ Position = UDim2.fromOffset(18, 8), Size = UDim2.new(1, -90, 0, 38), FontFace = U.font, TextSize = 28, TextColor3 = U.gold, Text = "" }, panel)
local close
local closeB = U.button({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -14, 0, 10), Size = UDim2.fromOffset(40, 36), Text = "X" }, panel, function() close() end)
local tabsF = U.new("Frame", { Position = UDim2.fromOffset(12, 50), Size = UDim2.new(1, -24, 0, 38), BackgroundTransparency = 1 }, panel)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalFlex = Enum.UIFlexAlignment.SpaceBetween, SortOrder = Enum.SortOrder.LayoutOrder }, tabsF)
U.new("Frame", { Position = UDim2.new(0, 14, 0, 88), Size = UDim2.new(1, -28, 0, 1), BackgroundColor3 = U.gold, BackgroundTransparency = 0.6 }, panel)
local area = U.new("Frame", { Position = UDim2.fromOffset(14, 98), Size = UDim2.new(1, -28, 1, -98 - 226), BackgroundTransparency = 1 }, panel)
local colorF = U.new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 14, 1, -76), Size = UDim2.new(1, -28, 0, 142), BackgroundTransparency = 1 }, panel)
local foot = U.new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 14, 1, -14), Size = UDim2.new(1, -28, 0, 52), BackgroundTransparency = 1 }, panel)

local TABS = {
	{ "body", "รูปร่าง" },
	{ "face", "หน้าตา", { { "สีตา", "eyeC" }, { "สีคิ้ว", "browC" } } },
	{ "hair", "ทรงผม", { { "สีผม", "hairC" }, { "สีไฮไลต์", "hairC2" } } },
	{ "beard", "หนวด", { { "สีหนวด", "beardC" } } },
	{ "shirt", "เสื้อ", { { "สีเสื้อ", "shirtC" }, { "สีขอบ", "shirtC2" } } },
	{ "pant", "ผ้านุ่ง", { { "สีผ้า", "pantC" }, { "สีขอบ", "pantC2" } } },
	{ "sash", "คาดเอว", { { "สีหลัก", "sashC" }, { "สีรอง", "sashC2" } } },
	{ "acc", "เครื่องประดับ" },
}
local info, tabB = {}, {}
for _, t in ipairs(TABS) do info[t[1]] = t end
local function select(id) tab, slot, mixing = id, 1, false; refresh(true) end
for i, t in ipairs(TABS) do
	local b = U.new("TextButton", { Name = t[1], LayoutOrder = i, AutomaticSize = Enum.AutomaticSize.X, Size = UDim2.new(0, 0, 1, 0), BackgroundTransparency = 1, FontFace = U.font, TextSize = 16, TextColor3 = U.dim, Text = t[2] }, tabsF)
	U.new("UIPadding", { PaddingLeft = UDim.new(0, 4), PaddingRight = UDim.new(0, 4) }, b)
	local line = U.round(U.new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 4), BackgroundColor3 = U.gold, Visible = false }, b), 2)
	b.Activated:Connect(function() select(t[1]) end)
	tabB[t[1]] = { b, line }
end

-- แถบเลื่อน: ลากหรือแตะ คืนค่า 0-1
local dragging
UIS.InputChanged:Connect(function(i)
	if not dragging or (i.UserInputType ~= Enum.UserInputType.MouseMovement and i.UserInputType ~= Enum.UserInputType.Touch) then return end
	dragging(i.Position)
end)
UIS.InputEnded:Connect(function(i) if i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch then dragging = nil end end)
local function slider(parent, y, left, right, value, fn, gradient)
	U.label({ Position = UDim2.fromOffset(0, y), Size = UDim2.fromOffset(70, 34), TextSize = 17, FontFace = U.font, Text = left }, parent)
	if right then U.label({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, y), Size = UDim2.fromOffset(60, 34), TextSize = 17, FontFace = U.font, TextXAlignment = Enum.TextXAlignment.Right, Text = right }, parent) end
	local hit = U.new("TextButton", { Position = UDim2.fromOffset(78, y - 3), Size = UDim2.new(1, right and -148 or -88, 0, 40), BackgroundTransparency = 1, Text = "", AutoButtonColor = false }, parent)
	local bar = U.round(U.new("Frame", { AnchorPoint = Vector2.new(0, 0.5), Position = UDim2.fromScale(0, 0.5), Size = UDim2.new(1, 0, 0, gradient and 16 or 8), BackgroundColor3 = gradient and Color3.new(1, 1, 1) or C(72, 86, 94) }, hit), 8)
	if gradient then U.new("UIGradient", { Color = gradient }, bar) end
	local knob = U.round(U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(value, 0.5), Size = UDim2.fromOffset(26, 26), BackgroundColor3 = U.gold, ZIndex = 3 }, hit), 13)
	U.new("UIStroke", { Color = U.bg, Thickness = 3 }, knob)
	local function set(p) local v = math.clamp((p.X - hit.AbsolutePosition.X) / hit.AbsoluteSize.X, 0, 1); knob.Position = UDim2.fromScale(v, 0.5); fn(v) end
	hit.InputBegan:Connect(function(i) if i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch then dragging = set; set(i.Position) end end)
	return knob, bar
end

---------------- รูปย่อของแต่ละแบบ ----------------
local drawColors
local FACE = { face = true, eye = true, brow = true, mouth = true, nose = true, mark = true }
local VIEW = { face = { 0, 4.1, 0.25 }, eye = { 0.1, 2.55, 0.12 }, brow = { 0.16, 2.55, 0.12 }, mouth = { -0.2, 2.45, 0.12 }, nose = { -0.06, 2.45, 0.3 }, mark = { 0.04, 3.4, 0.12 }, hair = { 0.1, 6.4, 0.42 }, beard = { -0.12, 4.9, 0.24 }, shirt = { 0.1, 12, 0.4 }, pant = { -1.35, 11.5, 0.4 }, sash = { -1.2, 8.6, 0.3 }, acc = { 0.6, 12, 0.4 } }
local function thumbLook(kind, id)
	local l = table.clone(look)
	l.w, l.h, l.hd = 1, 1, 1
	if FACE[kind] then
		l.acc = {}
		if kind == "face" then W.setFace(l, id) else if l.eye == "classic" then W.setFace(l, "cheer") end; l[kind] = id end
	elseif kind == "acc" then l.acc = { id } else l[kind], l.acc = id, {} end
	if kind == "sash" and l.shirt ~= "none" then l.shirt = "none" end
	return l
end
local function fillThumb(vp, kind, id, turnBy)
	local head = FACE[kind] or kind == "hair" or kind == "beard"
	local m, l = nil, thumbLook(kind, id)
	if head then
		m = Instance.new("Model"); local h = avatar.Head:Clone(); h.Anchored = true; h.CFrame = CFrame.new(); h.Parent = m; h.Color = Color3.fromHex(l.skin)
		m.Parent = vp; Look.wear(m, l, (kind == "hair" or kind == "face") and { "hair" } or FACE[kind] and {} or { "hair", "beard" })
	else
		m = avatar:Clone(); m.Parent = vp
		m:PivotTo(CFrame.new()); Look.apply(m, l, true)
	end
	local v = VIEW[kind]
	local c = Instance.new("Camera"); c.FieldOfView = 24
	local y, d, a = v[1], v[2], turnBy or v[3]
	if kind == "hair" then -- ทรงมวยสูง: ถอยกล้องให้เห็นครบ
		local top = 0; for _, p in ipairs(m.LookParts:GetChildren()) do if p:IsA("BasePart") then top = math.max(top, p.Position.Y + p.Size.Y / 2) end end
		if top > 1.35 then y = (top + 0.1 - 1.2) / 2; d = v[2] * (top + 1.3) / 2.72 end
	end
	c.CFrame = CFrame.lookAt(Vector3.new(-math.sin(a) * d, y + (FACE[kind] and 0.12 or 0.4), -math.cos(a) * d), Vector3.new(0, y, 0)); c.Parent = vp
	vp.CurrentCamera = c
	table.insert(thumbs, m)
end
local job, group, sub = 0, "all", "face"
local SUBS = { { "face", "ทั้งหน้า" }, { "eye", "ตา" }, { "brow", "คิ้ว" }, { "mouth", "ปาก" }, { "nose", "จมูก" }, { "mark", "ลายหน้า" } }
local views -- ภาพมุมหน้า ข้าง หลัง ของทรงผมที่เลือก
local function drawGrid(kind)
	job = job + 1
	local mine, first = job, nil
	local top = (kind == "hair" or FACE[kind]) and 44 or 0
	if FACE[kind] then
		local row = U.new("Frame", { Name = "Subs", Size = UDim2.new(1, 0, 0, 36), BackgroundTransparency = 1 }, area)
		for i, g in ipairs(SUBS) do
			local on = sub == g[1]
			U.button({ Name = g[1], Position = UDim2.new((i - 1) / #SUBS, 0, 0, 0), Size = UDim2.new(1 / #SUBS, -6, 0, 34), Text = g[2], TextSize = 15, TextWrapped = false, BackgroundColor3 = on and U.gold or U.bg2, TextColor3 = on and U.ink or U.text }, row, function() sub = g[1]; refresh(true) end)
		end
	end
	if kind == "hair" then
		local row = U.new("Frame", { Name = "Groups", Size = UDim2.new(1, 0, 0, 36), BackgroundTransparency = 1 }, area)
		U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalFlex = Enum.UIFlexAlignment.SpaceBetween, SortOrder = Enum.SortOrder.LayoutOrder }, row)
		for i, g in ipairs(W.hairGroups) do
			local on, n = group == g[1], 0
			for _, v in ipairs(W.hair) do if W.inGroup(v[1], g[1]) then n = n + 1 end end
			local b = U.button({ Name = g[1], LayoutOrder = i, AutomaticSize = Enum.AutomaticSize.X, Size = UDim2.fromOffset(0, 34), Text = g[2] .. " " .. n, TextSize = 15, TextWrapped = false, BackgroundColor3 = on and U.gold or U.bg2, TextColor3 = on and U.ink or U.text }, row, function() group = g[1]; refresh(true) end)
			U.new("UIPadding", { PaddingLeft = UDim.new(0, 8), PaddingRight = UDim.new(0, 8) }, b)
		end
	end
	local s = U.new("ScrollingFrame", { Position = UDim2.fromOffset(0, top), Size = UDim2.new(1, 0, 1, -top), BackgroundTransparency = 1, ScrollBarThickness = 6, ScrollBarImageColor3 = U.gold, CanvasSize = UDim2.new(), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollingDirection = Enum.ScrollingDirection.Y }, area)
	U.new("UIGridLayout", { CellSize = UDim2.fromOffset(122, 142), CellPadding = UDim2.fromOffset(9, 9), SortOrder = Enum.SortOrder.LayoutOrder }, s)
	U.new("UIPadding", { PaddingLeft = UDim.new(0, 2), PaddingTop = UDim.new(0, 2), PaddingBottom = UDim.new(0, 6) }, s)
	local cells, waiting = {}, {}
	local function mark()
		for id, c in pairs(cells) do
			local on; if kind == "acc" then on = table.find(look.acc, id) ~= nil elseif kind == "face" then on = W.isFace(look, id) else on = look[kind] == id and (look.eye ~= "classic" or not FACE[kind]) end
			c.stroke.Transparency, c.frame.BackgroundColor3, c.tick.Visible = on and 0 or 1, on and C(92, 108, 118) or U.bg2, on
		end
	end
	for i, v in ipairs(W[kind]) do if kind ~= "hair" or W.inGroup(v[1], group) then
		local b = U.round(U.new("TextButton", { Name = v[1], LayoutOrder = i, BackgroundColor3 = U.bg2, Text = "", AutoButtonColor = true }, s), 8)
		local st = U.new("UIStroke", { Color = U.gold, Thickness = 2.4, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b)
		local vp = U.round(U.new("ViewportFrame", { Position = UDim2.fromOffset(4, 4), Size = UDim2.new(1, -8, 0, 106), BackgroundColor3 = C(126, 90, 64), Ambient = C(150, 140, 132), LightColor = C(255, 244, 226), LightDirection = Vector3.new(0.5, -0.8, 1) }, b), 6)
		U.new("UIGradient", { Rotation = 90, Color = ColorSequence.new(C(255, 255, 255), C(140, 130, 124)) }, vp)
		U.label({ Position = UDim2.new(0, 2, 1, -31), Size = UDim2.new(1, -4, 0, 30), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 15, TextWrapped = false, Text = v[2] }, b)
		local tick = U.round(U.label({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -8, 0, 8), Size = UDim2.fromOffset(24, 24), BackgroundTransparency = 0, BackgroundColor3 = U.gold, TextColor3 = U.bg, TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 16, Text = "✓", ZIndex = 4 }, b), 12)
		if kind == "hair" and W.isNew[v[1]] then U.round(U.new("TextLabel", { Position = UDim2.fromOffset(8, 8), Size = UDim2.fromOffset(38, 20), BackgroundColor3 = C(200, 50, 30), TextColor3 = C(255, 255, 255), FontFace = U.font, TextSize = 13, Text = "ใหม่", ZIndex = 4 }, b), 10) end
		cells[v[1]] = { frame = b, stroke = st, tick = tick }
		table.insert(waiting, { vp, v[1] })
		b.Activated:Connect(function()
			if kind == "acc" then
				local at = table.find(look.acc, v[1])
				if at then table.remove(look.acc, at) elseif #look.acc < W.MAX_ACC then table.insert(look.acc, v[1]) end
			elseif kind == "face" then W.setFace(look, v[1]); drawColors()
			elseif FACE[kind] then if look.eye == "classic" then W.setFace(look, "cheer"); drawColors() end; look[kind] = v[1] -- เริ่มผสมจากหน้ายิ้มแย้ม
			else look[kind] = v[1] end
			mark(); redraw(); if views then views() end
		end)
	end end
	mark()
	task.spawn(function()
		for i, w in ipairs(waiting) do
			if mine ~= job or not isOpen then return end
			fillThumb(w[1], kind, w[2])
			if i % 2 == 0 then task.wait() end
		end
	end)
end

---------------- สี ----------------
local function colorKey() local t = info[tab][3]; return tab == "body" and "skin" or t and t[slot][2] end
local function setColor(hex)
	look[colorKey()] = hex
	-- ย้อมของเดิมแทนการสร้างใหม่ ลากสีได้ลื่น
	if tab == "body" then redraw() elseif preview then Look.recolor(preview, look) end
	for _, m in ipairs(thumbs) do if m.Parent then Look.recolor(m, look) end end
end
function drawColors()
	colorF:ClearAllChildren()
	local key = colorKey()
	if not key then
		U.label({ Size = UDim2.new(1, 0, 0, 30), FontFace = U.font, TextSize = 17, TextColor3 = U.dim, Text = "ใส่พร้อมกันได้ " .. W.MAX_ACC .. " ชิ้น แตะซ้ำเพื่อถอด" }, colorF)
		return
	end
	if tab == "face" and look.eye == "classic" then
		U.label({ Size = UDim2.new(1, 0, 0, 30), FontFace = U.font, TextSize = 17, TextColor3 = U.dim, Text = "หน้าเดิมเปลี่ยนสีไม่ได้ เลือกหน้าอื่นเพื่อเปลี่ยนสีตาและคิ้ว" }, colorF)
		return
	end
	local x = 0
	for i, s in ipairs(tab == "body" and { { "สีผิว" } } or info[tab][3]) do
		local on = i == slot
		local b = U.button({ Position = UDim2.fromOffset(x, 0), Size = UDim2.fromOffset(104, 34), Text = s[1], TextSize = 16, BackgroundColor3 = on and C(92, 108, 118) or U.bg2 }, colorF, function() slot = i; drawColors() end)
		b.Name = "slot" .. i
		x = x + 112
	end
	U.button({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.fromOffset(118, 34), Text = mixing and "สีสำเร็จรูป" or "ผสมสีเอง", TextSize = 16 }, colorF, function() mixing = not mixing; drawColors() end)
	if key == "browC" then
		U.button({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -126, 0, 0), Size = UDim2.fromOffset(118, 34), Text = "ตามสีผม", TextSize = 16 }, colorF, function() setColor(look.hairC); drawColors() end)
	end
	if key == "beardC" then
		U.button({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -126, 0, 0), Size = UDim2.fromOffset(118, 34), Text = "ตามสีผม", TextSize = 16 }, colorF, function() setColor(nil); drawColors() end)
	end
	local now = look[key] or look.hairC
	if mixing then
		local h, s, v = Color3.fromHex(now):ToHSV()
		local rainbow = {}; for i = 0, 6 do table.insert(rainbow, ColorSequenceKeypoint.new(i / 6, Color3.fromHSV(i / 6 % 1, 0.85, 0.95))) end
		local satBar, valBar
		local function push()
			satBar.UIGradient.Color = ColorSequence.new(Color3.fromHSV(h, 0, math.max(v, 0.3)), Color3.fromHSV(h, 1, math.max(v, 0.3)))
			valBar.UIGradient.Color = ColorSequence.new(Color3.new(0, 0, 0), Color3.fromHSV(h, s, 1))
		end
		local function set() push(); setColor(Color3.fromHSV(math.min(h, 0.999), s, v):ToHex():upper()) end
		slider(colorF, 40, "เฉดสี", nil, h, function(q) h = q; set() end, ColorSequence.new(rainbow))
		_, satBar = slider(colorF, 74, "ความสด", nil, s, function(q) s = q; set() end, ColorSequence.new(U.gold))
		_, valBar = slider(colorF, 108, "ความสว่าง", nil, v, function(q) v = q; set() end, ColorSequence.new(U.gold))
		push()
		return
	end
	local list = key == "skin" and W.skins or key == "eyeC" and W.eyeColors or (key:sub(1, 4) == "hair" or key == "beardC" or key == "browC") and W.hairColors or W.clothColors
	local grid = U.new("Frame", { Position = UDim2.fromOffset(4, 46), Size = UDim2.new(1, -8, 0, 92), BackgroundTransparency = 1 }, colorF)
	U.new("UIGridLayout", { CellSize = UDim2.fromOffset(38, 38), CellPadding = UDim2.fromOffset(15.5, 12), SortOrder = Enum.SortOrder.LayoutOrder }, grid)
	for i, hex in ipairs(list) do
		local b = U.round(U.new("TextButton", { Name = hex, LayoutOrder = i, BackgroundColor3 = Color3.fromHex(hex), Text = "" }, grid), 19)
		local on = hex == now
		U.new("UIStroke", { Color = on and U.gold or U.text, Thickness = on and 4 or 1.4, Transparency = on and 0 or 0.65, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b)
		b.Activated:Connect(function() setColor(hex); drawColors() end)
	end
end

---------------- รูปร่าง ----------------
local function rebuild() if loadAvatar() and isOpen then buildPreview(); redraw() end end
local function pickBody(id) if look.body ~= id then look.body = id; rebuild(); if isOpen then refresh(true) end end end
local function drawBody()
	local function ratio(k) local r, v = W.ranges[k], look[k]; return v < 1 and (v - r[1]) / (1 - r[1]) * 0.5 or 0.5 + (v - 1) / (r[2] - 1) * 0.5 end
	for i, v in ipairs(W.body) do
		local on = look.body == v[1]
		local b = U.button({ Name = "body" .. i, Position = UDim2.new((i - 1) / #W.body, i > 1 and 5 or 0, 0, 2), Size = UDim2.new(1 / #W.body, -5, 0, 46), Text = v[2], TextSize = 19, BackgroundColor3 = on and C(92, 108, 118) or U.bg2 }, area, function() pickBody(v[1]) end)
		if on then U.new("UIStroke", { Color = U.gold, Thickness = 2.4, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b) end
	end
	for i, s in ipairs({ { "h", "เตี้ย", "สูง" }, { "w", "ผอม", "อ้วน" }, { "hd", "หัวเล็ก", "หัวโต" } }) do
		slider(area, 72 + (i - 1) * 58, s[2], s[3], ratio(s[1]), function(v)
			local r = W.ranges[s[1]]
			if math.abs(v - 0.5) < 0.025 then v = 0.5 end
			look[s[1]] = v < 0.5 and r[1] + (1 - r[1]) * v * 2 or 1 + (r[2] - 1) * (v - 0.5) * 2
			redraw()
		end)
	end
	U.button({ Position = UDim2.fromOffset(0, 250), Size = UDim2.fromOffset(150, 40), Text = "คืนรูปร่างเดิม", TextSize = 16 }, area, function() look.h, look.w, look.hd = 1, 1, 1; redraw(); refresh(true) end)
end

---------------- ปุ่มล่าง และหมุนตัว ----------------
local rng = Random.new()
local lucky = U.button({ Size = UDim2.new(0, 140, 1, 0), Text = "สุ่มทั้งตัว" }, foot, function()
	if tab == "face" then W.randomFace(look, rng); redraw() elseif tab == "hair" then look.hair = W.hair[rng:NextInteger(1, #W.hair)][1]; group = "all"; redraw() else look = W.random(rng); rebuild() end
	refresh(true)
end)
-- ปุ่มดูหน้า ข้าง หลัง
local side = U.new("Frame", { AnchorPoint = Vector2.new(0, 0.5), Position = UDim2.new(0, 18, 0.5, 0), Size = UDim2.fromOffset(116, 414), BackgroundTransparency = 1, Visible = false }, root)
local VIEWS, viewP = { { "หน้า", 0 }, { "ข้าง", math.pi / 2 }, { "หลัง", math.pi } }, {}
for i, v in ipairs(VIEWS) do
	local b = U.round(U.new("TextButton", { Position = UDim2.fromOffset(0, (i - 1) * 140), Size = UDim2.fromOffset(116, 132), BackgroundColor3 = U.bg, BackgroundTransparency = 0.12, Text = "" }, side), 12)
	U.new("UIStroke", { Color = U.gold, Thickness = 1.6, Transparency = 0.4, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b)
	viewP[i] = U.round(U.new("ViewportFrame", { Position = UDim2.fromOffset(6, 6), Size = UDim2.new(1, -12, 0, 94), BackgroundColor3 = C(126, 90, 64), Ambient = C(150, 140, 132), LightColor = C(255, 244, 226), LightDirection = Vector3.new(0.5, -0.8, ({ 1, 0, -1 })[i]) }, b), 8)
	U.label({ Position = UDim2.new(0, 0, 1, -31), Size = UDim2.new(1, 0, 0, 28), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 16, Text = v[1] }, b)
	b.Activated:Connect(function() yaw = v[2] end)
end
function views()
	if not avatar then return end
	for i, vp in ipairs(viewP) do
		for _, m in ipairs(vp:GetChildren()) do
			if m:IsA("Model") then local at = table.find(thumbs, m); if at then table.remove(thumbs, at) end; m:Destroy() elseif m:IsA("Camera") then m:Destroy() end
		end
		fillThumb(vp, "hair", look.hair, VIEWS[i][2])
	end
end
local go = U.button({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(1, -152, 1, 0), BackgroundColor3 = U.gold, TextColor3 = U.ink, TextSize = 21, Text = "" }, foot)
local turn = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, -PANEL / 2, 1, -18), Size = UDim2.fromOffset(300, 48), BackgroundTransparency = 1 }, root)
local spin = 0
for _, d in ipairs({ -1, 1 }) do
	local b = U.button({ AnchorPoint = Vector2.new(d < 0 and 0 or 1, 0), Position = UDim2.fromScale(d < 0 and 0 or 1, 0), Size = UDim2.fromOffset(48, 48), Text = d < 0 and "<" or ">", TextSize = 22, BackgroundTransparency = 0.1 }, turn)
	b.InputBegan:Connect(function(i) if i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch then spin = d end end)
	b.InputEnded:Connect(function() spin = 0 end)
end
U.label({ Position = UDim2.fromOffset(54, 0), Size = UDim2.new(1, -108, 1, 0), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 17, TextStrokeTransparency = 0.4, Text = "ลากเพื่อหมุนตัว" }, turn)
drag.InputBegan:Connect(function(i)
	if i.UserInputType ~= Enum.UserInputType.MouseButton1 and i.UserInputType ~= Enum.UserInputType.Touch then return end
	local x0, y0 = i.Position.X, yaw
	dragging = function(p) yaw = y0 + (p.X - x0) * 0.011 end
end)

function refresh(full)
	for id, t in pairs(tabB) do t[1].TextColor3, t[2].Visible = id == tab and U.text or U.dim, id == tab end
	if full then
		job = job + 1; table.clear(thumbs); area:ClearAllChildren()
		if tab == "body" then drawBody() else drawGrid(tab == "face" and sub or tab) end
		side.Visible = tab == "hair"; lucky.Text = tab == "hair" and "สุ่มทรงผม" or tab == "face" and "สุ่มหน้า" or "สุ่มทั้งตัว"
		if tab == "hair" then views() end
	end
	drawColors()
end

---------------- เปิดและปิด ----------------
local hidden, controls = {}, nil
pcall(function() controls = require(me:WaitForChild("PlayerScripts"):WaitForChild("PlayerModule", 10)):GetControls() end)
local focusY, dist = 3, 13
local function hideOthers()
	for _, n in ipairs({ "HUD", "Drive", "Guide", "Skills", "Yantra" }) do local g = me.PlayerGui:FindFirstChild(n); if g and g.Enabled then g.Enabled = false; hidden[g] = true end end
end
local function step(dt)
	hideOthers() -- บางหน้าจอโหลดเสร็จทีหลัง
	if not preview then return end
	if dirty then dirty = false; Look.apply(preview, look) end
	yaw = yaw + spin * dt * 2.4
	place()
	local head = preview:FindFirstChild("Head")
	local close_ = tab == "hair" or tab == "beard" or tab == "face"
	local top = head and (head.Position.Y - O.Y) or 4.5
	local wantY, wantD = close_ and top or top * 0.54, close_ and (tab == "face" and 5.4 or 6.6) * math.max(look.hd, 0.9) or 9 + top * 1.35
	local k = 1 - math.exp(-dt * 7)
	focusY, dist = focusY + (wantY - focusY) * k, dist + (wantD - dist) * k
	-- เลื่อนกล้องไปทางขวา ให้ตัวละครอยู่กลางที่ว่างด้านซ้ายของแผง
	local v = cam.ViewportSize
	local free = (PANEL + 14) * scaler.Scale / v.X
	local side = free * dist * math.tan(math.rad(20)) * v.X / v.Y
	cam.CameraType, cam.FieldOfView = Enum.CameraType.Scriptable, 40
	cam.CFrame = CFrame.lookAt(O.Position + Vector3.new(-side, focusY + dist * 0.07, -dist), O.Position + Vector3.new(-side, focusY, 0))
	cam.Focus = O
end
function close()
	if not isOpen then return end
	isOpen, forced = false, false
	job = job + 1; table.clear(thumbs)
	Run:UnbindFromRenderStep("Dresser")
	gui.Enabled = false
	for g in pairs(hidden) do g.Enabled = true end
	table.clear(hidden)
	pcall(function() StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Backpack, false) end)
	if controls then controls:Enable() end
	me:SetAttribute("DressRoom", nil)
	area:ClearAllChildren()
	if room then room:Destroy(); room, preview = nil, nil end
	cam.CameraType, cam.FieldOfView = Enum.CameraType.Custom, 70
	local hum = me.Character and me.Character:FindFirstChildOfClass("Humanoid")
	if hum then cam.CameraSubject = hum end
end
local function open(must)
	if isOpen then return end
	isOpen, forced = true, must
	look = W.clean(saved or W.default)
	title.Text, go.Text, closeB.Visible = must and "แต่งตัวก่อนเข้ากรุง" or "แต่งตัว", must and "เข้าสู่กรุงศรีอยุธยา" or "ใช้ชุดนี้", not must
	-- ซ่อนหน้าจออื่น
	hideOthers()
	pcall(function() StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Backpack, false); StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, false) end)
	if controls then controls:Disable() end
	me:SetAttribute("DressRoom", true)
	room = buildRoom()
	yaw, tab, slot, mixing = 0.3, "body", 1, false
	Run:BindToRenderStep("Dresser", Enum.RenderPriority.Camera.Value + 5, step)
	gui.Enabled = true
	if not loadAvatar() then return end
	buildPreview(); redraw(); refresh(true)
end
local function confirm()
	if not preview then return end
	saved = W.clean(look)
	Request:FireServer("look", saved)
	if not forced then close(); return end
	go.Text = "กำลังเข้ากรุง..."
	task.delay(6, function() if isOpen and forced then go.Text = "เข้าสู่กรุงศรีอยุธยา" end end)
end
go.Activated:Connect(confirm)
Event.OnClientEvent:Connect(function(kind, s) if kind == "state" and s.look then saved = s.look end end)
me:GetAttributeChangedSignal("OpenDress"):Connect(function() open(false) end)
me:GetAttributeChangedSignal("Dressing"):Connect(function() if me:GetAttribute("Dressing") then open(true) elseif forced then close() end end)
if me:GetAttribute("Dressing") then open(true) end
