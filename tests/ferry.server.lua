-- แพข้ามฟาก: P เดินเท้าไป-เรียกกลับ · H ขี่ม้า · C ขับเกวียน · E เกวียนจอดว่าง และจุดพักเติมเลือด
local Players, L, RS, CS = game:GetService("Players"), game:GetService("Lighting"), game:GetService("ReplicatedStorage"), game:GetService("CollectionService")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function shot(n) print("SHOT " .. n .. " " .. DateTime.now().UnixTimestampMillis) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	task.wait(5); require(script.Parent.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(0.8); L.ClockTime = 9
	local F, M, FM = require(script.Parent.Ferry), require(script.Parent.Mounts), require(RS.Shared.FerryMath)
	local raft = CS:GetTagged("Ferry")[1]; local home = raft.PrimaryPart.CFrame; local dir = V3(raft:GetAttribute("DX"), 0, raft:GetAttribute("DZ")); local u = dir.Unit
	local function rel() return (home + FM.offset(raft, workspace:GetServerTimeNow())):PointToObjectSpace(root.Position) end
	pcall(plr.RequestStreamAroundAsync, plr, home.Position, 5)
	local side = home.RightVector * 26
	local function cross(tag, who)
		local p0 = who.Position; F.press(plr); task.wait(FM.WAIT + 1); local lo, hi = 99, -99; local r0 = rel(); shot(tag .. "_go"); local worst = 0
		for _ = 1, 40 do task.wait(0.25); local r = rel(); lo, hi = math.min(lo, r.Y), math.max(hi, r.Y); worst = math.max(worst, (V3(r.X, 0, r.Z) - V3(r0.X, 0, r0.Z)).Magnitude); if _ == 16 then shot(tag .. "_mid") end end
		task.wait(3); local d = who.Position - p0; ck(tag .. " crossed", math.abs((d - dir).Magnitude) < 6, ("moved %.1f of %.1f, slip %.1f, height %.1f..%.1f"):format(d:Dot(u), dir.Magnitude, worst, lo, hi)); shot(tag .. "_end")
	end
	if PART == "P" then
		char:PivotTo(CFrame.lookAt(home.Position - u * 40 + V3(0, 5, 0), home.Position + V3(0, 5, 0))); task.wait(2); shot("f_pier"); task.wait(1)
		hum:MoveTo(home.Position + V3(0, 3, 0)); task.wait(3.5); ck("walks on deck", FM.on(raft.PrimaryPart.CFrame, root.Position), tostring(rel()))
		cross("foot", root)
		hum:MoveTo(home.Position + dir + u * 48 + V3(0, 3, 0)); task.wait(3); ck("walks off", not FM.on(raft.PrimaryPart.CFrame, root.Position) and root.Position.Y > 1, tostring(root.Position))
		char:PivotTo(CFrame.new(home.Position - u * 42 + V3(0, 5, 0))); task.wait(1.5); F.press(plr); task.wait(FM.WAIT + FM.TIME + 1); ck("called back", raft:GetAttribute("Side") == 0 and (raft.PrimaryPart.Position - home.Position).Magnitude < 0.1); shot("f_back")
		char:PivotTo(CFrame.new(0, 10, 100)); task.wait(1); F.press(plr); ck("too far is ignored", raft:GetAttribute("T0") == 0)
	elseif PART == "H" then
		char:PivotTo(CFrame.lookAt(home.Position - u * 44 + V3(0, 6, 0), home.Position + V3(0, 6, 0))); task.wait(1); M.mount(plr, "Horse"); task.wait(1.5); hum:MoveTo(home.Position + V3(0, 3, 0)); task.wait(4); ck("horse on deck", FM.on(raft.PrimaryPart.CFrame, root.Position), tostring(rel())); cross("horse", root); ck("still riding", M.riding[plr] ~= nil)
	else
		local style = PART == "C" and "army" or "farm"
		local m; for _, v in ipairs(CS:GetTagged("Vehicle")) do if v:GetAttribute("Style") == style then m = v end end
		local r = m.PrimaryPart; local at = home.Position - u * 72; at = V3(at.X, 2.2, at.Z); r.CFrame = CFrame.lookAt(at, at + u); char:PivotTo(r.CFrame * CFrame.new(9, 4, 0)); task.wait(1.5)
		m.Driver:Sit(hum); task.wait(1); workspace:SetAttribute("Follow", home.RightVector * -34 + V3(0, 16, 0) - u * 12); workspace:SetAttribute("TestDrive", 1); local t = os.clock()
		while os.clock() - t < 14 and (r.Position - home.Position):Dot(u) < -3 do task.wait(0.05) end
		workspace:SetAttribute("TestDrive", 0); task.wait(1.5); ck("cart on deck", FM.on(raft.PrimaryPart.CFrame, r.Position), ("%.1f from middle, y %.1f"):format((r.Position - home.Position):Dot(u), r.Position.Y))
		do local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude; rp.IgnoreWater = false; local t = CS:GetTagged("Vehicle"); table.insert(t, char); rp.FilterDescendantsInstances = t
			local function say(n, h) print("INFO rror " .. n .. " " .. (h and h.Instance:GetFullName() .. " " .. tostring(h.Position) .. " " .. h.Material.Name .. " n" .. tostring(h.Normal) .. " col " .. tostring(h.Instance.CanCollide) or "none")) end
			local p = r.Position; print("INFO rror cart at", p, "look", r.CFrame.LookVector, "raft", home.Position)
			say("wall", workspace:Raycast(p + V3(0, 2.5, 0), r.CFrame.LookVector * V3(1, 0, 1) * 15, rp)); for _, d in ipairs({ 0, 5, 10, 13, 14, 16, 20 }) do say("floor" .. d, workspace:Raycast(p + u * d + V3(0, 9, 0), V3(0, -35, 0), rp)) end
		end
		if PART == "E" then hum.Sit = false; task.wait(0.4); hum:ChangeState(Enum.HumanoidStateType.Jumping); task.wait(1.5); ck("driver left", m.Driver.Occupant == nil) end
		cross("cart", r)
		if PART == "C" then
			workspace:SetAttribute("TestDrive", 1); local t2 = os.clock(); while os.clock() - t2 < 12 and (r.Position - home.Position - dir):Dot(u) < 62 do task.wait(0.05) end
			workspace:SetAttribute("TestDrive", 0); task.wait(1); shot("cart_off"); ck("drives off", (r.Position - home.Position - dir):Dot(u) > 58, ("%.1f y %.1f"):format((r.Position - home.Position - dir):Dot(u), r.Position.Y))
		else
			workspace:SetAttribute("Follow", nil); char:PivotTo(CFrame.new(955, 5, 930)); task.wait(2); hum.Health = 30; task.wait(9); ck("rest heals", hum.Health > 60, hum.Health); shot("rest")
			local b = hum.Health; char:PivotTo(CFrame.new(955, 5, 1000)); task.wait(1); hum.Health = 30; task.wait(7); ck("no fast healing outside", hum.Health < 45, hum.Health)
		end
	end
end)
if err then print("rror " .. tostring(err)) end
game:GetService("StudioTestService"):EndTest(ok and "PASS ferry" or "FAIL ferry " .. tostring(err))
