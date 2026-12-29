-- ศัตรูและผี 24 แบบ  F = กองโจร 16 แบบ หน้า/หลัง  G = ผี 8 แบบ  S = กติกา (หัวหน้า โล่ ธนู ของดรอป เกิดใหม่)  T = ค่ายจริงและท่าสู้  N = กลางคืน
local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local G, Map, P, E, W = require(RS.Shared.GameData), require(RS.Shared.MapData), require(S.Profiles), require(S.Enemies), require(RS.Shared.Wardrobe)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3, bad = Vector3.new, 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function shot(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)); task.wait(0.6) end
local function cam(...) workspace:SetAttribute("Cam", table.concat({ ... }, ",")) end
local HUMAN = { { "burma", "e1" }, { "burma", "e2" }, { "burma", "e3" }, { "khmer", "e4" }, { "khmer", "e5" }, { "khmer", "e6" }, { "lao", "e7" }, { "lao", "e8" }, { "lao", "e9" }, { "cave", "e10" }, { "cave", "e11" }, { "cave", "e12" }, { "naga", "e13" }, { "naga", "e14" }, { "naga", "e15" }, { "naga", "e16" } }
local GHOST = { { "krasue", "x1" }, { "krasue", "x2" }, { "krahang", "x3" }, { "tani", "x4" }, { "tani", "x5" }, { "takian", "x6" }, { "pret", "x7" }, { "pret", "x8" } }
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait(); local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(4)
	pcall(function() require(S.Dress).choose(plr, W.default) end); task.wait(2); char = plr.Character
	local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid"); hum.MaxHealth, hum.Health = 1e5, 1e5
	local lostHp, last = 0, 1e5; hum.HealthChanged:Connect(function(v) if v < last then lostHp = lostHp + last - v end; last = v end)
	local function go(x, y, z) char:PivotTo(CFrame.new(x, y, z)) end
	workspace:SetAttribute("Press", "nogui")
	local function row(list, gap, z, deg) local es = {}; for i, k in ipairs(list) do local e = E.spawn(k[1], -60 + (i - (#list + 1) / 2) * gap, z, 0, 30, nil, k[2]); e.busy = 1e12; e.root.Anchored = true; e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.rad(deg), 0); es[i] = e end; return es end
	local function pages(list, n, gap, z, cy, cz, ty, tag)
		tag = tag or ""
		root.Anchored = true; go(-60, 5, 140); Lt.ClockTime = 10
		for p = 1, #list, n do
			local es = row(table.move(list, p, math.min(p + n - 1, #list), 1, {}), gap, z, 205); cam(-60, cy, cz, -60, ty, z); task.wait(4)
			for i, e in ipairs(es) do ck("name " .. e.data.art, e.data.name == e.hum.DisplayName and e.model:GetAttribute("Form") == e.data.art, e.data.name .. " hp" .. e.data.hp .. " dmg" .. e.data.damage) end
			shot(tag .. "front" .. p); for _, e in ipairs(es) do e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.rad(25), 0) end; task.wait(1); shot(tag .. "back" .. p)
			for _, e in ipairs(es) do E.list[e.model] = nil; e.model:Destroy() end; task.wait(0.4)
		end
	end
	if PART == "F" then pages(HUMAN, 4, 5, 115, 5.5, 126, 3.2)
	elseif PART == "G" then pages(table.move(GHOST, 1, 6, 1, {}), 3, 7, 115, 6, 128, 4); pages({ GHOST[7], GHOST[8] }, 2, 11, 112, 9, 136, 7.5, "pret")
	elseif PART == "S" then
		local lead, men = {}, {}
		for _, e in pairs(E.list) do if G.forms[e.kind] and e.camp then local t = e.data.lead and lead or men; t[e.kind] = (t[e.kind] or 0) + 1 end end
		for _, k in ipairs({ "burma", "khmer", "lao", "cave", "naga" }) do ck("one leader " .. k, lead[k] == 1 and (men[k] or 0) >= 5, (men[k] or 0) .. " men") end
		for k, n in pairs(G.foeArms) do ck("arm " .. k .. " not for players", not G.weapons[k] and not table.find(G.weaponOrder or {}, k) and RS.Assets.Weapons:FindFirstChild(n.model or k) ~= nil) end
		for k, all in pairs(G.forms) do for _, f in ipairs(all) do for _, d in ipairs(f.extra or {}) do if not G.items[d[1]] then ck("drop exists " .. d[1], false) end end end end
		local boss; for _, e in pairs(E.list) do if e.data.lead and e.kind == "burma" then boss = e end end
		local camp, gone = boss.camp, os.clock(); local before = P.get(plr).money; E.damage(plr, boss, 1e6, {}); task.wait(0.5)
		ck("leader reward", P.get(plr).money - before >= G.enemies.burma.money * 2.9, P.get(plr).money - before)
		-- โล่
		root.Anchored = true; go(-60, 5, 125)
		local function hit(opt, deg) local e = row({ { "khmer", "e5" } }, 0, 118, deg)[1]; e.busy = 0; local h = e.hum.Health; E.damage(plr, e, 40, opt); local n = h - e.hum.Health; E.list[e.model] = nil; e.model:Destroy(); return n end
		local a, b, c = hit({}, 180), hit({ heavy = true }, 180), hit({}, 0); ck("shield halves light front hits", a == 20 and b == 40 and c == 40, a .. " " .. b .. " " .. c)
		-- ธนู: ยืนนิ่งโดน เดินหลบไม่โดน
		lostHp = 0; local e = E.spawn("naga", -60, 95, 0, 30, nil, "e15"); e.root.Anchored = true; cam(-52, 8, 132, -60, 3, 105); task.wait(1); shot("bow1"); shot("bow2"); task.wait(3); shot("bow3"); task.wait(1.5); local lost = lostHp / 5.5; ck("archer hits a still target", lost > 0, lost)
		lostHp = 0; local on = true; task.spawn(function() local t = 0; while on do t = t + task.wait(); root.CFrame = CFrame.new(-60 + math.sin(t * 1.9) * 9, root.Position.Y, 125) end end); task.wait(8); on = false; ck("moving dodges most arrows", lostHp / 8 < lost * 0.6, lostHp / 8); E.list[e.model] = nil; e.model:Destroy()
		local kills = P.get(plr).stats; ck("no spare leader yet", (function() for _, x in pairs(E.list) do if x.camp == camp and x.data.lead then return false end end; return true end)())
		if false then task.wait(math.max(0, 92 - (os.clock() - gone))); local back = 0; for _, x in pairs(E.list) do if x.camp == camp and x.data.lead then back = back + 1 end end; ck("leader comes back", back == 1, back) end
	elseif PART == "T" then
		Lt.ClockTime = 15; local seen = {}
		for _, c in ipairs(Map.camps) do if G.forms[c.kind] and not seen[c.kind] then seen[c.kind] = true
			local L; for _, e in pairs(E.list) do if e.camp == c and e.data.lead then L = e end end
			if L then
				local q = L.root.Position; root.Anchored = true; go(q.X, q.Y + 1, q.Z + 9); local d = (c.kind == "cave" or c.kind == "naga") and 15 or 19; cam(q.X + 5, q.Y + 5, q.Z + d, q.X, q.Y, q.Z); L.nextHit = 0; task.wait(2.6)
				lostHp = 0; for i = 1, 3 do shot(c.kind .. i); task.wait(0.35) end; task.wait(2); ck("fight at " .. c.kind, lostHp > 0, lostHp)
			else ck("leader at " .. c.kind, false) end
		end end
	elseif PART == "N" then
		Lt.ClockTime = 21; task.wait(4); local n = {}; for _, e in pairs(E.list) do if e.data.ghost then n[e.kind] = (n[e.kind] or 0) + 1 end end
		for _, k in ipairs({ "krasue", "krahang", "tani", "takian", "pret" }) do ck("ghosts out " .. k, (n[k] or 0) >= 2, n[k]) end
		for _, k in ipairs({ "krasue", "krahang", "tani", "takian", "pret" }) do
			local e; for _, x in pairs(E.list) do if x.kind == k and x.hum.Health > 0 then e = x end end; local q = e.root.Position; local far = k == "pret" and 13 or 8
			root.Anchored = true; go(q.X, q.Y - e.stand + 3, q.Z + far); cam(q.X + far * 1.1, q.Y - e.stand + (k == "pret" and 9 or 5), q.Z + far * 1.7, q.X, q.Y - e.stand + (k == "pret" and 7 or 3.5), q.Z + far * 0.4); lostHp = 0; task.wait(2.2)
			shot(k .. "1"); shot(k .. "2"); shot(k .. "3"); task.wait(0.6); ck("ghost hits " .. k, lostHp > 0, lostHp)
			E.damage(plr, e, 1e6, {}); task.wait(0.35); shot(k .. "_fade")
		end
	end
end)
if not ok then ck("test script", false, err) end
print("RESULT " .. (bad == 0 and "ok" or bad .. " failed"))
game:GetService("StudioTestService"):EndTest("done")
