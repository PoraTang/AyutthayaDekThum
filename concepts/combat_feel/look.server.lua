-- ภาพตัวอย่างมุมกล้องตอนสู้แบบใหม่ (งานออกแบบ ไม่ใช่การตรวจ)  LK
local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local W, E = require(S.Weapons), require(S.Enemies)
local V3 = Vector3.new
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(4)
	require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(2)
	char = plr.Character; local root, hum = char.HumanoidRootPart, char.Humanoid
	local cp = require(RS.Shared.MapData).camps[1].pos; local AT = V3(cp[1], 5, cp[2] + 16)
	pcall(plr.RequestStreamAroundAsync, plr, AT, 8)
	local rp = RaycastParams.new(); rp.FilterDescendantsInstances = { char, workspace.Enemies }
	local g = workspace:Raycast(AT + V3(0, 60, 0), V3(0, -200, 0), rp); AT = V3(AT.X, (g and g.Position.Y or 2) + 3.1, AT.Z)
	char:PivotTo(CFrame.lookAt(AT, AT + V3(0, 0, -1))); Lt.ClockTime = 9.4; task.wait(1.5); root.Anchored = true
	for _, e in pairs(E.list) do e.model:Destroy() end; table.clear(E.list)
	for _, x in ipairs(workspace:GetDescendants()) do if (x:IsA("Fire") or x:IsA("ParticleEmitter")) and x:FindFirstAncestorWhichIsA("BasePart") then local q = x:FindFirstAncestorWhichIsA("BasePart"); if (q.Position - AT).Magnitude < 40 and not q:IsDescendantOf(char) then
		for _, r in ipairs(workspace:GetPartBoundsInRadius(q.Position, 4)) do if r.Size.Magnitude < 9 and not r:IsDescendantOf(char) then r:Destroy() end end; if q.Parent then q:Destroy() end end end end
	for i, s in ipairs({ { 1.5, -17 }, { 9, -26 }, { -8, -30 }, { -15, -21 } }) do
		local e = E.spawn("burma", AT.X + s[1], AT.Z + s[2], 0, 30); e.busy = 1e12; e.hum.WalkSpeed = 0; task.wait(0.1); e.model:PivotTo(CFrame.lookAt(e.root.Position, V3(AT.X, e.root.Position.Y, AT.Z))); task.delay(2.5, function() e.root.Anchored = true end)
	end
	local function hold(id) workspace:SetAttribute("LookPose", ""); hum:UnequipTools(); W.hand(plr, id); task.wait(0.15); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then hum:EquipTool(t) end end; task.wait(0.8) end
	local function cam(a, b, fov) local p = root.Position; workspace:SetAttribute("Cam", table.concat({ p.X + a.X, p.Y + a.Y, p.Z + a.Z, p.X + b.X, p.Y + b.Y, p.Z + b.Z }, ",")); workspace:SetAttribute("LookFov", fov) end
	local function take(n, pose, a, b, fov) workspace:SetAttribute("LookPose", pose); cam(a, b, fov); task.wait(1.3); mark(n); task.wait(0.7) end
	print("PASS start")
	task.wait(2); hold("matchlock"); workspace:SetAttribute("Hot", true)
	take("lk_now", "", V3(0, 5.8, 12.5), V3(0, 1.5, 0), 70)
	take("lk_hip", "", V3(2.9, 2.7, 7.2), V3(1.9, 1.0, -20), 70)
	take("lk_aim", "aim", V3(2.5, 2.7, 5.4), V3(1.5, 1.5, -17), 48)
	take("lk_aim2", "aim", V3(1.5, 3.0, 4.6), V3(1.5, 1.5, -17), 50)
	hold("twin_pistols"); take("lk_pistol", "aim", V3(2.6, 2.6, 6), V3(1.5, 0.2, -17), 58)
	hold("iron_sword"); root.Anchored = true; char:PivotTo(CFrame.lookAt(AT + V3(0, 0, -11.5), AT + V3(1.5, 0, -17)))
	take("lk_lock", "", V3(3.4, 3.0, 7.4), V3(1.2, 0.2, -6), 70)
	take("lk_hit", "step:1:0.36", V3(4.2, 1.4, 5.2), V3(0.8, 0.2, -5), 60)
	take("lk_hit3", "step:3:0.4", V3(4.2, 1.4, 5.2), V3(0.8, 0.2, -5), 60)
end)
if not ok then print("FAIL " .. tostring(err)) end
print("RESULT done"); game:GetService("StudioTestService"):EndTest("done")
