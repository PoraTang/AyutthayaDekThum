local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local E, W = require(S.Enemies), require(RS.Shared.Wardrobe)
local bad = 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function shot(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)); task.wait(0.7) end
local function cam(...) workspace:SetAttribute("Cam", table.concat({ ... }, ",")) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait(); local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(4)
	pcall(function() require(S.Dress).choose(plr, W.default) end); task.wait(2); char = plr.Character
	local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid"); hum.MaxHealth, hum.Health = 1e6, 1e6
	workspace:SetAttribute("Press", "nogui"); root.Anchored = true
	Lt.ClockTime = 20.6; task.wait(2)
	local n = {}; for _, e in pairs(E.list) do if e.data.ghost or e.data.night then n[e.kind] = (n[e.kind] or 0) + 1 end end
	for _, k in ipairs({ "krasue", "krahang", "tani", "takian", "pret", "boss_spirit" }) do ck("out " .. k, (n[k] or 0) >= 1, n[k]) end
	-- ชื่อ, ชนิด, แบบ, x, z, ห่าง, กล้องไกล, กล้องสูง, มองสูง, คนยืนด้วย
	local L = { { "x1", "krasue", -888, 0 }, { "x2", "krasue", -888, 0 }, { "x3", "krahang", -1128, -440 }, { "x6", "takian", 352, -1460, -4 }, { "x4", "tani", -848, 640, 0, true }, { "x5", "tani", -848, 640, 0, true } }
	for _, s in ipairs(L) do
		local x, z = s[3] + (s[5] or 0), s[4]; pcall(plr.RequestStreamAroundAsync, plr, Vector3.new(x, 5, z), 6)
		for m, e in pairs(E.list) do if (e.data.ghost or e.data.night) and (e.root.Position - Vector3.new(x, 5, z)).Magnitude < 90 then E.list[m] = nil; m:Destroy() end end
		if s[6] then -- หาที่โล่งใกล้ดงกล้วย: ไม่มีอะไรบังระหว่างกล้องกับผี
			local best, bc = nil, 1e9
			for ix = -4, 4 do for iz = -3, 3 do local p = Vector3.new(x + ix * 9, 9, z + iz * 9); local c = #workspace:GetPartBoundsInBox(CFrame.new(p + Vector3.new(0, 0, 7)), Vector3.new(12, 12, 24)); if c < bc then best, bc = p, c end end end
			x, z = best.X, best.Z; print("open", x, z, bc)
		end
		local e = E.spawn(s[2], x, z, 0, nil, nil, s[1]); e.busy = 1e12; e.root.Anchored = true; e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.rad(192), 0)
		local y = E.groundAt(x, z) or 0; if typeof(y) == "Vector3" then y = y.Y end
		char:PivotTo(CFrame.new(x + 5.2, y + 3.1, z + 1.5) * CFrame.Angles(0, math.rad(180), 0))
		cam(x + 1.6, y + 4.6, z + 14.5, x + 1.6, y + 4.6, z); Lt.ClockTime = 20.6; task.wait(3.6); shot(s[1]); 
		-- ตีกันได้จริงไหม: เราตีถึงผี และผีเดินมาตีเรา
		if s[1] ~= "x2" and s[1] ~= "x5" then
			local pos = e.root.Position; root.Anchored = false; char:PivotTo(CFrame.new(x, y + 3.1, z + 7)); task.wait(0.2)
			ck("we reach " .. s[1], #E.within(root.Position, (Vector3.new(pos.X, root.Position.Y, pos.Z) - root.Position).Unit, 8, 100) > 0, e.size)
			local hp = hum.Health; e.root.Anchored = false; e.busy = 0; local t = os.clock(); repeat task.wait(0.1) until hum.Health < hp or os.clock() - t > 7
			ck("ghost hits " .. s[1], hum.Health < hp, ("%.1fs"):format(os.clock() - t)); local h2 = e.hum.Health; E.damage(plr, e, 5); ck("ghost hurt " .. s[1], e.hum.Health < h2); root.Anchored = true
		end
		E.list[e.model] = nil; e.model:Destroy()
	end
end)
ck("no errors", ok, err)
print(bad == 0 and "RESULT PASS" or "RESULT FAIL " .. bad); task.wait(1)
game:GetService("StudioTestService"):EndTest(bad)
