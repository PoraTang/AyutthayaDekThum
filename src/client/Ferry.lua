-- เลื่อนแพให้ลื่นในเครื่องผู้เล่น พาคนกับม้าไปด้วย และปุ่มกดข้ามฟาก
local RS, CS, Run, UIS, Players = game:GetService("ReplicatedStorage"), game:GetService("CollectionService"), game:GetService("RunService"), game:GetService("UserInputService"), game:GetService("Players")
local FM = require(RS:WaitForChild("Shared"):WaitForChild("FerryMath"))
local U = require(script.Parent:WaitForChild("UI"))
local me = Players.LocalPlayer
local F = { delta = Vector3.zero, moving = false }
local raft, home, at
-- รถที่เราขับอยู่บนแพหรือไม่ / ต้องเลื่อนเท่าไรในเฟรมนี้
function F.carry(p) if raft and at and F.moving and FM.on(at, p) then return F.total end end
local gui, root = U.gui("Ferry", 3)
local b
local function press() RS.Request:FireServer("ferry") end
b = U.button({ AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, U.touch and -150 or -190), Size = UDim2.fromOffset(230, 48), TextSize = 20, Text = "", Visible = false }, root, press)
UIS.InputBegan:Connect(function(i, used) if not used and b.Visible and b.Active and (i.KeyCode == Enum.KeyCode.E or i.KeyCode == Enum.KeyCode.ButtonX) then press() end end)
local function find()
	raft = CS:GetTagged("Ferry")[1]; if not raft or not raft.PrimaryPart then raft = nil; return end
	home = raft.PrimaryPart.CFrame - FM.offset(raft, 0) -- ก่อนเริ่มออก แพจอดอยู่ฝั่งที่จดไว้
	if raft:GetAttribute("T0") > 0 then home = raft.PrimaryPart.CFrame - Vector3.new(raft:GetAttribute("DX"), 0, raft:GetAttribute("DZ")) * raft:GetAttribute("Side") end
	at = raft.PrimaryPart.CFrame; F.total = FM.offset(raft, workspace:GetServerTimeNow())
end
Run.PreSimulation:Connect(function()
	if not raft or not raft.Parent then find(); if not raft then return end end
	local t = workspace:GetServerTimeNow(); local off = FM.offset(raft, t); local cf = home + off; local d = cf.Position - at.Position
	F.moving = FM.moving(raft, t) and t >= raft:GetAttribute("T0")
	if d.Magnitude < 1e-4 and (raft.PrimaryPart.Position - cf.Position).Magnitude < 1e-3 then F.total = off; return end
	local c = me.Character; local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid")
	if d.Magnitude < 20 and r and h and not h.SeatPart and not r.Anchored and FM.on(at, r.Position) then r.CFrame = r.CFrame + d end
	raft:PivotTo(cf * raft.PrimaryPart.PivotOffset); at, F.total = cf, off
	for _, m in ipairs(CS:GetTagged("Vehicle")) do local rel = m:GetAttribute("Ferry"); if rel and m.PrimaryPart and m.PrimaryPart.Anchored then m.PrimaryPart.CFrame = cf * rel end end
end)
task.spawn(function()
	while true do
		task.wait(0.2)
		local c = me.Character; local r = c and c:FindFirstChild("HumanoidRootPart"); local show = false
		if raft and at and r then
			local dir = Vector3.new(raft:GetAttribute("DX"), 0, raft:GetAttribute("DZ")); local t0 = raft:GetAttribute("T0")
			local a, z = home.Position, home.Position + dir; local da, dz = (r.Position - a).Magnitude, (r.Position - z).Magnitude; local on = FM.on(at, r.Position)
			show = on or math.min(da, dz) < 62
			if show then
				local here = (da < dz and 0 or 1) == raft:GetAttribute("Side"); b.Active = t0 == 0
				b.Text = t0 > 0 and (F.moving and "แพกำลังข้ามแม่น้ำ" or "แพกำลังจะออก") or (U.touch and "" or "E  ") .. ((on or here) and "ข้ามฟาก" or "เรียกแพกลับ")
				b.BackgroundTransparency = t0 > 0 and 0.45 or 0
			end
		end
		b.Visible = show
	end
end)
return F
