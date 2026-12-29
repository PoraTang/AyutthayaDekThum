-- ควบคุมเรือ/รถม้า/เกวียน ท่านั่งบนหลังสัตว์ ขาเดิน และการเล็งปืนใหญ่
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local UIS = game:GetService("UserInputService")
local CS = game:GetService("CollectionService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local U = require(script.Parent:WaitForChild("UI"))
local Ferry = require(script.Parent:WaitForChild("Ferry"))
local Horse = require(script.Parent:WaitForChild("HorseAnim"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me = Players.LocalPlayer
local gui, root = U.gui("Drive", 2)
local hint = U.label({ AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -140), Size = UDim2.fromOffset(620, 26), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 17, TextStrokeTransparency = 0.3, Text = "" }, root)

---------------- ยานพาหนะ ----------------
local token = 0
local PPS = game:GetService("ProximityPromptService")
-- ความสูงพื้นที่เหยียบได้จริง (ไม่นับหญ้า ของตกแต่ง น้ำ รถ และคน)
local solid = RaycastParams.new(); solid.FilterType, solid.IgnoreWater, solid.RespectCanCollide = Enum.RaycastFilterType.Exclude, true, true
local function skip()
	local t = CS:GetTagged("Vehicle")
	for _, p in ipairs(Players:GetPlayers()) do if p.Character then table.insert(t, p.Character) end end
	solid.FilterDescendantsInstances = t
end
local function ground(x, y, z, up)
	local h = workspace:Raycast(Vector3.new(x, y + (up or 6), z), Vector3.new(0, -(up or 6) - 14, 0), solid)
	return h and h.Position.Y
end
-- จุดที่รถแตะพื้น เทียบกับ Root: r = รัศมีล้อ (nil = เท้าสัตว์ที่ลากอยู่ข้างหน้า)
local function touchPoints(m, body)
	local wheels, beasts = {}, {}
	for _, x in ipairs(m:GetChildren()) do
		if x.Name:match("^Hub%d+$") then table.insert(wheels, { z = body.CFrame:PointToObjectSpace(x.Position).Z, r = x:GetAttribute("R") or 4 })
		elseif x:IsA("Model") and x:FindFirstChild("HNeck") and x:FindFirstChild("Body") then table.insert(beasts, body.CFrame:PointToObjectSpace(x.Body.Position).Z) end
	end
	if #wheels == 0 then return end
	table.sort(wheels, function(a, b) return a.z > b.z end)
	local back, front = wheels[1], wheels[#wheels]
	if back.z - front.z < 3 then if #beasts == 0 then return end; front = { z = beasts[1] } end
	return back, front
end
local function drive(m, startPos, startCF)
	token = token + 1
	local my = token
	PPS.Enabled = false
	local info, body = G.vehicles[m:GetAttribute("Kind")], m:WaitForChild("Root")
	local top, title = m:GetAttribute("Speed") or info.speed, m:GetAttribute("Title") or info.name
	local seat, ap, ao = m:WaitForChild("Driver"), body:WaitForChild("AlignPosition"), body:WaitForChild("AlignOrientation")
	local pos, yaw = startPos, select(2, startCF:ToOrientation())
	local speed, pitch, y = 0, 0, pos.Y
	hint.Text = title .. ": เดินหน้า/ถอยด้วยปุ่มเดิน เลี้ยวซ้ายขวา กระโดดเพื่อลง"
	task.delay(5, function() if token == my then hint.Text = "" end end)
	local params = RaycastParams.new(); params.FilterType = Enum.RaycastFilterType.Exclude; params.IgnoreWater = false
	local function refresh()
		local t = CS:GetTagged("Vehicle")
		for _, p in ipairs(Players:GetPlayers()) do if p.Character then table.insert(t, p.Character) end end
		params.FilterDescendantsInstances = t
	end
	refresh()
	local since = 0
	local back, front = touchPoints(m, body)
	-- ความสูงพื้นใต้จุดแตะ: ล้อกลมลองหลายจุดรอบล้อ จึงไม่จมตรงรอยต่อทางลาดหรือขอบถนน
	local function rest(p, look, c)
		local x, z = p.X - look.X * c.z * math.cos(pitch), p.Z - look.Z * c.z * math.cos(pitch)
		if not c.r then local a, b = ground(x + look.X * 2.5, y, z + look.Z * 2.5), ground(x - look.X * 2.5, y, z - look.Z * 2.5); return a and b and (a + b) / 2 end
		local best
		for i = -2, 2 do local d = i * c.r * 0.32; local h = ground(x + look.X * d, y, z + look.Z * d); if h then h = h + math.sqrt(c.r * c.r - d * d) - c.r; best = best and math.max(best, h) or h end end
		return best
	end
	skip()
	local function floor(p, up)
		local down = Vector3.new(0, -up - 26, 0); local h = workspace:Raycast(p + Vector3.new(0, up, 0), down, params)
		if info.water or h and h.Material ~= Enum.Material.Water then return h end
		for _, o in ipairs({ Vector3.new(0.4, up, 0), Vector3.new(0, up, 0.4) }) do -- ร่องแคบระหว่างแผ่นไม้ ไม่นับว่าเป็นน้ำ
			local q = workspace:Raycast(p + o, down, params); if q and q.Material ~= Enum.Material.Water then return q end
		end
		return h
	end
	local raftAt
	while token == my and m.Parent do
		local dt = math.min(Run.Heartbeat:Wait(), 0.05)
		local off = Ferry.carry(pos) -- อยู่บนแพที่กำลังข้าม: จอดนิ่งและเลื่อนไปกับแพ
		if off then
			if raftAt then pos = pos + (off - raftAt) end
			raftAt, speed = off, 0
			ap.Position, body.CFrame = Vector3.new(pos.X, y, pos.Z), CFrame.new(pos.X, y, pos.Z) * body.CFrame.Rotation
			if not seat.Occupant or seat.Occupant.Parent ~= me.Character then break end
			continue
		elseif raftAt then pos = pos + (Ferry.total - raftAt); raftAt = nil end
		since = since + dt
		if since > 0.6 and (not seat.Occupant or seat.Occupant.Parent ~= me.Character) then break end
		if since % 2 < dt then refresh(); skip() end
		local want = seat.ThrottleFloat * top * (seat.ThrottleFloat < 0 and 0.4 or 1)
		speed = speed + math.clamp(want - speed, -top * 1.4 * dt, top * 0.7 * dt)
		yaw = yaw - seat.SteerFloat * info.turn * dt * math.clamp(math.abs(speed) / 12, 0.35, 1)
		local look = Vector3.new(-math.sin(yaw), 0, -math.cos(yaw))
		local nxt = pos + look * speed * dt
		local dir = speed >= 0 and look or -look
		local nose = nxt + dir * (info.length + 1)
		local ok = true
		if info.water then
			local h = floor(nose, 5)
			ok = h ~= nil and h.Material == Enum.Material.Water
		else
			local h, c = floor(nose, 9), floor(nxt, 9)
			if not h or not c or h.Material == Enum.Material.Water or c.Material == Enum.Material.Water then ok = false
			else
				local wall = workspace:Raycast(nxt + Vector3.new(0, 2.5, 0), dir * (info.length + 2), params)
				if wall and wall.Instance.CanCollide and wall.Normal.Y < 0.5 then ok = false end
				if ok then
					local b = floor(nxt - look * 5, 9)
					local hb, hf = back and rest(nxt, look, back), front and rest(nxt, look, front)
					if hb and hf then -- เอียงตามล้อกับสัตว์ลาก และให้ล้อแตะพื้นพอดี
						pitch = pitch + (math.clamp(math.atan2(hf - hb, back.z - front.z), -0.5, 0.5) - pitch) * math.min(1, dt * 32)
						y = y + speed * math.sin(pitch) * dt
						y = y + (hb + back.r - (back.r - 2) * math.cos(pitch) + back.z * math.sin(pitch) - y) * math.min(1, dt * 32)
						b = nil
					else y = y + (c.Position.Y + 2 - y) * math.min(1, dt * 12) end
					local f2 = floor(nxt + look * 5, 9)
					if b and f2 then pitch = pitch + (math.atan2(f2.Position.Y - b.Position.Y, 10) - pitch) * math.min(1, dt * 8) end
				end
			end
		end
		if ok then pos = Vector3.new(nxt.X, y, nxt.Z) elseif math.abs(speed) > 0.5 then speed = -speed * 0.15 end
		local bob = info.water and math.sin(os.clock() * 1.6) * 0.18 or 0
		ap.Position = Vector3.new(pos.X, y + bob, pos.Z)
		ao.CFrame = CFrame.Angles(0, yaw, 0) * CFrame.Angles(math.clamp(pitch, -0.5, 0.5), 0, info.water and math.sin(os.clock() * 1.1) * 0.02 or 0)
	end
	if token == my then hint.Text = ""; PPS.Enabled = true end
end

---------------- ท่านั่งบนหลังสัตว์ ----------------
local sit
local ST = G.mountStamina
local stam, want, lock, ranAt = ST.max, false, false, 0 -- แรงม้า, กดวิ่งอยู่, เหนื่อยจนวิ่งไม่ได้
local touch = UIS.TouchEnabled and not UIS.MouseEnabled
-- แรงม้า: มุมซ้ายล่างเหนือคำบอกปุ่ม (มือถืออยู่ซ้ายบน เพราะมุมล่างเป็นปุ่มเดิน)
local bar = U.new("Frame", { AnchorPoint = Vector2.new(0, touch and 0 or 1), Position = touch and UDim2.new(0, 20, 0, 8) or UDim2.new(0, 24, 1, -58), Size = UDim2.fromOffset(230, 34), BackgroundTransparency = 1, Visible = false }, root)
local barIcon, paintIcon = require(script.Parent:WaitForChild("Icons")).draw("horse", 30, Color3.new(1, 1, 1), bar)
local barText = U.float({ Position = UDim2.fromOffset(40, 0), Size = UDim2.new(1, -40, 0, 20), TextSize = 14, FontFace = U.font, TextWrapped = false, Text = "" }, bar)
local fill = U.slim({ Position = UDim2.fromOffset(40, 24), Size = UDim2.fromOffset(170, 5) }, U.gold, bar)
local runB
runB = U.button({ AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -24, 1, -112), Size = UDim2.fromOffset(74, 74), Text = "วิ่ง", TextSize = 20, BackgroundTransparency = 0.2, Visible = false }, root, function() want = not want end)
runB:FindFirstChildOfClass("UICorner").CornerRadius = UDim.new(0.5, 0)
local RUN = { [Enum.KeyCode.LeftShift] = true, [Enum.KeyCode.RightShift] = true, [Enum.KeyCode.ButtonL2] = true }
UIS.InputBegan:Connect(function(i) if RUN[i.KeyCode] and not UIS:GetFocusedTextBox() then want = true end end)
UIS.InputEnded:Connect(function(i) if RUN[i.KeyCode] then want = false end end)
UIS.WindowFocusReleased:Connect(function() want = false end)
-- แรงม้า: วิ่งแล้วลด เดินหรือพักแล้วฟื้น หมดแล้ววิ่งไม่ได้จนกว่าจะพักถึงกำหนด
-- วิ่งด้วยเท้า: กด Shift ค้าง (มือถือกดปุ่มวิ่งสลับ) เซิร์ฟเวอร์เป็นคนตั้งความเร็ว
local footRun = false
local function footSprint(char)
	local h = char and char:FindFirstChildOfClass("Humanoid")
	local free = h ~= nil and h.Health > 0 and not char:GetAttribute("Mount") and not char:GetAttribute("Cannon") and not h.SeatPart and not me:GetAttribute("Dressing")
	local on = free and want
	if on ~= footRun then footRun = on; Request:FireServer("run", on) end
	return free, on
end
local function horseStamina(dt)
	local char = me.Character
	local info = char and G.mounts[char:GetAttribute("Mount") or ""]
	local mm, r = char and char:FindFirstChild("MountModel"), char and char:FindFirstChild("HumanoidRootPart")
	local can = info ~= nil
	local now, v = os.clock(), r and r.AssemblyLinearVelocity or Vector3.zero
	local speed = Vector3.new(v.X, 0, v.Z).Magnitude
	local run = can and want and not lock
	if run and speed > (info.walk or G.MOUNT_WALK) + 2 then
		stam = math.max(0, stam - ST.run / (info.stam or 1) * dt); ranAt = now
		if stam <= 0 then lock = true; run = false; if touch then want = false end; hint.Text = info.name .. "เหนื่อยแล้ว เดินพักสักครู่"; task.delay(3, function() if hint.Text:find("เหนื่อย") then hint.Text = "" end end) end
	elseif now - ranAt > 0.7 then stam = math.min(ST.max, stam + (can and speed > 3 and ST.walk or ST.rest) * dt) end
	if lock and stam >= ST.ready then lock = false end
	Horse.run, Horse.tired = run, lock and can
	bar.Visible = can and mm ~= nil; 
	local foot, going = footSprint(char)
	runB.Visible = touch and (can or foot)
	if touch then runB.Position, runB.Size = foot and UDim2.new(1, -196, 1, -130) or UDim2.new(1, -24, 1, -112), UDim2.fromOffset(foot and 58 or 74, foot and 58 or 74) end -- เดินเท้า: หลบปุ่มโจมตี
	if foot then runB.BackgroundColor3, runB.TextColor3 = going and U.gold or U.bg, going and U.ink or U.text end
	if can then
		fill.Size = UDim2.fromScale(stam / ST.max, 1)
		fill.BackgroundColor3 = lock and U.red or U.gold; paintIcon(lock and U.red or Color3.new(1, 1, 1))
		local animal = info.family == "Buffalo" and "ควาย" or info.family == "Elephant" and "ช้าง" or "ม้า"
		barText.Text = lock and animal .. "เหนื่อย ต้องพัก" or "แรง" .. animal
		runB.BackgroundColor3, runB.TextColor3 = run and U.gold or U.bg, run and U.ink or U.text
	end
	me:SetAttribute("HorseStam", math.floor(stam))
end
workspace:GetAttributeChangedSignal("TestRun"):Connect(function() if game:GetService("RunService"):IsStudio() then want = workspace:GetAttribute("TestRun") == true end end)
local function mounted(kind)
	if sit then sit:Stop(); sit = nil end
	local hum = me.Character and me.Character:FindFirstChildOfClass("Humanoid")
	if not kind then want = false end
	if not (kind and hum) then return end
	local a = Instance.new("Animation")
	a.AnimationId = "rbxassetid://178130996"
	-- หุ่น R15 ใช้ท่าคร่อมใน Ride.lua; R6 ใช้ท่านั่งสำเร็จรูป
	local ok, t = pcall(function() return hum.RigType == Enum.HumanoidRigType.R6 and hum:WaitForChild("Animator"):LoadAnimation(a) end)
	if ok and t then sit = t; t.Priority = Enum.AnimationPriority.Action; t.Looped = true; t:Play() end
	hint.Text = touch and ("กดปุ่ม วิ่ง เพื่อให้วิ่ง   กดปุ่ม ลง เพื่อลงจาก" .. G.mounts[kind].name) or ("กด Shift ค้างเพื่อวิ่ง   กด H เพื่อลงจาก" .. G.mounts[kind].name)
	task.delay(6, function() hint.Text = "" end)
	local conn
	conn = hum.StateChanged:Connect(function(_, s)
		if s == Enum.HumanoidStateType.Swimming then Request:FireServer("dismount") end
	end)
	task.spawn(function() while me.Character and me.Character:GetAttribute("Mount") do task.wait(0.5) end; conn:Disconnect() end)
end
-- ท่าของสัตว์ขี่ (HorseAnim) ทุกตัวที่มองเห็น
-- ต้องเป็น PreSimulation: ถ้าตั้ง Motor6D.Transform ใน RenderStepped จะถูกระบบแอนิเมชันล้างทิ้งก่อนแสดงผล
Run.PreSimulation:Connect(function(dt)
	Horse.sweep(); horseStamina(dt)
	for _, p in ipairs(Players:GetPlayers()) do
		local char = p.Character
		local kind = char and char:GetAttribute("Mount")
		local mm, r = kind and char:FindFirstChild("MountModel"), char and char:FindFirstChild("HumanoidRootPart")
		local body = mm and mm:FindFirstChild("Body")
		if body and r then Horse.step(p, char, mm, body, r, dt) end
	end
end)

---------------- ล้อหมุนและสัตว์ลากเดิน ----------------
local carts = {} -- รถทุกคันที่อยู่ในระยะ: รถ -> { root, hubs, animals, ตำแหน่งก่อนหน้า, ระยะที่กลิ้งไป }
local function look(m)
	local r = m.PrimaryPart
	if not r then return end
	local c = { root = r, hubs = {}, animals = {}, last = r.Position, roll = 0, speed = 0 }
	for _, x in ipairs(m:GetChildren()) do
		if x.Name:match("^Hub%d+$") then local j = x:FindFirstChild(x.Name); if j then table.insert(c.hubs, { j, x:GetAttribute("R") or 3 }) end
		elseif x:IsA("Model") and x:FindFirstChild("Body") and x:FindFirstChild("HNeck") then table.insert(c.animals, x) end
	end
	return #c.hubs > 0 and c or nil
end
task.spawn(function()
	while true do
		local at, near = workspace.CurrentCamera.CFrame.Position, {}
		for _, m in ipairs(CS:GetTagged("Vehicle")) do
			local r = m.PrimaryPart
			if r and not G.vehicles[m:GetAttribute("Kind")].water and (r.Position - at).Magnitude < 220 then
				local old = carts[m]
				near[m] = old and old.full and old or look(m)
				if near[m] then near[m].full = #near[m].hubs >= (m:GetAttribute("Hubs") or 2) and #near[m].animals >= (m:GetAttribute("Team") or 1) end
			end
		end
		carts = near
		task.wait(1)
	end
end)
-- สัตว์ลากเหยียบพื้นของตัวเอง: ขึ้นลงทางลาดแล้วเท้าไม่จมและไม่ลอย แม้ตัวรถยังเอียงอีกแบบ
local function stand(c, a, b, dt)
	local j = b:FindFirstChild("MountRoot"); if not j then return end
	c.foot = c.foot or {}
	local st, R = c.foot[a], c.root.CFrame
	if not st then st = { y = 0, p = 0, new = true }; c.foot[a] = st end
	if (math.abs(c.speed) > 0.2 or st.new) and (R.Position - workspace.CurrentCamera.CFrame.Position).Magnitude < 150 then
		local at = R * Vector3.new(j.C0.X, -2, j.C0.Z); local l = Vector3.new(R.LookVector.X, 0, R.LookVector.Z).Unit
		local f, k = ground(at.X + l.X * 2.5, at.Y, at.Z + l.Z * 2.5), ground(at.X - l.X * 2.5, at.Y, at.Z - l.Z * 2.5)
		if f and k then
			local q = st.new and 1 or math.min(1, dt * 14)
			local up, tilt = math.clamp((f + k) / 2 - at.Y, -2.5, 2.5), math.clamp(math.atan2(f - k, 5) - math.asin(math.clamp(R.LookVector.Y, -1, 1)), -0.5, 0.5)
			st.y, st.p, st.new = st.y + (up - st.y) * q, st.p + (tilt - st.p) * q, nil
		end
	end
	if math.abs(st.y) < 0.02 and math.abs(st.p) < 0.004 then return end
	local g = CFrame.new(j.C0.X, -2, j.C0.Z)
	local A = g * CFrame.new(R:VectorToObjectSpace(Vector3.new(0, st.y, 0))) * CFrame.Angles(st.p, 0, 0) * g:Inverse()
	j.Transform = j.C0:Inverse() * A * j.C0 * j.Transform
end
task.spawn(function() while true do skip(); task.wait(2) end end)
Run.PreSimulation:Connect(function(dt)
	for _, c in pairs(carts) do
		if c.root.Parent then
			local p = c.root.Position
			local go = (p - c.last):Dot(c.root.CFrame.LookVector); c.last = p
			if math.abs(go) > 12 then go = 0 end -- ถูกย้ายกลับที่จอด
			c.roll = c.roll + go
			c.speed = c.speed + (go / math.max(dt, 1 / 240) - c.speed) * math.min(1, dt * 8)
			if math.abs(go) > 1e-4 then for _, h in ipairs(c.hubs) do h[1].Transform = CFrame.Angles(-c.roll / h[2], 0, 0) end end
			for _, a in ipairs(c.animals) do local b = a:FindFirstChild("Body"); if b then Horse.pull(a, b, math.abs(c.speed) < 0.3 and 0 or c.speed, dt); stand(c, a, b, dt) end end
		end
	end
end)

---------------- ปืนใหญ่ ----------------
local aim
local cross = U.label({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.42), Size = UDim2.fromOffset(40, 40), Text = "+", TextSize = 40, TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextStrokeTransparency = 0.3, Visible = false }, root)
local function fire()
	if not aim or os.clock() - aim.last < 1.4 then return end
	aim.last = os.clock(); aim.kick = 1
	Request:FireServer("fire", aim.yaw, aim.pitch)
end
local fireB = U.button({ AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -30, 1, -40), Size = UDim2.fromOffset(110, 80), Text = "ยิง!", TextSize = 28, BackgroundColor3 = U.red, Visible = false }, root, fire)
local exitB = U.button({ AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 30, 1, -40), Size = UDim2.fromOffset(120, 54), Text = "เลิกใช้ [Q]", Visible = false }, root, function() Request:FireServer("leaveCannon") end)
local function cannon(base)
	local cam = workspace.CurrentCamera
	local on = base ~= nil
	PPS.Enabled = not on
	cross.Visible, fireB.Visible, exitB.Visible = on, on, on
	if on then
		aim = { base = base, yaw = 0, pitch = 0.12, last = 0, kick = 0 }
		cam.CameraType = Enum.CameraType.Scriptable
		hint.Text = "ลากเมาส์ขวา/ลากนิ้ว หรือกด WASD เพื่อเล็ง  กด Space เพื่อยิง"
	else
		aim = nil; cam.CameraType = Enum.CameraType.Custom; hint.Text = ""; UIS.MouseBehavior = Enum.MouseBehavior.Default
	end
