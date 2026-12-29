local Players, L, RS, CS = game:GetService("Players"), game:GetService("Lighting"), game:GetService("ReplicatedStorage"), game:GetService("CollectionService")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function shot(n) print("SHOT " .. n .. " " .. DateTime.now().UnixTimestampMillis) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local hum = char:WaitForChild("Humanoid"); char:WaitForChild("HumanoidRootPart")
	task.wait(4); require(script.Parent.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(0.8); workspace:SetAttribute("Press", "nogui"); L.ClockTime = 10
	local ramp; local want = (PART == "A" or PART == "C") and 24 or 0; for _, p in ipairs(workspace.Map:GetDescendants()) do if p:IsA("BasePart") and p.Parent.Name == "Bridge" and p.Size.Y < 1.3 and p.CFrame.UpVector.Y < 0.99 then if PART == "B" then if not ramp or p.Size.Z > ramp.Size.Z then ramp = p end elseif p.Size.X == 24 then ramp = ramp or p end end end
	local ax = ramp.CFrame.LookVector; if ax.Y < 0 then ax = -ax end; local up = V3(ax.X, 0, ax.Z).Unit
	local low = ramp.Position - ax * ramp.Size.Z / 2; print("INFO rror ramp", ramp.Position, ramp.Size, math.deg(math.asin(ax.Y)))
	local list = PART == "A" and { "army" } or PART == "B" and { "army" } or { "Carriage" }
	for _, s in ipairs(list) do
		local m; for _, v in ipairs(CS:GetTagged("Vehicle")) do if v:GetAttribute("Style") == s or v:GetAttribute("Kind") == s then m = v end end
		local r = m.PrimaryPart; local rp = RaycastParams.new(); rp.FilterDescendantsInstances = { m, char }; rp.IgnoreWater = true; rp.RespectCanCollide = true
		local at = low - up * 13; pcall(plr.RequestStreamAroundAsync, plr, at, 5)
		local g = workspace:Raycast(at + V3(0, 9, 0), V3(0, -20, 0), rp); at = g.Position + V3(0, 2, 0); r.CFrame = CFrame.lookAt(at, at + up); char:PivotTo(r.CFrame * CFrame.new(9, 4, 0)); task.wait(1.5)
		m.Driver:Sit(hum); task.wait(0.8); local side = up:Cross(V3(0, 1, 0)); workspace:SetAttribute("Follow", side * -20 + V3(0, 5, 0) - up * 3)
		local hubs = {}; for _, h in ipairs(m:GetChildren()) do if h.Name:match("^Hub") then table.insert(hubs, h) end end
		task.wait(0.6); shot(s .. "_0"); task.wait(0.7); workspace:SetAttribute("TestDrive", 1)
		local lo, hi, t0, n = 9, -9, os.clock(), 0; local len = 0
		while os.clock() - t0 < 24 and len < (PART == "B" and 210 or 62) do
			task.wait(0.05); len = (r.Position - at):Dot(up)
			for _, h in ipairs(hubs) do
				local R0, best = h:GetAttribute("R") or 4, nil
				for i = -4, 4 do local d = i * R0 * 0.2; local q = h.Position + up * d; local y = workspace:Raycast(q + V3(0, 1, 0), V3(0, -12, 0), rp); if y then local e = y.Position.Y + math.sqrt(R0 * R0 - d * d); best = best and math.max(best, e) or e end end
				if best then local gap = h.Position.Y - best; lo, hi = math.min(lo, gap), math.max(hi, gap) end
			end
			if len > 12 + (PART == "B" and 40 or 12) * n and n < 5 then n = n + 1; shot(s .. "_" .. n) end
		end
		if len < 58 then
			local q = RaycastParams.new(); local t = CS:GetTagged("Vehicle"); table.insert(t, char); q.FilterDescendantsInstances = t; q.IgnoreWater = false
			local w = workspace:Raycast(r.Position + V3(0, 2.5, 0), up * 17, q); print("INFO rror wall", w and w.Instance:GetFullName(), w and w.Position, w and w.Normal, w and w.Instance.Size, w and w.Instance.CanCollide)
			for d = 10, 18, 2 do local n = r.Position + up * d; local f = workspace:Raycast(n + V3(0, 9, 0), V3(0, -35, 0), q); print("INFO rror nose", d, f and f.Instance:GetFullName(), f and f.Position, f and f.Material) end
			print("INFO rror at", r.Position, r.CFrame.LookVector)
		end
		workspace:SetAttribute("TestDrive", 0); task.wait(1); shot(s .. "_top"); task.wait(0.6)
		ck(s .. " climbs", len > (PART == "B" and 200 or 60), math.floor(len)); ck(s .. " wheels touch", lo > -0.6 and hi < 0.8, ("sink %.2f float %.2f"):format(lo, hi))
		workspace:SetAttribute("Follow", side * -7 + V3(0, 6, 0) + up * 13); task.wait(0.5); shot(s .. "_seat"); task.wait(0.6)
	end
end)
if err then print("rror " .. tostring(err)) end
game:GetService("StudioTestService"):EndTest(ok and "PASS slope" or "FAIL slope " .. tostring(err))
