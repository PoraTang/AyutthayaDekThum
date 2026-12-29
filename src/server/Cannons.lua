-- ปืนใหญ่และแพเป้าในแม่น้ำ
local RS = game:GetService("ReplicatedStorage")
local CS = game:GetService("CollectionService")
local Run = game:GetService("RunService")
local Players = game:GetService("Players")
local Map = require(RS.Shared.MapData)
local M = require(script.Parent.Mounts)
local E = require(script.Parent.Enemies)
local P = require(script.Parent.Profiles)
local Q = require(script.Parent.Quests)
local C = { users = {}, targets = {} }
C.SPEED, C.GRAVITY = 230, 70 -- ฝั่งผู้เล่นใช้ค่าเดียวกันเพื่อวาดลูกปืน
local function release(plr)
	local u = C.users[plr]
	if not u then return end
	C.users[plr] = nil
	u.model:SetAttribute("User", nil)
	if u.root.Parent then u.root.Anchored = false end
	RS.Event:FireClient(plr, "cannon", nil)
end
C.release = release
function C.base(model) return model.PrimaryPart.CFrame * CFrame.Angles(0, -math.pi / 2, 0) end
local function hitTarget(plr, t)
	if t.down then return end
	t.down = true
	for _, p in ipairs(t.model:GetChildren()) do p.Transparency = 1 end
	P.tally(plr, "cannon"); P.push(plr)
	Q.progress(plr, "cannon", nil)
	task.delay(8, function() t.down = false; for _, p in ipairs(t.model:GetChildren()) do p.Transparency = 0 end end)
end
function C.fire(plr, yaw, pitch)
	local u = C.users[plr]
	if not u or type(yaw) ~= "number" or type(pitch) ~= "number" or yaw ~= yaw or pitch ~= pitch then return end
	if os.clock() - u.last < 1.3 then return end
	u.last = os.clock()
	yaw, pitch = math.clamp(yaw, -1.1, 1.1), math.clamp(pitch, -0.35, 0.6)
	local cf = u.base * CFrame.Angles(0, yaw, 0) * CFrame.Angles(pitch, 0, 0)
	local pos, vel = (cf * CFrame.new(0, 0.6, -6)).Position, cf.LookVector * C.SPEED
	RS.Event:FireAllClients("shot", pos, vel)
	local params = RaycastParams.new(); params.FilterType = Enum.RaycastFilterType.Exclude; params.FilterDescendantsInstances = { u.model, plr.Character, workspace.Map.Walls:FindFirstChild("PomPhet") }; params.IgnoreWater = false
	local born, conn = os.clock(), nil
	conn = Run.Heartbeat:Connect(function(dt)
		local step = vel * dt
		local hit = workspace:Raycast(pos, step, params)
		vel = vel - Vector3.new(0, C.GRAVITY * dt, 0)
		pos = hit and hit.Position or pos + step
		if hit or os.clock() - born > 8 then
			conn:Disconnect()
			if not hit then return end
			RS.Event:FireAllClients("boom", pos)
			E.blast(plr, pos, 22, 90)
			for _, t in ipairs(C.targets) do if (t.pos - pos).Magnitude < 20 then hitTarget(plr, t) end end
		end
	end)
end
function C.start(prompt)
	for _, m in ipairs(CS:GetTagged("Cannon")) do
		local base = C.base(m)
		prompt(m.PrimaryPart, "ใช้ปืนใหญ่", "", 0, 12, function(plr)
			local char = plr.Character
			local root, hum = char and char:FindFirstChild("HumanoidRootPart"), char and char:FindFirstChildOfClass("Humanoid")
			if not root or hum.Health <= 0 or hum.SeatPart or m:GetAttribute("User") or C.users[plr] then return end
			M.dismount(plr)
			m:SetAttribute("User", plr.Name)
			root.CFrame = base * CFrame.new(0, 0, 8)
			root.Anchored = true
			C.users[plr] = { model = m, root = root, base = base, last = 0 }
			RS.Event:FireClient(plr, "cannon", base)
		end)
	end
	local f = Instance.new("Folder"); f.Name = "CannonTargets"; f.Parent = workspace
	for _, t in ipairs(Map.targets) do
		local m = Instance.new("Model"); m.Name = "Target"
		local pos = Vector3.new(t[1], -1.6, t[2])
		local function add(size, off, color, mat) local p = Instance.new("Part"); p.Anchored, p.Size, p.CFrame, p.Color, p.Material, p.Parent = true, size, CFrame.new(pos) * off, color, mat, m end
		add(Vector3.new(14, 1, 14), CFrame.new(), Color3.fromRGB(122, 82, 48), Enum.Material.WoodPlanks)
		add(Vector3.new(0.8, 14, 0.8), CFrame.new(0, 7, 0), Color3.fromRGB(90, 58, 34), Enum.Material.Wood)
		add(Vector3.new(9, 6, 0.4), CFrame.new(0, 11, 0), Color3.fromRGB(196, 40, 34), Enum.Material.Fabric)
		add(Vector3.new(4, 5, 4), CFrame.new(3, 3, 3), Color3.fromRGB(154, 110, 62), Enum.Material.WoodPlanks)
		m.Parent = f
		table.insert(C.targets, { model = m, pos = pos })
	end
	Players.PlayerRemoving:Connect(release)
end
return C
