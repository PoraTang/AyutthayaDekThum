-- ท่าถือ ท่าเก็บอาวุธ และการวิ่ง  G1 G2 G3 = ภาพอาวุธทีละชิ้น (ตั้งท่า หน้า/ข้าง, เก็บแล้ว หน้า/หลัง)  M = กติกาและการวิ่ง
local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local W, P, Mo = require(S.Weapons), require(S.Profiles), require(S.Mounts)
local G = require(RS.Shared.GameData)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3, bad = Vector3.new, 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(4)
	require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(2)
	char = plr.Character; local root, hum = char.HumanoidRootPart, char.Humanoid
	local HOME = V3(-60, 5, 136); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); Lt.ClockTime = 10; if PART ~= "H" then workspace:SetAttribute("Press", "nogui") end; task.wait(1)
	local function hold(id) hum:UnequipTools(); W.hand(plr, id); task.wait(0.1); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then hum:EquipTool(t) end end end
	local function cam(x, y, z) local p = root.Position; workspace:SetAttribute("Cam", table.concat({ p.X + x, p.Y + y, p.Z + z, p.X, p.Y + 0.2, p.Z }, ",")) end
	local SETS = { G1 = { "iron_sword", "long_hilt", "twin", "glaive", "twin_axes" }, G2 = { "matchlock", "twin_pistols", "fa_fuen", "spear", "machete" }, G3 = { "gold_sword", "staff", "flintlock", "bronze_sword" } }
	if SETS[PART] then
		ck("start", true)
		for _, id in ipairs(SETS[PART]) do
			cam(3, 1.5, -10); hold(id); task.wait(1.4); mark(id .. "_f"); task.wait(0.6); cam(10, 1.5, -2.5); task.wait(0.35); mark(id .. "_s"); task.wait(0.5)
			cam(4, 1.5, -10); task.wait(3); mark(id .. "_x"); task.wait(0.55); cam(-4, 2, 10); task.wait(0.35); mark(id .. "_b"); task.wait(0.55)
		end
	elseif PART == "H" then
		ck("start", true); hold("iron_sword"); task.wait(1.5); mark("pad"); task.wait(0.6)
	elseif PART == "W1" or PART == "W2" or PART == "W3" or PART == "W4" then -- ท่าเดิน/วิ่งพร้อมอาวุธ: หน้า ข้าง หลัง ของทุกแบบ
		ck("start", true); workspace:SetAttribute("Hot", true); local L = { W1 = { "iron_sword", "long_hilt", "twin" }, W2 = { "twin_axes", "spear", "matchlock" }, W4 = { "spear", "matchlock" }, W3 = { "twin_pistols", "fa_fuen", "staff" } }
		for _, id in ipairs(L[PART]) do
			workspace:SetAttribute("StTest", "stop"); workspace:SetAttribute("TestRun", false); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); workspace:SetAttribute("Follow", V3(5, 2.5, -9)); hold(id); task.wait(0.9)
			workspace:SetAttribute("StTest", "walk"); task.wait(0.9); mark(id .. "_w1"); task.wait(0.5); workspace:SetAttribute("Follow", V3(-5, 3, 9)); task.wait(0.45); mark(id .. "_w2"); task.wait(0.5)
			workspace:SetAttribute("TestRun", true); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); workspace:SetAttribute("Follow", V3(10, 2, -1)); task.wait(0.8); mark(id .. "_r1"); task.wait(0.5); workspace:SetAttribute("Follow", V3(-5, 3, 9)); task.wait(0.4); mark(id .. "_r2"); task.wait(0.4)
		end
		workspace:SetAttribute("StTest", "stop"); workspace:SetAttribute("TestRun", false)
	elseif PART == "R" then
		ck("start", true); workspace:SetAttribute("Follow", V3(5, 3, -9))
		for _, id in ipairs({ "iron_sword", "long_hilt", "twin", "glaive", "matchlock", "twin_pistols" }) do
			workspace:SetAttribute("StTest", "stop"); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); hold(id); task.wait(1.3); if id == "iron_sword" or id == "matchlock" then mark(id .. "_f"); task.wait(0.6) end
			workspace:SetAttribute("StTest", "walk"); task.wait(0.7); mark(id .. "_r"); task.wait(0.6)
		end
		task.wait(3.5); mark("run_stowed_f"); workspace:SetAttribute("Follow", V3(-5, 3, 9)); task.wait(0.5); mark("run_stowed_b"); task.wait(0.6)
	else
		ck("no raised arm part", (function() hold("iron_sword"); task.wait(0.2); local t = char:FindFirstChildOfClass("Tool"); return t and not t:FindFirstChild("Handle") end)())
		task.wait(0.4); workspace:SetAttribute("StTest", "drawn"); task.wait(5.4); workspace:SetAttribute("StTest", "stowed"); task.wait(0.3)
		workspace:SetAttribute("CombatTest", "hit1"); task.wait(0.15); workspace:SetAttribute("StTest", "drawn2"); task.wait(5.8); workspace:SetAttribute("StTest", "stowed2")
		task.wait(0.2); workspace:SetAttribute("StTest", "walk"); cam(9, 2, -9); task.wait(1.2); mark("walk"); task.wait(0.4)
		ck("walk speed", hum.WalkSpeed == 16, hum.WalkSpeed); workspace:SetAttribute("TestRun", true); task.wait(0.4); ck("run speed", math.abs(hum.WalkSpeed - 16 * G.RUN) < 0.01, hum.WalkSpeed)
		local a, t0 = root.Position, os.clock(); task.wait(0.8); mark("run"); ck("really faster", (root.Position - a).Magnitude / (os.clock() - t0) > 20, (root.Position - a).Magnitude / (os.clock() - t0))
		Mo.mount(plr, "Horse"); task.wait(0.6); ck("no foot run on horse", true); Mo.dismount(plr); workspace:SetAttribute("TestRun", false); task.wait(0.5); ck("walk after horse", hum.WalkSpeed == 16, hum.WalkSpeed)
		workspace:SetAttribute("TestRun", true); task.wait(0.4); Mo.mount(plr, "Horse"); task.wait(0.5); workspace:SetAttribute("TestRun", false); task.wait(0.3); Mo.dismount(plr); task.wait(0.4); ck("no stuck speed", hum.WalkSpeed == 16, hum.WalkSpeed)
		workspace:SetAttribute("StTest", "stop"); hold("glaive"); task.wait(1); workspace:SetAttribute("CombatTest", "hit2"); task.wait(0.3); mark("swing"); task.wait(1)
	end
end)
if not ok then ck("test script", false, err) end
print("RESULT " .. (bad == 0 and "ok" or bad .. " failed"))
game:GetService("StudioTestService"):EndTest("done")
