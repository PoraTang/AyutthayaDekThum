-- ตรวจอาจารย์ 8 คน: A B = ภาพสถานที่  1-8 = เล่นแต่ละด่านด้วยตัวเล่นอัตโนมัติ  S T = ผลและภาพของท่า  U = หน้าใส่สกิลกับกติกา
local S, RS, Players, L, CS = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting"), game:GetService("CollectionService")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function mark(n, ahead) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750 + math.floor((ahead or 0) * 1000))) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(1)
	char = plr.Character; local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	local P, E, F, W, Q, A, T, Sk = require(S.Profiles), require(S.Enemies), require(S.Fight), require(S.Weapons), require(S.Quests), require(S.Arts), require(S.Trials), require(S.Skills)
	local X, G, Map = require(RS.Shared.Arts), require(RS.Shared.GameData), require(RS.Shared.MapData)
	local d = P.get(plr)
	local function cam(v) workspace:SetAttribute("Cam", v and table.concat(v, ",") or nil) end
	local function go(p, look) pcall(plr.RequestStreamAroundAsync, plr, p, 6); char:PivotTo(look and CFrame.lookAt(p, V3(look.X, p.Y, look.Z)) or CFrame.new(p)); root.AssemblyLinearVelocity = V3(); task.wait(1.2) end
	local start = {}; for _, m in ipairs(CS:GetTagged("TrialStart")) do start[m:GetAttribute("Trial")] = m:GetPivot().Position end
	if PART == "A" or PART == "B" then
		workspace:SetAttribute("Press", "nogui"); L.ClockTime = 10; root.Anchored = true
		local set = PART == "A" and { { "fist", 650, 26, 128, 600, 2, 190 }, { "tiger", 838, 34, -1918, 798, 22, -1985 }, { "fire", 252, 14, -2226, 285, 3, -2240 }, { "shade", -1030, 14, -560, -1085, 2, -505 } } or { { "stone", 1100, 34, -612, 1070, 6, -660 }, { "hawk", -1355, 112, 1500, -1400, 92, 1540 }, { "naga", 1050, 12, 1612, 1070, 2, 1590 }, { "bolt", -1160, 150, -2205, -1200, 122, -2280 } }
		for _, s in ipairs(set) do
			if s[1] == "shade" then L.ClockTime = 21 else L.ClockTime = 10 end
			go(start[s[1]] + V3(0, 30, 0)); cam({ s[2], s[3], s[4], s[5], s[6], s[7] }); task.wait(1.6); mark("m_" .. s[1], 0.6); task.wait(1.3)
			local n = Q.npcs["m_" .. s[1]]; local p = n:GetPivot(); local at = p.Position; local rp = RaycastParams.new(); rp.FilterDescendantsInstances = { n, char }; local h = workspace:Raycast(at + V3(0, 3, 0), V3(0, -9, 0), rp)
			ck("teacher stands " .. s[1], h and math.abs(h.Position.Y - Map.npcs[1][5] * 0 - (function() for _, q in ipairs(Map.npcs) do if q[1] == "m_" .. s[1] then return q[5] end end end)()) < 0.5, h and h.Position.Y .. " " .. h.Instance.Name)
			local f = p.LookVector; cam({ at.X + f.X * 9 + 2, at.Y + 3.6, at.Z + f.Z * 9, at.X, at.Y + 2.6, at.Z }); go(at + V3(0, 24, 0)); task.wait(0.8); mark("n_" .. s[1], 0.5); task.wait(1.2)
		end
	elseif X.order[tonumber(PART) or 0] then
		local id = X.order[tonumber(PART)]; local s0 = start[id]; L.ClockTime = id == "shade" and 21 or 10; hum.MaxHealth, hum.Health = 1000, 1000
		local function begin(free) P.FREE_UPGRADE_IN_STUDIO = free or false; go(s0 + V3(3.5, 3, 2), (id == "fire" and s0 + V3(20, 0, 4)) or (id == "tiger" and V3(800, 0, -1990)) or nil); return T.start(plr, id) end
		local a = X.list[id]; d.level = a.level - 1; ck("level too low refused", not begin()); d.level = a.level; if a.night then L.ClockTime = 12; ck("daytime refused", not T.start(plr, id)); L.ClockTime = 21 end
		local function run(max) local t = os.clock(); while T.on[plr] and os.clock() - t < max do task.wait(0.1) end; return A.own(plr, id), os.clock() - t end
		ck("trial starts", begin() == true and plr:GetAttribute("Trial") == id); task.wait(0.6); workspace:SetAttribute("TrTest", "fits")
		if id == "fist" then
			for _, q in ipairs({ { 640, 230 }, { 603, 150 } }) do local h = workspace:Raycast(V3(q[1], 40, q[2]), V3(0, -80, 0)); ck("river has water", h and h.Material == Enum.Material.Water, h and h.Material.Name .. " " .. h.Position.Y .. " " .. h.Instance.Name) end
			task.wait(1); local s = T.on[plr]; mark("t_fist", 0.4); ck("on a pole", root.Position.Y > 4 and s.foe ~= nil, root.Position); local h0 = hum.Health; local seen; for i = 1, 26 do if hum.Health < h0 then break end; if s.foe and not s.pause then local to = s.foe.root.Position; local f = V3(to.X - root.Position.X, 0, to.Z - root.Position.Z); local pole; for _, q in ipairs(s.poles) do if V3(q.Position.X - root.Position.X, 0, q.Position.Z - root.Position.Z).Magnitude < 3.4 then pole = q end end; if pole then hum:MoveTo(pole.Position + f.Unit * 1.7) end; task.wait(0.45); if f.Magnitude < 9.5 then local n = #E.within(root.Position, f.Unit, G.fist.reach or 6, 90); seen = seen or n > 0; if i > 3 then mark("t_fist2", 0) end end end end; ck("punch reaches the teacher", seen); ck("teacher hits back", hum.Health < h0); print("INFO rror teacher hits " .. h0 - hum.Health .. " lost " .. s.lost)
			if s.foe then char:PivotTo(CFrame.new(603, 0, 170)) end; task.wait(0.6); ck("water loses a round", s.lost >= 1, s.lost); task.wait(2.2)
			for i = 1, 3 do local t = os.clock(); while not s.foe and os.clock() - t < 4 do task.wait(0.1) end; if s.foe then local hp = s.foe.hum.Health; E.damage(plr, s.foe, 40, {}); ck("teacher can be hurt", s.foe.hum.Health < hp); s.foe.hum.Health = 0 end; task.wait(0.4) end
			local won, t = run(4); ck("win gives the art", won, t); ck("teacher removed", not s.foe)
		elseif id == "tiger" then
			T.on[plr].till = workspace:GetServerTimeNow() + 1; local t0 = os.clock(); run(4); ck("time over ends it", not T.on[plr] and os.clock() - t0 < 2.5); task.wait(0.8); ck("again", begin() == true)
			workspace:SetAttribute("TrTest", "bot:tiger"); task.wait(5); mark("t_tiger", 0); task.spawn(function() local hi = 0; while T.on[plr] do task.wait(0.05); local y = root.Position.Y; if y > hi then hi = y elseif y < hi - 9 then print("INFO rror fell from " .. math.floor(hi)); hi = y end end end); local won, t = run(52); ck("bot climbs to the top", won, t); mark("t_tiger2", 0.5)
		elseif id == "fire" then
			mark("t_fire", 0.8); workspace:SetAttribute("TrTest", "bot:fire"); task.wait(2); mark("t_fire2", 0.3); local won, t = run(30); ck("bot crosses the fire", won, t); task.wait(1.2)
			ck("again", begin() == true); local v = workspace:FindFirstChild("Vent_2_1", true).Position; local h0 = hum.Health; char:PivotTo(CFrame.new(v + V3(0, 3, 0))); local _, t2 = run(16); ck("standing in fire fails", not T.on[plr] and hum.Health < h0, t2)
			task.wait(1); begin(); char:PivotTo(CFrame.new(workspace:FindFirstChild("Trial_fire", true):FindFirstChild("Goal", true).Position + V3(0, 3, 0))); local _, t3 = run(3); ck("going around fails", not T.on[plr] and t3 < 1, t3)
		elseif id == "shade" then
			workspace:SetAttribute("TrTest", "bot:shade"); task.wait(3); mark("t_shade", 0.2); task.wait(3); mark("t_shade2", 0.2); local won, t = run(50); ck("bot walks to the end", won, t); task.wait(1.2)
			ck("again", begin() == true); workspace:SetAttribute("TrTest", "stop"); workspace:SetAttribute("TrTest", "bot:shade"); task.wait(3.2); local p, l = root.Position, root.CFrame.LookVector; workspace:SetAttribute("TrTest", "stop"); task.wait(0.3); hum:MoveTo(p - l * 14); local _, t2 = run(4); ck("looking back fails", not T.on[plr] and t2 < 3, t2)
		elseif id == "stone" then
			workspace:SetAttribute("TrTest", "bot:stone"); task.wait(2.6); mark("t_stone", 0.2); local s = T.on[plr]; local won, t = run(34); ck("bot walks the path", won, t); mark("t_stone2", 0); task.wait(1.4)
			ck("again", begin() == true); s = T.on[plr]; workspace:SetAttribute("TrTest", "stop"); local n = 0
			while T.on[plr] == s and n < 3 do while os.clock() < s.open + 0.3 do task.wait(0.1) end; local bad; for i = 0, 5 do if not s.ok[i .. "_1"] then bad = i end end; local c = workspace:FindFirstChild("Tile_" .. bad .. "_1", true).Position; char:PivotTo(CFrame.new(c + V3(0, 3.5, 0))); if n == 0 then mark("t_stone3", 0.5) end; n += 1; task.wait(2.2) end
			ck("three wrong tiles fail", n == 3 and not T.on[plr], n)
		elseif id == "hawk" then
			workspace:SetAttribute("TrTest", "bot:hawk"); task.wait(4); mark("t_hawk", 0); local s = T.on[plr]; task.spawn(function() while T.on[plr] do task.wait(4); print("INFO rror target " .. s.i .. " hit " .. s.hit) end end); local won, t = run(48); ck("bot hits the targets", won, t .. " hit " .. s.hit); ck("missed shot not counted", s.hit < s.i - 1 + 1 and s.hit <= 9, s.hit)
		elseif id == "naga" then
			local s = T.on[plr]; for i, p in pairs(s.pearls) do print("INFO rror pearl " .. i .. " " .. tostring(p)) end
			local c = s.c; go(V3(c.X + s.rx * 0.7, 3, c.Z)); workspace:SetAttribute("TrTest", "bot:naga"); task.wait(3); mark("t_naga", 0); print("INFO rror swim " .. tostring(hum:GetState()) .. " y " .. root.Position.Y); local won, t = run(45); ck("bot collects pearls", won, t .. " hp " .. hum.Health); task.wait(1)
			ck("again", begin() == true); s = T.on[plr]; workspace:SetAttribute("TrTest", "stop"); local h0 = hum.Health; local TM = require(RS.Shared.TrialMath); for _ = 1, 3 do char:PivotTo(CFrame.new((TM.croc(1, workspace:GetServerTimeNow() + 0.1, s.c, s.rx, s.rz)))); task.wait(0.35) end; mark("t_naga2", 0); ck("crocodile bites", hum.Health < h0, h0 - hum.Health); s.till = 0; run(2); ck("out of breath ends it", not T.on[plr])
		elseif id == "bolt" then
			a.time = 40; T.quit(plr); task.wait(1.2); begin(); workspace:SetAttribute("TrTest", "bot:bolt"); task.spawn(function() local h0 = hum.Health; while T.on[plr] do task.wait(0.05); if hum.Health < h0 - 50 then print("INFO rror struck, health " .. math.floor(hum.Health)) end; h0 = hum.Health end end); task.wait(12); mark("t_bolt", 0); task.wait(8); mark("t_bolt2", 0); local won, t = run(30); ck("bot survives", won, t .. " hp " .. hum.Health); task.wait(1)
			ck("again", begin() == true); workspace:SetAttribute("TrTest", "stop"); local _, t2 = run(16); ck("standing still fails", not T.on[plr], t2)
		end
		ck("no trial left on", plr:GetAttribute("Trial") == nil); task.wait(1.4)
	elseif PART == "S" or PART == "T" or PART == "V" then
		local HOME = V3(-60, 5, 136); L.ClockTime = 15; go(HOME, HOME - V3(0, 0, 9)); hum.MaxHealth, hum.Health = 1e5, 1e5; hum:UnequipTools()
		local es = {}; local function clear() for _, e in ipairs(es) do E.list[e.model] = nil; e.model:Destroy() end; es = {} end
		local function foe(x, z) local e = E.spawn("burma", root.Position.X + x, root.Position.Z + z, 0, 30); e.hum.MaxHealth, e.hum.Health = 1e6, 1e6; e.busy = 1e12; table.insert(es, e); return e end
		local function lost(e) return 1e6 - e.hum.Health end
		local base = F.power(plr, G.fist)
		local WAIT = { fist = 0.24, tiger = 0.52, fire = 0.5, shade = 0.9, stone = 1, hawk = 0.5, naga = 0.55, bolt = 0.85 }
		local side = PART == "S" and { "fist", "tiger", "fire" } or PART == "T" and { "shade", "stone", "hawk" } or { "naga", "bolt" }
		for _, id in ipairs(side) do
			go(HOME, HOME - V3(0, 0, 9)); A.reset(plr); A.wear(plr, 1, id); ck("worn " .. id, A.inSlot(plr, 1) == id)
			local z = (id == "tiger" or id == "naga" or id == "bolt") and -17 or -7; local e, e2, back = foe(0, z), foe(5, z - 3), foe(0, 24); task.wait(1.1)
			local p = root.Position; cam({ p.X + 17, p.Y + 8, p.Z + 5, p.X, p.Y + 1, p.Z + z / 2 }); task.wait(0.4)
			mark("s_" .. id, WAIT[id]); if id == "bolt" or id == "naga" then mark("s_" .. id .. "2", WAIT[id] + 0.45) end
			ck("cast " .. id, Sk.cast(plr, 1, e.root.Position) == true); ck("cooldown " .. id, not Sk.cast(plr, 1, e.root.Position)); task.wait(1.7)
			if id == "shade" then ck("enemies cannot see", E.veil(plr) == math.huge); local b0 = lost(e); E.damage(plr, e, 100, {}); ck("first hit double", lost(e) - b0 >= 190, lost(e) - b0); ck("seen again", E.veil(plr) ~= math.huge)
			elseif id == "stone" then hum.Health = 1e5; F.guardTime(plr, -9); E.hurtPlayer(plr, hum, 100, back); local a1 = 1e5 - hum.Health; task.wait(4); hum.Health = 1e5; F.guardTime(plr, -9); E.hurtPlayer(plr, hum, 100, back); ck("half damage", a1 > 0 and math.abs(a1 * 2 - (1e5 - hum.Health)) <= 3, a1 .. " vs " .. 1e5 - hum.Health)
			else ck("hits in front " .. id, lost(e) > base * X.list[id].power * 0.6, lost(e) .. " base " .. base); ck("not behind " .. id, lost(back) == 0, lost(back)); if id ~= "hawk" then ck("second enemy " .. id, lost(e2) > 0, lost(e2)) end end
			if id == "fire" then local a1 = lost(e); task.wait(1.6); ck("keeps burning", lost(e) > a1, lost(e) - a1) end
			if id == "hawk" then ck("marked", (e.curse or 0) > 1 and e.curseTill > os.clock()) end
			clear(); cam(nil); task.wait(0.5)
		end
	elseif PART == "U" then
		P.FREE_UPGRADE_IN_STUDIO = false; d.level = 12; d.class = nil; go(V3(-60, 5, 136)); P.push(plr); task.wait(1)
		ck("cannot wear unlearned", not A.wear(plr, 1, "tiger")); ck("bad slot", not A.wear(plr, 9, "tiger") and not A.wear(plr, 1.5, "tiger") and not A.wear(plr, "1", "tiger")); ck("bad name", not A.wear(plr, 1, "zzz") and not A.wear(plr, 1, {}))
		mark("u_got", 1); ck("learn", A.learn(plr, "tiger") == true and A.inSlot(plr, 1) == "tiger"); ck("learn once", not A.learn(plr, "tiger")); task.wait(4.6)
		workspace:SetAttribute("ArTest", "open"); task.wait(0.8); mark("u_page", 0.4); task.wait(1.2)
		for _, id in ipairs(X.order) do workspace:SetAttribute("ArTest", "pick:" .. id); task.wait(0.35) end; mark("u_lock", 0.4); task.wait(1.2)
		d.class = "tank"; d.level = 15; ck("empty slot does nothing", not Sk.cast(plr, 2)); A.learn(plr, "fire"); ck("goes to next empty slot", A.inSlot(plr, 2) == "fire"); E.damage(plr, E.spawn('burma', -60, 100, 0, 30), 1, {}); ck("no change while fighting", not A.wear(plr, 3, "fire")); for m in pairs(E.list) do m:Destroy(); E.list[m] = nil end; task.wait(5.2); A.wear(plr, 3, "fire"); ck("choose slot", A.inSlot(plr, 3) == "fire"); A.wear(plr, 4, "fire"); ck("moves slot", A.inSlot(plr, 3) == nil and A.inSlot(plr, 4) == "fire"); task.wait(0.4); workspace:SetAttribute("ArTest", "pick:fire"); mark("u_mix", 0.6); task.wait(1.4)
		workspace:SetAttribute("ArTest", "close"); task.wait(3.6); mark("u_bar", 0.4); task.wait(1); plr:SetAttribute("WarGate", true); task.wait(0.4); mark("u_gate", 0.4); task.wait(1); plr:SetAttribute("WarGate", nil); P.FREE_UPGRADE_IN_STUDIO = true; P.push(plr); task.wait(0.5); workspace:SetAttribute("ArTest", "open"); mark("u_free", 0.8); task.wait(1.6)
	end
end)
if err then print("rror " .. tostring(err)) end
game:GetService("StudioTestService"):EndTest(ok and "PASS master" or "FAIL master " .. tostring(err))
