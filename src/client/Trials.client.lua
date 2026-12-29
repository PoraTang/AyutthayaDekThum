-- ด่านทดสอบของอาจารย์ฝั่งผู้เล่น: ป้ายบอกกติกา และภาพของไฟ ซุง ผี เป้า มุก จระเข้ ฟ้าผ่า (ตัดสินที่ server/Trials.lua)
local RS, Players, Run, Tween, Debris, UIS = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("RunService"), game:GetService("TweenService"), game:GetService("Debris"), game:GetService("UserInputService")
local X, TM = require(RS:WaitForChild("Shared"):WaitForChild("Arts")), require(RS.Shared:WaitForChild("TrialMath"))
local U, Icons, Fx = require(script.Parent:WaitForChild("UI")), require(script.Parent:WaitForChild("Icons")), require(script.Parent:WaitForChild("Fx"))
local Event, Request, me = RS:WaitForChild("Event"), RS:WaitForChild("Request"), Players.LocalPlayer
while not Fx.kit do task.wait(0.1) end
local V3, V2, CF, ANG, C, OFF, WHITE, rad = Vector3.new, Vector2.new, CFrame.new, CFrame.Angles, Color3.fromRGB, UDim2.fromOffset, Color3.new(1, 1, 1), math.rad
local part, burst, ring, sound = Fx.part, Fx.burst, Fx.ring, Fx.sound
local M, BALL, CYL, CEN = Enum.Material, Enum.PartType.Ball, Enum.PartType.Cylinder, Enum.TextXAlignment.Center
local HIDE = CF(0, -600, 0)
local FIRE, HOT, GOLD, RED, BLUE = C(255, 106, 30), C(255, 214, 96), C(255, 200, 80), C(255, 64, 48), C(120, 200, 255)
local function now() return workspace:GetServerTimeNow() end
local function flat(v) return V3(v.X, 0, v.Z) end
local function rootPart() local c = me.Character; return c and c:FindFirstChild("HumanoidRootPart") end
local function place(id) return workspace:FindFirstChild("Trial_" .. id, true) end
local on, bag = nil, {} -- ด่านที่กำลังเล่น และของที่ต้องเก็บเมื่อจบ
local function keep(x) table.insert(bag, x); return x end
local function clear() for _, x in ipairs(bag) do if typeof(x) == "Instance" then x:Destroy() elseif typeof(x) == "RBXScriptConnection" then x:Disconnect() else x() end end; bag = {} end

