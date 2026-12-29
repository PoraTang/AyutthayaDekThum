-- ท่าของอาชีพฝั่งผู้เล่น: ปุ่มท่า เวลารอ หน้าเลือกอาชีพ และเอฟเฟกต์ (กติกาและความเสียหายอยู่ใน server/Skills.lua)
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local UIS = game:GetService("UserInputService")
local Tween = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local K = require(RS.Shared:WaitForChild("Classes"))
local X = require(RS.Shared:WaitForChild("Arts"))
local M = require(RS.Shared:WaitForChild("Moves"))
local F = require(script.Parent:WaitForChild("Fighter"))
local U = require(script.Parent:WaitForChild("UI"))
local Icons = require(script.Parent:WaitForChild("Icons"))
local Fx = require(script.Parent:WaitForChild("Fx"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me = Players.LocalPlayer
local V3, C, V2, OFF, WHITE = Vector3.new, Color3.fromRGB, Vector2.new, UDim2.fromOffset, Color3.new(1, 1, 1)
local CF, ANG, rad = CFrame.new, CFrame.Angles, math.rad
local touch, CENTER = U.touch, Enum.TextXAlignment.Center
local part, burst, ring, sound, FLAT = Fx.part, Fx.burst, Fx.ring, Fx.sound, Fx.FLAT
local BALL, CYL = Enum.PartType.Ball, Enum.PartType.Cylinder
local state

---------------- ปุ่มท่า ----------------
local gui, root = U.gui("Skills", 1)
local bar = U.new("Frame", { AnchorPoint = V2(touch and 1 or 0, 1), Position = touch and UDim2.new(1, -16, 1, -190) or UDim2.new(0.5, -91, 1, -18), Size = OFF(260, 76), BackgroundTransparency = 1 }, root)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, 10), HorizontalAlignment = Enum.HorizontalAlignment.Right, VerticalAlignment = Enum.VerticalAlignment.Bottom, SortOrder = Enum.SortOrder.LayoutOrder }, bar)
if not touch then local function at() bar.Position = UDim2.new(0.5, me:GetAttribute("YantBar") and -233 or -91, 1, -18) end; me:GetAttributeChangedSignal("YantBar"):Connect(at); at() end -- เว้นที่ให้ปุ่มยันต์ 5-8
-- เลข 1-4 = ท่าที่เรียนจากอาจารย์ (ในประตูศึกเป็นท่าอาชีพ)  5-8 = ยันต์
local KEYS, btn, cdTill, sentAt = { "One", "Two", "Three", "Four" }, {}, { 0, 0, 0, 0 }, 0
local function gate() return me:GetAttribute("WarGate") == true end
local function art(i) if gate() then return end; local w = state and state.arts and state.arts.wear[tostring(i)]; return w and X.list[w] end -- วิชาจากอาจารย์ที่ใส่ช่องนี้
local function use(i)
	if not (gui.Enabled and me:GetAttribute("HudPlay")) then return end
	if not gate() and not art(i) then me:SetAttribute("OpenArts", os.clock()); return end -- ช่องว่าง: เปิดหน้าใส่สกิล
	if os.clock() < cdTill[i] or os.clock() - sentAt < 0.15 then return end
	sentAt = os.clock()
	Request:FireServer("skill", i, Fx.aim and Fx.aim() or nil)
