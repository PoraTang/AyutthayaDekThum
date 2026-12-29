-- ตรวจนาฬิกาบนจอทุกชั่วโมง แล้วถ่ายภาพสี่ช่วงเวลา (python tools/build.py build/test.rbxlx tests/clock.server.lua)
local Players, L = game:GetService("Players"), game:GetService("Lighting")
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local root = (plr.Character or plr.CharacterAdded:Wait()):WaitForChild("HumanoidRootPart")
	task.wait(5); require(script.Parent.Dress).choose(plr, require(game:GetService("ReplicatedStorage").Shared.Wardrobe).default); task.wait(3); root.Anchored = true
	workspace:SetAttribute("UITest", "clock"); task.wait(1.5)
	for _, s in ipairs({ { "c0630", 6.5 }, { "c1215", 12.25 }, { "c1730", 17.5 }, { "c1828", 18.45 }, { "c2118", 21.3 }, { "c0500", 5 } }) do
		L.ClockTime = s[2]; task.wait(2.6); print("SHOT " .. s[1] .. " " .. DateTime.now().UnixTimestampMillis); task.wait(1.4)
	end
end)
game:GetService("StudioTestService"):EndTest(ok and "PASS clock" or "FAIL clock " .. tostring(err))