---------------- ป้ายด้านบน ----------------
local gui, root = U.gui("Trial", 4)
local box = U.panel({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0, 62), Size = OFF(430, 92), BackgroundTransparency = 0.2, Visible = false }, root)
local edge = U.new("UIStroke", { Color = GOLD, Thickness = 1.5, Transparency = 0.3 }, box)
local pic = U.new("Frame", { Position = OFF(12, 14), Size = OFF(44, 44), BackgroundTransparency = 1 }, box)
local title = U.label({ Position = OFF(66, 8), Size = OFF(250, 26), FontFace = U.font, TextSize = 20, TextWrapped = false, Text = "" }, box)
local rule = U.label({ Position = OFF(66, 33), Size = OFF(354, 20), TextSize = 14, TextWrapped = false, TextColor3 = U.dim, Text = "" }, box)
local prog = U.label({ Position = OFF(66, 54), Size = OFF(270, 24), FontFace = U.font, TextSize = 17, TextWrapped = false, TextColor3 = GOLD, Text = "" }, box)
local clock = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 52), Size = OFF(90, 28), TextXAlignment = Enum.TextXAlignment.Right, FontFace = U.font, TextSize = 24, TextWrapped = false, Text = "" }, box)
local bar, barBack = U.slim({ Position = UDim2.new(0, 14, 1, -9), Size = UDim2.new(1, -28, 0, 4) }, GOLD, box)
U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -10, 0, 8), Size = OFF(74, 26), Text = "เลิก", TextSize = 14 }, box, function() Request:FireServer("trialQuit") end)
local till, long
local function say(text, color, big)
	local l = U.float({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.new(0.5, 0, 0, 180), Size = OFF(700, 50), TextXAlignment = CEN, FontFace = U.font, TextSize = big and 40 or 26, TextColor3 = color, Text = text }, root)
	Tween:Create(l, TweenInfo.new(0.5, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, big and 1.8 or 1.1), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play(); Debris:AddItem(l, 2.6)
end

---------------- ไฟในถ้ำ และซุงที่ผา (เห็นทุกคนที่อยู่ใกล้) ----------------
local vents, logs = nil, {}
local function fireRoom(t)
	local r = rootPart(); if not r then return end
	if (r.Position - V3(277, 3, -2237)).Magnitude > 120 then if vents then for _, v in pairs(vents) do v.a:Destroy(); v.p:Destroy() end; vents = nil end; return end
	if not vents then
		local m = place("fire"); if not m then return end
		local list = {}
		for i = 0, 4 do for j = 0, 3 do
			local v = m:FindFirstChild(("Vent_%d_%d"):format(i, j), true); if not v then for _, w in pairs(list) do w.a:Destroy(); w.p:Destroy() end; return end
			local a = Instance.new("Attachment"); a.WorldPosition = v.Position + V3(0, 0.3, 0); a.Parent = workspace.Terrain
			local e = Instance.new("ParticleEmitter"); e.Texture, e.Rate, e.Lifetime, e.Speed, e.SpreadAngle, e.LightEmission, e.Enabled = "rbxasset://textures/particles/fire_main.dds", 46, NumberRange.new(0.35, 0.55), NumberRange.new(13, 18), V2(12, 12), 0.9, false
			e.Size, e.Color, e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 3.2), NumberSequenceKeypoint.new(0.5, 4), NumberSequenceKeypoint.new(1, 0.8) }), ColorSequence.new(HOT, FIRE), NumberSequence.new(0.15, 1); e.Parent = a
			local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Enabled = FIRE, 11, 1.4, false; l.Parent = a
			list[i * 4 + j] = { a = a, e = e, l = l, i = i, j = j, p = part(V3(0.2, 4.8, 4.8), CF(v.Position + V3(0, 0.14, 0)) * Fx.FLAT, FIRE, 1, nil, CYL) }
		end end
		vents = list
	end
	for _, v in pairs(vents) do
		local go, soon = TM.fireOn(v.i, v.j, t), TM.fireSoon(v.i, v.j, t)
		if go ~= v.go then v.go = go; v.e.Enabled = go; v.l.Enabled = go; if go and v.i % 2 == 0 and v.j == 1 then sound("swing", v.a.WorldPosition, 0.5) end end
		v.p.Transparency = go and 0.1 or soon and 0.35 or 1
	end
end
local shoved = 0
local function rolling(t)
	local r = rootPart(); if not r then return end
	local c = V3(800, 0, -1990)
	if (r.Position - c).Magnitude > 170 then if logs[1] then for _, l in ipairs(logs) do for _, p in ipairs(l) do p:Destroy() end end; logs = {} end; return end
	for k = 1, TM.LOGS do
		local l = logs[k]
		if not l then l = { part(V3(9, 3.2, 3.2), HIDE, C(122, 80, 48), 0, M.Wood, CYL), part(V3(9.1, 2.4, 2.4), HIDE, C(198, 152, 98), 0, M.Wood, CYL), part(V3(0.6, 3.4, 3.4), HIDE, C(84, 54, 32), 0, M.Wood, CYL) }; logs[k] = l end
		local x, y, u = TM.log(k, t)
		if x then
			local at = c + V3(x, y + 1.6, 24); local cf = CF(at) * ANG(u * 6, 0, 0); l[1].CFrame, l[2].CFrame, l[3].CFrame = cf, cf, cf * CF(2.4, 0, 0)
			local p = r.Position - at
			if math.abs(p.X) < 5.4 and math.abs(p.Y) < 4 and math.abs(p.Z) < 2.7 and os.clock() - shoved > 0.8 then
				shoved = os.clock(); r.AssemblyLinearVelocity = V3(p.X > 0 and 12 or -12, 6, 26); burst(r.Position, 14, C(200, 160, 110), { speed = 18, size = 0.9, glow = 0 }); sound("punch", r, 0.6); Fx.kick(0.9); if on == "tiger" then say("โดนซุง", RED); me:SetAttribute("LogHits", (me:GetAttribute("LogHits") or 0) + 1) end
			end
		else for _, p in ipairs(l) do p.CFrame = HIDE end end
	end
