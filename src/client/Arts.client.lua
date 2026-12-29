-- วิชาจากอาจารย์ฝั่งผู้เล่น: เอฟเฟกต์ของ 8 ท่า และหน้าใส่สกิล (กติกาอยู่ที่ server/Arts.lua)
local RS, Players, Run, Tween, Debris, UIS = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("RunService"), game:GetService("TweenService"), game:GetService("Debris"), game:GetService("UserInputService")
local X = require(RS:WaitForChild("Shared"):WaitForChild("Arts"))
local F, U, Icons, Fx = require(script.Parent:WaitForChild("Fighter")), require(script.Parent:WaitForChild("UI")), require(script.Parent:WaitForChild("Icons")), require(script.Parent:WaitForChild("Fx"))
local Event, Request, me = RS:WaitForChild("Event"), RS:WaitForChild("Request"), Players.LocalPlayer
while not Fx.kit do task.wait(0.1) end
local V3, V2, CF, ANG, C, OFF, WHITE, rad = Vector3.new, Vector2.new, CFrame.new, CFrame.Angles, Color3.fromRGB, UDim2.fromOffset, Color3.new(1, 1, 1), math.rad
local kit, part, burst, ring, sound = Fx.kit, Fx.part, Fx.burst, Fx.ring, Fx.sound
local rootOf, fade, during, ground, slash, pose, tag = kit.rootOf, kit.fade, kit.during, kit.ground, kit.slash, kit.pose, kit.tag
local BALL, M = Enum.PartType.Ball, Enum.Material
local FIRE, HOT, GOLD, BLUE, SEA, VIOLET = C(255, 110, 36), C(255, 206, 84), C(255, 196, 70), C(110, 196, 255), C(60, 170, 226), C(150, 90, 240)
local function flat(v) return V3(v.X, 0, v.Z) end

---------------- เอฟเฟกต์  (char, r, d, mine) ----------------
local SHOW = {}
function SHOW.fist(char, r, d, mine)
	if mine then Fx.hold(0.7); Fx.dash(d.dir, 5, 0.22) end
	kit.spinStep(char); sound("swing", r, 0.8)
	task.delay(0.16, function()
		if not r.Parent then return end
		slash(CFrame.lookAt(r.Position + V3(0, 0.6, 0), r.Position + d.dir + V3(0, 0.6, 0)) * ANG(0, 0, 0.16), 6.4, -130, 130, C(255, 84, 60), 2, 0.4); slash(CFrame.lookAt(r.Position, r.Position + d.dir) * ANG(0, 0, 0.1), 5, -120, 120, C(255, 214, 150), 0.8, 0.32)
		sound("punch", r, 0.8); burst(r.Position + d.dir * 6, 16, C(255, 120, 80), { speed = 26, size = 1 }); ring(ground(r), 8, C(255, 90, 60), 0.35); if mine then Fx.kick(0.7) end
	end)
end
function SHOW.tiger(char, r, d, mine)
	if mine then Fx.hold(0.8); Fx.dash(d.dir, d.dist, 0.42); local v = r.AssemblyLinearVelocity; r.AssemblyLinearVelocity = V3(v.X, 34, v.Z) end
	pose(char, 1); sound("roll", r, 0.8)
	for i = 1, 7 do task.delay(i * 0.05, function() if r.Parent then local p = part(V3(1.4, 1.4, 1.4), r.CFrame * ANG(i, i, 0), C(255, 160, 60), 0.5); fade(p, 0.35, { Size = V3(0.1, 0.1, 0.1) }) end end) end
	task.delay(0.46, function()
		if not r.Parent then return end
		local at = ground(r) + d.dir * 3; sound("slam", at, 1); if mine then Fx.kick(0.9) end
		for q = -1, 1 do slash(CFrame.lookAt(at + V3(0, 3 + q * 1.1, 0), at + d.dir + V3(0, 3 + q * 1.1, 0)) * ANG(0, 0, 0.7), 5.4, -70, 70, q == 0 and HOT or C(255, 146, 50), 1.1, 0.4) end
		ring(at, d.r, C(255, 170, 70), 0.45); burst(at + V3(0, 1, 0), 24, C(200, 170, 120), { tex = "smoke_main", speed = 20, size = 1.4, size2 = 3, glow = 0, tr = 0.4, g = 0, life = 0.6 })
	end)
