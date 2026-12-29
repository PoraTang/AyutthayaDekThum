-- หน้าตาคนในเมืองเทียบกับภาพออกแบบ  A/B = คนให้เควส  C/D = ชาวเมืองและทหาร  (เรียงแถวกลางลาน กล้องใกล้)
local S, RS, Players, Lt, CS = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting"), game:GetService("CollectionService")
local W = require(RS.Shared.Wardrobe)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local function shot(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)); task.wait(0.6) end
local function cam(...) workspace:SetAttribute("Cam", table.concat({ ... }, ",")) end
local SETS = {
	NP = { { "palace", "lopburi", "monk", "smith" } },
	NA = { { "market", "smith", "palace", "monk" }, { "fort", "japan", "dutch", "portugal" } },
	NB = { { "priest", "lopburi", "bang", "mahout" }, { "north", "shaman", "vendor1", "vendor2" } },
	NC = { { "vendor3", "vendor4", "sweep", "novice" }, { "boxer", "farmer", "dancer", "china" } },
	ND = { { "g13", "g14", "g15", "g16" }, { "doctor", "cloth", "w1", "w2" }, { "w3", "w4", "w5" } },
}
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait(); local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(4)
	pcall(function() require(S.Dress).choose(plr, W.default) end); task.wait(2); char = plr.Character
	local root = char:WaitForChild("HumanoidRootPart"); workspace:SetAttribute("Press", "nogui")
	root.Anchored = true; char:PivotTo(CFrame.new(-60, 5, 175)); Lt.ClockTime = 10
	for p, ids in ipairs(SETS[PART]) do
		local ms = {}
		for i, id in ipairs(ids) do
			local m = Instance.new("Model"); m:SetAttribute("Folk", id); local t = Instance.new("Part"); t.Anchored, t.CanCollide, t.Transparency, t.Size = true, false, 1, Vector3.new(1, 1, 1)
			t.CFrame = CFrame.new(-60 + (i - (#ids + 1) / 2) * 6, 3, 115) * CFrame.Angles(0, math.rad(205), 0); t.Parent = m; m.PrimaryPart = t; m.Parent = workspace; m:AddTag("Folk"); ms[i] = m
		end
		cam(-60, 4.6, 126, -60, 3.1, 115); task.wait(6); shot(PART .. "front" .. p)
		for _, m in ipairs(ms) do m.PrimaryPart.CFrame = CFrame.new(m.PrimaryPart.Position) * CFrame.Angles(0, math.rad(25), 0); m:RemoveTag("Folk"); task.wait(); m:AddTag("Folk") end
		task.wait(5); shot(PART .. "back" .. p)
		for _, m in ipairs(ms) do m:Destroy() end; task.wait(1)
	end
end)
workspace:SetAttribute("Cam", "-40,16,150,-40,8,40"); task.wait(9); workspace:SetAttribute("Press", "fps"); task.wait(14)
print(ok and "PASS npcs drawn" or "FAIL npcs drawn", ok and "" or err)
game:GetService("StudioTestService"):EndTest("done")