end
Run.Heartbeat:Connect(function() local t = now(); fireRoom(t); rolling(t) end)

---------------- ป่าช้า: โคมถัดไป และเงาที่ตามหลัง ----------------
local mark
local function lantern(n)
	if mark then mark() end
	local m = place("shade"); local w = m and m:FindFirstChild("Way_" .. (n + 1), true); if not w then return end
	local p, q = part(V3(40, 2.2, 2.2), CF(w.Position + V3(0, 20, 0)) * Fx.FLAT, GOLD, 0.72, nil, CYL), part(V3(0.2, 6, 6), CF(w.Position + V3(0, 0.25, 0)) * Fx.FLAT, GOLD, 0.45, nil, CYL)
	mark = function() p:Destroy(); q:Destroy(); mark = nil end
end
local function haunt()
	local all = {}
	for k = 1, 3 do
		local set = {}
		for _, s in ipairs({ { V3(2.4, 5, 1.6), V3(0, 0, 0), C(18, 14, 24), 0.25 }, { V3(1.7, 1.8, 1.7), V3(0, 3.3, 0), C(206, 208, 196), 0.15 }, { V3(2.1, 2.6, 0.8), V3(0, 3, 0.8), C(8, 6, 10), 0.05 }, { V3(0.3, 0.3, 0.2), V3(-0.4, 3.4, -0.88), RED, 0, true }, { V3(0.3, 0.3, 0.2), V3(0.4, 3.4, -0.88), RED, 0, true }, { V3(0.7, 0.4, 0.2), V3(0, 2.8, -0.88), C(30, 4, 6), 0 }, { V3(0.6, 0.6, 3.4), V3(-1.4, 1.2, -1.6), C(196, 200, 188), 0.2 }, { V3(0.6, 0.6, 3.4), V3(1.4, 1.2, -1.6), C(196, 200, 188), 0.2 } }) do table.insert(set, { keep(part(s[1], HIDE, s[3], s[4], s[5] and M.Neon or M.SmoothPlastic)), s[2] }) end
		all[k] = { set = set, at = nil }
	end
	local nxt, way = os.clock() + 1.5, V3(0, 0, 1)
	keep(Run.Heartbeat:Connect(function(dt)
		local r = rootPart(); if not r then return end
		local v = flat(r.AssemblyLinearVelocity); if v.Magnitude > 4 then way = way:Lerp(v.Unit, 1 - math.exp(-dt * 3)) end
		local d = way.Magnitude > 0.1 and way.Unit or V3(0, 0, 1); local s = V3(d.Z, 0, -d.X)
		for k, g in ipairs(all) do
			local want = r.Position - d * (13 + k * 2.4 + math.sin(os.clock() * 0.8 + k) * 2) + s * ((k - 2) * 8) + V3(0, 0.6 + math.sin(os.clock() * 2 + k * 2) * 0.5, 0)
			g.at = g.at and g.at:Lerp(want, 1 - math.exp(-dt * 2.2)) or want
			local cf = CFrame.lookAt(g.at, V3(r.Position.X, g.at.Y, r.Position.Z)); for _, x in ipairs(g.set) do x[1].CFrame = cf * CF(x[2]) end
		end
		if os.clock() > nxt then nxt = os.clock() + 2.6 + math.random() * 2; sound("roll", r.Position - d * 8, 0.35) end
	end))
end

---------------- แผ่นหิน ----------------
local function tile(i, j) local m = place("stone"); return m and m:FindFirstChild(("Tile_%d_%d"):format(i, j), true) end
local base = {}
local function glow(t, c, time)
	if not t then return end; base[t] = base[t] or { t.Color, t.Material, t.CFrame }
	t.Color, t.Material = c, M.Neon; local b = base[t]; local k = (b.n or 0) + 1; b.n = k
	task.delay(time, function() if b.n == k and t.Parent then t.Color, t.Material = b[1], b[2] end end)
