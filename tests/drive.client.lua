game:GetService("RunService"):BindToRenderStep("TestDrive", 2001, function()
	local v = workspace:GetAttribute("TestDrive")
	local c = game:GetService("Players").LocalPlayer.Character
	local h = c and c:FindFirstChildOfClass("Humanoid")
	if v == 1 and h and h.SeatPart and h.SeatPart:IsA("VehicleSeat") then h.SeatPart.ThrottleFloat = 1; h.SeatPart.Throttle = 1 end
end)
-- จำลองการกดของผู้เล่น: เซิร์ฟเวอร์ตั้ง attribute แล้วฝั่งผู้เล่นกดให้
local RS, CS, me = game:GetService("ReplicatedStorage"), game:GetService("CollectionService"), game:GetService("Players").LocalPlayer
local function press(p) p:InputHoldBegin(); task.wait(p.HoldDuration + 0.3); p:InputHoldEnd() end
local function click(text)
	for _, b in ipairs(me.PlayerGui:GetDescendants()) do
		if b:IsA("TextButton") and b.Text == text and b.Visible then print("found button " .. text, b.AbsolutePosition, b.AbsoluteSize); return true end
	end
end
workspace:GetAttributeChangedSignal("Press"):Connect(function()
	local what = workspace:GetAttribute("Press")
	local root = me.Character.HumanoidRootPart
	if what == "prompt" then
		local best, bd = nil, 20
		for _, p in ipairs(workspace:GetDescendants()) do
			if p:IsA("ProximityPrompt") and p.Enabled and p.Parent:IsA("BasePart") then local d = (p.Parent.Position - root.Position).Magnitude; if d < bd then best, bd = p, d end end
		end
		if best then press(best) end
		task.wait(0.4); click("รับเควส")
	elseif what == "attack" then local t = me.Character:FindFirstChildOfClass("Tool"); if t then t:Activate() end
	elseif what == "horse" then RS.Request:FireServer("horse") end
end)
