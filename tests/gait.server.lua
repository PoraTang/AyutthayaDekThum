-- ตรวจท่าช้างและควาย  A = ช้าง 1-4  B = ช้าง 5-8  C = ควาย 1-4  D = ควาย 5-8  E = แรงหมด กระโดด ชนศัตรู
local S, RS, Players = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players")
local M, G = require(S.Mounts), require(RS.Shared.GameData)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local function ck(n, ok, info) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function shot(n) print("SHOT " .. n .. " " .. DateTime.now().UnixTimestampMillis); task.wait(1.1) end
local function set(k, v) workspace:SetAttribute(k, v) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(5)
	require(S.Dress).choose(plr, table.clone(require(RS.Shared.Wardrobe).default)); task.wait(2)
	char = plr.Character; local root, hum = char.HumanoidRootPart, char.Humanoid; set("Press", "nogui")
	local function flat() local v = root.AssemblyLinearVelocity; return V3(v.X, 0, v.Z).Magnitude end
	local function field() local h = workspace:Raycast(V3(-1000, 300, 700), V3(0, -600, 0)); char:PivotTo(CFrame.new(-1000, (h and h.Position.Y or 0) + 5, 700)); task.wait(0.3) end
	local function watch(v) set("Press", nil); task.wait(0.05); set("Press", v) end
	pcall(plr.RequestStreamAroundAsync, plr, V3(-1000, 5, 700), 5); set("TestRun", false); field(); task.wait(1)
	if PART ~= "E" then
		local pre = (PART == "A" or PART == "B") and "Elephant" or "Buffalo"; local a = (PART == "A" or PART == "C") and 1 or 5
		local far = pre == "Elephant" and 1.9 or 1.1
		for i = a, a + 3 do
			local k = pre .. i; local s = G.mounts[k]; local f = k == "Elephant7" and 1.2 or far; field(); local hip = hum.HipHeight; M.mount(plr, k); set("Follow", V3(13, 4, -9) * f); task.wait(1)
			if i == a then shot(k .. "_stand") end
			set("WalkTest", 1); task.wait(1); watch("gaitwatch:" .. k .. "walk:0.9:" .. s.walk); shot(k .. "_walk")
			set("Follow", V3(16, 2, -4) * f); set("TestRun", true); task.wait(1.3); watch("gaitwatch:" .. k .. "run:0.9:" .. s.speed); shot(k .. "_run"); shot(k .. "_run2")
			set("TestRun", false); set("WalkTest", 0); task.wait(0.4); M.dismount(plr); task.wait(0.4)
			ck(k .. " dismount", hum.HipHeight == hip and hum.WalkSpeed == 16 and not char:FindFirstChild("MountModel"))
		end
	else
		field(); M.mount(plr, "Elephant1"); set("Follow", V3(30, 6, -16)); task.wait(0.8); local E = require(S.Enemies); local old, n = E.blast, 0; E.blast = function() n = n + 1 end
		watch("gaitwatch:Elephant1idle:0.5:0"); task.wait(0.8)
		set("WalkTest", 1); task.wait(2.2); watch("gaitwatch:Elephant1walk:0.5:12.6"); task.wait(0.8); ck("walking elephant does not ram", n == 0, n); set("TestRun", true); task.wait(2.2); watch("gaitwatch:Elephant1run:0.5:30"); task.wait(0.7); shot("ele_run"); ck("running elephant rams", n >= 2, n); E.blast = old
		set("Press", "tire"); task.wait(3.5); local v = flat(); ck("tired elephant only walks", v > 11 and v < 14, v); shot("ele_tired")
		set("TestRun", false); set("WalkTest", 0); M.dismount(plr); task.wait(0.5); field(); M.mount(plr, "Buffalo1"); set("Follow", V3(16, 2, -5)); task.wait(0.8)
		for i = 1, 3 do set("WalkTest", 1); task.wait(0.6); local y0, top = root.Position.Y, 0; set("JumpNow", i); if i == 1 then shot("buf_jump") else for _ = 1, 25 do task.wait(0.05); top = math.max(top, root.Position.Y - y0) end; ck("buffalo jumps", top > 3, top) end end
		set("WalkTest", 0); M.dismount(plr); task.wait(0.5); field(); M.mount(plr, "Horse"); task.wait(0.8); watch("gaitwatch:Horseidle:0.4:0"); task.wait(0.6); set("WalkTest", 1); task.wait(1.3); v = flat(); ck("horse walk speed same", v > 14.5 and v < 17.5, v); shot("horse_walk"); set("TestRun", true); task.wait(1.2); watch("gaitwatch:Horserun:0.5:44"); shot("horse_run")
	end
end)
if not ok then print("FAIL error " .. tostring(err)) end
task.wait(1); game:GetService("StudioTestService"):EndTest("done")
