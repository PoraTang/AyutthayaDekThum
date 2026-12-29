-- ทดสอบอัตโนมัติ (ใส่เฉพาะไฟล์ทดสอบ ไม่อยู่ในเกมจริง)
local S = script.Parent
local Players, CS, RS, L = game:GetService("Players"), game:GetService("CollectionService"), game:GetService("ReplicatedStorage"), game:GetService("Lighting")
local P, Q, W, E, M, C = require(S.Profiles), require(S.Quests), require(S.Weapons), require(S.Enemies), require(S.Mounts), require(S.Cannons)
local Dr, Wr = require(S.Dress), require(game:GetService("ReplicatedStorage").Shared.Wardrobe)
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
	local function go(x, y, z, yaw) pcall(plr.RequestStreamAroundAsync, plr, Vector3.new(x, y, z), 6); char:PivotTo(CFrame.new(x, y, z) * CFrame.Angles(0, math.rad(yaw or 0), 0)); root.AssemblyLinearVelocity = Vector3.new(); task.wait(1.6) end
	if PART ~= "H" and PART ~= "I" then Dr.choose(plr, Wr.default); task.wait(0.6) end
	local function press(v) workspace:SetAttribute("DressTest", v) end
	if PART == "H" then
	ck("forced dressing", plr:GetAttribute("Dressing") == true and root.Anchored and P.get(plr).look == nil); task.wait(2)
	for _, t in ipairs({ "body", "hair", "beard", "shirt", "pant", "sash", "acc" }) do press("tab:" .. t); task.wait(t == "body" and 1 or 2.6); shot("dress_" .. t) end
	press("random:5"); task.wait(1.5); press("mix"); task.wait(0.6); shot("dress_mix")
	local c = Wr.clean({ hair = "xx", h = 99, w = 0 / 0, hairC = "zzzzzz", shirtC = 5, acc = { "takrut", "takrut", "nope", {} }, junk = 1 })
	ck("bad data cleaned", c.hair == Wr.default.hair and c.h == 1.25 and c.w == 1 and c.hairC == Wr.default.hairC and c.shirtC == Wr.default.shirtC and #c.acc == 1 and c.junk == nil)
	ck("bad data types", pcall(Wr.clean, 5) and pcall(Wr.clean, { acc = 4, h = "a", hair = {} }))
	press("go"); task.wait(3); ck("let in after choosing", not plr:GetAttribute("Dressing") and not root.Anchored and P.get(plr).look ~= nil and char:FindFirstChild("LookParts") ~= nil); shot("dress_done")
	elseif PART == "I" then
	task.wait(1); press("pick:x"); press("tab:hair"); task.wait(0.3); press("pick:long"); task.wait(0.3); press("color:C4502A"); task.wait(0.3); press("tab:shirt"); task.wait(0.3); press("pick:noble"); task.wait(0.5); press("go"); task.wait(3)
	local d = P.get(plr); ck("saved choice", d.look and d.look.hair == "long" and d.look.shirt == "noble" and d.look.hairC == "C4502A", d.look and d.look.hair)
	local y0, n0 = char.UpperTorso.Size, #char.LookParts:GetChildren(); print("INFO rror parts " .. n0)
	plr:LoadCharacter(); task.wait(5); char = plr.Character; hum, root = char.Humanoid, char.HumanoidRootPart
	ck("worn again after respawn", char:FindFirstChild("LookParts") and #char.LookParts:GetChildren() == n0 and not root.Anchored and not plr:GetAttribute("Dressing"), tostring(char:FindFirstChild("LookParts") and #char.LookParts:GetChildren()) .. " " .. tostring(root.Anchored) .. " " .. tostring(plr:GetAttribute("Dressing")))
	local hats = 0; for _, a in ipairs(char:GetChildren()) do if a:IsA("Accessory") then hats = hats + 1 end end; ck("own hair and hats removed", hats == 0, hats)
	plr:SetAttribute("OpenDress", 1); task.wait(2.5); press("shape:125x150"); task.wait(1); shot("edit_tall"); press("go"); task.wait(1.5); press("turn:0")
	ck("bigger body", math.abs(char.UpperTorso.Size.X / y0.X - 1.5) < 0.05 and math.abs(char.UpperTorso.Size.Y / y0.Y - 1.25) < 0.05, tostring(char.UpperTorso.Size)); ck("edit did not freeze", not root.Anchored)
	local function off() local m = 0; for _, x in ipairs(char.LookParts:GetChildren()) do m = math.max(m, (x.Position - root.Position).Magnitude) end; return m end
	ck("parts attached", off() < 7, off()); local a = root.Position; hum:MoveTo(a + Vector3.new(0, 0, -26)); task.wait(1.2); shot("walk"); task.wait(0.8); ck("walks", (root.Position - a).Magnitude > 15, math.floor((root.Position - a).Magnitude)); ck("still attached", off() < 7, off())
	local hip = hum.HipHeight; M.mount(plr, "Horse"); task.wait(1.6); shot("big_horse"); M.dismount(plr); task.wait(1); ck("dismount", hum.HipHeight == hip and not char:FindFirstChild("MountModel"), hum.HipHeight)
	local p = root.Position; root.Anchored = true; root.CFrame = CFrame.new(p) * CFrame.Angles(0, 0, 0); workspace:SetAttribute("Cam", table.concat({ p.X + 3, p.Y + 2, p.Z - 11, p.X, p.Y + 0.4, p.Z }, ",")); task.wait(1); shot("world_front")
	end
	if PART ~= "H" and PART ~= "I" then
	ck("rig", true, hum.RigType.Name); shot("spawn")
	ck("profile", P.get(plr) ~= nil); ck("machete", plr.Backpack:FindFirstChild("มีดพร้า") ~= nil)
	ck("npcs", #CS:GetTagged("NPC") == 26, #CS:GetTagged("NPC")); ck("vehicles", #CS:GetTagged("Vehicle") >= 20, #CS:GetTagged("Vehicle"))
	local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { workspace.Terrain }
	local bad = {}
	for _, o in ipairs(CS:GetTagged("Ore")) do local p = o.PrimaryPart.Position; local up, dn = workspace:Raycast(p + Vector3.new(0, 1, 0), Vector3.new(0, 14, 0), rp), workspace:Raycast(p + Vector3.new(0, 3, 0), Vector3.new(0, -9, 0), rp); if (up and up.Distance < 6) or not dn then table.insert(bad, ("%s %s up=%s dn=%s"):format(o.Name, tostring(p), up and ("%.1f"):format(up.Distance) or "-", dn and ("%.1f"):format(dn.Distance) or "-")) end end
	ck("ores in open cave", #bad == 0, table.concat(bad, ","))
	bad = {}
	for _, n in ipairs(Map.npcs) do local h = workspace:Raycast(Vector3.new(n[4], n[5] + 3, n[6]), Vector3.new(0, -8, 0)); if not h or math.abs(h.Position.Y - n[5]) > 1.6 then table.insert(bad, n[1] .. ":" .. (h and h.Position.Y - n[5] or "none")) end end
	ck("npc on ground", #bad == 0, table.concat(bad, ","))
	local d = P.get(plr)
	if PART == "0" then
		-- ฉากเปล่าไม่มี UI ไว้ทำภาพออกแบบ
		workspace:SetAttribute("Press", "nogui"); require(S.Armor).wear(plr, "royal"); L.ClockTime = 15.4
		local function cam(...) workspace:SetAttribute("Cam", table.concat({ ... }, ",")) end
		go(-40, 5, 118, 0); M.mount(plr, "Horse12"); task.wait(1.5); local p = root.Position; cam(p.X + 7, p.Y + 4.5, p.Z + 19, p.X + 2, p.Y + 1.5, p.Z - 20); task.wait(1.2); shot("bg_ride")
		cam(p.X - 11, p.Y + 1, p.Z - 13, p.X + 3, p.Y - 0.5, p.Z); task.wait(1); shot("bg_front"); M.dismount(plr); task.wait(0.8)
		local camp = nil; for _, c in ipairs(Map.camps or {}) do if c[1] == "burma" then camp = c break end end
		L.ClockTime = 17.4; go(-78, 5, -330, 0); p = root.Position; cam(p.X + 5, p.Y + 4, p.Z + 15, p.X + 2, p.Y + 6, p.Z - 30); task.wait(1.2); shot("bg_palace")
	elseif PART == "1" or PART == "2" then
		-- หน้าจอแบบเรียบใส: 1 = หน้าจอปกติและกระเป๋า  2 = หน้าต่างอื่น บอส และม้า
		local function ui(v) workspace:SetAttribute("UITest", v); task.wait(1.1) end
		for i, id in ipairs(G.itemOrder) do d.items[id] = (d.items[id] or 0) + i % 7 + 2 end; d.money, d.level, d.path = 1250, 12, "white"; P.push(plr)
		L.ClockTime = 15.4; go(-40, 5, 118, 0); task.wait(1.5)
		if PART == "1" then
			ui("info"); ui("slot:1"); ui("slot:3"); shot("ui_play"); ui("open:bag"); shot("ui_bag"); ui("scroll:400"); shot("ui_bag2"); ui("scroll:0"); ui("pick:ของiruby"); task.wait(0.5); shot("ui_item"); ui("pick:ของimeal")
			hum.Health = 40; local n = d.items.meal; ui("act"); ck("ate from bag", d.items.meal == n - 1 and hum.Health > 40, d.items.meal)
			ui("pick:อาวุธwiron_sword"); ui("act"); ck("held from bag", char:FindFirstChildOfClass("Tool") and char:FindFirstChildOfClass("Tool"):GetAttribute("WeaponId") == "iron_sword"); ui("close"); shot("ui_play2"); ui("off")
			plr:LoadCharacter(); task.wait(4.5); char = plr.Character; hum, root = char.Humanoid, char.HumanoidRootPart; ui("info"); ui("slot:2"); ui("map:1"); shot("ui_map"); ui("map:0")
		else
			d.done = { rice = true }; d.active = { burma = 5, blade = 0, ghosts = 3, elephant = 0 }; P.push(plr); task.wait(0.4)
			ui("open:forge"); shot("ui_forge"); ui("open:armor"); shot("ui_armor"); ui("act"); ck("wore armour from window", plr:GetAttribute("Armor") ~= nil or d.armor ~= nil, d.armor); ui("open:quest"); shot("ui_quest"); ui("close")
			for _, n in ipairs(Map.npcs) do if n[1] == G.shopNpc then go(n[4], n[5] + 3, n[6] + 8, 0) end end
			RS.Event:FireClient(plr, "shop"); task.wait(1.2); shot("ui_shop"); local m = d.money; ui("act"); ck("shop button", d.money ~= m, d.money - m); ui("close"); d.items = {}; d.active.ghosts = 1; P.push(plr)
			workspace:SetAttribute("Press", "track"); task.wait(1.6); shot("ui_track"); task.wait(2.4); M.mount(plr, "Horse12"); task.wait(1); shot("ui_ride"); M.dismount(plr); task.wait(0.8)
		end
	elseif PART == "3" or PART == "4" then
		-- ดูหน้าตาคนให้เควสทีละคน
		workspace:SetAttribute("Press", "nogui"); L.ClockTime = 14.2
		local function cam(a, b) workspace:SetAttribute("Cam", table.concat({ a.X, a.Y, a.Z, b.X, b.Y, b.Z }, ",")) end
		for i = PART == "3" and 1 or 8, PART == "3" and 7 or #Map.npcs do
			local n = Map.npcs[i]; local pv = Q.npcs[n[1]]:GetPivot(); local at = Vector3.new(n[4], n[5], n[6]); local f = Vector3.new(pv.LookVector.X, 0, pv.LookVector.Z).Unit; local r = f:Cross(Vector3.yAxis)
			local s = at + f * 10 + r * 4 + Vector3.new(0, 3.5, 0); go(s.X, s.Y, s.Z, 0); cam(at + f * 9 + r * 1.5 + Vector3.new(0, 4.6, 0), at + Vector3.new(0, 2.7, 0)); task.wait(1.1); workspace:SetAttribute("Press", "person:" .. n[1]); shot("n_" .. n[1])
		end
		workspace:SetAttribute("Cam", nil)
	elseif PART == "6" or PART == "7" then
		-- แผ่นท่าทุกอาวุธ
		L.ClockTime = 14; workspace:SetAttribute("Press", "nogui"); go(-60, 5, 130, 0)
		for _, id in ipairs(PART == "6" and { "fa_fuen", "twin" } or { "long_hilt", "glaive" }) do
			for half = 1, 2 do workspace:SetAttribute("SheetYaw", half == 1 and 35 or 35); workspace:SetAttribute("Cam", "-60,70,24,-60,69,60"); workspace:SetAttribute("Press", "sheet:" .. id .. ":" .. half); task.wait(3.2); shot("sheet_" .. id .. half) end
		end
		workspace:SetAttribute("Cam", nil)
	elseif PART == "8" then
		-- กองโจรหุ่นใหม่: แถวตัวอย่าง ฟัน เซ ล้ม และวิ่งเข้าหา
		L.ClockTime = 14; workspace:SetAttribute("Press", "nogui"); go(-60, 5, 136, 0); hum.MaxHealth, hum.Health = 1e5, 1e5; root.Anchored = true
		local kinds = { "burma", "khmer", "lao", "cave", "naga", "burma" }
		local function row(list) local es = {}; for i, k in ipairs(list) do local e = E.spawn(k, -60 + (i - 3.5) * 6.2, 115, 0, 30); e.busy = 1e12; e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.rad(180 + 30), 0); e.root.Anchored = true; es[i] = e end; return es end
		workspace:SetAttribute("Cam", "-60,8,132,-60,3,115")
		local es = row(kinds); task.wait(5); shot("foe_guard"); workspace:SetAttribute("Cam", "-69,5,125,-69,3.4,115"); shot("foe_near1"); workspace:SetAttribute("Cam", "-52,5,125,-52,3.4,115"); shot("foe_near2"); workspace:SetAttribute("Cam", "-60,8,132,-60,3,115")
		for i = 1, 5 do workspace:SetAttribute("Press", "foestep:" .. i); task.wait(1.1); shot("foe_step" .. i); task.wait(2.2) end
		workspace:SetAttribute("Press", "foeflinch"); task.wait(1.1); shot("foe_flinch"); task.wait(2)
		for i, e in ipairs(es) do task.delay((6 - i) * 0.13, function() e.hum.Health = 0 end) end
		task.wait(0.28); shot("foe_fall1"); shot("foe_fall2"); task.wait(3)
		local far = E.spawn("burma", -60, 60, 0, 30); far.home = root.Position; task.wait(2)
		root.Anchored = false; hum.WalkSpeed = 0
		local on = true; task.spawn(function() while on and far.root.Parent do local q = far.root.Position; workspace:SetAttribute("Cam", table.concat({ q.X + 9, q.Y + 1, q.Z + 7, q.X, q.Y, q.Z }, ",")); task.wait() end end)
		E.damage(plr, far, 1, {}); far.home = root.Position; go(-60, 5, 150, 0); shot("foe_run1"); shot("foe_run2"); task.wait(1); shot("foe_fight1"); shot("foe_fight2"); shot("foe_fight3"); on = false; workspace:SetAttribute("Cam", nil)
	elseif PART == "5" then
		-- ชาวบ้าน คนขาย คนเดินถนน และการคุยรับเควส
		L.ClockTime = 14.2; local function cam(...) workspace:SetAttribute("Cam", table.concat({ ... }, ",")) end
		go(-34, 4, 72, 180); Q.talk(plr, "market"); task.wait(0.7); shot("f_talk"); workspace:SetAttribute("Press", "nogui")
		local function look(name, x, y, dx, dz, h) local px, pz = (x - 384) * 2, (y - 640) * 2; go(px + dx + 6, 4, pz + dz + 3, 0); cam(px + dx, h or 5, pz + dz, px, 2.8, pz); task.wait(1.3); shot(name) end
		look("f_vendor", 280, 616, 4, 15); look("f_chat", 319.3, 648, 2, 11); look("f_sweep", 372, 652, -7, -8); look("f_guard", 334, 443, 5, 9, 5)
		go(-40, 4, 45, 0); cam(-74, 9, 82, -40, 3, 0); task.wait(5); workspace:SetAttribute("Press", "walkers"); shot("f_walk1"); task.wait(2); shot("f_walk2")
		L.ClockTime = 20.5; task.wait(4); shot("f_night")
	elseif PART == "P" then
		-- ท่าคนขี่ เดิน/วิ่ง และแรงม้า
		local function hold(id) hum:UnequipTools(); if id == "none" then return end; W.hand(plr, id); task.wait(0.4); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then hum:EquipTool(t) end end end
		local function flat() local v = root.AssemblyLinearVelocity; return Vector3.new(v.X, 0, v.Z).Magnitude end
		local function field() local h = workspace:Raycast(Vector3.new(-1000, 300, 700), Vector3.new(0, -600, 0)); go(-1000, (h and h.Position.Y or 0) + 5, 700, 0) end
		field()
		local function look(x, y, z) workspace:SetAttribute("Follow", Vector3.new(x, y, z)) end
		field(); hold("none"); M.mount(plr, "Horse"); task.wait(1.2)
		look(6, 1.5, -6); task.wait(0.2); shot("ride_stand"); look(0.5, 3, -13); shot("ride_front"); look(-6, 4, 11); shot("ride_back")
		look(11, 1, -2); workspace:SetAttribute("WalkTest", 1); task.wait(1.6); local v = flat(); ck("horse walks without shift", v > 13 and v < 18, v); shot("ride_walk")
		workspace:SetAttribute("TestRun", true); task.wait(1.6); v = flat(); ck("horse runs with shift", v > 40, v); shot("ride_run"); look(9, 3, -12); shot("ride_run2")
		workspace:SetAttribute("TestRun", false); task.wait(1.4); v = flat(); ck("letting go of shift walks again", v > 13 and v < 18, v)
		workspace:SetAttribute("WalkTest", 0); field(); workspace:SetAttribute("Press", "tire"); task.wait(0.3); workspace:SetAttribute("TestRun", true); workspace:SetAttribute("WalkTest", 1); task.wait(4.4); v = flat(); ck("tired horse only walks", v > 13 and v < 18, v); shot("ride_tired")
		v = 0; for _ = 1, 80 do task.wait(0.1); v = math.max(v, flat()) end; ck("runs again after rest", v > 25, v); workspace:SetAttribute("TestRun", false); workspace:SetAttribute("WalkTest", 0); M.dismount(plr); task.wait(0.6)
		for _, k in ipairs({ "Horse12", "Buffalo5", "Elephant2" }) do field(); hold(k == "Horse12" and "iron_sword" or "none"); M.mount(plr, k); task.wait(1); local f = k == "Elephant2" and 1.5 or 1; look(8 * f, 2, -7 * f); task.wait(0.2); shot("ride_" .. k); if k == "Horse12" then workspace:SetAttribute("Press", "attack"); task.wait(0.1); shot("ride_sword") end; M.dismount(plr); task.wait(0.5) end
		look(0, 2, -9); task.wait(0.4); shot("ride_off")
	else
	workspace:SetAttribute("TestRun", true)
	end
	if PART == "J" or PART == "K" then
	-- ม้า: ยืน เดิน ควบ กระโดด ทั้งสองแบบ
	local function watch(v) workspace:SetAttribute("Press", nil); task.wait(0.1); workspace:SetAttribute("Press", v) end
	for _, k in ipairs({ PART == "J" and "Horse" or "WarHorse" }) do
		go(-60, 5, 130, 0); local hip = hum.HipHeight; local c0 = char.LowerTorso.Root.C0; workspace:SetAttribute("Follow", Vector3.new(17, 1, 0)); M.mount(plr, k); task.wait(1.5)
		watch("horsewatch:idle:1"); task.wait(1.2); shot(k .. "_stand"); workspace:SetAttribute("Follow", Vector3.new(11, 3, -12)); task.wait(0.3); shot(k .. "_front"); workspace:SetAttribute("Follow", Vector3.new(17, 1, 0))
		workspace:SetAttribute("WalkTest", 0.2); task.wait(1.2); watch("horsewatch:walk:2"); task.wait(0.4); shot(k .. "_walk1"); shot(k .. "_walk2"); workspace:SetAttribute("WalkTest", 0); task.wait(0.4); go(-60, 9, 130, 0); task.wait(0.4)
		local a = root.Position; watch("horsewatch:run:3"); workspace:SetAttribute("WalkTest", 1); task.wait(0.1); shot(k .. "_start"); shot(k .. "_run1"); shot(k .. "_run2"); ck(k .. " moves", (root.Position - a).Magnitude > 70, math.floor((root.Position - a).Magnitude)); task.wait(0.4)
		workspace:SetAttribute("WalkTest", 0); task.wait(0.8); go(-60, 9, 130, 0); task.wait(0.5)
		for i = 1, 3 do watch("horsewatch:jump:1"); workspace:SetAttribute("WalkTest", 1); task.wait(0.5); workspace:SetAttribute("JumpNow", i); task.wait(0.12 * (i - 1)); shot(k .. "_jump" .. i); task.wait(0.4) end
		workspace:SetAttribute("WalkTest", 0); task.wait(0.6); M.dismount(plr); task.wait(1); ck(k .. " dismount", hum.HipHeight == hip and not char:FindFirstChild("MountModel"), hum.HipHeight)
	end
	if PART == "K" then go(-60, 5, 130, 0); M.mount(plr, "Elephant1"); task.wait(1); workspace:SetAttribute("Follow", Vector3.new(34, 2, 0)); workspace:SetAttribute("WalkTest", 1); task.wait(0.8); watch("legs"); shot("Elephant_walk"); workspace:SetAttribute("WalkTest", 0); M.dismount(plr); task.wait(0.8) end
	local prompts, war = 0, 0; for _, m in ipairs(CS:GetTagged("Mount")) do if m:GetAttribute("Kind") == "WarHorse" then war = war + 1; if m.PrimaryPart:FindFirstChildWhichIsA("ProximityPrompt") then prompts = prompts + 1 end end end; ck("war horses in map", war == 2 and prompts == 2, war .. "/" .. prompts)
	local hits = {}; for _, m in ipairs(CS:GetTagged("Mount")) do if m.PrimaryPart then
		local cf = m.PrimaryPart.CFrame; local op = OverlapParams.new(); op.FilterDescendantsInstances = { m, workspace.Terrain }
		for _, x in ipairs(workspace:GetPartBoundsInBox(cf, Vector3.new(3, 5, 10), op)) do if x.CanCollide then table.insert(hits, m:GetAttribute("Kind") .. "@" .. math.floor(cf.X) .. "," .. math.floor(cf.Z) .. ":" .. x:GetFullName()) end end
		local dn = workspace:Raycast(cf.Position, Vector3.new(0, -12, 0), rp); if dn and dn.Material == Enum.Material.Water then table.insert(hits, "water " .. math.floor(cf.X)) end
	end end; ck("map horses stand clear", #hits == 0, table.concat(hits, " | "))
	workspace:SetAttribute("Follow", nil); go(300, 5, 655); for _, m in ipairs(CS:GetTagged("Mount")) do if m:GetAttribute("Kind") == "WarHorse" and (m.PrimaryPart.Position - Vector3.new(0, 0, 0)).Magnitude < 1e5 then local q = m.PrimaryPart.Position; go(q.X + 6, q.Y, q.Z + 12); workspace:SetAttribute("Cam", table.concat({ q.X + 14, q.Y + 6, q.Z - 20, q.X - 6, q.Y, q.Z }, ",")); task.wait(1); shot("stable"); break end end
	elseif PART == "L" or PART == "M" or PART == "N" or PART == "O" or PART == "Q" or PART == "R" then
	-- สัตว์แบบใหม่ทุกตัว: ขึ้น ยืน วิ่ง ลง
	local pre, a, b = "Horse", 3, 8; if PART == "M" then a, b = 9, 14 elseif PART == "N" or PART == "Q" then pre, a, b = "Elephant", PART == "N" and 1 or 5, PART == "N" and 4 or 8 elseif PART == "O" or PART == "R" then pre, a, b = "Buffalo", PART == "O" and 1 or 5, PART == "O" and 4 or 8 end
	local far = pre == "Elephant" and 2 or 1
	local function watch(v) workspace:SetAttribute("Press", nil); task.wait(0.05); workspace:SetAttribute("Press", v) end
	for i = a, b do
		local k = pre .. i; go(-60, 5, 130, 0); local hip = hum.HipHeight; workspace:SetAttribute("Follow", Vector3.new(13, 5, -13) * far); M.mount(plr, k); workspace:SetAttribute("TestRun", false); task.wait(0.6); workspace:SetAttribute("TestRun", true)
		ck(k .. " mounted", char:GetAttribute("Mount") == k and char:FindFirstChild("MountModel") ~= nil); shot(k .. "_stand")
		local p0 = root.Position; workspace:SetAttribute("Follow", Vector3.new(17, 1, 0) * far); workspace:SetAttribute("WalkTest", 1); task.wait(0.5); watch("horsewatch:run" .. k .. ":1"); shot(k .. "_run"); task.wait(0.15)
		ck(k .. (pre == "Elephant" and " moves" or " runs"), (root.Position - p0).Magnitude > (pre == "Elephant" and 20 or 28), math.floor((root.Position - p0).Magnitude))
		if k == "Buffalo1" or k == "Horse13" then workspace:SetAttribute("JumpNow", i); task.wait(0.2); shot(k .. "_jump") end
		workspace:SetAttribute("WalkTest", 0); M.dismount(plr); task.wait(0.35); ck(k .. " dismount", hum.HipHeight == hip and hum.WalkSpeed == 16 and not char:FindFirstChild("MountModel"), hum.HipHeight .. "/" .. hum.WalkSpeed)
	end
	workspace:SetAttribute("Follow", nil)
	local n, pr = 0, 0; for _, m in ipairs(CS:GetTagged("Mount")) do if G.mounts[m:GetAttribute("Kind")] then n = n + 1 end; if m.PrimaryPart:FindFirstChildWhichIsA("ProximityPrompt") then pr = pr + 1 end end; ck("all map mounts rideable", n == 42 and pr == 42, n .. "/" .. pr)
	elseif PART == "S" or PART == "T" then
		-- อาวุธทุกแบบ: ถือ และฟันต่อเนื่อง
		local all = table.clone(G.weaponOrder); table.insert(all, 1, "machete"); local n = 0
		for _, id in ipairs(all) do for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then n = n + 1 end end end
		ck("owner has every weapon", n == 14, n); go(-60, 5, 130, 0); workspace:SetAttribute("Follow", Vector3.new(5, 2.5, -9)); workspace:SetAttribute("WalkTest", 0.21)
		for i = PART == "S" and 1 or 8, PART == "S" and 7 or 14 do
			local id = all[i]; hum:UnequipTools(); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then hum:EquipTool(t) end end
			char:PivotTo(CFrame.new(-60, root.Position.Y, 130))
			task.wait(0.35); shot(id .. "_hold"); workspace:SetAttribute("CombatTest", nil); task.wait(); workspace:SetAttribute("CombatTest", "hold1"); shot(id .. "_a"); shot(id .. "_b"); workspace:SetAttribute("CombatTest", "hold0"); task.wait(0.3)
		end
		workspace:SetAttribute("WalkTest", nil); workspace:SetAttribute("Follow", nil)
	elseif PART == "U" then
		-- ต่อสู้จริงผ่านปุ่มของผู้เล่น
		local F = require(S.Fight); local function act(v) workspace:SetAttribute("CombatTest", nil); task.wait(0.08); workspace:SetAttribute("CombatTest", v) end
		local function hold(id) hum:UnequipTools(); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then hum:EquipTool(t) end end; task.wait(0.4) end
		local function foe(kind) local b, bd = nil, 1e9; for _, e in pairs(E.list) do if e.kind == kind and e.hum.Health > 0 then local q = (e.root.Position - root.Position).Magnitude; if q < bd then b, bd = e, q end end end; return b or E.spawn(kind, root.Position.X, root.Position.Z - 9, 2, 30) end
		hum.MaxHealth, hum.Health = 9000, 9000
		local camp; for _, c in ipairs(Map.camps) do if c.kind == "burma" then camp = c; break end end
		go(camp.pos[1], 5, camp.pos[2] + 14, 0); hold("machete"); hum.MaxHealth, hum.Health = 9000, 9000
		local e = foe("burma"); local q = e.root.Position; char:PivotTo(CFrame.lookAt(q + Vector3.new(0, 0.5, 9), q + Vector3.new(0, 0.5, 0))); task.wait(0.3)
		workspace:SetAttribute("Follow", Vector3.new(7, 6, 13)); local kills0 = d.xp + d.level * 1000; local hits, last = 0, hum.Health; local hc = hum.HealthChanged:Connect(function(v) if v < last - 1 then hits = hits + 1 end; last = v end); act("hold1"); shot("fightA"); shot("fightB"); shot("fightC"); shot("fightD"); task.wait(2); act("hold0"); ck("kills by holding the button", d.xp + d.level * 1000 > kills0, d.xp .. "/" .. d.level); task.wait(3); hc:Disconnect(); ck("enemies hit back", hits > 0, hits); hold("iron_sword")
		e = foe("burma"); q = e.root.Position; char:PivotTo(CFrame.lookAt(q + Vector3.new(0, 0.5, 5), q + Vector3.new(0, 0.5, 0))); e.hum.MaxHealth, e.hum.Health = 5000, 5000; task.wait(0.3); act("heavy1"); shot("heavy"); ck("heavy hits", e.hum.Health < 5000, e.hum.Health)
		workspace:SetAttribute("Follow", Vector3.new(9, 3, 5)); go(-60, 5, 130, 0); hum.MaxHealth, hum.Health = 9000, 9000; task.wait(1.5); local a = root.Position; act("roll1"); task.wait(0.12); hum.Health = 5000; E.hurtPlayer(plr, hum, 100, e); ck("dodge avoids damage", hum.Health >= 5000, hum.Health); shot("roll"); ck("dodge moves", (root.Position - a).Magnitude > 6, math.floor((root.Position - a).Magnitude)); hum.Health = 5000; E.hurtPlayer(plr, hum, 100, e); ck("hit after dodge ends", hum.Health < 4990, hum.Health)
		local n = 0; for _ = 1, 9 do if F.dodge(plr, Vector3.new(0, 0, 1)) then n = n + 1 end; task.wait(0.62) end; ck("stamina limits dodging", n < 8 and n > 2, n)
		-- ผลพิเศษ และปืน
		workspace:SetAttribute("Follow", nil); hold("matchlock"); go(-60, 5, 130, 0); local clear, at = nil, nil
		do -- หาทิศที่ไม่มีของบัง 40 studs
			local q2 = RaycastParams.new(); q2.FilterDescendantsInstances = { char, workspace.Enemies }
			for a = 0, 330, 30 do local v = Vector3.new(math.sin(math.rad(a)), 0, math.cos(math.rad(a))) * 40; local o = root.Position; local w = workspace:Raycast(o + Vector3.new(0, 1.2, 0), v, q2); if a == 180 then print("INFO rror toward old target blocked by " .. (w and w.Instance:GetFullName() .. " at " .. math.floor(w.Distance) or "nothing")) end; if not w and not at then clear, at = a, o + v * 0.85 end end
		end
		e = E.spawn("burma", at.X, at.Z, 0, 30); e.busy = os.clock() + 5; task.wait(0.5); e.hum.MaxHealth, e.hum.Health = 5000, 5000; local h1 = e.hum.Health; local fired = F.shoot(plr, e.root.Position); task.wait(0.3); ck("gun hits far target", fired and e.hum.Health < h1, tostring(fired) .. " " .. e.hum.Health .. " dir " .. clear); ck("gun must reload", not F.shoot(plr, e.root.Position))
		for _, k in ipairs({ "slow", "burn", "chain", "drain", "veil" }) do E.effect(plr, e, k, 40, hum) end; task.wait(0.4); shot("effects")
		-- ตีอาวุธ
		d.weapons, d.items, d.level = { machete = true }, {}, 1; ck("craft needs level", (function() for i, n in pairs(G.weapons.fa_fuen.cost) do d.items[i] = n end; return not W.craft(plr, "fa_fuen") end)()); d.level = 20
		local bad = {}; for _, id in ipairs(G.weaponOrder) do d.items = {}; for i, n in pairs(G.weapons[id].cost) do d.items[i] = n end; local ok = W.craft(plr, id); local left = 0; for _, n in pairs(d.items) do left = left + n end; if not ok or left ~= 0 or not d.weapons[id] then table.insert(bad, id) end end; ck("every weapon can be forged", #bad == 0, table.concat(bad, ",")); task.wait(0.5); shot("forged")
	elseif PART == "V" then
		-- บอสทั้งสี่
		hum.MaxHealth, hum.Health = 1e5, 1e5; d.level = 16; L.ClockTime = 12
		for _, b in ipairs(Map.bosses) do
			local id = b[1]; if G.enemies[id].night then L.ClockTime = 18.6; task.wait(1.2) end
			local e; for _, x in pairs(E.list) do if x.kind == id then e = x end end; ck(id .. " is there", e ~= nil)
			if e then
				local q = e.root.Position; go(q.X, q.Y, q.Z + 22 + 4 * e.size, 0); hum.MaxHealth, hum.Health = 1e5, 1e5; shot(id .. "_1"); q = e.root.Position; root.CFrame = CFrame.lookAt(root.Position, Vector3.new(q.X, root.Position.Y, q.Z)); task.wait(0.5)
				local filming = true; task.spawn(function() while filming and e.root.Parent do local m = (e.root.Position + root.Position) / 2; local s = 9 + 6 * e.size; workspace:SetAttribute("Cam", table.concat({ m.X + s * 1.5, m.Y + s * 0.55, m.Z + s * 0.75, m.X, m.Y + e.size, m.Z }, ",")); task.wait(0.05) end; workspace:SetAttribute("Cam", nil) end)
				local hits, last = 0, hum.Health; local hc = hum.HealthChanged:Connect(function(v) if v < last - 1 then hits = hits + 1 end; last = v end)
				for i = 2, 4 do shot(id .. "_" .. i); task.wait(0.5) end; for _ = 1, 25 do if hits > 0 then break end; task.wait(0.2) end; hc:Disconnect()
				filming = false; ck(id .. " attacks", hits > 0, hits .. " hits, move " .. tostring(e.lastMove)); ck(id .. " on the ground", math.abs(e.root.Position.Y - e.stand - E.groundAt(e.root.Position.X, e.root.Position.Z, e.root.Position.Y)) < 3, e.root.Position.Y)
				local t0 = d.items["t_" .. id:sub(6)] or 0; E.damage(plr, e, 1e6, { heavy = true }); task.wait(0.3); ck(id .. " drops", (d.items["t_" .. id:sub(6)] or 0) == t0 + 1); if id == "boss_tiger" then shot("bossdown") end
			end
		end
	elseif PART == "W" then
		-- ชุดพิเศษ และเควสหลายงาน
		local A = require(S.Armor); go(-60, 5, 130, 0); root.Anchored = true; root.CFrame = CFrame.new(-60, root.Position.Y, 130); L.ClockTime = 14; workspace:SetAttribute("Follow", Vector3.new(3.4, 2.2, -8)); local h0 = hum.MaxHealth
		for _, id in ipairs(G.armorOrder) do A.wear(plr, id); task.wait(0.5); ck(id .. " hp", hum.MaxHealth == h0 + G.armors[id].hp and plr:GetAttribute("MaxStamina") == 100 + G.armors[id].stamina, hum.MaxHealth); shot("suit_" .. id) end
		workspace:SetAttribute("Follow", Vector3.new(-3, 2.6, 8)); A.wear(plr, "war"); task.wait(0.5); shot("suit_war_back"); A.wear(plr, nil); task.wait(0.3); ck("armour off", hum.MaxHealth == h0); shot("suit_none"); root.Anchored = false; workspace:SetAttribute("Follow", nil)
		RS.Event:FireClient(plr, "armor"); task.wait(0.3); shot("win_armor"); RS.Event:FireClient(plr, "forge"); task.wait(0.3); shot("win_forge")
		local npc = Q.npcs.lopburi:GetPivot().Position; go(npc.X, npc.Y + 1, npc.Z + 5, 0); d.level = 1; d.done = {}; d.active = {}; Q.choose(plr, "lopburi", "accept:set_tiger"); ck("hard quest locked at first", d.active.set_tiger == nil)
		d.level = 5; d.done.lao = true; Q.talk(plr, "lopburi"); task.wait(0.3); shot("quest_offer"); Q.choose(plr, "lopburi", "accept:set_tiger"); ck("hard quest accepted", d.active.set_tiger ~= nil); task.wait(0.5); shot("quest_track")
		for _ = 1, 8 do Q.progress(plr, "kill", "lao") end; Q.talk(plr, "lopburi"); ck("not finished yet", not d.done.set_tiger); Q.progress(plr, "kill", "boss_tiger"); P.addItem(plr, "leather", 6); Q.talk(plr, "lopburi"); ck("armour from quest", d.done.set_tiger and d.armors.tiger and d.armor == "tiger", tostring(d.armor)); task.wait(0.6); shot("quest_done")
		plr:LoadCharacter(); task.wait(4.5); char = plr.Character; hum, root = char.Humanoid, char.HumanoidRootPart; ck("armour kept after respawn", plr:GetAttribute("MaxStamina") == 115 and char:FindFirstChild("LookParts") ~= nil, hum.MaxHealth)
	elseif PART == "X" or PART == "Y" then
		-- ภาพในถ้ำ
		local V = { { 1030.6, 9.0, 1198.4, 1067.6, 12.0, 1317.9 }, { 1094.1, 9.0, 1388.5, 1097.9, 12.0, 1475.3 }, { 1166.9, 9.0, 1462.7, 1231.5, 14.0, 1513.2 }, { 1054.5, 10.0, 1515.4, 1013.8, 8.0, 1589.9 }, { 1158.1, 12.0, 1588.9, 1174.9, 18.0, 1734.3 }, { 1120.6, 9.0, 1603.7, 1225.5, 14.0, 1690.3 }, { 146.0, 9.0, -2070.0, 152.0, 12.0, -2180.0 }, { 182.0, 10.0, -2110.0, 112.0, 14.0, -2180.0 }, { 142.0, 10.0, -2270.0, 177.0, 8.0, -2340.0 }, { -1522.7, 10.0, 1523.1, -1618.2, 12.0, 1565.3 }, { -1651.9, 10.0, 1633.6, -1734.4, 14.0, 1691.0 }, { -1545.6, 10.0, 1634.8, -1567.4, 8.0, 1732.4 } }
		hum.MaxHealth, hum.Health = 1e6, 1e6; for i = PART == "X" and 1 or 9, PART == "X" and 8 or #V do local v = V[i]; go(v[1], 6, v[3], 0); root.Anchored = true; workspace:SetAttribute("Cam", table.concat(v, ",")); task.wait(1.2); shot("cave" .. i); root.Anchored = false end
		if PART == "Y" then workspace:SetAttribute("Cam", nil); for _, b in ipairs(Map.bosses) do if b[1] ~= "boss_giant" then go(b[2], 6, b[3] + 40, 0); workspace:SetAttribute("Cam", table.concat({ b[2] + 30, 30, b[3] + 62, b[2], 4, b[3] }, ",")); task.wait(1); shot("arena_" .. b[1]) end end; workspace:SetAttribute("Press", "sounds"); task.wait(5) end
	elseif PART == "A" then
	Q.talk(plr, "smith"); task.wait(0.6); go(104, 4, 114, 180); Q.talk(plr, "smith"); shot("dialog"); Q.choose(plr, "smith", "accept:blade"); ck("accept", d.active.blade == 0)
	P.addItem(plr, "copper", 5); ck("ready marker", P.markers(plr).smith == "?"); Q.talk(plr, "smith")
	ck("turn in", d.done.blade and d.weapons.copper_sword and (d.items.copper or 0) == 0); ck("money/xp", d.xp > 0 or d.level > 1, d.level .. "/" .. d.xp)
	ck("craft refused", not W.craft(plr, "iron_sword")); d.level = 5; for _, i in ipairs({ "iron", "coal", "wood", "leather" }) do P.addItem(plr, i, 20) end; ck("craft", W.craft(plr, "iron_sword") == true and d.items.iron == 11, d.items.iron)
	RS.Event:FireClient(plr, "forge"); shot("forge")
	P.addItem(plr, "herb", 10); d.active.learn_white = 0; Q.talk(plr, "monk"); ck("path white", d.path == "white")
	d.active.learn_dark = 0; for _ = 1, 3 do Q.progress(plr, "kill", "krasue") end; Q.talk(plr, "shaman"); ck("switch to dark", d.path == "dark")
	-- ม้าและช้าง (ไม่กดวิ่ง ม้าต้องแค่เดิน)
	workspace:SetAttribute("TestRun", false)
	for _, k in ipairs({ "Horse", "Elephant1" }) do
		go(-60, 5, 130, 0); local hip = hum.HipHeight
		M.mount(plr, k); task.wait(2.2); local y0 = root.Position.Y; local a = root.Position
		shot(k); hum:MoveTo(Vector3.new(-78, 0, -130)); task.wait(1.6); a = root.Position; local t0 = os.clock(); task.wait(1.5); local dist = (root.Position - a).Magnitude / (os.clock() - t0)
		ck(k .. " moves", dist > (G.mounts[k].walk or G.MOUNT_WALK) * 0.8 and (k ~= "Horse" or dist < 20), math.floor(dist) .. " studs/s"); ck(k .. " height", math.abs(y0 - (G.mounts[k].lift + 3)) < 2.5, math.floor(y0 * 10) / 10); shot(k .. "Run")
		M.dismount(plr); task.wait(1); ck(k .. " dismount", hum.HipHeight == hip and hum.WalkSpeed == 16 and not char:FindFirstChild("MountModel"))
	end
	-- ต่อสู้
	local camp = Map.camps[1]; go(camp.pos[1], 5, camp.pos[2] + 10, 0)
	local n = 0; for _, e in pairs(E.list) do n = n + 1 end; ck("enemies", n >= 20, n)
		local high = 0; for _, e in pairs(E.list) do local g = workspace:Raycast(Vector3.new(e.home.X, e.home.Y + 1, e.home.Z), Vector3.new(0, -14, 0), rp); if not g then high = high + 1 end end; ck("no enemy on roofs", high == 0, high)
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
	elseif PART:find("^[P0-7]$") then
	elseif PART == "D" then
	local k = 0
	local function press(w, t) k = k + 1; workspace:SetAttribute("Press", nil); task.wait(0.15); workspace:SetAttribute("Press", w); task.wait(t or 1.2) end
	local npc = Q.npcs.palace:GetPivot().Position; go(npc.X, 4, npc.Z + 5, 0); press("prompt"); shot("talk")
	RS.Event:FireClient(plr, "dialog", { npc = "palace", name = "-", title = "-", text = "-", options = {} })
	local ore; for _, o in ipairs(CS:GetTagged("Ore")) do if o:GetAttribute("Ore") == "copper" then ore = o; break end end
	local op = ore.PrimaryPart.Position; local c = Vector3.new(152, op.Y, -2150); local side = (c - op).Unit * 5; go(op.X + side.X, 5, op.Z + side.Z, 0); task.wait(1)
	workspace:SetAttribute("Cam", table.concat({ op.X + side.X * 2.4, op.Y + 6, op.Z + side.Z * 2.4, op.X, op.Y, op.Z }, ",")); task.wait(0.6)
	press("prompt", 2.4); ck("mine by prompt", (d.items.copper or 0) > 0, d.items.copper); shot("mine"); workspace:SetAttribute("Cam", "")
	go(-60, 5, 130, 0); press("horse", 1); ck("horse by button", char:GetAttribute("Mount") == "Horse"); shot("horseSide"); press("horse", 0.8); ck("horse off by button", char:GetAttribute("Mount") == nil)
	local e; for _, x in pairs(E.list) do if x.kind == "lao" then e = x; break end end
	hum.MaxHealth, hum.Health = 5000, 5000; hum:EquipTool(plr.Backpack["มีดพร้า"]); local p = e.root.Position; char:PivotTo(CFrame.lookAt(p + Vector3.new(0, 0.5, 5), p + Vector3.new(0, 0.5, 0))); task.wait(1.6)
	for _ = 1, 6 do p = e.root.Position; char:PivotTo(CFrame.lookAt(p + Vector3.new(0, 0.5, 5), p + Vector3.new(0, 0.5, 0))); task.wait(0.2); press("attack", 0.5); if e.hum.Health < e.hum.MaxHealth then break end end
	ck("attack by click", e.hum.Health < e.hum.MaxHealth, e.hum.Health); shot("slash")
	elseif PART == "G" then
		local function ghosts() local n = 0; for _, e in pairs(E.list) do if e.data.ghost then n = n + 1 end end; return n end
		L.ClockTime = 18.45; task.wait(3); for _, e in pairs(E.list) do if e.data.ghost then e.hum.Health = 0; break end end
		task.wait(0.5); local n = ghosts(); task.wait(26); ck("ghost comes back", n == 11 and ghosts() == 12, n .. " -> " .. ghosts())
	elseif PART == "E" then
		-- เซฟ: ใช้ที่เก็บจำลอง
		local box, fail = {}, 0
		local function copy(v) if type(v) ~= "table" then return v end; local t = {}; for k, x in pairs(v) do t[k] = copy(x) end; return t end
		local real, wait0 = P.store, P.retryWait
		P.retryWait = 0.01
		P.store = { UpdateAsync = function(_, k, fn) if fail > 0 then fail = fail - 1; error("mock fail") end; local r = fn(copy(box[k])); if r ~= nil then box[k] = copy(r) end; return r end }
		local r, got = P.open(1, "s1", 1); ck("save: new player", r == "ok" and got == nil, r)
		ck("save: write", P.write(1, "s1", { money = 77, items = { iron = 3 } }, false, 1) == "ok" and box.p_1.money == 77)
		ck("save: other server locked out", P.open(1, "s2", 2) == "locked")
		ck("save: other server cannot write", P.write(1, "s2", { money = 0 }, true, 1) == "lost" and box.p_1.money == 77)
		ck("save: release", P.write(1, "s1", { money = 90 }, true, 1) == "ok" and box.p_1._lock == nil)
		ck("save: late autosave refused", P.write(1, "s1", { money = 1 }, false, 1) == "lost" and box.p_1.money == 90)
		fail = 2; r, got = P.open(1, "s3", 5); ck("save: retries then loads", r == "ok" and got.money == 90 and got._lock == nil, r)
		fail = 9; ck("save: reports failure", P.open(2, "s4", 3) == "error"); fail = 0
		box.p_1._lock.t = os.time() - 999; ck("save: stale lock expires", P.open(1, "s5", 1) == "ok")
		P.store, P.retryWait = real, wait0
		-- ร้านค้า
		local Shop = require(S.Shop); local mk = Q.npcs.market:GetPivot().Position
		d.money = 100; go(500, 5, 120); ck("shop: too far", not Shop.buy(plr, "meal") and d.money == 100)
		go(mk.X, 5, mk.Z + 6); ck("shop: buy", Shop.buy(plr, "meal") == true and d.money == 88 and d.items.meal == 1, d.money)
		ck("shop: cannot buy unsold item", not Shop.buy(plr, "gold")); d.money = 3; ck("shop: too poor", not Shop.buy(plr, "tonic") and d.money == 3)
		d.items.iron = 1; ck("shop: sell", Shop.sell(plr, "iron") == true and d.items.iron == 0 and d.money == 11, d.money); ck("shop: nothing to sell", not Shop.sell(plr, "iron"))
		hum.Health = 30; ck("shop: eat", Shop.use(plr, "meal") == true and hum.Health >= 69 and d.items.meal == 0, hum.Health)
		Q.choose(plr, "market", "shop"); shot("shop")
		-- รางวัลซ้ำ
		d.weapons.copper_sword = true; d.active.blade = 0; d.items.copper = 5; local m0 = d.money; Q.talk(plr, "smith"); ck("duplicate weapon pays money", d.money == m0 + G.duplicateWeaponMoney, d.money - m0)
		-- นำทาง: ทุกเควสต้องมีจุดหมายและเส้นทางที่ไม่ตัดน้ำนอกถนน
		local QG, Nav = require(RS.Shared.QuestGuide), require(RS.Shared.Nav); local from = Vector3.new(Map.spawn[1], 3, Map.spawn[2]); local t0, worst = os.clock(), 0
		for _, q in ipairs(G.quests) do
			for _, ready in ipairs({ false, true }) do
				local items = {}; if ready then for id, n in pairs(q.items or {}) do items[id] = n end; for _, t in ipairs(q.tasks or {}) do if t.kind == "item" then items[t.id] = t.count end end end
				local have = ready and q.count or 0; if q.kind == "multi" then have = {}; for i, t in ipairs(q.tasks) do have[i] = ready and t.count or 0 end end
				local t = QG.target(q, have, items, from, true)
				local route, len = Nav.route(Vector2.new(from.X, from.Z), Vector2.new(t.pos.X, t.pos.Z)); local direct = (Vector3.new(t.pos.X, 3, t.pos.Z) - from).Magnitude
				local wet = {}; if #route > 2 then for _, i in ipairs({ 1, #route - 1 }) do local a, b = route[i], route[i + 1]; if (a - b).Magnitude > 16 and Nav.blocked(a, b) then table.insert(wet, i) end end end
				worst = math.max(worst, len / math.max(direct, 60))
				if ready == false or q.kind ~= "talk" then ck("guide " .. q.id .. (ready and " return" or ""), #wet == 0 and len < 1e5, ("%s @ %s, %d studs, %d points%s"):format(t.text, t.place, len, #route, #wet > 0 and " BLOCKED END" or "")) end
			end
		end
		ck("guide not too long", worst < 3.3, math.floor(worst * 100) / 100); ck("guide fast", (os.clock() - t0) / 28 < 0.02, math.floor((os.clock() - t0) / 28 * 1e5) / 100 .. " ms")
		-- หน้าจอรับเควส
		d.active = {}; d.done = {}; P.push(plr); Q.talk(plr, "market"); shot("dialog2"); Q.choose(plr, "market", "accept:rice"); shot("accepted"); d.active.blade = 0; d.active.burma = 5; d.active.elephant = 0; d.active.cast = 0; d.active.ghosts = 0; P.push(plr); task.wait(3); shot("sixQuests"); workspace:SetAttribute("Press", "track"); task.wait(4.5)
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
	L.ClockTime = 18.45; task.wait(3); local gh = 0; for _, e in pairs(E.list) do if e.data.ghost then gh = gh + 1 end end; ck("ghosts at night", gh == 23, gh)
	local g1; for _, e in pairs(E.list) do if e.kind == "krasue" then g1 = e end end; go(g1.root.Position.X, g1.root.Position.Y + 3, g1.root.Position.Z + 16, 0); L.ClockTime = 20; task.wait(1.2); shot("ghost")
	go(-60, 5, 130, 0); task.wait(2); shot("night"); L.ClockTime = 5.6; task.wait(1.5); gh = 0; for _, e in pairs(E.list) do if e.data.ghost then gh = gh + 1 end end; ck("ghosts gone", gh == 0, gh)
	end
	end
	local low = 0; for _, e in pairs(E.list) do if e.root.Position.Y < -3 then low = low + 1 end end; ck("no enemy underground", low == 0, low)
end)
if not ok then ck("test script", false, err) end
game:GetService("StudioTestService"):EndTest(table.concat(out, "\n"))
