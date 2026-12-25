-- ควบคุมเรือ/รถม้า/เกวียน ท่านั่งบนหลังสัตว์ ขาเดิน และการเล็งปืนใหญ่
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local UIS = game:GetService("UserInputService")
local CS = game:GetService("CollectionService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local U = require(script.Parent:WaitForChild("UI"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me = Players.LocalPlayer
local gui, root = U.gui("Drive", 2)
local hint = U.label({ AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -90), Size = UDim2.fromOffset(520, 26), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 17, TextStrokeTransparency = 0.3, Text = "" }, root)

---------------- ยานพาหนะ ----------------
local token = 0
local PPS = game:GetService("ProximityPromptService")
local function drive(m, startPos, startCF)
	token = token + 1
	local my = token
	PPS.Enabled = false
	local info, body = G.vehicles[m:GetAttribute("Kind")], m:WaitForChild("Root")
	local seat, ap, ao = m:WaitForChild("Driver"), body:WaitForChild("AlignPosition"), body:WaitForChild("AlignOrientation")
	local pos, yaw = startPos, select(2, startCF:ToOrientation())
	local speed, pitch, y = 0, 0, pos.Y
	hint.Text = info.name .. ": เดินหน้า/ถอยด้วยปุ่มเดิน เลี้ยวซ้ายขวา กระโดดเพื่อลง"
	task.delay(5, function() if token == my then hint.Text = "" end end)
	local params = RaycastParams.new(); params.FilterType = Enum.RaycastFilterType.Exclude; params.IgnoreWater = false
	local function refresh()
		local t = CS:GetTagged("Vehicle")
		for _, p in ipairs(Players:GetPlayers()) do if p.Character then table.insert(t, p.Character) end end
		params.FilterDescendantsInstances = t
	end
	refresh()
	local since = 0
	local function floor(p, up) return workspace:Raycast(p + Vector3.new(0, up, 0), Vector3.new(0, -up - 26, 0), params) end
	while token == my and m.Parent do
		local dt = math.min(Run.Heartbeat:Wait(), 0.05)
		since = since + dt
		if since > 0.6 and (not seat.Occupant or seat.Occupant.Parent ~= me.Character) then break end
		if since % 2 < dt then refresh() end
		local want = seat.ThrottleFloat * info.speed * (seat.ThrottleFloat < 0 and 0.4 or 1)
		speed = speed + math.clamp(want - speed, -info.speed * 1.4 * dt, info.speed * 0.7 * dt)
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
					y = y + (c.Position.Y + 2 - y) * math.min(1, dt * 12)
					local f2 = floor(nxt + look * 5, 9)
					if b and f2 then pitch = pitch + (math.atan2(f2.Position.Y - b.Position.Y, 10) - pitch) * math.min(1, dt * 8) end
				end
			end
		end
		if ok then pos = nxt elseif math.abs(speed) > 0.5 then speed = -speed * 0.15 end
		local bob = info.water and math.sin(os.clock() * 1.6) * 0.18 or 0
		ap.Position = Vector3.new(pos.X, y + bob, pos.Z)
		ao.CFrame = CFrame.Angles(0, yaw, 0) * CFrame.Angles(math.clamp(pitch, -0.5, 0.5), 0, info.water and math.sin(os.clock() * 1.1) * 0.02 or 0)
	end
	if token == my then hint.Text = ""; PPS.Enabled = true end
end

---------------- ท่านั่งบนหลังสัตว์ ----------------
local sit
local function mounted(kind)
	if sit then sit:Stop(); sit = nil end
	local hum = me.Character and me.Character:FindFirstChildOfClass("Humanoid")
	if not (kind and hum) then return end
	local a = Instance.new("Animation")
	a.AnimationId = hum.RigType == Enum.HumanoidRigType.R15 and "rbxassetid://2506281703" or "rbxassetid://178130996"
	local ok, t = pcall(function() return hum:WaitForChild("Animator"):LoadAnimation(a) end)
	if ok then sit = t; t.Priority = Enum.AnimationPriority.Action; t.Looped = true; t:Play() end
	hint.Text = "กด H หรือปุ่ม ลง เพื่อลงจาก" .. G.mounts[kind].name
	task.delay(4, function() hint.Text = "" end)
	local conn
	conn = hum.StateChanged:Connect(function(_, s)
		if s == Enum.HumanoidStateType.Swimming then Request:FireServer("dismount") end
	end)
	task.spawn(function() while me.Character and me.Character:GetAttribute("Mount") do task.wait(0.5) end; conn:Disconnect() end)
end
-- ขาของม้า/ช้างทุกตัวที่มองเห็น
local phase = 0
Run.RenderStepped:Connect(function(dt)
	phase = phase + dt
	for _, p in ipairs(Players:GetPlayers()) do
		local char = p.Character
		local kind = char and char:GetAttribute("Mount")
		local mm, r = kind and char:FindFirstChild("MountModel"), char and char:FindFirstChild("HumanoidRootPart")
		local body = mm and mm:FindFirstChild("Body")
		if body and r then
			local v = r.AssemblyLinearVelocity
			local s = Vector3.new(v.X, 0, v.Z).Magnitude
			local amp = math.clamp(s / 30, 0, 1) * (kind == "Horse" and 0.75 or 0.42)
			local w = kind == "Horse" and 11 or 6
			for i = 1, 4 do
				local j = body:FindFirstChild("Leg" .. i)
				if j and j:IsA("Motor6D") then j.Transform = CFrame.Angles(math.sin(phase * w + ((i == 1 or i == 4) and 0 or math.pi)) * amp, 0, 0) end
			end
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
local fireB = U.button({ AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -30, 1, -40), Size = UDim2.fromOffset(110, 80), Text = "ยิง!", TextSize = 28, BackgroundColor3 = Color3.fromRGB(160, 50, 30), Visible = false }, root, fire)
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