end
function SHOW.fire(char, r, d, mine)
	if d.foe then -- ศัตรูติดไฟ
		local t = rootOf(d.foe); if not t then return end
		local a = Instance.new("Attachment"); a.Parent = t; local e = Instance.new("ParticleEmitter"); e.Texture, e.Rate, e.Lifetime, e.Speed, e.LightEmission = "rbxasset://textures/particles/fire_main.dds", 26, NumberRange.new(0.3, 0.6), NumberRange.new(3, 6), 0.8
		e.Size, e.Color, e.Acceleration = NumberSequence.new(1.8, 0), ColorSequence.new(HOT, FIRE), V3(0, 8, 0); e.Parent = a; task.delay(d.t, function() e.Enabled = false; Debris:AddItem(a, 1) end); return
	end
	if mine then Fx.hold(0.9) end
	pose(char, 2); sound("slam", r, 1.5)
	local nxt = 0
	during(0.65, {}, function(age)
		if not r.Parent then return false end
		if age < nxt then return end; nxt = age + 0.03
		for _ = 1, 3 do
			local spread = ANG(rad(math.random(-9, 9)), rad(math.random(-24, 24)), 0); local from = r.Position + V3(0, 1.6, 0) + d.dir * 2; local dir = (CFrame.lookAt(from, from + d.dir) * spread).LookVector
			local s = 0.8 + math.random() * 0.8; local p = part(V3(s, s, s), CFrame.lookAt(from, from + dir) * ANG(math.random() * 3, 0, math.random() * 3), math.random() < 0.4 and HOT or FIRE, 0.1)
			Tween:Create(p, TweenInfo.new(0.5, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { CFrame = p.CFrame.Rotation + from + dir * d.r * (0.7 + math.random() * 0.35), Size = V3(1, 1, 1) * (3 + math.random() * 2), Transparency = 1 }):Play(); Debris:AddItem(p, 0.55)
		end
		if mine then Fx.kick(0.08) end
	end)
	burst(r.Position + d.dir * 5, 24, FIRE, { tex = "fire_main", speed = 34, size = 2.4, size2 = 0.5, life = 0.6, g = 6 })
end
local ghosts = {} -- คนที่หายตัวอยู่
function SHOW.shade(char, r, d)
	if d.off then ghosts[char] = nil; burst(r.Position, 18, VIOLET, { tex = "smoke_main", speed = 16, size = 1.4, size2 = 2.8, tr = 0.3, g = 0 }); return end
	sound("draw", r, 0.5); burst(r.Position, 26, VIOLET, { tex = "smoke_main", speed = 14, size = 1.6, size2 = 3.4, tr = 0.3, g = 2 }); ring(ground(r), 7, VIOLET, 0.5)
	local mark = {}; ghosts[char] = mark; local mine = char == me.Character; local nxt = 0
	local conn; local t0 = os.clock()
	conn = Run.RenderStepped:Connect(function()
		local on = ghosts[char] == mark and os.clock() - t0 < d.t and char.Parent
		for _, p in ipairs(char:GetDescendants()) do if p:IsA("BasePart") and p.Name ~= "HumanoidRootPart" then p.LocalTransparencyModifier = on and (mine and 0.7 or 0.94) or 0 end end
		if on and os.clock() > nxt and r.Parent then nxt = os.clock() + 0.16; local p = part(V3(0.4, 0.4, 0.4), CF(r.Position + V3(math.random() * 3 - 1.5, math.random() * 4 - 2, math.random() * 3 - 1.5)), VIOLET, 0.35); fade(p, 0.6, { Size = V3(0.05, 0.05, 0.05), Position = p.Position + V3(0, 2, 0) }) end
		if not on then conn:Disconnect(); if ghosts[char] == mark then ghosts[char] = nil end end
	end)
end
function SHOW.stone(char, r, d, mine)
	pose(char, 3); sound("slam", r, 0.6); ring(ground(r), 7, GOLD, 0.5); if mine then Fx.kick(0.6) end
	local hl = Instance.new("Highlight"); hl.FillColor, hl.FillTransparency, hl.OutlineColor, hl.OutlineTransparency, hl.DepthMode, hl.Adornee, hl.Parent = C(146, 152, 148), 0.12, GOLD, 0.35, Enum.HighlightDepthMode.Occluded, char, Fx.folder
	Debris:AddItem(hl, d.t)
	local all = {}; for i = 1, 8 do all[i] = part(V3(1, 0.9, 1.1) * (0.7 + i % 3 * 0.2), CF(0, -500, 0), i % 2 == 0 and C(142, 147, 144) or C(110, 118, 114), 0, M.Slate) end
	during(d.t, all, function(age) if not r.Parent then return false end; local up = math.min(1, age / 0.3); for i, p in ipairs(all) do local a = i * math.pi / 4 + age * 1.3; p.CFrame = CF(ground(r) + V3(math.cos(a) * 3.4, up * (2.6 + math.sin(age * 2 + i) * 0.5), math.sin(a) * 3.4)) * ANG(age + i, age * 0.7, 0) end end, 0.3)
	task.delay(d.t, function() if r.Parent then burst(r.Position, 14, C(150, 150, 140), { tex = "smoke_main", speed = 12, size = 1, size2 = 2, glow = 0, tr = 0.4 }) end end)
end
local function bird()
	local all, set = {}, {}
	local function p(size, cf, c, wing) local x = part(size, CF(0, -500, 0), c, 0, M.SmoothPlastic); table.insert(all, x); table.insert(set, { x, cf, wing }) end
	local B, B2 = C(138, 90, 48), C(90, 58, 34)
	p(V3(1, 0.9, 3), CF(), B); p(V3(0.9, 0.9, 1), CF(0, 0.3, -1.8), B); p(V3(0.3, 0.35, 0.6), CF(0, 0.15, -2.5), C(224, 160, 48)); p(V3(1.4, 0.16, 1.6), CF(0, 0, 2.1), B2); p(V3(0.8, 0.3, 1.4), CF(0, -0.5, -0.4), C(240, 226, 196))
	for _, s in ipairs({ -1, 1 }) do p(V3(2.8, 0.18, 1.8), CF(s * 1.7, 0.2, 0), B, s); p(V3(2.6, 0.14, 1.3), CF(s * 4.2, 0.2, 0.3), B2, s) end
	return all, function(cf, flap) for _, x in ipairs(set) do x[1].CFrame = cf * (x[3] and ANG(0, 0, x[3] * flap) or CF()) * x[2] end end
end
function SHOW.hawk(char, r, d, mine)
	pose(char, 1); sound("bow", r, 0.7); if mine then Fx.hold(0.4) end
	local all, move = bird(); local a = r.Position + V3(0, 16, 0) - flat(r.CFrame.LookVector) * 8; local goal = d.at
	during(1.15, all, function(age)
		local t = d.foe and rootOf(d.foe); if t then goal = t.Position end
		local u = age / 0.55; local p, look
		if u < 1 then local e = u * u; p = a:Lerp(goal + V3(0, 1, 0), e); look = goal + V3(0, 0.5, 0) else local v = (u - 1); local out = flat(goal - a); out = out.Magnitude > 1 and out.Unit or V3(0, 0, -1); p = goal + out * v * 22 + V3(0, 1 + v * v * 18, 0); look = p + out * 4 + V3(0, 3, 0) end
		if (look - p).Magnitude > 0.1 then move(CFrame.lookAt(p, look), u < 1 and 0.5 or math.sin(age * 24) * 0.6) end
	end, 0.2)
	task.delay(0.55, function()
		burst(goal, 18, HOT, { speed = 28, size = 1.1 }); sound("hit", goal, 1.2); if mine then Fx.kick(0.5) end
		if d.foe and rootOf(d.foe) then
			slash(CFrame.lookAt(goal, goal + flat(goal - a) + V3(0, 0, 0.01)) * ANG(0, 0, 0.8), 3.6, -70, 70, HOT, 0.9, 0.35)
			local t = rootOf(d.foe); local q = part(V3(1.3, 1.3, 1.3), CF(0, -500, 0), C(255, 70, 50), 0.1); local fat = d.foe:GetExtentsSize().Y / 2
			during(d.t, { q }, function(age) if not t.Parent then return false end; q.CFrame = CF(t.Position + V3(0, fat + 2.6 + math.sin(age * 4) * 0.25, 0)) * ANG(0, age * 3, 0) * ANG(rad(45), 0, rad(35)) end, 0.2)
		end
	end)
end
function SHOW.naga(char, r, d, mine)
	if mine then Fx.hold(0.7) end; pose(char, 3); sound("hit", r, 0.5)
	local base, side = ground(r), V3(d.dir.Z, 0, -d.dir.X); local all, set = {}, {}
	local face = CFrame.lookAt(Vector3.zero, d.dir)
	for i = -5, 5 do
		local h = 7.5 - math.abs(i) * 0.55; local w = d.wide / 5
		for k, q in ipairs({ { V3(w, h, 3), 0, SEA, 0.25 }, { V3(w, 1.4, 3), -1.6, C(140, 224, 250), 0.1 }, { V3(w, 0.7, 1.4), -3.1, WHITE, 0.05 } }) do local p = part(q[1], CF(0, -500, 0), q[3], q[4], k == 1 and M.Glass or M.SmoothPlastic); table.insert(all, p); table.insert(set, { p, side * i * w, k == 1 and h / 2 or h - (k == 2 and 0.4 or 1), q[2] + math.abs(i) * 0.35, i }) end
	end
	-- หัวนาคบนยอดคลื่น
	for _, q in ipairs({ { V3(2.2, 6, 2.2), V3(0, 9, 0.6) }, { V3(2.6, 2.4, 4.4), V3(0, 12.4, -1) }, { V3(0.6, 4, 0.8), V3(0, 15, 0.6), GOLD }, { V3(0.5, 2.6, 0.6), V3(1, 14.4, 0.8), GOLD }, { V3(0.5, 2.6, 0.6), V3(-1, 14.4, 0.8), GOLD }, { V3(2.8, 0.5, 0.5), V3(0, 12.9, -2.6), C(255, 230, 120) } }) do local p = part(q[1], CF(0, -500, 0), q[3] or C(40, 140, 200), 0, q[3] and M.Neon or M.SmoothPlastic); table.insert(all, p); table.insert(set, { p, face:VectorToWorldSpace(V3(q[2].X, 0, 0)), q[2].Y, q[2].Z, 0 }) end
	local nxt = 0
	during(d.t, all, function(age)
		local u = age / d.t; local go = d.dist * u; local up = math.min(1, age / 0.16) * (u > 0.82 and (1 - u) / 0.18 or 1)
		for _, x in ipairs(set) do local p = base + d.dir * (go - x[4]) + x[2]; x[1].CFrame = CF(p + V3(0, (x[3]) * up - (1 - up) * 3 + math.sin(age * 16 + x[5]) * 0.25, 0)) * face.Rotation end
		if age > nxt then nxt = age + 0.07; burst(base + d.dir * (go + 2) + side * (math.random() * 2 - 1) * d.wide * 0.8 + V3(0, 1.5, 0), 8, C(190, 236, 255), { speed = 18, size = 1, life = 0.6 }) end
		if mine then Fx.kick(0.06) end
	end, 0.25)
end
function SHOW.bolt(char, r, d, mine)
	pose(char, 3); sound("draw", r, 0.5); if mine then Fx.hold(0.6) end
	local mid = d.list[1] and d.list[1][2] or d.at; local cloud = {}
	for i = 1, 6 do cloud[i] = part(V3(16 - i, 3, 11 - i), CF(mid + V3((i * 7) % 11 - 5, 34 + (i % 3) * 2, (i * 5) % 9 - 4)), C(60, 66, 92), 0.15, M.SmoothPlastic) end
	during(1.5, cloud, function() end, 0.4)
	local from = mid + V3(0, 34, 0)
	for i, x in ipairs(d.list) do
		task.delay(0.35 + i * 0.22, function()
			local t = rootOf(x[1]); local at = t and t.Position or x[2]
			for k = 0, 2 do Fx.bolt(at + V3(k * 1.4 - 1.4, 34, k), at, k == 1 and WHITE or BLUE, 0.7 - k * 0.12) end
			if i > 1 then Fx.bolt(from, at, BLUE, 0.4) end; from = at
			burst(at, 22, BLUE, { speed = 38, size = 1.3 }); ring(at - V3(0, 2.6, 0), 7, BLUE, 0.4); sound("slam", at, 1.3 + i * 0.1); if mine then Fx.kick(0.8) end
		end)
	end
end

---------------- หน้าใส่สกิล ----------------
local gui, root = U.gui("Arts", 6); gui.IgnoreGuiInset, gui.Enabled = true, false
local state, pick, slotOf = nil, "fist", 1
local back = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 0.45, Text = "", AutoButtonColor = false, Active = true }, root)
local box = U.panel({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(1080, 600), BackgroundTransparency = 0.05, Active = true }, back); U.new("UIStroke", { Color = U.gold, Thickness = 1.5 }, box)
U.label({ Position = OFF(26, 12), Size = OFF(300, 38), FontFace = U.font, TextSize = 28, TextColor3 = U.gold, Text = "สกิลของเรา" }, box)
local count = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -78, 0, 16), Size = OFF(560, 30), TextXAlignment = Enum.TextXAlignment.Right, TextSize = 17, TextColor3 = U.dim, Text = "" }, box)
local function close() gui.Enabled = false; me:SetAttribute("Upgrading", nil) end
U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 12), Size = OFF(46, 38), Text = "X" }, box, close)
local function card(x, y, w, h, p) return U.round(U.new("Frame", { Position = OFF(x, y), Size = OFF(w, h), BackgroundColor3 = U.bg2, BackgroundTransparency = 0.25 }, p or box), 12) end
local top = card(22, 60, 660, 120); U.label({ Position = OFF(16, 6), Size = OFF(620, 24), TextSize = 16, TextColor3 = U.dim, Text = "ช่องใส่สกิล ใส่ได้ 4 ท่า เลือกท่าด้านล่าง แล้วกดเลขช่องทางขวา" }, top)
local CEN = Enum.TextXAlignment.Center
local slots, cards = {}, {}
local function disc(parent, x, y, s) local b = U.new("TextButton", { AnchorPoint = V2(0.5, 0.5), Position = OFF(x, y), Size = OFF(s, s), BackgroundColor3 = U.bg, Text = "", AutoButtonColor = true }, parent); U.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, b); return b, U.new("UIStroke", { Color = WHITE, Thickness = 2, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b) end
local function icon(b, name, s, c) if b:FindFirstChild("Icon") then b.Icon:Destroy() end; if name then local i = Icons.draw(name, s, c, b); i.AnchorPoint, i.Position = V2(0.5, 0.5), UDim2.fromScale(0.5, 0.5) end end
local draw
for i = 1, X.SLOTS do
	local b, e = disc(top, 90 + (i - 1) * 160, 62, 54); local n = U.label({ AnchorPoint = V2(0.5, 0), Position = OFF(90 + (i - 1) * 160, 91), Size = OFF(156, 24), TextXAlignment = CEN, TextSize = 15, TextWrapped = false, Text = "" }, top)
	U.float({ AnchorPoint = V2(1, 1), Position = UDim2.new(1, 4, 1, 4), Size = OFF(18, 18), TextXAlignment = CEN, FontFace = U.font, TextSize = 16, ZIndex = 5, Text = tostring(i) }, b); slots[i] = { b, e, n }
	b.Activated:Connect(function() local w = state and state.arts and state.arts.wear[tostring(i)]; if w then pick = w end; slotOf = i; draw() end)
end
for n, id in ipairs(X.order) do
	local a = X.list[id]; local f = U.new("TextButton", { Position = OFF(22 + ((n - 1) % 4) * 167, 192 + math.floor((n - 1) / 4) * 198), Size = OFF(159, 190), BackgroundColor3 = U.bg2, BackgroundTransparency = 0.25, Text = "", AutoButtonColor = true }, box); U.round(f, 12)
	local e = U.new("UIStroke", { Color = U.gold, Thickness = 2, Transparency = 1, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, f); local b, be = disc(f, 79, 66, 92); b.Active, b.Interactable = false, false
	U.label({ Position = OFF(4, 120), Size = OFF(151, 26), TextXAlignment = CEN, FontFace = U.font, TextSize = 18, TextWrapped = false, Text = a.name }, f); local s = U.label({ Position = OFF(4, 146), Size = OFF(151, 38), TextXAlignment = CEN, TextYAlignment = Enum.TextYAlignment.Top, TextSize = 13, Text = "" }, f)
	cards[id] = { f, e, b, be, s }; f.Activated:Connect(function() pick = id; draw() end)
end
local side = card(694, 60, 364, 522); local big, bigE = disc(side, 182, 92, 130); big.Active, big.Interactable = false, false
local function line(y, h, size, o) o.Position, o.Size, o.TextSize = OFF(20, y), OFF(324, h), size; return U.label(o, side) end
local nm, from, what, cd, need = line(166, 40, 27, { FontFace = U.font, TextColor3 = U.gold, Text = "" }), line(204, 24, 16, { TextColor3 = U.dim, Text = "" }), line(232, 52, 18, { TextYAlignment = Enum.TextYAlignment.Top, Text = "" }), line(284, 24, 16, { TextColor3 = U.dim, Text = "" }), line(312, 100, 16, { TextYAlignment = Enum.TextYAlignment.Top, Text = "" })
local ask = line(414, 24, 16, { TextColor3 = U.dim, Text = "ใส่ช่องไหน" }); local put = {}
for i = 1, X.SLOTS do put[i] = U.button({ Position = OFF(20 + (i - 1) * 82, 442), Size = OFF(74, 58), Text = tostring(i), TextSize = 24 }, side, function()
	local w = state and state.arts and state.arts.wear or {}; Request:FireServer("artWear", i, w[tostring(i)] ~= pick and pick or nil)
end) end
local function owned(id) return state and state.arts and (state.free or state.arts.own[id]) end
function draw()
	if not (gui.Enabled and state) then return end
	local ar = state.arts or { own = {}, wear = {} }; local n = 0; for _ in pairs(ar.own) do n += 1 end
	count.Text = state.free and "โหมดทดสอบใน Studio ใส่ได้ทุกท่า · เรียนแล้ว " .. n .. " จาก 8" or "เรียนแล้ว " .. n .. " จาก 8"
	for i, s in ipairs(slots) do local id = ar.wear[tostring(i)]; local a = id and X.list[id]; icon(s[1], a and a.icon, 28, a and a.color); s[2].Color, s[2].Transparency = a and a.color or WHITE, a and 0 or 0.6; s[3].Text = a and a.name or "ว่าง"; s[3].TextColor3 = a and U.text or U.dim end
	for id, c in pairs(cards) do
		local a, on = X.list[id], owned(id); local at; for i = 1, X.SLOTS do if ar.wear[tostring(i)] == id then at = i end end
		c[2].Transparency = id == pick and 0 or 1; icon(c[3], a.icon, 46, on and a.color or C(84, 92, 98)); c[4].Color, c[4].Transparency = a.color, on and 0 or 0.75
		c[5].Text = at and "ใส่ช่อง " .. at .. " อยู่" or on and "เรียนแล้ว" or a.place; c[5].TextColor3 = at and C(120, 220, 130) or on and U.dim or U.gold
	end
	local a, on = X.list[pick], owned(pick); icon(big, a.icon, 72, a.color); bigE.Color = a.color; nm.Text, from.Text, what.Text, cd.Text = a.name, "เรียนจาก " .. a.teacher, a.about, "พัก " .. a.cd .. " วินาที"
	need.Text = (ar.own[pick] and "" or ("ด่าน %s: %s\nที่ %s\n%s\nเลเวล %d ขึ้นไป"):format(a.trial, a.rule, a.place, a.way, a.level)); ask.Text = on and "ใส่ช่องไหน (กดซ้ำเพื่อถอด)" or "ผ่านด่านก่อน จึงใส่ช่องได้"
	for i, b in ipairs(put) do local w = ar.wear[tostring(i)] == pick; b.Visible = on == true; b.BackgroundColor3 = w and U.gold or U.bg; b.TextColor3 = w and U.ink or U.text end
end
me:GetAttributeChangedSignal("OpenArts"):Connect(function() if gui.Enabled then close() elseif not me:GetAttribute("Upgrading") and me:GetAttribute("HudPlay") then gui.Enabled = true; me:SetAttribute("Upgrading", "arts"); draw() end end)

Event.OnClientEvent:Connect(function(kind, a, b, c)
	if kind == "state" then state = a; draw()
	elseif kind == "art" then
		local char = a.Character; local r = rootOf(char); if not r or (r.Position - workspace.CurrentCamera.CFrame.Position).Magnitude > 260 then return end
		SHOW[b](char, r, c, a == me)
	elseif kind == "artgot" then
		local k = X.list[a]; pick = a
		local l = U.label({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.28), Size = OFF(760, 96), RichText = true, TextXAlignment = CEN, FontFace = U.font, TextSize = 34, TextColor3 = k.color, TextStrokeTransparency = 0, Text = "ได้วิชา " .. k.name .. '\n<font size="19" color="#FFFFFF">กด ' .. (U.touch and "ปุ่มวิชา" or "U") .. " เพื่อเลือกช่องใส่สกิล</font>" }, U.gui("ArtGot", 9)); local holder = select(1, l:FindFirstAncestorOfClass("ScreenGui"))
		Tween:Create(l, TweenInfo.new(0.7, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, 3.4), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play(); Debris:AddItem(holder, 4.4)
		local r = rootOf(me.Character); if r then sound("draw", r, 1.5); ring(ground(r), 12, k.color, 0.8); burst(r.Position, 40, k.color, { speed = 30, size = 1.2, life = 0.9 }) end
	end
end)