end
local function restore() for t, b in pairs(base) do if t.Parent then t.Color, t.Material, t.CFrame, t.CanCollide = b[1], b[2], b[3], true end end; base = {} end

---------------- เป้าบนสะพานเหว ----------------
local aim
local cross = U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Size = OFF(40, 40), BackgroundTransparency = 1, Visible = false }, gui)
do U.new("UIStroke", { Color = WHITE, Thickness = 2, Transparency = 0.15 }, U.round(U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(30, 30), BackgroundTransparency = 1 }, cross), 15)); U.round(U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(5, 5), BackgroundColor3 = RED }, cross), 3) end
local function board()
	local list = {}
	for k, s in ipairs({ { 6, WHITE }, { 4.6, RED }, { 3, WHITE }, { 1.5, RED } }) do list[k] = part(V3(0.3 + k * 0.08, s[1], s[1]), HIDE, s[2], 0, M.SmoothPlastic, CYL) end
	list[5] = part(V3(0.25, 7, 0.25), HIDE, C(92, 62, 38), 0, M.Wood); return list
end
local function drop(a) for _, p in ipairs(a.list) do p:Destroy() end; if aim == a then aim = nil end end
local function shoot(pos)
	local a = aim; if not a or a.shot or now() < a.t0 then return end
	local cam = workspace.CurrentCamera; local ray = cam:ViewportPointToRay(pos.X, pos.Y); a.shot = true
	Request:FireServer("trialShot", a.i, ray.Origin, ray.Direction); local r = rootPart(); if not r then return end
	sound("bow", r, 1); local goal = ray.Origin + ray.Direction * ((a.at or r.Position) - ray.Origin).Magnitude
	local from = r.Position + V3(0, 1.4, 0); local p = part(V3(0.18, 0.18, 3.4), CFrame.lookAt(from, goal), C(230, 200, 140), 0, M.Wood); Tween:Create(p, TweenInfo.new(0.16, Enum.EasingStyle.Linear), { CFrame = CFrame.lookAt(goal, goal + ray.Direction) }):Play(); Debris:AddItem(p, 0.3)
end
local function mouseAt() return UIS:GetMouseLocation() end
UIS.InputBegan:Connect(function(i, busy)
	if on ~= "hawk" or busy then return end
	if i.UserInputType == Enum.UserInputType.MouseButton1 then shoot(mouseAt())
	elseif i.KeyCode == Enum.KeyCode.ButtonR2 then shoot(workspace.CurrentCamera.ViewportSize / 2) end
end)
UIS.TouchTapInWorld:Connect(function(p, busy) if on == "hawk" and not busy then local inset = game:GetService("GuiService"):GetGuiInset(); shoot(p + inset) end end)
Run:BindToRenderStep("TrialSway", Enum.RenderPriority.Camera.Value + 8, function()
	if on ~= "hawk" then if cross.Visible then cross.Visible = false; UIS.MouseIconEnabled = true end; return end
	local cam, t = workspace.CurrentCamera, os.clock()
	if not workspace:GetAttribute("Cam") then cam.CFrame *= ANG(rad(math.sin(t * 1.3) * 0.7), rad(math.sin(t * 0.9) * 0.9), rad(math.sin(t * 1.1) * 1.8)) end
	local pc = UIS.MouseEnabled; cross.Visible = pc; UIS.MouseIconEnabled = not pc; if pc then local m, inset = mouseAt(), game:GetService("GuiService"):GetGuiInset(); cross.Position = OFF(m.X - inset.X, m.Y - inset.Y) end
	local a = aim; if not a then return end
	if now() < a.t0 then for _, p in ipairs(a.list) do p.CFrame = HIDE end; return end
	a.at = TM.target(a.seed, a.i, now(), a.c); local face = CFrame.lookAt(a.at, V3(a.c.X, a.at.Y, a.c.Z))
	for k, p in ipairs(a.list) do p.CFrame = k < 5 and face * ANG(0, rad(90), 0) or face * CF(0, 4, 0.3) end
end)