end
UIS.InputChanged:Connect(function(i, busy)
	if not aim or busy then return end
	if i.UserInputType == Enum.UserInputType.Touch then aim.yaw = aim.yaw - i.Delta.X * 0.004; aim.pitch = aim.pitch - i.Delta.Y * 0.004
	elseif i.UserInputType == Enum.UserInputType.MouseMovement and UIS:IsMouseButtonPressed(Enum.UserInputType.MouseButton2) then aim.yaw = aim.yaw - i.Delta.X * 0.003; aim.pitch = aim.pitch - i.Delta.Y * 0.003 end
end)
UIS.InputBegan:Connect(function(i, busy)
	if not aim then return end
	if i.UserInputType == Enum.UserInputType.MouseButton2 then UIS.MouseBehavior = Enum.MouseBehavior.LockCurrentPosition end
	if i.KeyCode == Enum.KeyCode.Space then fire() elseif i.KeyCode == Enum.KeyCode.Q and not busy then Request:FireServer("leaveCannon") end
end)
UIS.InputEnded:Connect(function(i) if aim and i.UserInputType == Enum.UserInputType.MouseButton2 then UIS.MouseBehavior = Enum.MouseBehavior.Default end end)
Run:BindToRenderStep("CannonAim", Enum.RenderPriority.Camera.Value + 1, function(dt)
	if not aim then return end
	local function key(k) return UIS:IsKeyDown(Enum.KeyCode[k]) and 1 or 0 end
	aim.yaw = math.clamp(aim.yaw + (key("A") - key("D")) * dt * 0.7, -1.1, 1.1)
	aim.pitch = math.clamp(aim.pitch + (key("W") - key("S")) * dt * 0.5, -0.35, 0.6)
	aim.kick = math.max(0, aim.kick - dt * 3)
	workspace.CurrentCamera.CFrame = aim.base * CFrame.Angles(0, aim.yaw, 0) * CFrame.Angles(aim.pitch, 0, 0) * CFrame.new(0, 5, 13 + aim.kick * 2) * CFrame.Angles(-0.06, 0, 0)
end)

Event.OnClientEvent:Connect(function(kind, a, b, c)
	if kind == "drive" then task.spawn(drive, a, b, c) elseif kind == "mount" then mounted(a) elseif kind == "cannon" then cannon(a) end
end)
