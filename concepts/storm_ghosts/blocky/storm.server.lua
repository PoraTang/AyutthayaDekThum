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
	-- ฝนและฟ้าแลบสำหรับถ่ายรูป
	local function storm(c, far)
		local f = Instance.new("Folder"); f.Name = "PhotoStorm"; local r = Random.new(5)
		local function rod(a, b, w, col, tr) local p = Instance.new("Part"); p.Anchored, p.CanCollide, p.CanQuery, p.CastShadow = true, false, false, false; p.Material, p.Color, p.Transparency = Enum.Material.Neon, col, tr; p.Size = Vector3.new(w, w, (a - b).Magnitude); p.CFrame = CFrame.lookAt((a + b) / 2, b); p.Parent = f end
		for i = 1, 420 do local z = r:NextNumber(-far, 11); local s = 1.1 * (18 - z) / 2 + 6; local a = c + Vector3.new(r:NextNumber(-s, s), r:NextNumber(0, s * 1.3 + 4), z); rod(a, a + Vector3.new(0.35, -2.6, 0), 0.035 + math.max(0, -z) * 0.0016, Color3.fromRGB(170, 195, 220), 0.55) end
		for k = -1, 1, 2 do local p = c + Vector3.new(k * far * 0.9, far * 1.3, -far); for _ = 1, 11 do local q = p + Vector3.new(r:NextNumber(-7, 7), -far * 0.12, 0); rod(p, q, 0.5, Color3.fromRGB(215, 235, 255), 0); if r:NextNumber() < 0.35 then rod(q, q + Vector3.new(r:NextNumber(-14, 14), -9, 0), 0.25, Color3.fromRGB(190, 220, 255), 0.1) end; p = q end end
		f.Parent = workspace; return f
	end
	local C3 = Color3.fromRGB
	local L = { { "x9", "pret", C3(170, 190, 190) }, { "x11", "takian", C3(90, 255, 200) }, { "x13", "takian", C3(255, 120, 100) } }
	local x, z = -1128, -440
	for _, s in ipairs(L) do
		pcall(plr.RequestStreamAroundAsync, plr, Vector3.new(x, 5, z), 4)
		for m, e in pairs(E.list) do if (e.data.ghost or e.data.night) and (e.root.Position - Vector3.new(x, 5, z)).Magnitude < 90 then E.list[m] = nil; m:Destroy() end end
		local big = s[1] == "x9"
		local e = E.spawn(s[2], x, z, 0, nil, nil, s[1]); e.busy = 1e12; e.root.Anchored = true; e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.rad(192), 0)
		for _, l in ipairs(e.model:GetDescendants()) do if l:IsA("PointLight") then l.Color, l.Brightness, l.Range = s[3], big and 1 or 1.6, big and 60 or 20 end end
		local y = E.groundAt(x, z) or 0; if typeof(y) == "Vector3" then y = y.Y end
		char:PivotTo(CFrame.new(x + (big and -11 or 6.2), y + 3.1, z + (big and 8 or 2)) * CFrame.Angles(0, math.rad(180), 0))
		if big then cam(x - 9, y + 15, z + 60, x - 2, y + 26, z) else local k = s[1] == "x15" and 1.45 or 1; cam(x + 1.8, y + 5, z + 15.5 * k, x + 1.8, y + 5.4 * k, z) end
		local st = storm(Vector3.new(x + 1.8, y, z), big and 60 or 45); Lt.ClockTime = 20.6; if big or true then task.wait(3.4); shot(s[1]) else task.wait(1) end; st:Destroy()
		if s[1] == "x13" then
			ck("we reach " .. s[1], (function() char:PivotTo(CFrame.new(x, y + 3.1, z + 8)); task.wait(0.2); local h = #E.within(root.Position, Vector3.new(0, 0, -1), 8, 100) > 0; local a = e.hum.Health; E.damage(plr, e, 5); return h and e.hum.Health < a end)(), e.size)
			root.Anchored = false; char:PivotTo(CFrame.new(x, y + 3.1, z + 8)); local hp = hum.Health; e.root.Anchored = false; e.busy = 0; local t = os.clock(); repeat task.wait(0.1) until hum.Health < hp or os.clock() - t > 6
			ck("ghost hits " .. s[1], hum.Health < hp, ("%.1fs"):format(os.clock() - t)); root.Anchored = true
		end
		E.list[e.model] = nil; e.model:Destroy()
	end
end)
ck("no errors", ok, err)
print(bad == 0 and "RESULT PASS" or "RESULT FAIL " .. bad); task.wait(1)
game:GetService("StudioTestService"):EndTest(bad)