---------------- มุก และจระเข้ ----------------
local pearls = {}
local function diving(d)
	for i, p in ipairs(d.list) do
		local b, h = keep(part(V3(2.4, 2.4, 2.4), CF(p), C(236, 250, 255), 0, nil, BALL)), keep(part(V3(5, 5, 5), CF(p), BLUE, 0.7, nil, BALL)); local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Parent = BLUE, 26, 2.4, b
		local s = keep(part(V3(12, 0.5, 0.5), CF(p + V3(0, 6, 0)) * Fx.FLAT, BLUE, 0.6, nil, CYL)); pearls[i] = { b, h, s }
	end
	local G, D, W = C(74, 98, 58), C(50, 70, 42), C(240, 236, 214); local all = {}
	for k = 1, TM.CROCS do
		local set = {}; local function a(size, at, c, sway, mat) table.insert(set, { keep(part(size, HIDE, c, 0, mat or M.SmoothPlastic)), at, sway or 0 }) end
		a(V3(4, 2.2, 7), V3(0, 0, 0), G); a(V3(3, 1.8, 3), V3(0, 0, -4.8), G); a(V3(2.4, 0.8, 4.4), V3(0, 0.35, -8), G); a(V3(2.2, 0.6, 4), V3(0, -0.8, -7.7), D); a(V3(2.5, 0.35, 3.8), V3(0, -0.2, -7.9), W); a(V3(0.6, 0.7, 0.6), V3(-0.9, 1.1, -5.6), C(255, 210, 60), 0, M.Neon); a(V3(0.6, 0.7, 0.6), V3(0.9, 1.1, -5.6), C(255, 210, 60), 0, M.Neon)
		for q = 0, 2 do a(V3(3 - q * 0.8, 1.7 - q * 0.4, 3.4), V3(0, 0, 4.8 + q * 3), q % 2 == 0 and G or D, 0.5 + q * 0.7) end; for q = -1, 2 do a(V3(0.7, 0.8, 1), V3(0, 1.4, q * 2.2), D) end; for _, q in ipairs({ -1, 1 }) do a(V3(1.8, 0.6, 1), V3(q * 2.6, -0.8, -2.2), D); a(V3(1.8, 0.6, 1), V3(q * 2.6, -0.8, 2.2), D) end
		all[k] = set
	end
	keep(Run.Heartbeat:Connect(function()
		local t = now()
		for k, set in ipairs(all) do local p, f = TM.croc(k, t, d.c, d.rx, d.rz); local cf = CFrame.lookAt(p, p + f); for _, x in ipairs(set) do x[1].CFrame = cf * CF(x[2] + V3(math.sin(t * 5 - x[2].Z * 0.4) * x[3], 0, 0)) end end
		for _, q in pairs(pearls) do q[2].Size = V3(1, 1, 1) * (5 + math.sin(t * 3) * 0.8) end
	end))
end

---------------- ฟ้าผ่า ----------------
local function strike(d)
	local wait = math.max(0.1, d.at - now())
	for _, at in ipairs(d.list) do
		local y = at + V3(0, 0.55, 0); local a, b = part(V3(0.1, d.r * 2, d.r * 2), CF(y) * Fx.FLAT, RED, 0.72, nil, CYL), part(V3(0.14, 0.6, 0.6), CF(y + V3(0, 0.05, 0)) * Fx.FLAT, RED, 0.35, nil, CYL)
		Tween:Create(b, TweenInfo.new(wait, Enum.EasingStyle.Linear), { Size = V3(0.14, d.r * 2, d.r * 2) }):Play(); Debris:AddItem(a, wait); Debris:AddItem(b, wait + 0.1)
		task.delay(wait, function() Fx.bolt(at + V3(math.random(-6, 6), 60, math.random(-6, 6)), at, WHITE, 0.8); Fx.bolt(at + V3(math.random(-9, 9), 60, math.random(-9, 9)), at, BLUE, 0.5); burst(at + V3(0, 1, 0), 18, BLUE, { speed = 36, size = 1.2 }); ring(y, d.r + 1, BLUE, 0.35) end)
	end
	task.delay(wait, function() if on == "bolt" then sound("slam", d.list[1], 1.2); Fx.kick(0.5) end end)
