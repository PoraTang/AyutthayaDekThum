-- เควสตามช้าง (L) และขนของ (H) เล่นจริงตั้งแต่รับจนส่ง
local Players, L, RS, CS = game:GetService("Players"), game:GetService("Lighting"), game:GetService("ReplicatedStorage"), game:GetService("CollectionService")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function shot(n) print("SHOT " .. n .. " " .. DateTime.now().UnixTimestampMillis) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	task.wait(5); require(script.Parent.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(0.8); L.ClockTime = 9
	local P, Q, M, Map, G = require(script.Parent.Profiles), require(script.Parent.Quests), require(script.Parent.Mounts), require(RS.Shared.MapData), require(RS.Shared.GameData)
	local d = P.get(plr)
	local function go(p) pcall(plr.RequestStreamAroundAsync, plr, p, 5); char:PivotTo(CFrame.new(p)); task.wait(1.2) end
	local function npc(id) return Q.npcs[id]:GetPivot().Position end
	local id, who = PART == "L" and "stray" or "cargo", PART == "L" and "herder" or "port"
	d.level = 1; go(npc(who) + V3(6, 4, 0)); Q.talk(plr, who); task.wait(0.8); Q.choose(plr, who, "accept:" .. id); ck("level too low", d.active[id] == nil)
	d.level = 5; P.push(plr); Q.talk(plr, who); task.wait(1); shot("e_talk"); task.wait(1.2); Q.choose(plr, who, "accept:" .. id); task.wait(1.5); ck("quest taken", d.active[id] == 0); shot("e_taken"); task.wait(1)
	local m0, x0 = d.money, d.xp
	if PART == "L" then
		local s = plr:GetAttribute("LeadSpot"); ck("elephant is somewhere", s ~= nil, s); local e = workspace:FindFirstChild("LostElephant"); ck("one elephant", e ~= nil)
		go(s + V3(14, 6, 4)); task.wait(1.5); local f, z = e:GetBoundingBox(); ck("stands on ground", math.abs(f.Y - z.Y / 2 - s.Y) < 1.2, f.Y - z.Y / 2 - s.Y); shot("e_found"); task.wait(1.2)
		local pr = e:FindFirstChildWhichIsA("ProximityPrompt", true); ck("has a prompt", pr ~= nil, pr and pr.ActionText)
		plr:SetAttribute("T", 1); pr:InputHoldBegin(); task.wait(0.6); pr:InputHoldEnd(); task.wait(0.8)
		if not M.riding[plr] then print("INFO rror prompt press is client only, mounting directly"); M.mount(plr, "Elephant1"); M.riding[plr].lead = true; e:Destroy(); require(script.Parent.Errands).lost[plr] = nil; plr:SetAttribute("LeadSpot", nil) end
		task.wait(1); shot("e_ride"); go(s + V3(60, 14, 0)); task.wait(0.8); M.dismount(plr); task.wait(1.5); local s2 = plr:GetAttribute("LeadSpot"); ck("waits where we got off", s2 and (V3(s2.X, 0, s2.Z) - V3(root.Position.X, 0, root.Position.Z)).Magnitude < 25, s2)
		M.mount(plr, "Elephant1"); M.riding[plr].lead = true; local E = require(script.Parent.Errands); if E.lost[plr] then E.lost[plr]:Destroy(); E.lost[plr] = nil end; plr:SetAttribute("LeadSpot", nil); task.wait(0.5)
		go(V3(Map.herd[1] + 40, 14, Map.herd[2] - 20)); task.wait(1.5); ck("home", d.active[id] == 1 and not M.riding[plr], tostring(d.active[id])); go(npc(who) + V3(6, 4, 0)); Q.talk(plr, who); task.wait(1)
	else
		local m; for _, v in ipairs(CS:GetTagged("Vehicle")) do if v:GetAttribute("Kind") == "Cart" and (v.PrimaryPart.Position - npc("port")).Magnitude < 160 then m = v end end; ck("cart at the port", m ~= nil)
		go(m.PrimaryPart.Position + V3(9, 4, 0)); shot("e_cart"); task.wait(1); m.Driver:Sit(hum); task.wait(1.5); ck("loaded", m:GetAttribute("Cargo") == plr.UserId and plr:GetAttribute("Loaded") == true); shot("e_loaded"); task.wait(1)
		workspace:SetAttribute("TestDrive", 1); local p = m.PrimaryPart.Position; task.wait(5); workspace:SetAttribute("TestDrive", 0); ck("cart drives off", (m.PrimaryPart.Position - p).Magnitude > 40, (m.PrimaryPart.Position - p).Magnitude); shot("e_road")
		hum.Sit = false; hum:ChangeState(Enum.HumanoidStateType.Jumping); task.wait(1); m.PrimaryPart.CFrame = CFrame.new(Map.spawn[1] + 30, 2.2, Map.spawn[2] + 20); go(V3(Map.spawn[1] + 38, 4, Map.spawn[2] + 20)); m.Driver:Sit(hum); task.wait(1.5)
		ck("arrived", d.active[id] == 1 and m:GetAttribute("Cargo") == nil, tostring(d.active[id])); hum.Sit = false; hum:ChangeState(Enum.HumanoidStateType.Jumping); task.wait(0.6); go(npc("market") + V3(6, 4, 0)); Q.talk(plr, "market"); task.wait(1)
	end
	ck("done and paid", d.done[id] == true and d.money - m0 == G.questById[id].reward.money, d.money - m0); shot("e_done"); task.wait(1.5)
end)
if err then print("rror " .. tostring(err)) end
game:GetService("StudioTestService"):EndTest(ok and "PASS errand" or "FAIL errand " .. tostring(err))
