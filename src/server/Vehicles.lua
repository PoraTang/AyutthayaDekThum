-- เรือ รถม้า เกวียน: คนขับเป็นผู้คุมการเคลื่อนที่ (ดู src/client/Drive.client.lua)
local RS = game:GetService("ReplicatedStorage")
local CS = game:GetService("CollectionService")
local Players = game:GetService("Players")
local G = require(RS.Shared.GameData)
local M = require(script.Parent.Mounts)
local Rig = require(RS.Shared.HorseRig)
local V = {}
-- ล้อหมุนได้: HubN ต่อด้วยมอเตอร์ WheelN ติดไปกับ HubN / สัตว์ลากมีข้อต่อเหมือนสัตว์ขี่ (ฝั่งผู้เล่นขยับใน Drive.client.lua)
local function joint(m, root, p)
	local n = p.Name:match("^Hub(%d+)$")
	if n then
		local j, at = Instance.new("Motor6D"), root.CFrame.Rotation + p.Position
		j.Name, j.Part0, j.Part1, j.C0, j.C1, j.Parent = "Hub" .. n, root, p, root.CFrame:ToObjectSpace(at), p.CFrame:ToObjectSpace(at), p
		return true
	end
	n = p.Name:match("^Wheel(%d+)$")
	local on = n and m:FindFirstChild("Hub" .. n)
	local animal = p.Parent
	local body = animal ~= m and animal:IsA("Model") and animal:FindFirstChild("HNeck") and animal:FindFirstChild("Body")
	if body and p == body then
		local j = Instance.new("Motor6D"); j.Name, j.Part0, j.Part1, j.C0, j.Parent = "MountRoot", root, p, root.CFrame:ToObjectSpace(p.CFrame), p
		return true
	elseif body and Rig.join(animal, body, p) then return true
	elseif body then on = body end
	if not on then return false end
	local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = on, p, on.CFrame:ToObjectSpace(p.CFrame), p
	return true
end
local function setup(m, prompt)
	local kind, root = m:GetAttribute("Kind"), m.PrimaryPart
	local info, home, seats, driver, left = G.vehicles[kind], root.CFrame, {}, nil, 0
	root.Anchored = true
	for _, p in ipairs(m:GetDescendants()) do
		if p:IsA("BasePart") and p ~= root then
			p.Massless, p.CanCollide, p.CanTouch, p.CanQuery = true, false, false, false
			if not joint(m, root, p) then local w = Instance.new("WeldConstraint"); w.Part0, w.Part1, w.Parent = root, p, p end
			p.Anchored = false
			if p:IsA("VehicleSeat") then driver = p; table.insert(seats, 1, p) elseif p:IsA("Seat") then table.insert(seats, p) end
		end
	end
	root.CanQuery, root.CanTouch = false, false
	local a = Instance.new("Attachment"); a.Name = "Drive"; a.Parent = root
	local ap = Instance.new("AlignPosition"); ap.Mode, ap.Attachment0, ap.Position = Enum.PositionAlignmentMode.OneAttachment, a, home.Position
	ap.MaxForce, ap.Responsiveness, ap.MaxVelocity, ap.Parent = math.huge, 60, 200, root
	local ao = Instance.new("AlignOrientation"); ao.Mode, ao.Attachment0, ao.CFrame = Enum.OrientationAlignmentMode.OneAttachment, a, home.Rotation
	ao.MaxTorque, ao.Responsiveness, ao.Parent = math.huge, 60, root
	prompt(driver, "ขึ้น" .. (m:GetAttribute("Title") or info.name), "", 0, 16, function(plr)
		local hum = plr.Character and plr.Character:FindFirstChildOfClass("Humanoid")
		if not hum or hum.Health <= 0 or hum.SeatPart or V.ferry and V.ferry.busy(m) then return end
		M.dismount(plr)
		for _, s in ipairs(seats) do if not s.Occupant then s:Sit(hum); return end end
	end)
	driver:GetPropertyChangedSignal("Occupant"):Connect(function()
		local hum = driver.Occupant
		local plr = hum and Players:GetPlayerFromCharacter(hum.Parent)
		if plr then
			ap.Position, ao.CFrame = root.Position, root.CFrame.Rotation
			root.Anchored = false
			root:SetNetworkOwner(plr)
			RS.Event:FireClient(plr, "drive", m, ap.Position, ao.CFrame)
		else
			root.Anchored = true
			if V.ferry then V.ferry.adopt(m) end
			left = os.clock()
		end
	end)
	task.spawn(function()
		while m.Parent do
			task.wait(10)
			local empty = true
			for _, s in ipairs(seats) do if s.Occupant then empty = false end end
			if empty and not m:GetAttribute("Ferry") and os.clock() - left > 90 and (root.Position - home.Position).Magnitude > 12 then root.Anchored = true; root.CFrame = home; require(script.Parent.Errands).unload(m) end
		end
	end)
end
function V.start(prompt) for _, m in ipairs(CS:GetTagged("Vehicle")) do setup(m, prompt) end end
return V
