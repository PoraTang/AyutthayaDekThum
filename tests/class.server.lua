-- ตรวจระบบอาชีพ  K1 = กติกาและผลของทุกท่า  K2 K3 = ภาพท่า  K4 = หน้าจอ   (python tools/build.py build/test.rbxlx tests/class.server.lua แล้ว playtest.py K1)
local S, RS, Players, L = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local P, W, F, E, Q, Sk = require(S.Profiles), require(S.Weapons), require(S.Fight), require(S.Enemies), require(S.Quests), require(S.Skills)
local G, K, Map = require(RS.Shared.GameData), require(RS.Shared.Classes), require(RS.Shared.MapData)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local bad = 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function mark(n, ahead) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750 + math.floor((ahead or 0) * 1000))) end -- ภาพ ณ อีก ahead วินาที
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(2)
	char = plr.Character; root, hum = char.HumanoidRootPart, char.Humanoid
	local d = P.get(plr)
	plr:SetAttribute("WarGate", true) -- ท่าอาชีพใช้ในประตูศึก
	local HOME = V3(-60, 5, 136)
	local function go(p) char:PivotTo(CFrame.lookAt(p, p + V3(0, 0, -1))); root.AssemblyLinearVelocity = V3() end
	pcall(plr.RequestStreamAroundAsync, plr, HOME, 6); go(HOME); task.wait(1.2); hum.MaxHealth, hum.Health = 1e5, 1e5
	local function hold(id) hum:UnequipTools(); W.hand(plr, id); task.wait(0.1); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then hum:EquipTool(t) end end; task.wait(0.35) end
	local es = {}
	local function clear() for _, e in ipairs(es) do E.list[e.model] = nil; e.model:Destroy() end; es = {} end
	-- ศัตรูนิ่งที่ตำแหน่งเทียบกับผู้เล่น (ข้างหน้า = z ลบ)
	local function foe(kind, x, z, awake) local e = E.spawn(kind, root.Position.X + x, root.Position.Z + z, 0, 30); e.hum.MaxHealth, e.hum.Health = 1e6, 1e6; if not awake then e.busy = 1e12; e.root.Anchored = true end; table.insert(es, e); return e end
	local function lost(e) return 1e6 - e.hum.Health end
	local ahead = function() return root.Position + V3(0, 0, -20) end
	if PART == "K1" then
		P.FREE_UPGRADE_IN_STUDIO = false
		for _, id in ipairs(K.order) do local c = K.list[id]; if #c.skills ~= 4 then ck("four moves " .. id, false) end; for w in pairs(c.arms) do if not G.weapons[w] then ck("weapon exists " .. w, false) end end end
		local n = 0; for _, w in ipairs(G.weaponOrder) do local own = 0; for _, id in ipairs(K.order) do if K.list[id].arms[w] then own = own + 1 end end; if own ~= 1 then n = n + 1; print("INFO rror weapon in " .. own .. " classes " .. w) end end; ck("every weapon has one class", n == 0)
		d.class, d.path, d.level, d.money = nil, nil, 1, 1000
		Sk.learn(plr, "palace"); ck("level 1 refused", d.class == nil); d.level = 12
		Sk.learn(plr, "monk"); ck("white teacher needs white path", d.class == nil); d.path = "dark"; Sk.learn(plr, "monk"); ck("dark student refused by monk", d.class == nil)
		Sk.learn(plr, "shaman"); ck("dark mage learned, gets staff", d.class == "mage" and d.weapons.staff == true); ck("first time free", d.money == 1000)
		Sk.learn(plr, "palace"); ck("change costs 300", d.class == "tank" and d.money == 700); d.money = 10; Sk.learn(plr, "japan"); ck("no money no change", d.class == "tank" and d.money == 10); Sk.learn(plr, "nobody"); d.money = 1000
		Q.choose(plr, "japan", "class:blade"); ck("far from teacher refused", d.class == "tank"); ck("window cannot pick in real game", Sk.pick(plr, "blade") == nil and d.class == "tank")
		-- เงื่อนไขการใช้ท่า
		hold("matchlock"); ck("wrong weapon refused", Sk.cast(plr, 1, ahead()) == nil); hum:UnequipTools(); ck("no weapon refused", Sk.cast(plr, 1, ahead()) == nil); hold("iron_sword")
		d.level = 4; ck("locked move refused", Sk.cast(plr, 2, ahead()) == nil); d.level = 12
		for _, v in ipairs({ 0, 5, 1.5, "1", {}, 0 / 0 }) do if Sk.cast(plr, v, ahead()) then ck("bad slot", false, v) end end
		ck("cast works", Sk.cast(plr, 1, ahead()) == true); ck("cooldown holds", Sk.cast(plr, 1, ahead()) == nil)
		-- ขุนโล่
		local base = F.power(plr, G.weapons.iron_sword, "iron_sword"); local e = foe("burma", 0, -8); local back = foe("burma", 0, 8)
		local function hurt(from) hum.Health = 1e5; F.guardTime(plr, -9); require(S.Enemies).hurtPlayer(plr, hum, 100, from); return 1e5 - hum.Health end
		local full = hurt(back); local front = hurt(e); ck("shield front only", front < full * 0.25 and full > 50, front .. " vs " .. full); Sk.reset(plr); task.wait(4.1); ck("shield ends", hurt(e) == full)
		Sk.cast(plr, 2, ahead()); task.wait(0.4); ck("bash hits front not back", lost(e) > base * 1.4 and lost(back) == 0, lost(e)); ck("bash stuns", e.busy > os.clock() + 1.2 and e.busy < os.clock() + 2.5)
		Sk.cast(plr, 3, ahead()); ck("taunt", e.taunt == plr and back.taunt == plr and e.tauntTill > os.clock() + 5)
		Sk.cast(plr, 4, ahead()); ck("wall blocks all sides", hurt(back) == 0 and hurt(e) == 0); go(HOME + V3(40, 0, 0)); task.wait(0.2); ck("outside wall is hurt", hurt(e) > 0); go(HOME); task.wait(0.2)
		task.wait(5.6); ck("wall ends", hurt(back) == full); clear()
		-- จอมดาบ
		d.class = "blade"; hold("twin"); base = F.power(plr, G.weapons.twin, "twin"); e, back = foe("burma", 0, -14), foe("burma", 0, 10); Sk.reset(plr)
		root.Anchored = false; Sk.cast(plr, 1, ahead()); task.wait(0.6); ck("dash hits path", lost(e) > base * 1.8 and lost(back) == 0, lost(e)); ck("player moved", (root.Position - HOME).Magnitude > 10, (root.Position - HOME).Magnitude); go(HOME); task.wait(0.4)
		local a0, b0 = lost(e), lost(back); Sk.cast(plr, 2, ahead()); task.wait(0.8); ck("spin hits around", lost(back) - b0 > base * 1.9, lost(back) - b0)
		b0 = lost(back); Sk.cast(plr, 3, ahead()); ck("counter blocks", hurt(back) == 0); ck("counter hits back", lost(back) - b0 > base * 1.8, lost(back) - b0); ck("counter once", hurt(back) > 0)
		clear(); local far = foe("burma", 13, 0, true); far.hum.MaxHealth, far.hum.Health = 1e6, 1e6; Sk.cast(plr, 4, ahead()); task.wait(2.2); ck("storm pulls in", (far.root.Position - root.Position).Magnitude < 10, (far.root.Position - root.Position).Magnitude); task.wait(2.2); ck("storm hits many times", lost(far) > base * 0.7 * 7, lost(far)); clear()
		-- พรานปืน
		d.class = "gunner"; hold("flintlock"); go(HOME); base = F.power(plr, G.weapons.flintlock, "flintlock"); local r1, r2, r3 = foe("burma", 0, -12), foe("burma", 0, -22), foe("burma", 12, -20); Sk.reset(plr)
		Sk.cast(plr, 1, r2.root.Position); task.wait(0.1); ck("pierce hits the row", lost(r1) > base * 1.7 and lost(r2) > base * 1.7 and lost(r3) == 0, lost(r1)); clear()
		Sk.reset(plr); Sk.cast(plr, 2, ahead()); local v = foe("burma", 0, -5, true); task.wait(0.35); ck("trap roots", (v.rootTill or 0) > os.clock() + 2 and lost(v) > 0); local at = v.root.Position; task.wait(1.6); ck("rooted foe stays", (v.root.Position - at).Magnitude < 5, (v.root.Position - at).Magnitude); clear()
		for i = 1, 5 do Sk.reset(plr); Sk.cast(plr, 2, ahead()) end; task.wait(0.2); ck("three traps at most", #workspace.Traps:GetChildren() == 3, #workspace.Traps:GetChildren())
		go(HOME); task.wait(0.2); r1 = foe("burma", 0, -14); Sk.cast(plr, 3, ahead()); task.wait(0.7); ck("retreat shot", lost(r1) > base * 1.3, lost(r1)); ck("moved back", root.Position.Z > HOME.Z + 7, root.Position.Z - HOME.Z); go(HOME); a0 = lost(r1); Sk.cast(plr, 4, r1.root.Position); task.wait(3.6); ck("rain hits", lost(r1) - a0 > base * 2, lost(r1) - a0); clear()
		-- หมออาคม
		d.class = "mage"; hold("staff"); base = F.power(plr, G.weapons.staff, "staff"); local g; for k, x in pairs(G.enemies) do if x.ghost and not x.boss then g = k end end
		Sk.reset(plr); local one = foe("burma", 0, -20); Sk.cast(plr, 1, ahead()); task.wait(1.1); a0 = lost(one); ck("orbs hit", a0 > base * 3, a0); clear(); local gh = foe(g, 0, -20); Sk.reset(plr); Sk.cast(plr, 1, ahead()); task.wait(1.1); ck("stronger on ghosts", lost(gh) > a0 * 1.3, g .. " " .. lost(gh)); clear()
		hum.MaxHealth, hum.Health = 1000, 100; Sk.cast(plr, 2, ahead()); task.wait(6.3); ck("lotus heals about 36%", hum.Health > 420 and hum.Health < 560, hum.Health); hum.MaxHealth, hum.Health = 1e5, 1e5
		one = foe("burma", 0, -10); Sk.cast(plr, 3, ahead()); E.damage(plr, one, 100, {}); ck("talisman +30% and slow", lost(one) == 130 and one.slowTill > os.clock() + 4, lost(one))
		a0 = lost(one); d.path = "dark"; Sk.cast(plr, 4, ahead()); task.wait(0.8); ck("dark ultimate explodes", lost(one) - a0 > base * 4.5, lost(one) - a0)
		Sk.reset(plr); d.path = "white"; a0 = lost(one); hum.Health = 1e4; Sk.cast(plr, 4, ahead()); task.wait(0.8); ck("white ultimate heals, no harm", lost(one) == a0 and hum.Health > 6e4, hum.Health); clear()
		-- โหมดทดสอบแยกจากข้อมูลจริง
		P.FREE_UPGRADE_IN_STUDIO = true; workspace:SetAttribute("SkTest", "pick:gunner"); task.wait(0.8); ck("studio trial pick", P.class(plr) == "gunner" and d.class == "mage")
		hum.Health = 0; task.wait(0.5); ck("dead cannot cast", Sk.cast(plr, 1, ahead()) == nil)
	elseif PART == "K2" or PART == "K3" then
		L.ClockTime = 16; workspace:SetAttribute("Press", "nogui")
		local shotsAt = { tank = { 0.7, 0.35, 0.45, 1.2 }, blade = { 0.3, 0.42, 0.35, 1.6 }, gunner = { 0.24, 0.5, 0.42, 2.3 }, mage = { 0.4, 2, 0.8, 0.85 } }
		for _, c in ipairs(PART == "K2" and { "tank", "blade" } or { "gunner", "mage" }) do
			P.setClass(plr, c); hold(({ tank = "iron_sword", blade = "twin", gunner = "flintlock", mage = "staff" })[c])
			for i = 1, 4 do
				go(HOME); clear(); for j, x in ipairs({ { -5, -9 }, { 1, -12 }, { 7, -8 } }) do foe(({ "burma", "khmer", "lao" })[j], x[1], x[2]) end
				local p = HOME; local big = i == 4 and 1.7 or 1; workspace:SetAttribute("Cam", table.concat({ p.X + 11 * big, p.Y + 7 * big, p.Z + 13 * big, p.X, p.Y + 1, p.Z - 6 }, ",")); task.wait(1.6)
				Sk.reset(plr); if not Sk.cast(plr, i, p + V3(1, 0, -12)) then ck("cast " .. c .. i, false) end
				mark(c .. i, shotsAt[c][i]); if c == "blade" and i == 3 then task.wait(0.3); mark("blade3hit", 0.3); E.hurtPlayer(plr, hum, 10, es[2]) end
				if c == "mage" and i == 4 then task.wait(2.4); Sk.reset(plr); d.path = d.path == "dark" and "white" or "dark"; Sk.cast(plr, 4, p); mark("mage4b", 0.85) end
				task.wait(i == 4 and 4 or 2.4)
			end
		end
		clear(); ck("all moves shown", true)
	else
		L.ClockTime = 15; P.setClass(plr, "blade"); d.level = 12; P.push(plr); hold("twin"); local function sk(v) workspace:SetAttribute("SkTest", v); task.wait(1.1) end
		sk("bar:4"); hold("spear"); sk("bar:0"); hold("twin")
		sk("use:2"); mark("k_bar", 0.2); sk("bar:3")
		workspace:SetAttribute("UITest", "swap:1"); task.wait(0.8); workspace:SetAttribute("UITest", "swap:2"); mark("k_swap", 0.15); mark("k_swap2", 0.55); mark("k_swap3", 1.1); task.wait(3.6); workspace:SetAttribute("UITest", "strip"); mark("k_after", 0.4); task.wait(1); hum:UnequipTools(); task.wait(0.3); workspace:SetAttribute("UITest", "swap:3"); task.wait(0.8)
		sk("open"); mark("k_window", 0.3); task.wait(1.3); sk("pick:mage"); ck("picked mage", P.class(plr) == "mage"); mark("k_mage", 0.3); task.wait(1.3); sk("close"); sk("open"); sk("close")
		-- เรียนกับครูในเกมจริง
		P.FREE_UPGRADE_IN_STUDIO = false; d.class, d.path, d.level, d.money = nil, "white", 12, 1000; P.push(plr); for _, n in ipairs(Map.npcs) do if n[1] == "japan" then local p = V3(n[4], n[5] + 3, n[6] + 7); pcall(plr.RequestStreamAroundAsync, plr, p, 6); go(p) end end
		task.wait(1.5); sk("open"); mark("k_real", 0.3); task.wait(1.3); sk("close"); Q.talk(plr, "japan"); task.wait(1.2); mark("k_teacher", 0); task.wait(0.5); Q.choose(plr, "japan", "class:blade"); ck("learned from teacher", d.class == "blade"); RS.Event:FireClient(plr, "nothing"); task.wait(0.6); mark("k_learned", 0); task.wait(1)
	end
end)
game:GetService("StudioTestService"):EndTest((ok and bad == 0 and "PASS class" or "FAIL class " .. bad .. " " .. tostring(err)))
