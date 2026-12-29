-- ตรวจต้นไม้ในเกม (python tools/build.py build/test.rbxlx tests/trees.server.lua แล้ว playtest.py A ถึง D)
local Players, L, RS = game:GetService("Players"), game:GetService("Lighting"), game:GetService("ReplicatedStorage")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local DATA = require(RS.Shared.TreeData)
local out = {}
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) table.insert(out, ok) end
-- ชื่อ, เวลา, กล้อง x,y,z มอง x,y,z หรือ ชื่อต้นไม้, ระยะกล้อง, มุม
local SETS = {
	A = { { "road", 9, -40, 16, 150, -40, 8, 40 }, { "aerial", 10, 150, 120, 420, 0, 0, 100 }, { "wild", 13, -900, 30, 500, -1100, 8, 300 }, { "japan", 9, -640, 26, 1010, -600, 4, 890 }, { "palace", 9.5, -78, 60, -330, -40, 25, -700 } },
	B = { { "takian", 10, 44, 200 }, { "lamphu", 9, 36, 60 }, { "tan", 16, 46, 120 }, { "banyan", 10, 48, 30 }, { "flame", 10, 30, 200 }, { "bamboo", 10, 36, 60 } },
	C = { { "frangipani", 9, 24, 40 }, { "golden", 9, 28, 200 }, { "banana", 10, 24, 120 } },
	D = { { "bodhi", 10, 42, 300 }, { "lamphu", 21, 36, 60 }, { "dead", 21, 30, 90 } },
}
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local root = char:WaitForChild("HumanoidRootPart")
	task.wait(5); require(script.Parent.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(0.8); workspace:SetAttribute("Press", "nogui"); task.wait(1)
	root.Anchored = true
	if PART == "A" then
		local models, lost = 0, 0
		for _, m in ipairs(workspace.Map:GetDescendants()) do if m:IsA("Model") and m.Name:sub(1, 5) == "Tree_" then models += 1; local solid = 0; for _, p in ipairs(m:GetChildren()) do if p:IsA("BasePart") and p.CanCollide then solid += 1 end end; if solid == 0 and m.Name ~= "Tree_bamboo" and m.Name ~= "Tree_banana" then lost += 1 end end end
		ck("every tree listed", models == #DATA and models > 800, models .. " / " .. #DATA); ck("trunks are solid", lost == 0, lost)
		local miss = 0; for _, d in ipairs(DATA) do if not RS.Assets.Trees:FindFirstChild(d[1]) then miss += 1 end end; ck("templates", miss == 0, miss)
	end
	for _, s in ipairs(SETS[PART]) do
		L.ClockTime = s[2]; local eye, look
		if #s == 8 then eye, look = Vector3.new(s[3], s[4], s[5]), Vector3.new(s[6], s[7], s[8])
		else
			local best, q = nil, 1e9
			for _, d in ipairs(DATA) do if d[1]:sub(1, -2) == s[1] then local r = Vector3.new(d[2], 0, d[4]).Magnitude; if r > 300 and r < q then best, q = d, r end end end
			local h = (s[3] * 0.3); look = Vector3.new(best[2], best[3] + h * best[6], best[4]); local a = math.rad(s[4]); eye = look + Vector3.new(math.cos(a), 0.12, math.sin(a)) * s[3] * best[6]
		end
		pcall(plr.RequestStreamAroundAsync, plr, look, 5); char:PivotTo(CFrame.new(eye + Vector3.new(0, 60, 0)))
		workspace:SetAttribute("Cam", table.concat({ eye.X, eye.Y, eye.Z, look.X, look.Y, look.Z }, ","))
		task.wait(3.6); print("SHOT " .. s[1] .. (s[2] > 19 and "Night" or "") .. " " .. DateTime.now().UnixTimestampMillis); task.wait(1.3)
		if s[1] == "wild" or s[1] == "road" or s[1] == "takian" or s[1] == "frangipani" then workspace:SetAttribute("Press", "trees:" .. s[1]); task.wait(5) end
	end
end)
if err then print("rror " .. tostring(err)) end
game:GetService("StudioTestService"):EndTest(ok and "PASS trees" or "FAIL trees " .. tostring(err))
