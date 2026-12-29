-- คัตซีนสั้นของโจรบุกบ้านสีทา (Raid.lua): โจรวิ่งเข้าประตู / บอสออกมา / ชนะ   แตะจอเพื่อข้ามได้ทุกฉาก
local RS, Players, Run, UIS = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("RunService"), game:GetService("UserInputService")
local Tween = game:GetService("TweenService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local U, Fx = require(script.Parent:WaitForChild("UI")), require(script.Parent:WaitForChild("Fx"))
local me, cam = Players.LocalPlayer, workspace.CurrentCamera
local V3, V2 = Vector3.new, Vector2.new
local controls; task.spawn(function() pcall(function() controls = require(me:WaitForChild("PlayerScripts"):WaitForChild("PlayerModule", 20)):GetControls() end) end)

---------------- แถบดำ ชื่อ และปุ่มข้าม ----------------
local gui = U.new("ScreenGui", { Name = "RaidScene", ResetOnSpawn = false, IgnoreGuiInset = true, DisplayOrder = 35, Enabled = false }, me:WaitForChild("PlayerGui"))
local BLACK = Color3.new()
local top = U.new("Frame", { Size = UDim2.fromScale(1, 0.1), BackgroundColor3 = BLACK }, gui)
local bottom = U.new("Frame", { AnchorPoint = V2(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.fromScale(1, 0.1), BackgroundColor3 = BLACK }, gui)
local name = U.float({ AnchorPoint = V2(0.5, 1), Position = UDim2.fromScale(0.5, 0.8), Size = UDim2.new(0.9, 0, 0, 54), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = U.touch and 38 or 48, TextColor3 = U.gold, Text = "" }, gui)
local sub = U.float({ AnchorPoint = V2(0.5, 0), Position = UDim2.fromScale(0.5, 0.8), Size = UDim2.new(0.9, 0, 0, 28), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 20, Text = "" }, gui)
U.float({ AnchorPoint = V2(1, 0.5), Position = UDim2.new(1, -24, 0.95, 0), Size = UDim2.fromOffset(220, 26), TextXAlignment = Enum.TextXAlignment.Right, FontFace = U.font, TextSize = 16, Text = "แตะเพื่อข้าม" }, gui)

---------------- เล่นฉาก ----------------
local now, hidden = nil, {}
local function stop()
	if not now then return end
	now = nil; Run:UnbindFromRenderStep("RaidScene"); gui.Enabled = false
	for g in pairs(hidden) do g.Enabled = true end; table.clear(hidden)
	cam.CameraType, cam.FieldOfView = Enum.CameraType.Custom, 70
	local h = me.Character and me.Character:FindFirstChildOfClass("Humanoid"); if h then cam.CameraSubject = h end
	if controls then controls:Enable() end
end
-- shot(u, t) คืนตำแหน่งกล้อง จุดที่มอง และองศา (u = 0 ถึง 1)
local function play(long, shot, title, line, when)
	if now or cam.CameraType == Enum.CameraType.Scriptable then return end -- กำลังอยู่หน้าจออื่น ไม่แทรก
	local s = { t0 = os.clock() }; now = s
	name.Text, sub.Text, name.TextTransparency, sub.TextTransparency, name.TextStrokeTransparency, sub.TextStrokeTransparency = title or "", line or "", 1, 1, 1, 1
	for _, g in ipairs(me.PlayerGui:GetChildren()) do if g:IsA("ScreenGui") and g.Enabled and g ~= gui then g.Enabled = false; hidden[g] = true end end
	gui.Enabled = true; if controls then controls:Disable() end
	if title then task.delay(when or 0.2, function() if now == s then for _, l in ipairs({ name, sub }) do Tween:Create(l, TweenInfo.new(0.3), { TextTransparency = 0, TextStrokeTransparency = 0.4 }):Play() end end end) end
	Run:BindToRenderStep("RaidScene", Enum.RenderPriority.Camera.Value + 6, function()
		local t = os.clock() - s.t0; local h = me.Character and me.Character:FindFirstChildOfClass("Humanoid")
		if t >= long or not h or h.Health <= 0 then stop(); return end
		local ok, from, to, fov = pcall(shot, t / long, t); if not ok or not from then stop(); return end
		cam.CameraType, cam.FieldOfView, cam.CFrame = Enum.CameraType.Scriptable, fov or 55, CFrame.lookAt(from, to); cam.Focus = CFrame.new(to)
	end)
end
UIS.InputBegan:Connect(function(i)
	if not now or os.clock() - now.t0 < 0.4 then return end
	local k, t = i.KeyCode, i.UserInputType
	if t == Enum.UserInputType.Touch or t == Enum.UserInputType.MouseButton1 or k == Enum.KeyCode.Space or k == Enum.KeyCode.Return or k == Enum.KeyCode.ButtonA then stop() end
end)
me.CharacterAdded:Connect(stop)

local function ease(u) return u * u * (3 - 2 * u) end
local UP = V3(0, 1, 0)
RS:WaitForChild("Event").OnClientEvent:Connect(function(kind, what, long, a, b, model)
	if kind ~= "raid" then return end
	if what == "in" then -- a = ประตู, b = ด้านในประตู: มองออกไปเห็นโจรวิ่งเข้ามา
		local f = (a - b).Unit; local side = f:Cross(UP)
		play(long, function(u) return b - f * (6 + 14 * ease(u)) + side * 2.5 + UP * (4.2 + 2.5 * u), a + UP * 3.6, 58 end, "โจรบุกบ้านสีทา!", nil, 0.3)
	elseif what == "boss" then -- กล้องต่ำถอยนำหน้าบอส แล้วดันเข้าไปตอนทุบพื้น
		local f = (a - b).Unit; local root = model and model:WaitForChild("HumanoidRootPart", 1); if not root then return end
		local side, eye = f:Cross(UP), nil; local e = G.enemies[model:GetAttribute("Enemy")]
		Fx.sound("slam", nil, 0.6)
		play(long, function(u)
			if not root.Parent then return end
			local p = V3(root.Position.X, 0, root.Position.Z); eye = eye and eye:Lerp(p, 0.12) or p
			return eye - f * (19 - 5 * ease(u)) + side * (4 - 7 * u) + UP * (2.6 + 1.2 * u), eye + UP * 6, 52
		end, e.name, e.title, 0.9)
	elseif what == "win" then -- a = จุดที่บอสล้ม: วนรอบช้า ๆ
		local p = V3(a.X, 0, a.Z); local g = math.random() * 6.28
		play(long, function(u) local w = g + u * 0.9; return p + V3(math.cos(w) * 13, 6 + 3 * u, math.sin(w) * 13), p + UP * 2.5, 58 end, "ชนะแล้ว!", "บ้านสีทาปลอดภัย", 0.5)
	end
end)
