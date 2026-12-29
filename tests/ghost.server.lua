-- ตรวจผี: N = กฎการสุ่มที่เกิด  A B = ภาพผีกลางคืนและเปรตยักษ์  1-7 = ท่าของเปรตยักษ์และผีพายุ  S = พายุทั้งรอบ  D = ภาพพายุ
local S, RS, Players, L = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function mark(n, ahead) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750 + math.floor((ahead or 0) * 1000))) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(1)
	char = plr.Character; local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	local P, E, Q, St = require(S.Profiles), require(S.Enemies), require(S.Quests), require(S.Storm)
	local G, Map, QG = require(RS.Shared.GameData), require(RS.Shared.MapData), require(RS.Shared.QuestGuide)
	local function cam(...) workspace:SetAttribute("Cam", ... and table.concat({ ... }, ",") or nil) end
	local function go(p) pcall(plr.RequestStreamAroundAsync, plr, p, 6); char:PivotTo(CFrame.new(p)); root.AssemblyLinearVelocity = V3() end
	local function count(f) local n = 0; for _, e in pairs(E.list) do if f(e) then n = n + 1 end end return n end
	local function wipe() for m, e in pairs(E.list) do if not e.camp then E.list[m] = nil; m:Destroy() end end end
	local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude
	local function onLand(p) rp.FilterDescendantsInstances = { workspace.Enemies, char }; local h = workspace:Raycast(p + V3(0, 14, 0), V3(0, -60, 0), rp); return h and h.Instance == workspace.Terrain and h.Material ~= Enum.Material.Water, h and (h.Instance.Name .. " " .. h.Material.Name) end
	local w = Map.wall; local lx, hx, lz, hz = 1e9, -1e9, 1e9, -1e9; for _, l in ipairs(w) do lx, hx, lz, hz = math.min(lx, l[1], l[3]), math.max(hx, l[1], l[3]), math.min(lz, l[2], l[4]), math.max(hz, l[2], l[4]) end
	local function wallGap(p) local b = 1e9; for _, l in ipairs(w) do local a, c = Vector2.new(l[1], l[2]), Vector2.new(l[3], l[4]); local q = Vector2.new(p.X, p.Z); local d = c - a; local t = math.clamp((q - a):Dot(d) / math.max(d:Dot(d), 1e-6), 0, 1); b = math.min(b, (a + d * t - q).Magnitude) end return b end
	if PART == "N" then
		print("INFO rror city " .. table.concat({ lx, hx, lz, hz }, " "))
		go(V3(-700, 6, 900)); L.ClockTime = 18.45; task.wait(4)
		local ghost = function(e) return e.data.ghost end
		ck("23 ghosts out", count(ghost) == 23, count(ghost)); ck("one giant pret", count(function(e) return e.kind == "pret" end) == 1); ck("lord stays", count(function(e) return e.kind == "boss_spirit" end) == 1)
		local bad = {}; for _, e in pairs(E.list) do if ghost(e) then local ok2, why = onLand(e.home); if not ok2 then table.insert(bad, e.kind .. " " .. tostring(e.home) .. " " .. tostring(why)) end; if (e.home - root.Position).Magnitude < 85 then table.insert(bad, "near " .. e.kind) end; if wallGap(e.home) < 100 then table.insert(bad, "city " .. tostring(e.home)) end end end
		ck("all on dry land away from city and player", #bad == 0, table.concat(bad, " | "))
		for _, e in pairs(E.list) do if e.kind == "pret" then local x = wallGap(e.home); ck("pret far from city", x > 700, math.floor(x)); ck("pret upright", e.root.Position.Y - e.home.Y > -4, e.root.Position.Y - e.home.Y) end end
		-- ลองสุ่มเยอะ ๆ
		local seen, wet, far, close = {}, 0, 0, 0; for i = 1, 240 do local g = E.wild(false, 90); seen[g] = true; local p = V3(g[1], 0, g[2]); local y = E.groundAt(g[1], g[2]); if not onLand(V3(g[1], y, g[2])) then wet = wet + 1 end; if (p - V3(root.Position.X, 0, root.Position.Z)).Magnitude < 88 then close = close + 1 end end
		local n = 0; for _ in pairs(seen) do n = n + 1 end; ck("spots really vary", n > 60, n); ck("no bad spot", wet == 0, wet); ck("never next to player", close == 0, close)
		for _ = 1, 60 do if E.wild(true, 140)[3] ~= 1 then far = far + 1 end end; ck("far only", far == 0, far)
		for _, g in ipairs(Map.ghosts) do for _, q in ipairs(Map.npcs) do if (V3(g[1], 0, g[2]) - V3(q[4], 0, q[6])).Magnitude < 110 then ck("spot near npc", false, q[1]) end end end
		-- เควสชี้ผีที่ใกล้ที่สุด
		task.wait(2.2); local best, bd; for _, e in pairs(E.list) do if ghost(e) and not e.data.boss then local d = (e.root.Position - root.Position).Magnitude; if not bd or d < bd then best, bd = e, d end end end
		local t = QG.target(G.questById.ghosts, 0, {}, root.Position, true); ck("quest points at nearest ghost", (V3(t.pos.X, 0, t.pos.Z) - V3(best.root.Position.X, 0, best.root.Position.Z)).Magnitude < 40, tostring(t.pos) .. " vs " .. tostring(best.root.Position))
		local h0 = best.home; local k = best.kind; local d = P.get(plr); d.active.ghosts = 0; E.damage(plr, best, 1e5, {}); task.wait(0.5); ck("quest counts", d.active.ghosts == 1, d.active.ghosts)
		task.wait(26); ck("comes back somewhere else", count(ghost) == 23, count(ghost)); local same = 0; for _, e in pairs(E.list) do if (e.home - h0).Magnitude < 3 then same = 1 end end; ck("not at the old place", same == 0)
		L.ClockTime = 5.55; task.wait(1.5); ck("gone at dawn", count(ghost) == 0, count(ghost)); t = QG.target(G.questById.ghosts, 1, {}, root.Position, false); ck("day note", t.note ~= nil, t.note)
	elseif PART == "A" or PART == "B" then
		workspace:SetAttribute("Press", "nogui"); L.ClockTime = 20.6; task.wait(1); go(V3(-1128, 6, -440)); root.Anchored = true; task.wait(1); wipe()
		local x, z = -1128, -440; local list = PART == "A" and { { "krasue", "x1" }, { "krasue", "x2" }, { "krahang", "x3" }, { "tani", "x4" }, { "tani", "x5" }, { "takian", "x6" } } or { { "pret", "x9" }, { "s_bolt" }, { "s_rain" }, { "s_lord" }, { "s_pob" }, { "s_hop" }, { "s_rama" } }
		for _, s in ipairs(list) do
			local e = E.spawn(s[1], x, z, 0, nil, nil, s[2]); e.busy = 1e12; e.root.Anchored = true; e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.rad(192), 0); local y = E.groundAt(x, z); local big = s[1] == "pret"
			char:PivotTo(CFrame.new(x + (big and -11 or 6.2), y + 3.1, z + (big and 8 or 2)) * CFrame.Angles(0, math.rad(180), 0)); local k = s[1] == "s_rama" and 1.45 or 1
			if big then cam(x - 9, y + 15, z + 60, x - 2, y + 26, z) else cam(x + 1.8, y + 5, z + 15.5 * k, x + 1.8, y + 5.4 * k, z) end
			task.wait(2.6); mark("g_" .. (s[2] or s[1]), 0); task.wait(0.8); wipe()
		end
	elseif tonumber(PART) then
		local kind = ({ "pret", "s_bolt", "s_rain", "s_lord", "s_pob", "s_hop", "s_rama" })[tonumber(PART)]
		workspace:SetAttribute("Press", "nogui"); L.ClockTime = 20.6; task.wait(1); go(V3(-1128, 6, -440)); task.wait(1.5); wipe(); hum.MaxHealth, hum.Health = 1e6, 1e6
		local e = E.spawn(kind, -1128, -478, 0); local y0 = e.root.Position.Y; e.busy = os.clock() + 1.5; local used, last, dmg, n, big = {}, nil, 0, 0, 0
		hum.HealthChanged:Connect(function(h) local x = 1e6 - h; if x > 0 then dmg = dmg + x; n = n + 1; big = math.max(big, x); task.defer(function() hum.Health = 1e6 end) end end)
		local base = P.get(plr); local t0 = os.clock(); local shots = {}; local cnt = 0
		local step = 0
		while os.clock() - t0 < 56 and e.hum.Health > 0 do
			task.wait(0.05)
			local a, b = root.Position, e.root.Position; local d = V3(b.X - a.X, 0, b.Z - a.Z); local f = d.Magnitude > 1 and d.Unit or V3(0, 0, -1); local side = V3(-f.Z, 0, f.X); local k = kind == "pret" and 2.3 or 1; local c = a - f * 15 * k + side * 9 * k + V3(0, 9 * k, 0); local m = a:Lerp(b, 0.5); cam(c.X, c.Y, c.Z, m.X, m.Y + (kind == "pret" and 8 or 1), m.Z)
			if e.lastMove and e.act ~= last then last = e.act; local mv = e.lastMove; used[mv] = (used[mv] or 0) + 1; if used[mv] == 1 and mv ~= "swing" then mark("f_" .. kind .. "_" .. mv, mv == "zap" and 2.2 or mv == "axe" and 1.35 or mv == "thunder" and 2.1 or 0.9) end end
			step = step + 1; if step % 170 == 0 then local dir = V3(math.random() - 0.5, 0, math.random() - 0.5).Unit; local q = a + dir * (step % 340 == 0 and 24 or 12); go(V3(q.X, E.groundAt(q.X, q.Z, 60) + 3.2, q.Z)) end
			if (e.root.Position - e.home).Magnitude > 60 then e.home = e.root.Position end
		end
		local l = {}; for _, m in ipairs(e.data.moves) do table.insert(l, m .. "=" .. (used[m] or 0)); if not used[m] then ck("used " .. m, false) end end
		ck("all moves " .. kind, true, table.concat(l, " ")); ck("hurts", n > 6 and big < 200, "hits " .. n .. " per min " .. math.floor(dmg) .. " biggest " .. big); ck("stands on ground", math.abs(e.root.Position.Y - e.stand - E.groundAt(e.root.Position.X, e.root.Position.Z, 60)) < 5, e.root.Position.Y - e.stand)
		local d = P.get(plr); local m0, x0 = d.money, d.level; hum.Health = 1e6; E.damage(plr, e, 1e6, {}); task.wait(1.2); ck("reward", d.money > m0, d.money - m0); mark("dead_" .. kind, 0); task.wait(1.5); ck("does not come back", count(function(q) return q.kind == kind end) == 0)
	elseif PART == "P" or PART == "Q" then
		-- ภาพรวมสำหรับเจ้าของ: ผีพายุในพายุจริง และเปรตยักษ์ในที่โล่ง
		workspace:SetAttribute("Press", "nogui"); hum.MaxHealth, hum.Health = 1e6, 1e6; L.ClockTime = 20.6
		if PART == "Q" then
			for i, g in ipairs(Map.ghosts) do
				if g[3] == 1 then
					local y = E.groundAt(g[1], g[2]); local at, c = V3(g[1], y + 26, g[2]), V3(g[1] - 9, y + 13, g[2] + 58); rp.FilterDescendantsInstances = { char }
					pcall(plr.RequestStreamAroundAsync, plr, V3(g[1], y, g[2]), 3); local clear = true
					for dx = -14, 14, 7 do for dy = -22, 20, 7 do if workspace:Raycast(c, at + V3(dx, dy, 0) - c, rp) then clear = false end end end
					if clear then
						go(V3(g[1] - 11, y + 3.1, g[2] + 8)); root.Anchored = true; char:PivotTo(CFrame.new(g[1] - 11, y + 3.1, g[2] + 8)); task.wait(1.5); wipe(); local e = E.spawn("pret", g[1], g[2], 0); e.busy = 1e12; e.root.Anchored = true; e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.rad(192), 0)
						cam(c.X, c.Y, c.Z, at.X - 2, at.Y - 1, at.Z); task.wait(4); mark("pret_big", 0); task.wait(1); break
					end
				end
			end
		end
		go(V3(-1128, 6, -440)); task.wait(1); wipe(); task.spawn(St.start, {}, 100); task.wait(PART == "Q" and 13 or 9); root.Anchored = true
		for _, s in ipairs(PART == "P" and { { "s_bolt", "zap", 26, 1.5 }, { "s_rain", "pull", 14, 0.75 }, { "s_lord", "spin", 10, 0.55 } } or { { "s_pob", "leap", 20, 0.95 }, { "s_hop", "hop", 20, 1 }, { "s_rama", "axe", 24, 1.3 } }) do
			local x, z = -1128, -440; local y = E.groundAt(x, z); local fz = z - s[3]; char:PivotTo(CFrame.new(x, y + 3.1, z) ); local e = E.spawn(s[1], x, fz, 0); e.data.moves, s[5] = { s[2] }, e.data.moves; e.busy = os.clock() + 2.2; e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.pi, 0)
			cam(x + 11, y + 8, z + 13, x - 1, y + 5, fz * 0.62 + z * 0.38); local t = os.clock(); while not e.lastMove and os.clock() - t < 12 do task.wait() end
			for q = 0, 3 do task.delay(q * 0.28, function() mark("w_" .. s[1] .. q, s[4]) end) end; task.wait(4.2); e.data.moves = s[5]; wipe(); hum.Health = 1e6
		end
	elseif PART == "S" then
		go(V3(-700, 6, 900)); L.ClockTime = 14; task.wait(1.5); local storms = function(e) return e.data.storm end
		task.spawn(St.start, nil, 24); task.wait(0.5); mark("s_warn", 0.5); ck("storm on", workspace:GetAttribute("Storm") == true); ck("no ghost yet", count(storms) == 0); task.wait(11.9); mark("s_banner", 0.6); task.wait(1.1)
		local n = count(storms); local names = {}; for _, e in pairs(E.list) do if storms(e) then table.insert(names, e.kind); local ok2, why = onLand(e.home); ck("on land " .. e.kind, ok2, why); ck("not near player", (e.home - root.Position).Magnitude > 130, (e.home - root.Position).Magnitude) end end
		ck("1-3 ghosts", n >= 1 and n <= 3, table.concat(names, " ")); task.wait(2.2); ck("on the map", #(workspace:GetAttribute("Omens") or "") > 5, workspace:GetAttribute("Omens")); workspace:SetAttribute("UITest", "map:1"); task.wait(1.2); mark("s_map", 0); task.wait(0.8); workspace:SetAttribute("UITest", "map:0")
		L.ClockTime = 5.4; task.wait(1.5); ck("dawn does not remove storm ghosts", count(storms) == n); local t = os.clock(); while St.on and os.clock() - t < 30 do task.wait(0.2) end; ck("storm ends", not St.on and workspace:GetAttribute("Storm") == nil, os.clock() - t); ck("ghosts go with it", count(storms) == 0)
		task.wait(1); task.spawn(St.start, { "s_hop" }, 5); task.wait(13); for _, e in pairs(E.list) do if storms(e) then E.damage(plr, e, 5, {}) end end; task.wait(7); ck("waits while fighting", St.on); for _, e in pairs(E.list) do if storms(e) then E.damage(plr, e, 1e6, {}) end end
		t = os.clock(); while St.on and os.clock() - t < 34 do task.wait(0.2) end; ck("calms after the kill", not St.on, os.clock() - t)
	elseif PART == "D" then
		workspace:SetAttribute("Press", "nogui"); task.spawn(St.start, {}, 90)
		local function fps(n) local t, c = os.clock(), 0; end
		L.ClockTime = 14; go(V3(-60, 6, 130)); task.wait(13); cam(-60, 12, 150, -60, 9, 60); task.wait(1.5); mark("d_city", 0); task.wait(1); cam(-1128, 12, -420, -1090, 14, -520); go(V3(-1128, 6, -440)); task.wait(3); mark("d_field", 0); task.wait(1)
		local home = Map.npcs[1]; L.ClockTime = 20.6; task.wait(1.5); for i = 1, 6 do mark("d_night" .. i, 0); task.wait(1.4) end
		workspace:SetAttribute("Press", "fps"); task.wait(5)
		go(V3(home[4], home[5] + 3, home[6] + 5)); cam(nil); task.wait(3); mark("d_play", 0); task.wait(1); St.stop(); task.wait(14); go(V3(-1128, 6, -440)); cam(-1128, 12, -420, -1090, 14, -520); task.wait(3); workspace:SetAttribute("Press", nil); workspace:SetAttribute("Press", "fps"); task.wait(5)
	end
end)
if not ok then ck("test script", false, err) end
task.wait(0.5); game:GetService("StudioTestService"):EndTest("done")
