-- ทดสอบอัตโนมัติ (ใส่เฉพาะไฟล์ทดสอบ ไม่อยู่ในเกมจริง)
local S = script.Parent
local Players, CS, RS, L = game:GetService("Players"), game:GetService("CollectionService"), game:GetService("ReplicatedStorage"), game:GetService("Lighting")
local P, Q, W, E, M, C = require(S.Profiles), require(S.Quests), require(S.Weapons), require(S.Enemies), require(S.Mounts), require(S.Cannons)
local Map, G = require(RS.Shared.MapData), require(RS.Shared.GameData)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local out = {}
local function ck(n, ok, info) local s = (ok and "PASS " or "FAIL ") .. n .. (info and "  " .. tostring(info) or ""); table.insert(out, s); print(s) end
local function shot(n) print("SHOT " .. n .. " " .. DateTime.now().UnixTimestampMillis); task.wait(1) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait()
	local hum, root = char:WaitForChild("Humanoid"), char:WaitForChild("HumanoidRootPart")
	task.wait(5)
	local function go(x, y, z, yaw) char:PivotTo(CFrame.new(x, y, z) * CFrame.Angles(0, math.rad(yaw or 0), 0)); root.AssemblyLinearVelocity = Vector3.new(); task.wait(1.6) end
	ck("rig", true, hum.RigType.Name); shot("spawn")
	ck("profile", P.get(plr) ~= nil); ck("machete", plr.Backpack:FindFirstChild("มีดพร้า") ~= nil)
	ck("npcs", #CS:GetTagged("NPC") == 14, #CS:GetTagged("NPC")); ck("vehicles", #CS:GetTagged("Vehicle") >= 20, #CS:GetTagged("Vehicle"))
	local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { workspace.Terrain }
	local bad = {}
	for _, o in ipairs(CS:GetTagged("Ore")) do local p = o.PrimaryPart.Position; local up, dn = workspace:Raycast(p + Vector3.new(0, 1, 0), Vector3.new(0, 14, 0), rp), workspace:Raycast(p + Vector3.new(0, 3, 0), Vector3.new(0, -9, 0), rp); if up or not dn then table.insert(bad, o.Name) end end
	ck("ores in open cave", #bad == 0, table.concat(bad, ","))
	bad = {}
	for _, n in ipairs(Map.npcs) do local h = workspace:Raycast(Vector3.new(n[4], n[5] + 3, n[6]), Vector3.new(0, -8, 0)); if not h or math.abs(h.Position.Y - n[5]) > 1.6 then table.insert(bad, n[1] .. ":" .. (h and h.Position.Y - n[5] or "none")) end end
	ck("npc on ground", #bad == 0, table.concat(bad, ","))
	local d = P.get(plr)
	if PART == "A" then
	Q.talk(plr, "smith"); task.wait(0.6); go(-0 + (432 - 384) * 2, 4, 90, 180); Q.talk(plr, "smith"); shot("dialog"); Q.choose(plr, "smith", "accept:blade"); ck("accept", d.active.blade == 0)
	P.addItem(plr, "copper", 5); ck("ready marker", P.markers(plr).smith == "?"); Q.talk(plr, "smith")
	ck("turn in", d.done.blade and d.weapons.copper_sword and (d.items.copper or 0) == 0); ck("money/xp", d.xp > 0 or d.level > 1, d.level .. "/" .. d.xp)
	ck("craft refused", not W.craft(plr, "iron_sword")); P.addItem(plr, "iron", 20); P.addItem(plr, "copper", 20); ck("craft", W.craft(plr, "iron_sword") == true and d.items.iron == 11, d.items.iron)
	RS.Event:FireClient(plr, "forge"); shot("forge")
	P.addItem(plr, "herb", 10); d.active.learn_white = 0; Q.talk(plr, "monk"); ck("path white", d.path == "white")
	d.active.learn_dark = 0; for _ = 1, 3 do Q.progress(plr, "kill", "krasue") end; Q.talk(plr, "shaman"); ck("switch to dark", d.path == "dark")
	-- ม้าและช้าง
	for _, k in ipairs({ "Horse", "Elephant" }) do
		go(-60, 5, 130, 0); local hip = hum.HipHeight
		M.mount(plr, k); task.wait(2.2); local y0 = root.Position.Y; local a = root.Position
		shot(k); hum:MoveTo(Vector3.new(-78, 0, -130)); task.wait(3.5); local dist = (root.Position - a).Magnitude
		ck(k .. " moves", dist > G.mounts[k].speed * 2, math.floor(dist)); ck(k .. " height", math.abs(y0 - (G.mounts[k].lift + 3)) < 2.5, math.floor(y0 * 10) / 10); shot(k .. "Run")
		M.dismount(plr); task.wait(1); ck(k .. " dismount", hum.HipHeight == hip and hum.WalkSpeed == 16 and not char:FindFirstChild("MountModel"))
	end
	-- ต่อสู้
	local camp = Map.camps[1]; go(camp.pos[1], 5, camp.pos[2] + 10, 0)
	local n = 0; for _, e in pairs(E.list) do n = n + 1 end; ck("enemies", n >= 20, n)
	for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == "iron_sword" then hum:EquipTool(t) end end
	local target, bd = nil, 1e9
	for _, e in pairs(E.list) do local q = (e.root.Position - root.Position).Magnitude; if e.kind == "burma" and q < bd then target, bd = e, q end end
	hum.MaxHealth = 5000; hum.Health = 5000; local m0 = d.money
	ck("enemy grounded", target.root.Position.Y > -2 and target.root.Position.Y < 12, target.root.Position.Y)
	for i = 1, 14 do if target.hum.Health <= 0 then break end; local p = target.root.Position; char:PivotTo(CFrame.lookAt(p + Vector3.new(0, 0.5, 5), p + Vector3.new(0, 0.5, 0))); task.wait(0.25); E.attack(plr); if i == 1 then shot("fight") end; task.wait(0.4) end
	ck("kill enemy", target.hum.Health <= 0, target.hum.Health); task.wait(0.5); ck("loot", d.money > m0, d.money - m0)
	local h0; for _, e in pairs(E.list) do if e.kind == "burma" then local q = e.root.Position; char:PivotTo(CFrame.new(q + Vector3.new(0, 1, 4))); break end end; hum.Health = 5000; local low = 5000; for _ = 1, 40 do task.wait(0.1); low = math.min(low, hum.Health) end; ck("enemy hits player", low < 5000, low)
	-- ถ้ำ
	local ore; for _, o in ipairs(CS:GetTagged("Ore")) do ore = o; break end
	local p = ore.PrimaryPart.Position; go(152, 5, -2130, 20); ck("stands in cave", root.Position.Y > 1 and root.Position.Y < 9, root.Position.Y); task.wait(1.5); shot("cave")
	go(152, 5, -1890, 0); shot("caveMouth")
	elseif PART == "D" then
	local k = 0
	local function press(w, t) k = k + 1; workspace:SetAttribute("Press", nil); task.wait(0.15); workspace:SetAttribute("Press", w); task.wait(t or 1.2) end
	local npc = Q.npcs.palace:GetPivot().Position; go(npc.X, 4, npc.Z + 5, 0); press("prompt"); shot("talk")
	RS.Event:FireClient(plr, "dialog", { npc = "palace", name = "-", title = "-", text = "-", options = {} })
	local ore; for _, o in ipairs(CS:GetTagged("Ore")) do if o:GetAttribute("Ore") == "copper" then ore = o; break end end
	local op = ore.PrimaryPart.Position; local c = Vector3.new(152, op.Y, -2150); local side = (c - op).Unit * 5; go(op.X + side.X, 5, op.Z + side.Z, 0); task.wait(1)
	press("prompt", 2.4); ck("mine by prompt", (d.items.copper or 0) > 0, d.items.copper); shot("mine")
	go(-60, 5, 130, 0); press("horse", 1); ck("horse by button", char:GetAttribute("Mount") == "Horse"); shot("horseSide"); press("horse", 0.8); ck("horse off by button", char:GetAttribute("Mount") == nil)
	local e; for _, x in pairs(E.list) do if x.kind == "lao" then e = x; break end end
	hum.MaxHealth, hum.Health = 5000, 5000; hum:EquipTool(plr.Backpack["มีดพร้า"]); local p = e.root.Position; char:PivotTo(CFrame.lookAt(p + Vector3.new(0, 0.5, 5), p + Vector3.new(0, 0.5, 0))); task.wait(1.6)
	for _ = 1, 6 do p = e.root.Position; char:PivotTo(CFrame.lookAt(p + Vector3.new(0, 0.5, 5), p + Vector3.new(0, 0.5, 0))); task.wait(0.2); press("attack", 0.5); if e.hum.Health < e.hum.MaxHealth then break end end
	ck("attack by click", e.hum.Health < e.hum.MaxHealth, e.hum.Health); shot("slash")
	elseif PART == "B" then
	for _, v in ipairs({ { "Boat" }, { "BigBoat" }, { "Carriage" }, { "Cart" } }) do
		local best; for _, m in ipairs(CS:GetTagged("Vehicle")) do if m:GetAttribute("Kind") == v[1] and not (v[1] == "Boat" and math.abs(m.PrimaryPart.Position.X) < 480) then best = m; break end end
		go(best.PrimaryPart.Position.X, best.PrimaryPart.Position.Y + 6, best.PrimaryPart.Position.Z)
		best.Driver:Sit(hum); task.wait(1.2); local a = best.PrimaryPart.Position; workspace:SetAttribute("TestDrive", 1); for _ = 1, 12 do task.wait(0.5); if (best.PrimaryPart.Position - a).Magnitude > 40 then break end end; shot(v[1]); workspace:SetAttribute("TestDrive", 0)
		ck(v[1] .. " drives", (best.PrimaryPart.Position - a).Magnitude > 15, tostring(a) .. " -> " .. tostring(best.PrimaryPart.Position)); hum.Sit = false; task.wait(0.8); ck(v[1] .. " exit", best.Driver.Occupant == nil and best.PrimaryPart.Anchored)
	end
	else
	local cn, cd = nil, 1e9; for _, m in ipairs(CS:GetTagged("Cannon")) do local q = (m.PrimaryPart.Position - Vector3.new(72, 22, 898)).Magnitude; if q < cd then cn, cd = m, q end end
	local base = C.base(cn); go(cn.PrimaryPart.Position.X, 24, cn.PrimaryPart.Position.Z - 7, 180); ck("on fort", root.Position.Y > 18, root.Position.Y)
	root.Anchored = true; C.users[plr] = { model = cn, root = root, base = base, last = 0 }; RS.Event:FireClient(plr, "cannon", base); d.active.cannon = 0; task.wait(1); shot("cannon")
	for _, t in ipairs(C.targets) do
		local rel = base:PointToObjectSpace(t.pos + Vector3.new(0, 3, 0)); local yaw = math.atan2(-rel.X, -rel.Z); local dx, dy = math.sqrt(rel.X ^ 2 + rel.Z ^ 2) - 6, rel.Y - 0.6
		local v, g = C.SPEED, C.GRAVITY; local disc = v ^ 4 - g * (g * dx * dx + 2 * dy * v * v); local pitch = disc > 0 and math.atan((v * v - math.sqrt(disc)) / (g * dx)) or 0
		C.fire(plr, yaw, pitch); task.wait(1.6)
	end
	task.wait(1); ck("cannon hits", (d.active.cannon or 0) >= 3, d.active.cannon); C.release(plr); task.wait(0.4); ck("cannon release", not root.Anchored)
	-- กลางคืน
	L.ClockTime = 18.45; task.wait(3); local gh = 0; for _, e in pairs(E.list) do if e.data.ghost then gh = gh + 1 end end; ck("ghosts at night", gh == 12, gh)
	local g1; for _, e in pairs(E.list) do if e.kind == "krasue" then g1 = e end end; go(g1.root.Position.X, 6, g1.root.Position.Z + 16, 0); L.ClockTime = 20; task.wait(1.2); shot("ghost")
	go(-60, 5, 130, 0); task.wait(2); shot("night"); L.ClockTime = 5.6; task.wait(1.5); gh = 0; for _, e in pairs(E.list) do if e.data.ghost then gh = gh + 1 end end; ck("ghosts gone", gh == 0, gh)
	end
	local low = 0; for _, e in pairs(E.list) do if e.root.Position.Y < -3 then low = low + 1 end end; ck("no enemy underground", low == 0, low)
end)
if not ok then ck("test script", false, err) end
game:GetService("StudioTestService"):EndTest(table.concat(out, "\n"))