end
for i, k in ipairs(KEYS) do
	local b = U.button({ Size = OFF(54, 54), Text = "", LayoutOrder = i, BackgroundColor3 = U.bg, BackgroundTransparency = 0.35 }, bar, function() use(i) end)
	b:FindFirstChildOfClass("UICorner").CornerRadius = UDim.new(0.5, 0)
	local edge = U.new("UIStroke", { Color = WHITE, Thickness = 1.8, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b)
	if not touch then U.float({ AnchorPoint = V2(1, 1), Position = UDim2.new(1, 2, 1, 3), Size = OFF(18, 18), TextXAlignment = CENTER, FontFace = U.font, TextSize = 15, ZIndex = 6, Text = tostring(i) }, b) end
	local left = U.float({ Size = UDim2.fromScale(1, 1), TextXAlignment = CENTER, FontFace = U.font, TextSize = 22, ZIndex = 5, Text = "" }, b)
	btn[i] = { b = b, edge = edge, left = left }
end
local tip = U.float({ AnchorPoint = V2(0.5, 1), Position = UDim2.new(0, 91, 0, -36), Size = OFF(540, 22), TextXAlignment = CENTER, FontFace = U.font, TextSize = 15, TextWrapped = false, Text = "" }, bar)
for i, x in ipairs(btn) do
	x.b.MouseEnter:Connect(function() local c = gate() and state and state.class; local s = art(i) or c and K.list[c].skills[i]; if not touch then tip.Text = s and s.name .. ": " .. s.about or "ช่องว่าง กดเพื่อเลือกท่าที่เรียนจากอาจารย์" end end)
	x.b.MouseLeave:Connect(function() tip.Text = "" end)
end
local function open(i) return state and (state.free or state.level >= K.unlock[i]) end
local function dress() -- ไอคอนตามอาชีพ
	local c = gate() and state and state.class or nil
	for i, x in ipairs(btn) do
		local a = art(i); local key = a and a.id or c or ""
		if x.class ~= key then
			x.class = key; if x.icon then x.icon:Destroy(); x.icon = nil end
			local pic = a and a.icon or c and K.list[c].skills[i].icon
			if pic then x.icon, x.paint = Icons.draw(pic, 28, WHITE, x.b); x.icon.AnchorPoint, x.icon.Position = V2(0.5, 0.5), UDim2.fromScale(0.5, 0.5) end
			cdTill[i] = 0
		end
	end
end
local function holds() local c = state and state.class; local f = me.Character and F.of(me.Character); return c and f and f.id and K.list[c].arms[f.id] or false end
task.spawn(function()
	while true do
		task.wait(0.1)
		bar.Visible = me:GetAttribute("HudPlay") == true
		if state then
			local ok = holds()
			for i, x in ipairs(btn) do
				local a = art(i); local c = gate() and state.class; local t = cdTill[i] - os.clock(); local on = (a or c and ok and open(i)) and t <= 0
				local col = on and (a or K.list[state.class]).color or WHITE
				if x.icon then x.paint(on and col or WHITE, on and 0 or t > 0 and 0.75 or 0.55) end; x.edge.Color, x.edge.Transparency = col, on and 0.05 or 0.65
				x.left.Text = t > 0 and tostring(math.ceil(t)) or not a and not c and "+" or c and not open(i) and "Lv" .. K.unlock[i] or ""; x.left.TextSize = (t > 0 or not a and not c) and 22 or 15
			end
		end
	end
end)
UIS.InputBegan:Connect(function(i, busy)
	if busy or UIS:GetFocusedTextBox() then return end
	for n, name in ipairs(KEYS) do if i.KeyCode == Enum.KeyCode[name] then use(n) end end
end)

---------------- หน้าเลือกอาชีพ ----------------
local wg, wroot = U.gui("Classes", 6)
wg.IgnoreGuiInset, wg.Enabled = true, false
local back = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 0.45, Text = "", AutoButtonColor = false, Active = true }, wroot)
local box = U.panel({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(1128, 622), BackgroundTransparency = 0.05, Active = true }, back)
U.new("UIStroke", { Color = U.gold, Thickness = 1.5 }, box)
U.label({ Position = OFF(26, 12), Size = OFF(200, 38), FontFace = U.font, TextSize = 28, TextColor3 = U.gold, Text = "อาชีพ" }, box)
local note = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -78, 0, 14), Size = OFF(780, 36), TextXAlignment = Enum.TextXAlignment.Right, TextSize = 16, TextWrapped = false, TextColor3 = U.dim, Text = "" }, box)
local cards = {}
local function close() wg.Enabled = false; me:SetAttribute("Upgrading", nil) end
U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 12), Size = OFF(46, 38), Text = "X" }, box, close)
for n, id in ipairs(K.order) do
	local c = K.list[id]
	local f = U.round(U.new("Frame", { Position = OFF(20 + (n - 1) * 274, 60), Size = OFF(266, 546), BackgroundColor3 = U.bg2, BackgroundTransparency = 0.25 }, box), 12)
	local edge = U.new("UIStroke", { Color = c.color, Thickness = 2, Transparency = 0.7 }, f)
	local function line(x, y, w, h, size, o) o.Position, o.Size, o.TextSize = OFF(x, y), OFF(w, h), size; return U.label(o, f) end
	line(16, 10, 234, 34, 25, { FontFace = U.font, TextColor3 = c.color, Text = c.name })
	line(16, 43, 234, 22, 15, { TextWrapped = false, Text = c.line })
	line(16, 65, 246, 22, 14, { TextWrapped = false, TextColor3 = U.dim, Text = "ใช้" .. c.use })
	for i, s in ipairs(c.skills) do
		local y = 96 + (i - 1) * 97
		local big = i == 4
		local r = U.round(U.new("Frame", { Position = OFF(8, y), Size = OFF(250, 91), BackgroundColor3 = U.bg, BackgroundTransparency = 0.35 }, f), 9)
		if big then U.new("UIStroke", { Color = c.color, Thickness = 1, Transparency = 0.45 }, r) end
		local ic = Icons.draw(s.icon, 30, c.color, r); ic.Position = OFF(8, 8)
		U.label({ Position = OFF(46, 4), Size = OFF(150, 26), FontFace = U.font, TextSize = 17, TextWrapped = false, Text = s.name }, r)
		U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -8, 0, 5), Size = OFF(70, 24), TextXAlignment = Enum.TextXAlignment.Right, TextSize = 13, TextWrapped = false, TextColor3 = U.dim, Text = "รอ " .. s.cd .. " วิ" }, r)
		U.label({ Position = OFF(46, 29), Size = OFF(198, 60), TextSize = 15, TextYAlignment = Enum.TextYAlignment.Top, TextColor3 = Color3.fromRGB(214, 222, 226), Text = s.about }, r)
	end
	local go = U.button({ Position = OFF(8, 488), Size = OFF(250, 50), Text = "", TextSize = 16 }, f, function() if state and state.free then Request:FireServer("class", id) end end)
	cards[id] = { go = go, edge = edge }