end

---------------- เหตุการณ์ ----------------
local function finish() on = nil; till = nil; clear(); if mark then mark() end; pearls = {}; restore(); if aim then drop(aim) end; task.delay(1.4, function() if not on then box.Visible = false end end) end
Run.Heartbeat:Connect(function()
	if not till then return end
	local t = math.max(0, till - now()); clock.Text = ("%d"):format(math.ceil(t)); clock.TextColor3 = t < 10 and RED or U.text; bar.Size = UDim2.fromScale(math.clamp(t / long, 0, 1), 1)
end)
Event.OnClientEvent:Connect(function(ev, kind, id, d)
	if ev ~= "trial" then return end
	if kind == "look" then local r, cam = rootPart(), workspace.CurrentCamera; if r and typeof(d) == "Vector3" then cam.CFrame = CFrame.lookAt(r.Position - d * 13 + V3(0, 7, 0), r.Position + d * 8) end; return end
	d = d or {}; local a = X.list[id]
	if kind == "start" then
		if on then finish() end
		on = id; box.Visible = true; title.Text, rule.Text, prog.Text, clock.Text = "ด่าน " .. a.trial, a.rule, "", ""; edge.Color = a.color; barBack.Visible = false; pic:ClearAllChildren(); Icons.draw(a.icon, 44, a.color, pic)
		say(a.trial, a.color, true); if id == "shade" then haunt() end; return
	end
	if d.text and kind ~= "win" and kind ~= "lose" then prog.Text = d.text end
	if d.till then till = d.till; long = math.max(1, till - now()); barBack.Visible = true end
	local r = rootPart()
	if kind == "info" then if d.node then lantern(d.node) end
	elseif kind == "good" then say(d.text, C(130, 230, 140)); if r then sound("draw", r, 1.4) end
	elseif kind == "bad" then say(d.text, RED)
	elseif kind == "win" then prog.Text = "ผ่านด่านแล้ว"; finish()
	elseif kind == "lose" then prog.Text = d.text; say(d.text, RED); finish()
	elseif kind == "path" then restore(); for k, q in ipairs(d.way) do task.delay(0.8 + k * 0.45, function() if on == "stone" then glow(tile(q[1], q[2]), GOLD, 0.75); local t = tile(q[1], q[2]); if t then sound("draw", t.Position, 0.8 + k * 0.08) end end end) end
	elseif kind == "step" then glow(tile(d.i, d.j), C(120, 230, 140), 999); if r then sound("draw", r, 1.5) end
	elseif kind == "drop" then
		local t = tile(d.i, d.j); say(d.text, RED); if t then glow(t, RED, 999); t.CanCollide = false; Tween:Create(t, TweenInfo.new(0.5, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { CFrame = t.CFrame - V3(0, 7, 0) }):Play(); sound("slam", t.Position, 0.9) end
	elseif kind == "target" then if aim then drop(aim) end; aim = { i = d.i, seed = d.seed, t0 = d.t0, c = d.c, list = board() }
	elseif kind == "shot" then
		local q = aim; if q and q.i == d.i then if d.ok then burst(q.at, 26, GOLD, { speed = 30, size = 1.1 }); sound("hit", q.at, 1.2); say("โดนเป้า", C(130, 230, 140)); drop(q) else say("พลาด", RED) end end
	elseif kind == "pearls" then diving(d)
	elseif kind == "pearl" then local q = pearls[d.i]; if q then burst(q[1].Position, 26, BLUE, { speed = 20, size = 1 }); sound("draw", q[1].Position, 1.6); for _, p in ipairs(q) do p:Destroy() end; pearls[d.i] = nil; say(d.text, BLUE) end
	elseif kind == "shove" then if r then r.AssemblyLinearVelocity = d.v; Fx.kick(0.8) end
	elseif kind == "strike" then strike(d) end
end)
