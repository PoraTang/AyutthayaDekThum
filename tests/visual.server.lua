-- ถ่ายภาพฉากต่าง ๆ ตามเวลา เพื่อตรวจแสงและดีเทลด้วยตา (python tools/build.py build/test.rbxlx tests/visual.server.lua)
local Players, L, RS = game:GetService("Players"), game:GetService("Lighting"), game:GetService("ReplicatedStorage")
local E = require(script.Parent.Enemies)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
-- ชื่อ, เวลา, กล้อง x,y,z, มอง x,y,z
local SETS = {
	V = { { "market", 9, -40, 16, 150, -40, 8, 40 }, { "houses", 10, 150, 22, 215, 60, 10, 330 }, { "canal", 11, 176, 12, -10, 188, 0, -110 }, { "palace", 9.5, -78, 60, -330, -40, 25, -700 }, { "wat", 16, 180, 50, -480, 380, 40, -590 } },
	W = { { "marketDusk", 17.3, -40, 16, 150, -40, 8, 40 }, { "skyDusk", 18.1, 60, 40, 980, 0, 60, 200 }, { "marketNight", 20, -40, 16, 150, -40, 8, 40 }, { "housesNight", 21, 150, 22, 215, 60, 10, 330 }, { "palaceNight", 20.5, -78, 60, -330, -40, 25, -700 } },
	X = { { "dawn", 6, -500, 60, 760, 0, 20, 0 }, { "japan", 9, -640, 26, 1010, -600, 4, 890 }, { "church", 15, 640, 34, 660, 656, 26, 800 }, { "wild", 13, -900, 30, 500, -1100, 8, 300 }, { "caveIn", 12, 152, 14, -2070, 152, 8, -2220 } },
	Y = { { "krasue", 20 }, { "krahang", 20 }, { "tani", 21 }, { "takian", 21 }, { "pret", 22 } },
}
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait()
	local root = char:WaitForChild("HumanoidRootPart")
	-- ผ่านหน้าแต่งตัวให้ก่อน แล้วซ่อนหน้าจอเพื่อถ่ายฉาก
	task.wait(5); require(script.Parent.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(0.8); workspace:SetAttribute("Press", "nogui")
	task.wait(1); L.ClockTime = SETS[PART][1][2]; task.wait(1)
	root.Anchored = true
	for _, s in ipairs(SETS[PART]) do
		L.ClockTime = s[2]; task.wait(0.6)
		local eye, look = nil, nil
		if s[3] then eye, look = Vector3.new(s[3], s[4], s[5]), Vector3.new(s[6], s[7], s[8])
		else
			for _, e in pairs(E.list) do if e.kind == s[1] then local p = e.root.Position; local k = s[1] == "pret" and 2.4 or 1; e.root.Anchored = true; look = p + Vector3.new(0, 1, 0); eye = p + e.root.CFrame.LookVector * 11 * k + Vector3.new(4, 2.5 * k, 0); break end end
		end
		pcall(plr.RequestStreamAroundAsync, plr, look, 5)
		char:PivotTo(CFrame.new(eye + Vector3.new(0, 60, 0)))
		workspace:SetAttribute("Cam", table.concat({ eye.X, eye.Y, eye.Z, look.X, look.Y, look.Z }, ","))
		task.wait(3.2)
		print("SHOT " .. s[1] .. " " .. DateTime.now().UnixTimestampMillis); task.wait(1.4)
	end
end)
game:GetService("StudioTestService"):EndTest(ok and "PASS visual" or "FAIL visual " .. tostring(err))
