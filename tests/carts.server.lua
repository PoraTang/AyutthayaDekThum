-- ตรวจเกวียนใหม่และลม (python tools/build.py build/test.rbxlx tests/carts.server.lua แล้ว playtest.py A ถึง D)
local Players, L, RS, CS = game:GetService("Players"), game:GetService("Lighting"), game:GetService("ReplicatedStorage"), game:GetService("CollectionService")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function shot(n) print("SHOT " .. n .. " " .. DateTime.now().UnixTimestampMillis); task.wait(1.1) end
local SETS = { A = { "farm", "family", "merchant" }, B = { "hay", "army", "noble" }, C = {}, D = {} }
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local hum, root = char:WaitForChild("Humanoid"), char:WaitForChild("HumanoidRootPart")
	task.wait(5); require(script.Parent.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(0.8); workspace:SetAttribute("Press", "nogui"); L.ClockTime = 10
	for _, s in ipairs(SETS[PART]) do
		local m; for _, v in ipairs(CS:GetTagged("Vehicle")) do if v:GetAttribute("Style") == s then m = v end end
		ck(s .. " exists", m ~= nil); local r = m.PrimaryPart
		pcall(plr.RequestStreamAroundAsync, plr, r.Position, 5); char:PivotTo(r.CFrame * CFrame.new(9, 4, 0)); task.wait(2)
		workspace:SetAttribute("Follow", nil); local e, k = r.CFrame * Vector3.new(-17, 7, -19), r.CFrame * Vector3.new(0, 4, -1); workspace:SetAttribute("Cam", table.concat({ e.X, e.Y, e.Z, k.X, k.Y, k.Z }, ",")); task.wait(1); shot(s .. "_park")
		m.Driver:Sit(hum); task.wait(1); workspace:SetAttribute("Cam", nil); workspace:SetAttribute("Follow", r.CFrame.Rotation * Vector3.new(-22, 6, -6))
		workspace:SetAttribute("Press", "cart"); local a = r.Position; workspace:SetAttribute("TestDrive", 1); task.wait(1.6); shot(s .. "_go"); task.wait(0.4)
		workspace:SetAttribute("TestDrive", 0); ck(s .. " drives", (r.Position - a).Magnitude > 14, math.floor((r.Position - a).Magnitude)); hum.Sit = false; task.wait(0.8)
		ck(s .. " exit", m.Driver.Occupant == nil and r.Anchored); workspace:SetAttribute("Press", ""); workspace:SetAttribute("Follow", nil)
	end
	if PART == "D" then -- ผู้โดยสารนั่งพอดีไหม
		for _, s in ipairs({ "farm", "family", "merchant", "hay", "army", "noble" }) do
			local m; for _, v in ipairs(CS:GetTagged("Vehicle")) do if v:GetAttribute("Style") == s then m = v end end
			local r = m.PrimaryPart; pcall(plr.RequestStreamAroundAsync, plr, r.Position, 5); char:PivotTo(r.CFrame * CFrame.new(9, 4, 0)); task.wait(1)
			local seat = m:FindFirstChild("Passenger"); seat:Sit(hum); task.wait(1); ck(s .. " passenger", hum.SeatPart == seat)
			local e, k = r.CFrame * Vector3.new(-13, 11, -5), r.CFrame * Vector3.new(0, 5, 3); workspace:SetAttribute("Cam", table.concat({ e.X, e.Y, e.Z, k.X, k.Y, k.Z }, ",")); task.wait(1.2); shot(s .. "_seat"); hum.Sit = false; task.wait(0.6)
		end
	end
	if PART == "C" then
		root.Anchored = true
		for _, k in ipairs({ "sakura", "golden", "mango" }) do
			local best, q = nil, 1e9; for _, d in ipairs(require(RS.Shared.TreeData)) do if d[1]:sub(1, -2) == k and d[6] > 0.7 then local n = Vector3.new(d[2], 0, d[4]).Magnitude; if n < q then best, q = d, n end end end
			local look = Vector3.new(best[2], best[3] + 9 * best[6], best[4]); local eye = look + Vector3.new(20, 0, 17); pcall(plr.RequestStreamAroundAsync, plr, look, 5); char:PivotTo(CFrame.new(eye + Vector3.new(0, 50, 0)))
			workspace:SetAttribute("Cam", table.concat({ eye.X, eye.Y, eye.Z, look.X, look.Y, look.Z }, ",")); task.wait(6); shot(k .. "1"); shot(k .. "2"); workspace:SetAttribute("Press", "wind:" .. k); task.wait(5)
		end
	end
end)
if err then print("rror " .. tostring(err)) end
game:GetService("StudioTestService"):EndTest(ok and "PASS carts" or "FAIL carts " .. tostring(err))
