-- ขี่ม้าและช้าง: เชื่อมโมเดลสัตว์กับตัวละคร แล้วปรับความเร็วและความสูง
local RS = game:GetService("ReplicatedStorage")
local G = require(RS.Shared.GameData)
local Rig = require(RS.Shared.HorseRig)
local P = require(script.Parent.Profiles)
local Q = require(script.Parent.Quests)
local E = require(script.Parent.Enemies)
local M = { riding = {} }

function M.dismount(plr)
	local r = M.riding[plr]
	if not r then return end
	M.riding[plr] = nil
	if r.model then r.model:Destroy() end
	if r.hum.Parent then
		r.hum.HipHeight, r.hum.WalkSpeed, r.hum.JumpPower = r.hip, r.walk, r.jump
		if r.hum.Parent:IsA("Model") then r.hum.Parent:SetAttribute("Mount", nil) end
		if M.onFoot then M.onFoot(plr) end
	end
	RS.Event:FireClient(plr, "mount", nil)
end
function M.mount(plr, kind)
	local s, char = G.mounts[kind], plr.Character
	local hum, root = char and char:FindFirstChildOfClass("Humanoid"), char and char:FindFirstChild("HumanoidRootPart")
	if not (s and hum and root) or hum.Health <= 0 or hum.SeatPart or root.Anchored then return end
	if M.riding[plr] then M.dismount(plr) end
	local r = { hum = hum, hip = hum.HipHeight, walk = hum.WalkSpeed, jump = hum.JumpPower, kind = kind }
	M.riding[plr] = r
	-- ระยะจากพื้นถึงกลางลำตัวตอนยืนปกติ
	local stand = hum.HipHeight + root.Size.Y / 2
	if hum.RigType == Enum.HumanoidRigType.R6 then stand = stand + 2 end
	local m = RS.Assets[kind .. "Mount"]:Clone()
	local body = m.PrimaryPart
	local base = root.CFrame * CFrame.new(0, s.lift, 0)
	root.CFrame = base
	m:PivotTo(base * CFrame.new(0, -(stand + s.lift) + body.Position.Y, 0))
	for _, p in ipairs(m:GetDescendants()) do
		if p:IsA("BasePart") then
			p.CanCollide, p.CanTouch, p.CanQuery, p.Massless, p.Anchored = false, false, false, true, false
			if p ~= body and not Rig.join(m, body, p) then
				local w = Instance.new("Weld")
				w.Name, w.Part0, w.Part1, w.C0, w.Parent = p.Name, body, p, body.CFrame:ToObjectSpace(p.CFrame), body
			end
		end
	end
	local w = Instance.new("Motor6D"); w.Name, w.Part0, w.Part1, w.C0, w.Parent = "MountRoot", root, body, root.CFrame:ToObjectSpace(body.CFrame), body
	m.Name = "MountModel"
	m.Parent = char
	r.model = m
	hum.HipHeight, hum.WalkSpeed, hum.JumpPower = r.hip + s.lift, s.walk or G.MOUNT_WALK, s.jump
	char:SetAttribute("Mount", kind)
	RS.Event:FireClient(plr, "mount", kind)
	Q.progress(plr, "ride", s.family or kind)
end
function M.start(prompt)
	local CS = game:GetService("CollectionService")
	for _, m in ipairs(CS:GetTagged("Mount")) do
		local kind = m:GetAttribute("Kind")
		prompt(m.PrimaryPart, "ขี่" .. G.mounts[kind].name, "", 0, G.mounts[kind].family == "Elephant" and 18 or 12, function(plr) if not M.allow or M.allow(plr, kind) then M.mount(plr, kind) end end)
	end
	-- ช้างวิ่งชนศัตรู (เดินเฉย ๆ ไม่ชน)
	task.spawn(function()
		while true do
			task.wait(0.5)
			for plr, r in pairs(M.riding) do
				local root = r.hum.Parent and r.hum.Parent:FindFirstChild("HumanoidRootPart")
				if not root then M.riding[plr] = nil
				elseif G.mounts[r.kind].family == "Elephant" and root.AssemblyLinearVelocity.Magnitude > 20 then E.blast(plr, root.Position - Vector3.new(0, 10, 0) + root.CFrame.LookVector * 6, 11, 18) end
			end
		end
	end)
end
return M
