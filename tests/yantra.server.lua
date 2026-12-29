-- ตรวจระบบยันต์  R = เงื่อนไขและการสวม  N = งานใหม่ (เจดีย์ เต่า จระเข้ วิ่ง)  P = ผลติดตัว  W D = ท่าร่ายสายขาว/ดำ  V1 V2 V3 = ภาพท่า  S = หน้าจอ
local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local P, W, F, E, Q, Sk, Y, Shop, M = require(S.Profiles), require(S.Weapons), require(S.Fight), require(S.Enemies), require(S.Quests), require(S.Skills), require(S.Yantra), require(S.Shop), require(S.Mounts)
local G, L, Map = require(RS.Shared.GameData), require(RS.Shared.Yantra), require(RS.Shared.MapData)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local bad = 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(2)
	char = plr.Character; root, hum = char.HumanoidRootPart, char.Humanoid
	local d = P.get(plr); local HOME = V3(-60, 5, 136)
	local function go(p) char:PivotTo(CFrame.lookAt(p, p + V3(0, 0, -1))); root.AssemblyLinearVelocity = V3() end
	local function visit(p) pcall(plr.RequestStreamAroundAsync, plr, p, 5); go(p); task.wait(0.6) end
	visit(HOME)
	local function hold(id) hum:UnequipTools(); W.hand(plr, id); task.wait(0.1); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then hum:EquipTool(t) end end; task.wait(0.35) end
	local es = {}
	local function clear() for _, e in ipairs(es) do E.list[e.model] = nil; e.model:Destroy() end; es = {} end
	local function foe(kind, x, z, awake) local e = E.spawn(kind, root.Position.X + x, root.Position.Z + z, 0, 30); e.hum.MaxHealth, e.hum.Health = 1e6, 1e6; if not awake then e.busy = 1e12; e.root.Anchored = true end; table.insert(es, e); return e end
	local function lost(e) return 1e6 - e.hum.Health end
	local function ahead() return root.Position + V3(0, 0, -20) end
	local function wearOnly(...) local y = P.free(plr) and nil; for _, k in ipairs({ "5", "6", "7", "8" }) do local w = P.yantState(plr).wear[k]; if w then Y.wear(plr, w) end end; for _, id in ipairs({ ... }) do Y.wear(plr, id) end end
	local function own(id) P.FREE_UPGRADE_IN_STUDIO = false; d.path = L.list[id].path; d.yant.own[id] = true; d.yant.wear = {}; Y.wear(plr, id); Y.reset(plr) end
	local function hurt(from, far, n) hum.MaxHealth, hum.Health = 1e5, 1e5; F.guardTime(plr, -9); E.hurtPlayer(plr, hum, n or 1000, from, far); return 1e5 - hum.Health end
	if PART == "R" then
		P.FREE_UPGRADE_IN_STUDIO = false; local n = 0
		for id, y in pairs(L.list) do n = n + 1; for i in pairs(y.give) do if not G.items[i] then ck("item exists " .. i, false) end end; for _, t in ipairs(y.tasks) do local k = t.key and t.key:match("^k_(.+)"); if k and not G.enemies[k] or t.t == "done" and not G.questById[t.id] then ck("task target " .. id, false) end end end
		ck("30 designs", n == 30 and #L.order.white == 15 and #L.order.dark == 15); ck("townsfolk quests enough", (function() local all = {}; for _, q in ipairs(G.quests) do all[q.id] = true end; return L.folk(G, all) end)() >= 8)
		d.path, d.level, d.money, d.merit, d.karma = nil, 20, 5000, 500, 500; Y.take(plr, "w1"); ck("no path refused", not d.yant.own.w1)
		d.path = "white"; d.done.learn_white = true; Y.take(plr, "w1"); ck("far from teacher refused", not d.yant.own.w1)
		visit(V3(280, 6, 66)); Y.take(plr, "d1"); ck("other path refused", not d.yant.own.d1); ck("first design free", Y.take(plr, "w1") and d.yant.own.w1 and d.money == 5000 and d.yant.wear["5"] == "w1")
		ck("not twice", Y.take(plr, "w1") == nil)
		d.items = { herb = 14 }; d.count.tonic = 3; Y.take(plr, "w3"); ck("missing herb refused, nothing taken", not d.yant.own.w3 and d.items.herb == 14 and d.money == 5000)
		d.items.herb = 16; d.count.tonic = 2; Y.take(plr, "w3"); ck("missing task refused", not d.yant.own.w3 and d.items.herb == 16); d.count.tonic = 3; Y.take(plr, "w3"); ck("offerings consumed on success", d.yant.own.w3 and d.items.herb == 1 and d.money == 4920)
		d.level = 2; d.items.meal = 3; Y.take(plr, "w2"); ck("level refused", not d.yant.own.w2); d.level = 20; Y.take(plr, "w2"); ck("w2 without points", d.yant.own.w2)
		ck("three worn", d.yant.wear["5"] == "w1" and d.yant.wear["6"] == "w3" and d.yant.wear["7"] == "w2")
		d.yant.own.w8, d.yant.own.w5, d.yant.own.w10, d.yant.own.d1 = true, true, true, true
		ck("fourth normal refused", Y.wear(plr, "w8") == nil); Y.wear(plr, "w5"); ck("big goes to 8", d.yant.wear["8"] == "w5"); Y.wear(plr, "w10"); ck("one big only, swaps", d.yant.wear["8"] == "w10"); ck("dark refused", Y.wear(plr, "d1") == nil)
		Y.wear(plr, "w1"); ck("take off", d.yant.wear["5"] == nil); Y.wear(plr, "w8"); ck("free slot reused", d.yant.wear["5"] == "w8"); for _, v in ipairs({ 5, {}, "x", "w99" }) do if Y.wear(plr, v) or Y.take(plr, v) or Y.cast(plr, v, ahead()) then ck("bad input", false) end end
		d.path = "dark"; ck("other path yantra asleep", not Y.has(plr, "w8") and Y.cast(plr, "5", ahead()) == nil and d.yant.own.w8 == true); d.path = "white"; ck("back again", Y.has(plr, "w8"))
		-- สายดำตอนกลางคืน
		d.path = "dark"; d.count.k_boss_spirit = 1; d.items.t_spirit = 1; d.karma = 40; visit(V3(-1036, 6, -634)); Lt.ClockTime = 12; Y.take(plr, "d5"); ck("rahu refused by day", not d.yant.own.d5); Lt.ClockTime = 21; Y.take(plr, "d5"); ck("rahu at night", d.yant.own.d5 and d.items.t_spirit == 0)
		-- แต้มและตัวนับจากการปราบ
		local g = foe("krasue", 0, -8, true); local c0 = d.count.ghost or 0; hum.MaxHealth, hum.Health = 1000, 300; E.damage(plr, g, 2e6, {}); task.wait(0.5); ck("ghost counts", d.count.ghost == c0 + 1 and d.count.k_krasue == 1 and d.count.low == 1)
		-- ร่ายได้หรือไม่
		d.yant.wear = {}; Y.wear(plr, "d1"); hum.MaxHealth, hum.Health = 1e5, 1e5; ck("cast", Y.cast(plr, "5", ahead()) == true); ck("cooldown", Y.cast(plr, "5", ahead()) == nil); Y.wear(plr, "d1"); Y.wear(plr, "d1"); ck("re-wear keeps cooldown", Y.cast(plr, "5", ahead()) == nil); ck("empty slot", Y.cast(plr, "6", ahead()) == nil)
		-- โหมดทดสอบแยกจากข้อมูลจริง
		P.FREE_UPGRADE_IN_STUDIO = true; Y.wear(plr, "w4"); ck("studio trial separate", Y.has(plr, "w4") and not d.yant.own.w4); Y.wear(plr, "d6"); ck("trial swaps path", Y.has(plr, "d6") and not Y.has(plr, "w4")); ck("trial never saved", Y.take(plr, "w4") == nil and not d.yant.own.w4)
	elseif PART == "N" then
		P.FREE_UPGRADE_IN_STUDIO = false; d.path = "white"
		ck("temples to worship", Y.temples >= 5, Y.temples); local seen = 0; for _, p in ipairs(workspace.Map:GetDescendants()) do if p.Name == "Worship" then seen = seen + 1; print("INFO rror temple " .. tostring(p.Position) .. " " .. p.Parent.Name .. " reach " .. p:FindFirstChildOfClass("ProximityPrompt").MaxActivationDistance) end end
		Y.worship(plr, "a"); Y.worship(plr, "a"); Y.worship(plr, "b"); ck("each temple once", d.count.chedi == 2)
		d.money = 100; visit(V3(-28, 5, 76)); Shop.buy(plr, "turtle"); ck("turtle bought", d.items.turtle == 1 and d.money == 75); Shop.use(plr, "turtle"); ck("not away from water", d.items.turtle == 1, d.items.turtle)
		local crocs = {}; for _, c in ipairs(Map.camps) do if c.kind == "croc" then table.insert(crocs, c) end end; ck("crocodile banks", #crocs >= 2, #crocs)
		for i, c in ipairs(crocs) do visit(V3(c.pos[1], 8, c.pos[2])); local n = 0; for _, e in pairs(E.list) do if e.kind == "croc" and (e.root.Position - root.Position).Magnitude < 60 then n = n + 1; if e.root.Position.Y < -8 then ck("croc under water", false, e.root.Position.Y) end end end; ck("crocs alive at bank " .. i, n >= 1, n .. " at " .. c.pos[1] .. "," .. c.pos[2])
			if i == 1 then hum.MaxHealth, hum.Health = 1e5, 1e5; Shop.use(plr, "turtle"); ck("turtle released at bank", d.items.turtle == 0 and d.count.turtle == 1); Lt.ClockTime = 15; workspace:SetAttribute("Press", "nogui"); task.wait(2.2); mark("croc"); task.wait(0.6); ck("crocs attack", hum.Health < 1e5, 1e5 - hum.Health)
				for _, e in pairs(E.list) do if e.kind == "croc" then E.damage(plr, e, 1e5, {}); break end end; task.wait(0.3); ck("croc counted", d.count.k_croc == 1) end end
		visit(V3(280, 6, 66)); local t, far = Y.runTime(); ck("run time makes sense", type(far) == "number" and t > far / 25.6 * 1.2 and t < 200, t .. " s for " .. tostring(far)); Y.run(plr); task.wait(0.5); mark("run"); M.mount(plr, "Horse"); task.wait(0.6); go(V3(56, 23, 870)); task.wait(0.6); ck("riding cancels", (d.count.run or 0) == 0); M.dismount(plr)
		visit(V3(280, 6, 66)); Y.run(plr); task.wait(0.4); visit(V3(56, 23, 868)); task.wait(0.5); ck("message delivered", d.count.run == 1)
		d.money = 100; d.items.copper = 3; visit(V3(-28, 5, 76)); Shop.sell(plr, "copper"); ck("sales counted", d.count.sold == 5)
	elseif PART == "P" then
		hold("iron_sword"); own("w1"); local e = foe("burma", 0, -10); local full = 1000 * (1 - P.stats(plr).guard)
		ck("w1 -8%", math.abs(hurt(e) - full * 0.92) < 3, hurt(e)); own("w4"); ck("w4 only thrown", math.abs(hurt(e, true) - full * 0.85) < 3 and math.abs(hurt(e) - full) < 3); own("w9"); ck("w9", math.abs(hurt(e) - full * 0.95) < 3 and plr:GetAttribute("Steady"))
		own("w11"); ck("w11 near only", math.abs(hurt(e) - full * 0.92) < 3); own("d11"); ck("d11 blades", math.abs(hurt(e) - full * 0.94) < 3); local g = foe("krasue", 8, -10); own("d15"); ck("d15 ghosts", math.abs(hurt(g) - full * 0.75) < 3 and math.abs(hurt(e) - full) < 3)
		own("w2"); ck("w2 regen", math.abs((plr:GetAttribute("StamRegen") or 0) - 28.8) < 1e-6, plr:GetAttribute("StamRegen")); own("w8"); ck("w8 speed", math.abs(hum.WalkSpeed - 17.6) < 0.01, hum.WalkSpeed); M.mount(plr, "Horse"); task.wait(0.3); Y.wear(plr, "w8"); M.dismount(plr); ck("speed right after riding", hum.WalkSpeed == 16, hum.WalkSpeed); own("w7"); ck("w7 jump", hum.JumpPower == 62)
		own("w1"); P.applyLevel(plr); local h0 = hum.MaxHealth; own("w12"); ck("w12 hp", math.abs(hum.MaxHealth / h0 - 1.08) < 0.01, hum.MaxHealth); own("w13"); ck("w13 price", P.price(plr, { buy = 100 }) == 95); own("w3"); ck("w3 heal", P.healMult(plr) == 1.25)
		own("w10"); ck("w10 spell", P.spell(plr) == 1.1); own("w14"); local two = 0; for _ = 1, 4000 do if Y.oreLuck(plr) == 2 then two = two + 1 end end; ck("w14 about 5%", two > 130 and two < 280, two / 40); own("w15"); ck("w15 xp", P.xpUp(plr, 100) == 110, P.xpUp(plr, 100))
		own("d6"); ck("d6 haste", char:GetAttribute("Haste") == 1.08); own("d1"); ck("d1 sight", plr:GetAttribute("GhostEye") and not char:GetAttribute("Haste")); own("d3"); ck("d3 veil", E.veil(plr) > 1)
		Lt.ClockTime = 12; own("w5"); ck("w5 ghosts +30%", E.boost(plr, g, 1000, {}) == 1300 and E.boost(plr, e, 1000, {}) == 1000); own("d5"); ck("d5 day", E.boost(plr, e, 1000, {}) == 1000); Lt.ClockTime = 22; ck("d5 night", E.boost(plr, e, 1000, {}) == 1150); own("d9"); hum.MaxHealth, hum.Health = 1000, 500; ck("d9 half hp", E.boost(plr, e, 1000, {}) == 1150, E.boost(plr, e, 1000, {})); hum.Health = 1000
		own("d13"); e.root.CFrame = CFrame.lookAt(e.root.Position, e.root.Position + V3(0, 0, -1)); ck("d13 behind", E.boost(plr, e, 1000, {}) == 1150); e.root.CFrame = CFrame.lookAt(e.root.Position, e.root.Position + V3(0, 0, 1)); ck("d13 front", E.boost(plr, e, 1000, {}) == 1000); own("d4"); E.damage(plr, e, 10, {}); ck("d4 slows", e.dragTill > os.clock())
		own("d7"); local h1 = lost(e); for _ = 1, 60 do E.damage(plr, e, 100, {}) end; ck("d7 poison", e.poison == true); task.wait(3.6); ck("poison ends", not e.poison and lost(e) > h1 + 6000 + 40, lost(e) - h1); own("d8"); ck("d8 burn", E.burnMore(plr) == 3)
		own("d14"); local dud = 0; for _ = 1, 500 do if hurt(e, true) == 0 then dud = dud + 1 end end; ck("d14 about 10%", dud > 25 and dud < 80, dud / 5)
		own("w6"); ck("w6 money", E.loot(plr, e, { money = 100, item = {} }).money == 115); own("d12"); local n = 0; for _ = 1, 2000 do n = n + E.loot(plr, e, { money = 1, item = { cord = 1 } }).item.cord - 1 end; ck("d12 about 10%", n > 140 and n < 260, n / 20)
		own("d2"); hum.MaxHealth, hum.Health = 100, 40; F.guardTime(plr, -9); E.hurtPlayer(plr, hum, 5000, e); ck("d2 doll saves", hum.Health == 35, hum.Health); F.guardTime(plr, -99); task.wait(1.7); ck("only once", F.last(plr, hum) == nil)
		Lt.ClockTime = 12; clear()
	elseif PART == "W" or PART == "D" then
		hold("iron_sword"); local base, e, b
		local function cast(id) own(id); hum.MaxHealth, hum.Health = 1e5, 1e5; return Y.cast(plr, L.list[id].big and "8" or "5", ahead()) end
		local function set() clear(); go(HOME); e, b = foe("burma", 0, -9), foe("burma", 0, 9) end
		base = F.power(plr, G.weapons.iron_sword, "iron_sword"); Lt.ClockTime = 12
		if PART == "W" then
			set(); cast("w1"); local z = 0; for _ = 1, 9 do z = z + hurt(e) end; ck("w1 nine hits", z == 0); ck("w1 tenth hurts", hurt(e) > 0)
			cast("w2"); ck("w2 power and speed", P.stats(plr).power >= 0.2 and hum.WalkSpeed > 19, hum.WalkSpeed); task.wait(0.8); local y0 = root.Position.Y; cast("w3"); hum.MaxHealth, hum.Health = 1000, 100; task.wait(2); ck("w3 floats above lotus", root.Position.Y - y0 > 4.6 and root.Position.Y - y0 < 6.4, root.Position.Y - y0); task.wait(2.4); ck("w3 heals half (with its own +25%)", hum.Health > 580 and hum.Health < 660, hum.Health); task.wait(1.4); ck("w3 back on the ground", math.abs(root.Position.Y - y0) < 0.5, root.Position.Y - y0)
			Y.reset(plr); cast("w3"); task.wait(1.2); M.mount(plr, "Horse"); task.wait(1.5); local up = root.Position.Y - y0; M.dismount(plr); task.wait(3); ck("w3 then horse, then ground", math.abs(root.Position.Y - y0) < 0.6 and math.abs(up - G.mounts.Horse.lift) < 0.3, up); set()
			cast("w4"); task.wait(0.3); ck("w4 stops thrown only", hurt(e, true) == 0 and hurt(e) > 0 and e.slowTill > os.clock()); local g = foe("krasue", 8, -8); local a0 = lost(e); cast("w5"); task.wait(1); ck("w5 burns, ghosts more", lost(e) - a0 > base * 2 and lost(g) > base * 6, lost(g)); set()
			cast("w6"); ck("w6 rich", E.loot(plr, e, { money = 100, item = {} }).money > 165); cast("w7"); local w7, top = root.Position.Y, 0; for _ = 1, 20 do task.wait(0.05); top = math.max(top, root.Position.Y - w7) end; ck("w7 lifts", top > 14, top); task.wait(0.95); ck("w7 glides", root.AssemblyLinearVelocity.Y > -12, root.AssemblyLinearVelocity.Y); go(HOME); task.wait(3.4)
			set(); b.root.CFrame = b.root.CFrame + V3(0, 0, -33); cast("w8"); task.wait(1.1); ck("w8 leaps and slams", (root.Position - HOME).Magnitude > 12 and lost(b) > base * 2.4, (root.Position - HOME).Magnitude); set()
			cast("w9"); ck("w9 no damage, slow", hurt(e) == 0 and hurt(e, true) == 0 and hum.WalkSpeed < 10); cast("w10"); task.wait(1); ck("w10", lost(e) > base * 4 and lost(b) > base * 4, lost(e)); local run = foe("burma", 5, -5, true); cast("w11"); task.wait(2.2); ck("w11 flee", (run.root.Position - root.Position).Magnitude > 12, (run.root.Position - root.Position).Magnitude)
			cast("w12"); ck("w12 shell", hurt(e) == 0 and hurt(e, true) == 0); go(HOME + V3(40, 0, 0)); ck("w12 only inside", hurt(e) > 0); set(); task.wait(4); local v = foe("burma", 4, -4, true); cast("w13"); hum.Health = 1e5; task.wait(2.5); ck("w13 calms", hum.Health == 1e5 and v.busy > os.clock())
			local full = hurt(e); cast("w14"); task.wait(0.1); ck("w14 -30%", math.abs(hurt(e) / 1000 - 0.7) < 0.03, hurt(e)); cast("w15"); hum.MaxHealth, hum.Health = 1000, 100; task.wait(1); ck("w15 heals half", hum.Health >= 590, hum.Health)
		else
			set(); cast("d1"); task.wait(1.8); ck("d1 five spirits", lost(e) + lost(b) > base * 3.6, lost(e) + lost(b)); set(); local v = foe("burma", 0, -12, true); cast("d2"); ck("d2 three dolls", #E.decoys == 3 and #workspace.Dolls:GetChildren() == 3); local h = 0; for _, x in ipairs(E.decoys) do h = h + x.hum.Health end; task.wait(4); local h2 = 0; for _, x in ipairs(E.decoys) do h2 = h2 + x.hum.Health end; ck("dolls draw and deal damage", h2 < h and lost(v) > 0, h - h2 .. " / " .. lost(v)); ck("player left alone", hum.Health == 1e5); for _, x in ipairs(E.decoys) do x.hum.Health = 0 end; task.wait(1.4); ck("dolls leave", #E.decoys == 0 and #workspace.Dolls:GetChildren() == 0)
			set(); v = foe("burma", 0, -5, true); cast("d3"); ck("d3 blind", e.missTill > os.clock() + 5); set(); cast("d4"); ck("d4 chains", e.rootTill > os.clock() + 2 and lost(e) > base); cast("d5"); hum.MaxHealth, hum.Health = 1000, 100; local a0 = lost(e); task.wait(1); ck("d5 drains", lost(e) - a0 > base * 3.8 and hum.Health > 230, hum.Health)
			cast("d6"); ck("d6 tiger", P.stats(plr).power >= 0.35 and hum.WalkSpeed > 20, hum.WalkSpeed); set(); cast("d7"); task.wait(1.2); ck("d7 lane and poison", lost(e) > base and e.poison and lost(b) == 0, lost(e)); set(); cast("d8"); task.wait(0.9); ck("d8 lane and fire", e.burnt and lost(e) > base and lost(b) == 0)
			set(); cast("d9"); ck("d9 pays 20%", math.abs(hum.Health - 8e4) < 1, hum.Health); ck("d9 blades stop, bullets do not", hurt(e) == 0 and hurt(e, true) > 0); set(); cast("d10"); task.wait(1.1); ck("d10 charge", lost(e) > base * 6 and lost(e) < base * 8 and lost(b) == 0, lost(e))
			set(); cast("d11"); task.wait(0.7); ck("d11 bite one", lost(e) > base * 2.9 and lost(b) == 0); set(); v = foe("burma", 6, -6, true); cast("d12"); task.wait(0.3); local at = v.root.Position; hum.Health = 1e5; task.wait(2.5); ck("d12 web holds", (v.root.Position - at).Magnitude < 2 and hum.Health == 1e5, (v.root.Position - at).Magnitude)
			set(); cast("d13"); task.wait(2.5); ck("d13 eight bites on one", lost(e) > base * 4.4 and lost(e) < base * 7 and lost(b) == 0, lost(e) / base); cast("d14"); ck("d14 jams", e.jamTill > os.clock() + 4 and e.weakTill > os.clock() + 4); set(); local g = foe("pret", 9, -9); cast("d15"); task.wait(1.3); ck("d15 ghost gone, others hurt", g.hum.Health <= 0 and lost(e) > base * 4, lost(e))
		end
		clear()
	elseif PART == "F" then Lt.ClockTime = 15; workspace:SetAttribute("Press", "nogui"); workspace:SetAttribute("YtTest", "models"); task.wait(5); char:PivotTo(CFrame.new(HOME + V3(0, 0, 30)))
		for i, cm in ipairs({ "0,5,11,0,1.5,-6", "0,5,12,0,1.8,-6", "0,4,13,0,1.8,0" }) do workspace:SetAttribute("YtTest", "cam:" .. cm); task.wait(0.3); workspace:SetAttribute("YtTest", "face:" .. i); task.wait(1.6); mark("face" .. i); task.wait(1) end
	elseif PART == "L" then Lt.ClockTime = 15; workspace:SetAttribute("Press", "nogui"); workspace:SetAttribute("YtTest", "cam:0,14,-16,0,8,14"); task.wait(0.5); workspace:SetAttribute("YtTest", "lab"); task.wait(9); mark("lab")
	elseif PART:sub(1, 1) == "M" then -- โมเดลในท่าร่าย ถ่ายใกล้ 3 จังหวะ
		Lt.ClockTime = 15; workspace:SetAttribute("Press", "nogui"); hold("iron_sword"); hum.MaxHealth, hum.Health = 1e5, 1e5; workspace:SetAttribute("YtTest", "models"); task.wait(16)
		local list = ({ M1 = { "w3", "w4", "w7", "w10", "w13" }, M2 = { "d1", "d3", "d6", "d7", "d8" }, M3 = { "d10", "d11", "d13", "d15" } })[PART]
		local cam = { w3 = "0,11,-13,0,2,2", w4 = "14,8,-14,0,3,2", w7 = "4,13,-17,0,13,0", w10 = "3,12,-26,0,8,0", w13 = "9,9,15,0,6,0", d1 = "7,7,20,0,4,8", d3 = "10,9,2,0,5,14", d6 = "-11,6,10,0,3,-1", d7 = "17,9,18,0,4,9", d8 = "13,8,17,0,1,9", d10 = "22,8,20,0,5,11", d11 = "-3,8,-2,0,3,14", d13 = "13,7,22,0,3,13", d15 = "27,11,16,0,8,9" }
		local at = { d1 = { 0.3, 0.55, 0.85 }, d7 = { 0.25, 0.65, 1 }, d8 = { 0.4, 0.65, 0.95 }, d10 = { 0.12, 0.4, 0.7 }, d11 = { 0.3, 0.6, 0.95 }, d13 = { 0.4, 0.75, 1.1 }, d15 = { 0.5, 0.85, 1.2 }, w4 = { 0.3, 0.8, 1.4 }, w7 = { 0.25, 0.5, 0.8 } }
		for i, id in ipairs(list) do
			clear(); for _, x in ipairs(E.decoys) do x.hum.Health = 0 end; char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, 1))); root.AssemblyLinearVelocity = V3(); foe("burma", id == "d15" and -6 or 0, 15); foe("burma", -4, 18); workspace:SetAttribute("YtTest", "cam:" .. cam[id])
			for _, k in ipairs({ "5", "6", "7", "8" }) do local w = P.yantState(plr).wear[k]; if w then Y.wear(plr, w) end end; Y.wear(plr, id); Y.reset(plr); task.wait(1.6); Y.cast(plr, L.list[id].big and "8" or "5", root.Position + V3(0, 0, 15)); local t0 = os.clock()
			for j, t in ipairs(at[id] or { 0.5, 1, 1.6 }) do task.wait(math.max(0, t - (os.clock() - t0))); mark(id .. "_" .. j) end; task.wait(3.6)
		end
		clear()
	elseif PART:sub(1, 1) == "V" then
		Lt.ClockTime = 16.5; workspace:SetAttribute("Press", "nogui"); hold("iron_sword"); hum.MaxHealth, hum.Health = 1e5, 1e5
		local at = { w1 = 0.8, w2 = 1, w3 = 1.4, w4 = 0.9, w5 = 0.95, w6 = 1.6, w7 = 0.8, w8 = 0.85, w9 = 0.8, w10 = 0.85, w11 = 0.6, w12 = 0.9, w13 = 0.9, w14 = 0.8, w15 = 1, d1 = 0.7, d2 = 1, d3 = 1, d4 = 0.7, d5 = 0.8, d6 = 0.9, d7 = 0.75, d8 = 0.6, d9 = 0.7, d10 = 0.75, d11 = 0.42, d12 = 0.8, d13 = 1, d14 = 0.7, d15 = 1 }
		local i0 = (tonumber(PART:sub(2)) - 1) * 10
		for i = i0 + 1, i0 + 10 do
			local id = i <= 15 and "w" .. i or "d" .. i - 15; clear(); for _, x in ipairs(E.decoys) do x.hum.Health = 0 end; char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, 1))); root.AssemblyLinearVelocity = V3(); workspace:SetAttribute("YtTest", "clean:" .. i); for _, q in ipairs({ { -5, 13 }, { 3, 16 }, { 9, 10 }, { -11, 8 } }) do foe(id == "w5" and "krasue" or "burma", q[1], q[2]) end
			for _, k in ipairs({ "5", "6", "7", "8" }) do local w = P.yantState(plr).wear[k]; if w then Y.wear(plr, w) end end; Y.wear(plr, id); Y.reset(plr); task.wait(0.5); Y.cast(plr, L.list[id].big and "8" or "5", root.Position + V3(0, 0, 16)); task.wait(at[id]); mark(id); task.wait(math.max(0.6, 2.3 - at[id]))
		end
		clear()
	elseif PART == "S" then
		local function t(v, w) workspace:SetAttribute("YtTest", v .. ""); task.wait(w or 0.6) end
		Lt.ClockTime = 9; t("info:0"); mark("bar0"); task.wait(0.4); t("empty", 1.2); t("open", 0.9); mark("win1"); task.wait(0.5); t("sel:w8"); t("act"); t("sel:w5"); t("act"); t("sel:w3"); t("act"); t("sel:w12"); t("act"); mark("win2"); task.wait(0.5); ck("worn from window", Y.has(plr, "w8") and Y.has(plr, "w5") and Y.has(plr, "w3") and Y.has(plr, "w12")); t("close", 0.9); t("info:4"); hold("iron_sword"); P.setClass(plr, "tank"); P.push(plr); task.wait(0.6); mark("bar1"); task.wait(0.6)
		t("use:2", 0.9); mark("bar2"); task.wait(0.4); ck("button casts", Y.cast(plr, "6", ahead()) == nil)
		P.FREE_UPGRADE_IN_STUDIO = false; d.path, d.level, d.money, d.karma = "dark", 9, 320, 12; d.done.learn_dark = true; d.yant = { own = { d1 = true, d2 = true }, wear = { ["5"] = "d1" } }; d.count = { ghost = 9, k_burma = 14, k_lao = 12, k_pret = 2 }; d.items = { cord = 11, iron = 8, lead = 3 }; Y.apply(plr); P.push(plr); task.wait(0.5)
		t("info:1"); t("open", 0.8); t("sel:d4"); mark("win3"); task.wait(0.5); t("sel:d12"); mark("win4"); task.wait(0.4); t("fitall", 1.8); t("close"); visit(V3(-1036, 6, -634)); task.wait(4); Q.talk(plr, "shaman"); task.wait(1.2); t("dlg"); mark("talk"); task.wait(0.4); Q.choose(plr, "shaman", "yant"); task.wait(0.4); t("sel:d12"); t("act", 0.8); ck("window starts the ritual, nothing paid yet", plr:GetAttribute("Ritual") == "d12" and not d.yant.own.d12 and d.items.cord == 11 and d.money == 320); mark("got"); task.wait(0.5)
	end
end)
if not ok then ck("test script", false, err) end
print("RESULT " .. (bad == 0 and "ok" or bad .. " failed"))
game:GetService("StudioTestService"):EndTest("done")