end
local function draw()
	if not (wg.Enabled and state) then return end
	note.Text = state.free and "โหมดทดสอบใน Studio เลือกได้ทันที ในเกมจริงต้องไปฝึกกับครู · ท่าอาชีพใช้ในประตูศึก" or "เลเวล " .. K.LEVEL .. " ขึ้นไป ไปคุยกับครูเพื่อฝึก  ท่าปลดที่เลเวล " .. table.concat(K.unlock, " ") .. " ใช้ในประตูศึก"
	for id, x in pairs(cards) do
		local on = state.class == id
		x.edge.Transparency = on and 0 or 0.7; x.go.BackgroundColor3 = on and U.gold or U.bg2; x.go.TextColor3 = on and U.ink or U.text; x.go.AutoButtonColor = state.free or false
		x.go.Text = on and "อาชีพของคุณ" or state.free and "ลองอาชีพนี้" or "ฝึกกับ" .. K.list[id].teacher
	end
end
me:GetAttributeChangedSignal("OpenClass"):Connect(function()
	if wg.Enabled then close() elseif not me:GetAttribute("Upgrading") and me:GetAttribute("HudPlay") then wg.Enabled = true; me:SetAttribute("Upgrading", "class"); draw() end
end)

---------------- เครื่องมือเอฟเฟกต์ ----------------
local GOLD, CYAN, FIRE, RED, VIOLET = C(255, 184, 48), C(90, 205, 255), C(255, 140, 50), C(255, 70, 50), C(96, 40, 255)
local function rootOf(m) return m and m.Parent and m:FindFirstChild("HumanoidRootPart") end
local function fade(p, t, o) o = o or {}; o.Transparency = 1; Tween:Create(p, TweenInfo.new(t, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), o):Play(); Debris:AddItem(p, t + 0.05) end
-- ทำทุกเฟรมจนครบเวลา แล้วเก็บชิ้นส่วน
local function during(t, list, fn, out)
	task.spawn(function()
		local t0 = os.clock()
		while os.clock() - t0 < t do local dt = Run.Heartbeat:Wait(); if fn(os.clock() - t0, dt) == false then break end end
		for _, p in ipairs(list) do if p.Parent then fade(p, out or 0.3) end end
	end)
end
local function ground(r) return r.Position - V3(0, 2.9, 0) end
-- รอยฟันโค้งรอบตัว
local function slash(cf, r, a0, a1, color, wide, t)
	local n = math.max(6, math.floor(math.abs(a1 - a0) / 14))
	for i = 0, n - 1 do
		local u = (i + 0.5) / n; local a = rad(a0 + (a1 - a0) * u); local w = (wide or 1.2) * math.sin(math.pi * math.clamp(u, 0.06, 0.94))
		task.delay(u * 0.12, function() local p = part(V3(w, 0.08, r * rad(math.abs(a1 - a0)) / n * 1.15), cf * ANG(0, a, 0) * CF(r, 0, 0), color, 0.15); fade(p, t or 0.32, { Size = V3(w * 0.2, 0.05, p.Size.Z) }) end)
	end
end
local function boom(at, r, color)
	burst(at + V3(0, 1, 0), 22, color, { tex = "fire_main", speed = 26, size = 2.6, size2 = 0.6, life = 0.6, g = 8 }); burst(at + V3(0, 1, 0), 14, C(90, 80, 72), { tex = "smoke_main", speed = 20, size = 2.4, size2 = 5, glow = 0, tr = 0.35, life = 1.1, g = 4 })
	ring(at, r, color, 0.4); local b = part(V3(1, 1, 1), CF(at + V3(0, 1, 0)), color, 0.25, nil, BALL); fade(b, 0.28, { Size = V3(r, r, r) * 1.1 })
	sound("slam", at, 0.9 + math.random() * 0.2); local d = (at - workspace.CurrentCamera.CFrame.Position).Magnitude; if d < 90 then Fx.kick(0.5 * (1 - d / 90)) end
