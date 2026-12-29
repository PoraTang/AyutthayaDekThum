-- ดวลฝั่งผู้เล่น: แถบเลือดสองฝ่าย เวลา นับถอยหลัง และเตือนตอนออกนอกวง   กติกาอยู่ที่ src/server/Duel.lua
local Players = game:GetService("Players")
local U, Fx = require(script.Parent:WaitForChild("UI")), require(script.Parent:WaitForChild("Fx"))
local me = Players.LocalPlayer
local V2, OFF, C = Vector2.new, UDim2.fromOffset, Color3.fromRGB
local CEN, RIGHT = Enum.TextXAlignment.Center, Enum.TextXAlignment.Right
local R, LONG, OUT = 36, 120, 4 -- ตรงกับ Duel.lua ฝั่งเซิร์ฟเวอร์
local gui, root = U.gui("Duel", 3); gui.IgnoreGuiInset = true
local box = U.panel({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0, 62), Size = OFF(540, 58), BackgroundTransparency = 0.25, Visible = false }, root)
local function wing(right, color)
	local n = U.label({ AnchorPoint = V2(right and 1 or 0, 0), Position = UDim2.new(right and 1 or 0, right and -16 or 16, 0, 6), Size = OFF(210, 24), TextXAlignment = right and RIGHT or Enum.TextXAlignment.Left, FontFace = U.font, TextSize = 17, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = "" }, box)
	local b = U.round(U.new("Frame", { AnchorPoint = V2(right and 1 or 0, 0), Position = UDim2.new(right and 1 or 0, right and -16 or 16, 0, 35), Size = OFF(210, 11), BackgroundColor3 = Color3.new(), BackgroundTransparency = 0.45 }, box), 5)
	local f = U.round(U.new("Frame", { AnchorPoint = V2(right and 1 or 0, 0), Position = UDim2.fromScale(right and 1 or 0, 0), Size = UDim2.fromScale(1, 1), BackgroundColor3 = color }, b), 5)
	return n, f
end
local myN, myF = wing(false, U.green); local foeN, foeF = wing(true, U.red)
local clock = U.label({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0, 10), Size = OFF(80, 36), TextXAlignment = CEN, FontFace = U.font, TextSize = 26, TextColor3 = U.gold, Text = "" }, box)
local big = U.label({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.4), Size = OFF(420, 90), TextXAlignment = CEN, FontFace = U.font, TextSize = 72, TextColor3 = U.gold, TextStrokeTransparency = 0.2, Text = "", Visible = false }, root)
local warn = U.label({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0, 126), Size = OFF(420, 28), TextXAlignment = CEN, FontFace = U.font, TextSize = 19, TextColor3 = U.red, TextStrokeTransparency = 0.3, Text = "กลับเข้าวง ไม่งั้นแพ้", Visible = false }, root)
local function hp(p) local c = p and p.Character; local h = c and c:FindFirstChildOfClass("Humanoid"); return h and math.clamp(h.Health / math.max(1, h.MaxHealth), 0, 1) or 0 end
local shown
task.spawn(function()
	while true do
		task.wait(0.05)
		local id = me:GetAttribute("Duel"); box.Visible = id ~= nil
		if id then
			local foe = Players:GetPlayerByUserId(id); local go = (me:GetAttribute("DuelGo") or 0) - workspace:GetServerTimeNow()
			myN.Text, foeN.Text = me.DisplayName, foe and foe.DisplayName or "คู่ต่อสู้"; myF.Size, foeF.Size = UDim2.fromScale(hp(me), 1), UDim2.fromScale(hp(foe), 1)
			local n = go > 0 and tostring(math.ceil(go)) or go > -0.9 and "เริ่ม" or ""; big.Text, big.Visible = n, n ~= ""
			if n ~= shown then shown = n; if n ~= "" then Fx.sound("draw", workspace.CurrentCamera.CFrame.Position, go > 0 and 0.8 or 1.3) end end
			clock.Text = go > 0 and "" or tostring(math.max(0, math.ceil(LONG + go)))
			local r, at = me.Character and me.Character:FindFirstChild("HumanoidRootPart"), me:GetAttribute("DuelAt"); local d = r and at and Vector3.new(r.Position.X - at.X, 0, r.Position.Z - at.Z).Magnitude or 0; warn.Visible = d > R
		else shown = nil; big.Visible, warn.Visible = false, false end
	end
end)