end
local function beam(a, b, color, w, t) local p = part(V3(w, w, (b - a).Magnitude), CFrame.lookAt(a:Lerp(b, 0.5), b), color, 0.1); fade(p, t, { Size = V3(0.02, 0.02, p.Size.Z) }) end
-- เล่นท่าทางจากท่าอาวุธที่มีอยู่
local function pose(char, i) local f = F.of(char); if f and f.w then local s = M.of(f.w).steps; F.play(char, "step", { step = s[math.min(i, #s)] }) end end
local function spinStep(char) local f = F.of(char); if f and f.w then for _, s in ipairs(M.of(f.w).steps) do if s.spin then F.play(char, "step", { step = s }); return end end; pose(char, 1) end end
local function tag(m, t, text, color, size) -- ป้ายลอยเหนือศัตรู
	local r = rootOf(m); if not r then return end
	local bb = U.new("BillboardGui", { Size = OFF(60, 60), AlwaysOnTop = true, StudsOffsetWorldSpace = V3(0, 5.2 * math.max(1, m:GetExtentsSize().Y / 6), 0), Adornee = r }, gui)
	U.label({ Size = UDim2.fromScale(1, 1), TextXAlignment = CENTER, FontFace = U.font, TextSize = size or 44, TextColor3 = color, TextStrokeTransparency = 0, Text = text }, bb); Debris:AddItem(bb, t)
end
local function shieldParts(big)
	local s, out = big or 1, {}
	local function p(size, cf, color, mat, tr) local x = part(size * s, CF(0, -500, 0), color, tr or 0, mat or Enum.Material.SmoothPlastic); table.insert(out, { x, CF(cf.Position * s) * cf.Rotation }) end
	p(V3(3.2, 4.6, 0.24), CF(), C(150, 28, 22)); for _, x in ipairs({ -1.6, 1.6 }) do p(V3(0.26, 4.9, 0.36), CF(x, 0, 0), GOLD, Enum.Material.Metal) end; for _, y in ipairs({ -2.35, 2.35 }) do p(V3(3.46, 0.26, 0.36), CF(0, y, 0), GOLD, Enum.Material.Metal) end
	for i, q in ipairs({ 1.9, 1.3, 0.6 }) do p(V3(q, q, 0.3 + i * 0.05), ANG(0, 0, math.pi / 4), i == 2 and C(120, 20, 18) or GOLD, i == 3 and Enum.Material.Neon or Enum.Material.Metal) end
	for _, y in ipairs({ -1.75, 1.75 }) do p(V3(0.5, 0.5, 0.36), CF(0, y, 0) * ANG(0, 0, math.pi / 4), GOLD, Enum.Material.Metal) end
	return out
end
local function carry(char, t, arcs)
	local r = rootOf(char); if not r then return end
	local set, all = shieldParts(1), {}
	if arcs then for ring_ = 1, 2 do for i = -4, 4 do table.insert(set, { part(V3(0.1, 0.16, 1.1), CF(0, -500, 0), GOLD, 0.2 + ring_ * 0.15), CF(0, (ring_ - 1.5) * 3.4, 2.4) * ANG(0, rad(i * 15), 0) * CF(0, 0, -4.2) * ANG(0, math.pi / 2, 0) }) end end end
	for _, x in ipairs(set) do table.insert(all, x[1]) end
	during(t, all, function(age) if not r.Parent then return false end; local b = r.CFrame * CF(-0.4, 0.2 + math.max(0, 0.18 - age) * -8, -2.5); for _, x in ipairs(set) do x[1].CFrame = b * x[2] end end, 0.2)
end

Fx.kit = { rootOf = rootOf, fade = fade, during = during, ground = ground, slash = slash, boom = boom, beam = beam, pose = pose, spinStep = spinStep, tag = tag } -- ให้ Yantra.client.lua ใช้ร่วมกัน

---------------- เอฟเฟกต์ของแต่ละท่า  (plr, char, r, d, mine) ----------------
local SHOW = { tank = {}, blade = {}, gunner = {}, mage = {} }
SHOW.tank[1] = function(_, char, r, d) carry(char, d.t, true); ring(ground(r), 6, GOLD, 0.35); sound("draw", r, 0.7) end
SHOW.tank[2] = function(_, char, r, d, mine)
	carry(char, 0.6); if mine then Fx.hold(0.5); Fx.dash(d.dir, 14, 0.26) end
	sound("heavy", r, 0.8); pose(char, 1)
	for i = 1, 6 do local o = V3(d.dir.Z, 0, -d.dir.X) * (i - 3.5) * 0.9; task.delay(0.04 * (i % 3), function() local a = r.Position + o + V3(0, math.random() * 2 - 1, 0); beam(a - d.dir * 5, a, C(255, 230, 150), 0.18, 0.3) end) end
	task.delay(0.24, function() if r.Parent then local at = r.Position + d.dir * 3; burst(at, 20, GOLD, { speed = 34, size = 0.9 }); ring(ground(r) + d.dir * 3, 7, GOLD, 0.35); sound("slam", at, 1.1); if mine then Fx.kick(0.6) end end end)
end
SHOW.tank[3] = function(_, char, r, d, mine)
	pose(char, 4); sound("slam", r, 0.75); if mine then Fx.kick(0.5) end
	for i = 0, 2 do task.delay(i * 0.14, function() if r.Parent then ring(ground(r), d.r * (0.5 + i * 0.25), RED, 0.55) end end) end
	burst(r.Position + V3(0, 2, 0), 18, RED, { speed = 26, size = 1 }); for _, m in ipairs(d.list) do tag(m, d.t, "!", C(255, 80, 60)) end
end
SHOW.tank[4] = function(_, char, r, d, mine)
	pose(char, 9); sound("slam", r, 0.6); if mine then Fx.kick(0.8) end
	local all, set, n = {}, {}, 20
	local w = 2 * d.r * math.tan(math.pi / n) + 0.1
	local function add(size, cf, tr, col, mat) local p = part(size, cf, col or GOLD, tr, mat); table.insert(all, p); table.insert(set, { p, cf, tr }) end
	for i = 0, n - 1 do
		local cf = CF(d.pos) * ANG(0, i * 2 * math.pi / n, 0) * CF(0, 0, -d.r)
		add(V3(w, 7, 0.3), cf * CF(0, 3.5, 0), 0.72); add(V3(w, 0.35, 0.5), cf * CF(0, 7, 0), 0.15, C(255, 236, 160)); add(V3(w, 0.3, 0.5), cf * CF(0, 0.2, 0), 0.25)
		add(V3(w * 0.5, 1.5, 0.4), cf * CF(0, 7.9, 0), 0.45); add(V3(0.2, 7, 0.4), cf * CF(w / 2, 3.5, 0), 0.4, C(255, 236, 160)) -- ใบเสมา
		if i % 2 == 0 then add(V3(1.7, 1.7, 0.36), cf * CF(0, 4, 0) * ANG(0, 0, math.pi / 4), 0.3, C(255, 240, 180)) end
	end
	ring(d.pos, d.r, GOLD, 0.6)
	during(d.t - 0.3, all, function(age) local u = math.min(1, age / 0.35); local y = (1 - (1 - u) ^ 3 - 1) * 10; if age < 0.45 then for _, x in ipairs(set) do x[1].CFrame = CF(0, y, 0) * x[2] end end end, 0.4)
end
SHOW.blade[1] = function(_, char, r, d, mine)
	local a = r.Position; pose(char, 1); sound("swing", r, 1.3); if mine then Fx.hold(0.42); Fx.dash(d.dir, d.dist, 0.22) end
	local side = V3(d.dir.Z, 0, -d.dir.X)
	for i = 1, 9 do task.delay(i * 0.02, function() local o = a + side * (math.random() * 5 - 2.5) + V3(0, math.random() * 4 - 2, 0) + d.dir * math.random() * 4; beam(o, o + d.dir * d.dist, i % 3 == 0 and WHITE or CYAN, 0.16, 0.4) end) end
	task.delay(0.2, function() local cf = CFrame.lookAt(a + d.dir * d.dist * 0.6, a + d.dir * d.dist); slash(cf * ANG(0, 0, 0.5), 6, -60, 240, CYAN, 1.4, 0.35); slash(cf * ANG(0, 0, -0.5), 6, 240, -60, WHITE, 0.7, 0.3); sound("heavy", a, 1.3); if mine then Fx.kick(0.4) end end)
end
SHOW.blade[2] = function(_, char, r, d, mine)
	spinStep(char); if mine then Fx.hold(0.65) end
	for i = 0, 1 do task.delay(0.12 + i * 0.18, function() if not r.Parent then return end; slash(CF(r.Position + V3(0, i * 0.9 - 0.6, 0)) * ANG(0, i * 2, 0.12 - i * 0.24), d.r * 0.72, 0, 350, CYAN, 1.8, 0.4); slash(CF(r.Position + V3(0, i * 0.9 - 0.5, 0)) * ANG(0, i * 2, 0.12 - i * 0.24), d.r * 0.88, 0, 350, WHITE, 0.6, 0.3); sound("heavy", r, 1.15 + i * 0.1); ring(ground(r), d.r, CYAN, 0.35); if mine then Fx.kick(0.3) end end) end
end
SHOW.blade[3] = function(_, char, r, d, mine)
	if d.hit then
		pose(char, 5); slash(CFrame.lookAt(d.hit, r.Position) * ANG(math.pi / 2, 0.7, 0), 4.2, 0, 180, GOLD, 1.3, 0.4); slash(CFrame.lookAt(d.hit, r.Position) * ANG(math.pi / 2, -0.7, 0), 4.2, 0, 180, CYAN, 1.3, 0.4); burst(d.hit, 26, GOLD, { speed = 40, size = 1 }); sound("gun", d.hit, 1.6); if mine then Fx.kick(0.9, -5) end; return
	end
	pose(char, 2); if mine then Fx.hold(0.4) end; sound("draw", r, 1.4)
	local b = part(V3(1, 1, 1) * 7, r.CFrame, CYAN, 0.82, Enum.Material.ForceField, BALL); during(d.t, { b }, function() if not r.Parent then return false end; b.CFrame = r.CFrame end, 0.15)
end
SHOW.blade[4] = function(_, char, r, d, mine)
	if mine then Fx.hold(d.t) end
	local list, all = {}, {}
	for i = 1, 46 do local g = i % 3 == 0 and GOLD or i % 3 == 1 and CYAN or C(214, 248, 255); local p = part(V3(0.1, 0.42, 3), CF(0, -500, 0), g, 0.15); table.insert(all, p); table.insert(list, { p, i * 2.4, 3 + (i * 37 % 100) / 100 * (d.r - 5), (i * 53 % 100) / 100 * 9, 5 + (i % 4) * 1.5 }) end
	local nxt, sp = 0, 0
	during(d.t, all, function(age)
		if not r.Parent then return false end
		for _, x in ipairs(list) do local rr = x[3] * math.min(1, age * 3) * (1 - 0.35 * ((age * 0.8 + x[2]) % 1)); x[1].CFrame = CF(ground(r) + V3(0, x[4] * (0.35 + rr / d.r), 0)) * ANG(0, x[2] + age * x[5], 0) * CF(rr, 0, 0) * ANG(0.3, 0, 0.5) end
		if age > nxt then nxt = nxt + 0.4; slash(CF(r.Position + V3(0, math.random() * 3 - 1.5, 0)) * ANG(math.random() * 0.3, math.random() * 6, 0), 5 + math.random() * 8, 0, 300, math.random() < 0.4 and GOLD or CYAN, 1.3, 0.35); ring(ground(r), d.r, CYAN, 0.4); sound("swing", r, 1.4); if mine then Fx.kick(0.15) end end
		if age > sp then sp = sp + 0.72; spinStep(char) end
	end, 0.35)
end
SHOW.gunner[1] = function(_, char, r, d, mine)
	pose(char, 1); if mine then Fx.hold(0.5); Fx.dash(d.dir.Unit * V3(1, 0, 1), 0, 0.2); Fx.kick(1, 5) end
	local a = (F.tip(char) or r.CFrame * CF(0, 1, -3)).Position
	beam(a, d.to, C(255, 236, 170), 0.55, 0.45); beam(a, d.to, FIRE, 1.1, 0.28); burst(a, 16, FIRE, { speed = 30, size = 1.4, life = 0.25 }); burst(d.to, 18, FIRE, { speed = 24, size = 0.9 }); sound("gun", a, 0.7)
	local n = math.min(8, math.floor((d.to - a).Magnitude / 9)); for i = 1, n do task.delay(i * 0.025, function() local at = a:Lerp(d.to, i / (n + 1)); local p = part(V3(0.12, 1, 1), CFrame.lookAt(at, d.to) * ANG(0, math.pi / 2, 0), C(255, 214, 130), 0.45, nil, CYL); fade(p, 0.35, { Size = V3(0.05, 5, 5) }) end) end
end
SHOW.gunner[2] = function(_, _, r, d)
	if d.snap then burst(d.snap + V3(0, 1, 0), 16, C(255, 220, 150), { speed = 24, size = 0.8 }); ring(d.snap, 4, FIRE, 0.3); sound("heavy", d.snap, 0.7); tag(d.foe, d.t, "ติดกับ!", C(255, 214, 120), 20)
	else burst(d.at + V3(0, 0.4, 0), 10, C(180, 160, 130), { tex = "smoke_main", speed = 8, size = 0.8, size2 = 1.6, glow = 0, tr = 0.4, g = 0 }); ring(d.at, 3.4, FIRE, 0.4); sound("draw", d.at, 0.6) end
end
SHOW.gunner[3] = function(_, char, r, d, mine)
	if mine then Fx.hold(0.6); Fx.dash(-d.dir, 16, 0.3, d.dir) end
	F.play(char, "roll", { back = true }); sound("roll", r); burst(ground(r), 12, C(190, 168, 136), { tex = "smoke_main", speed = 12, size = 1, size2 = 2.4, glow = 0, tr = 0.5, life = 0.6, g = 0 })
	task.delay(0.28, function() if not r.Parent then return end; pose(char, 1); local a = (F.tip(char) or r.CFrame * CF(0, 1, -3)).Position; beam(a, d.to, C(255, 226, 150), 0.3, 0.3); burst(a, 12, FIRE, { speed = 26, size = 1.1, life = 0.2 }); burst(d.to, 12, FIRE, { speed = 22, size = 0.8 }); sound("gun", a, 1); if mine then Fx.kick(0.5) end end)
end
SHOW.gunner[4] = function(_, char, r, d)
	pose(char, 2); local last = d.list[#d.list][2]
	local a = part(V3(0.14, d.r * 2, d.r * 2), CF(d.at + V3(0, 0.15, 0)) * FLAT, FIRE, 0.82, nil, CYL); task.delay(last, function() fade(a, 0.3) end)
	for i = 0, 27 do local p = part(V3(0.35, 0.3, d.r * 0.2), CF(d.at + V3(0, 0.3, 0)) * ANG(0, i * 2 * math.pi / 28, 0) * CF(d.r, 0, 0), C(255, 200, 90), 0.1); task.delay(last, function() fade(p, 0.3) end) end
	for _, s in ipairs(d.list) do
		task.delay(s[2] - 0.55, function()
			local from = s[1] + V3(-14, 70, -8); local b = part(V3(1.7, 1.7, 1.7), CF(from), C(50, 42, 38), 0, Enum.Material.Metal, BALL); local tr = part(V3(0.9, 0.9, 1), CF(from), FIRE, 0.3); sound("swing", s[1], 0.6)
			during(0.55, { tr }, function(age) local p = from:Lerp(s[1], math.min(1, age / 0.55)); b.CFrame = CF(p); tr.Size = V3(0.9, 0.9, 9); tr.CFrame = CFrame.lookAt(p, from) * CF(0, 0, -4.5) end, 0.12)
			task.wait(0.55); b:Destroy(); boom(s[1], 8, FIRE)
		end)
	end
end
SHOW.mage[1] = function(_, char, r, d)
	pose(char, 1); sound("draw", r, 1.6); local a = (F.tip(char) or r.CFrame * CF(0, 2, -2)).Position; burst(a, 14, CYAN, { speed = 14, size = 1.2 })
	for i, x in ipairs(d.list) do
		local core, glow = part(V3(1, 1, 1), CF(a), C(240, 255, 250), 0, nil, BALL), part(V3(2, 2, 2), CF(a), i == 2 and GOLD or C(90, 240, 215), 0.55, nil, BALL)
		local off, last, nxt = r.CFrame.RightVector * (i - 2) * 9 + V3(0, 6, 0), a + d.dir * 45, 0
		during(x[2], { core, glow }, function(age)
			local t = x[1] and rootOf(x[1]); if t then last = t.Position end
			local u = math.min(1, age / x[2]); local p = a:Lerp(last, u) + off * math.sin(math.pi * u); core.CFrame, glow.CFrame = CF(p), CF(p)
			if age > nxt then nxt = age + 0.04; local q = part(V3(0.8, 0.8, 0.8), CF(p), glow.Color, 0.5, nil, BALL); fade(q, 0.3, { Size = V3(0.1, 0.1, 0.1) }) end
		end, 0.12)
		task.delay(x[2], function() burst(last, 14, glow.Color, { speed = 26, size = 1.1 }); if x[1] then sound("hit", last, 1.4) end end)
	end
end
SHOW.mage[2] = function(_, char, _, d)
	pose(char, 3); sound("draw", d.at, 0.8); ring(d.at, d.r, C(110, 250, 225), 0.6)
	local all, set = {}, {}
	local function add(size, cf, tr, col, shape) local p = part(size, CF(d.at) * cf, col, tr, nil, shape); table.insert(all, p); table.insert(set, { p, cf, size }); return p end
	add(V3(0.12, d.r * 2, d.r * 2), CF(0, 0.12, 0) * FLAT, 0.84, C(70, 220, 200), CYL)
	for lay, L in ipairs({ { 12, d.r * 0.66, d.r * 0.56, 16, 0.5 }, { 8, d.r * 0.38, d.r * 0.44, 34, 0.35 }, { 6, d.r * 0.17, d.r * 0.26, 56, 0.2 } }) do
		for i = 0, L[1] - 1 do
			local base = ANG(0, (i + lay * 0.5) * 2 * math.pi / L[1], 0) * CF(0, 0.5 + lay * 0.25, -L[2]) * ANG(rad(L[4]), 0, 0); local w = L[3] * 0.42
			-- กลีบเป็นรูปไข่แบน: สีเข้มข้างนอก สีอ่อนข้างใน
			for s = 1, 2 do local p = add(V3(w * (s == 1 and 1 or 0.5), 0.14 + s * 0.05, L[3] * (s == 1 and 1.15 or 0.8)), base, L[5] - (s - 1) * 0.12, s == 2 and C(170, 250, 232) or lay == 3 and C(120, 236, 216) or C(40, 190, 180)); Instance.new("SpecialMesh", p).MeshType = Enum.MeshType.Sphere end
		end
	end
	add(V3(2, 2, 2), CF(0, 1.4, 0), 0.1, C(255, 236, 160), BALL)
	local nxt = 0
	during(d.t - 0.2, all, function(age)
		local u = 1 - (1 - math.min(1, age / 0.5)) ^ 3; local turn = CF(d.at) * ANG(0, age * 0.35, 0)
		for _, x in ipairs(set) do x[1].Size = x[3] * math.max(0.05, u); x[1].CFrame = turn * CF(x[2].Position * u) * x[2].Rotation end
		if age > nxt then nxt = nxt + 0.12; local a, q = math.random() * 6.28, math.sqrt(math.random()) * d.r; local p = part(V3(0.3, 0.3, 0.3), CF(d.at + V3(math.cos(a) * q, 0.6, math.sin(a) * q)), C(170, 255, 220), 0.1, nil, BALL); fade(p, 1.1, { Position = p.Position + V3(0, 6, 0) }) end
	end, 0.5)
end
SHOW.mage[3] = function(_, char, r, d)
	pose(char, 2); sound("swing", r, 1.5); local a = (F.tip(char) or r.CFrame * CF(0, 2, -2)).Position
	for i, m in ipairs(d.list) do
		local t = rootOf(m)
		if t then
			local paper = {}; local function add(size, cf, col, mat) table.insert(paper, { part(size, CF(a), col, 0, mat), cf }) end
			add(V3(1.3, 2.6, 0.06), CF(), C(255, 220, 110), Enum.Material.SmoothPlastic); for _, y in ipairs({ 0.8, 0.3, -0.3, -0.8 }) do add(V3(0.8, 0.12, 0.09), CF(0, y, 0) * ANG(0, 0, y > 0 and 0.35 or -0.35), C(190, 30, 22)) end; add(V3(0.12, 2, 0.09), CF(), C(190, 30, 22))
			local all = {}; for _, p in ipairs(paper) do table.insert(all, p[1]) end
			local fat = math.max(1, m:GetExtentsSize().Y / 6); local stuck
			during(d.t, all, function(age)
				if not t.Parent then return false end
				local goal = t.CFrame * CF(0, 0.5, -1.1 * fat); local u = math.min(1, age / (0.2 + i * 0.04))
				local cf = u < 1 and CF(a:Lerp(goal.Position, u)) * ANG(age * 22, age * 15, 0) or goal; for _, p in ipairs(paper) do p[1].CFrame = cf * p[2] end
				if u >= 1 and not stuck then stuck = true; burst(goal.Position, 10, GOLD, { speed = 16, size = 0.8 }); sound("draw", goal.Position, 1.2) end
			end, 0.25)
		end
	end
	if #d.list == 0 then burst(a, 10, GOLD, { speed = 18, size = 0.8 }) end
end
SHOW.mage[4] = function(_, char, r, d, mine)
	local dark = d.path == "dark"; local col, hi = dark and VIOLET or C(255, 190, 60), dark and C(200, 170, 255) or C(255, 250, 214)
	pose(char, 9); if mine then Fx.hold(0.9) end; sound("draw", r, 0.5)
	local all = {}
	local floor_ = part(V3(0.14, 2, 2), CF(d.at + V3(0, 0.14, 0)) * FLAT, col, 0.86, nil, CYL); table.insert(all, floor_); Tween:Create(floor_, TweenInfo.new(0.55, Enum.EasingStyle.Quad), { Size = V3(0.14, d.r * 2, d.r * 2) }):Play()
	-- ลายวงยันต์บนพื้น
	for k = 0, 1 do for i = 0, 2 do local a0 = k * math.pi / 3 + i * 2 * math.pi / 3; local p, q = d.at + V3(math.cos(a0), 0, math.sin(a0)) * d.r * 0.8, d.at + V3(math.cos(a0 + 2 * math.pi / 3), 0, math.sin(a0 + 2 * math.pi / 3)) * d.r * 0.8; table.insert(all, part(V3(0.35, 0.16, (p - q).Magnitude), CFrame.lookAt(p:Lerp(q, 0.5), q) + V3(0, 0.3, 0), hi, 0.15)) end end
	task.delay(0.6, function()
		sound("slam", d.at, 0.55); if mine or (workspace.CurrentCamera.CFrame.Position - d.at).Magnitude < 70 then Fx.kick(1.1, 6) end
		for i = 0, 2 do local w = ({ 13, 8, 4 })[i + 1]; local p = part(V3(60, w, w), CF(d.at + V3(0, 30, 0)) * FLAT, i == 2 and hi or col, 0.75 - i * 0.22, nil, CYL); Tween:Create(p, TweenInfo.new(1.3, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Size = V3(60, 0.2, 0.2), Transparency = 1 }):Play(); Debris:AddItem(p, 1.4) end
		for i = 1, 3 do task.delay(i * 0.1, function() ring(d.at + V3(0, i * 0.5, 0), d.r * (0.5 + i * 0.17), col, 0.5) end) end
		burst(d.at + V3(0, 3, 0), 50, col, { speed = 60, size = 1.8, life = 0.9, g = dark and -10 or 6 })
		if dark then for i = 1, 7 do local a = i * 0.9; Fx.bolt(d.at + V3(0, 16, 0), d.at + V3(math.cos(a), 0, math.sin(a)) * d.r * 0.8, hi, 0.3) end end
	end)
	during(1.7, all, function() end, 0.5)
end

---------------- เหตุการณ์จากเซิร์ฟเวอร์ ----------------
local function toast(name, sub, color)
	local l = U.label({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.3), Size = OFF(700, 90), RichText = true, TextXAlignment = CENTER, FontFace = U.font, TextSize = 34, TextColor3 = color, TextStrokeTransparency = 0.3, Text = name .. '\n<font size="17" color="#F3F6F7">' .. sub .. "</font>" }, root)
	Tween:Create(l, TweenInfo.new(0.6, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, 2.6), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play(); Debris:AddItem(l, 3.4)
end
Event.OnClientEvent:Connect(function(kind, a, b, c, d)
	if kind == "state" then state = a; dress(); draw()
	elseif kind == "cool" then cdTill[a] = os.clock() + b
	elseif kind == "class" then local k = K.list[a]; for i = 1, 4 do cdTill[i] = 0 end; if not wg.Enabled then toast("คุณเป็น" .. k.name .. "แล้ว", "ท่าอาชีพใช้ในประตูศึก · นอกประตูศึกใช้ท่าที่เรียนจากอาจารย์", k.color) end
	elseif kind == "skill" then
		local char = a.Character; local r = rootOf(char); if not r then return end
		if (r.Position - workspace.CurrentCamera.CFrame.Position).Magnitude > 220 then return end
		SHOW[b][c](a, char, r, d, a == me)
	end
end)
me:GetAttributeChangedSignal("WarGate"):Connect(function() for i = 1, 4 do cdTill[i] = 0 end; dress() end)
Request:FireServer("ready")
