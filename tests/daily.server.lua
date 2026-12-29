-- ตรวจเควสรายวัน  R = กติกาและรางวัล  U = หน้าจอและการนำทาง
local S, RS, Players = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(1)
	char = plr.Character; local root = char:WaitForChild("HumanoidRootPart"); char.Humanoid.MaxHealth = 1e6; char.Humanoid.Health = 1e6
	local G, D, QG = require(RS.Shared.GameData), require(RS.Shared.Daily), require(RS.Shared.QuestGuide)
	local P, Q, E, R = require(S.Profiles), require(S.Quests), require(S.Enemies), require(S.Daily)
	local d = P.get(plr); local base = os.time(); local shift = 0; R.now = function() return base + shift * 86400 end
	if PART == "R" then
		-- งานทุกวันทุกช่วงเลเวล ใช้ได้จริงและไม่ซ้ำเมื่อวาน
		local bad, same, used, names = {}, 0, {}, 0
		for _, lv in ipairs({ 1, 5, 10, 18, 60 }) do local before = {}
			for day = 20000, 20060 do local l = D.pick(day, lv); if #l ~= 3 then table.insert(bad, "count") end
				for i, q in ipairs(l) do used[q.job] = true; if q.count < 1 or #D.what(q) < 5 then table.insert(bad, q.job) end; if before[i] == q.job then same = same + 1 end; before[i] = q.job
					for _, night in ipairs({ true, false }) do local t = QG.target(q, 0, {}, Vector3.new(), night); if not (t and t.pos and t.text and t.place) then table.insert(bad, "target " .. q.job) end end end end end
		for _, l in ipairs(D.JOBS) do for _, j in ipairs(l) do names = names + 1; if not used[j.id] then table.insert(bad, "never " .. j.id) end end end
		ck("every job works", #bad == 0, table.concat(bad, ",") .. " jobs " .. names); ck("never same as yesterday", same == 0, same)
		ck("thai midnight", D.today(17 * 3600 - 1) == 0 and D.today(17 * 3600) == 1 and D.left(17 * 3600) == 86400 and D.left(17 * 3600 - 1) == 1)
		-- ทำงานจนครบด้วยผลงานจริง
		d.level, d.xp, d.money, d.daily = 6, 0, 0, nil; d.items = {}
		for i = 0, 20 do shift = i; d.daily = nil; local l = D.pick(D.today(R.now()), 6); if l[1].target ~= "khmer" and l[2].target == "herb" and l[3].target == "ghost" then break end end
		local s = P.dailyState(plr); local l = D.pick(s.day, s.lv); ck("starts empty", s.have[1] == 0 and s.have[2] == 0 and s.have[3] == 0 and s.lv == 6, l[1].job .. " " .. l[2].job .. " " .. l[3].job)
		local function kill(kind) local e = E.spawn(kind, root.Position.X + 16, root.Position.Z, 0, nil, nil, "x4"); E.damage(plr, e, 1e6, {}); task.wait(0.25) end
		local other = l[1].target == "burma" and "lao" or "burma"; kill(other); ck("wrong foe does not count", s.have[1] == 0)
		for i = 1, l[1].count - 1 do kill(l[1].target) end; ck("counts kills", s.have[1] == l[1].count - 1, s.have[1]); local m0 = d.money; kill(l[1].target)
		ck("pays at once", s.have[1] == l[1].count and d.money - m0 == l[1].reward.money + G.enemies[l[1].target].money, d.money - m0); m0 = d.money; kill(l[1].target); ck("pays only once", s.have[1] == l[1].count and d.money - m0 == G.enemies[l[1].target].money, d.money - m0)
		-- เก็บสมุนไพรจริงด้วยปุ่ม
		local CS = game:GetService("CollectionService"); local n = 0
		Q.progress(plr, "gather", "copper", 9); ck("wrong item does not count", s.have[2] == 0)
		for _, h in ipairs(CS:GetTagged("Herb")) do if n < l[2].count then local pr = h.PrimaryPart:FindFirstChildOfClass("ProximityPrompt"); if pr and pr.Enabled then n = n + 1; char:PivotTo(h.PrimaryPart.CFrame + Vector3.new(0, 4, 3)); task.wait(0.35); pr.HoldDuration = 0; workspace:SetAttribute("DyTest", "press" .. n); task.wait(0.5) end end end
		ck("herbs count by hand", s.have[2] > 0, s.have[2]); Q.progress(plr, "gather", "herb", 99); ck("not over", s.have[2] == l[2].count)
		ck("no bonus yet", not s.all); m0 = d.money; local t0 = d.items.tonic or 0
		for i = 1, l[3].count do kill("tani") end; local b = D.bonus(6); ck("bonus at three", s.all and (d.items.tonic or 0) == t0 + 1 and d.money - m0 == b.money + l[3].reward.money + l[3].count * G.enemies.tani.money, d.money - m0); ck("level stays for the day", s.lv == 6, "now " .. d.level)
		-- แร่จริง
		local ore; for _, o in ipairs(CS:GetTagged("Ore")) do if o:GetAttribute("Ore") == "copper" then ore = o end end
		for i = 1, 40 do shift = shift + 1; d.daily = nil; d.level = 6; if D.pick(D.today(R.now()), 6)[2].target == "copper" then break end end; s = P.dailyState(plr)
		char:PivotTo(ore.PrimaryPart.CFrame + Vector3.new(0, 5, 4)); task.wait(0.8); ore.PrimaryPart:FindFirstChildOfClass("ProximityPrompt").HoldDuration = 0; workspace:SetAttribute("DyTest", "press_ore"); task.wait(0.8); ck("ore counts by hand", s.have[2] > 0, s.have[2])
		-- ขึ้นวันใหม่
		shift = shift + 1; R.tick(); ck("new day resets", d.daily ~= s and d.daily.have[2] == 0 and not d.daily.all); d.daily = { day = 5 }; ck("broken save is repaired", #P.dailyState(plr).have == 3); d.daily = "x"; ck("bad save too", #P.dailyState(plr).have == 3)
	else
		game:GetService("Lighting").ClockTime = 14; d.level = 6; d.daily = nil; local s = P.dailyState(plr); local l = D.pick(s.day, s.lv); P.push(plr); task.wait(1.5); mark("d_side")
		task.wait(1); workspace:SetAttribute("DyTest", "open"); task.wait(1.2); mark("d_window"); task.wait(1)
		s.have[1] = l[1].count - 1; P.push(plr); workspace:SetAttribute("DyTest", "nav1"); task.wait(1.5); mark("d_nav"); task.wait(1); Q.progress(plr, l[1].kind, l[1].target == "bandit" and "lao" or l[1].target, 1); task.wait(0.9); mark("d_paid"); task.wait(1); workspace:SetAttribute("DyTest", "next"); task.wait(3)
		d.active = { copper = 0, cannon = 0 }; for id in pairs(d.active) do if not G.questById[id] then d.active[id] = nil end end
		Q.progress(plr, l[2].kind, l[2].target, 99); task.wait(4); Q.progress(plr, l[3].kind, l[3].target, 99); task.wait(4.5); mark("d_bonus"); task.wait(2); workspace:SetAttribute("DyTest", "open2"); task.wait(1.2); mark("d_done"); task.wait(1); workspace:SetAttribute("DyTest", "fits"); task.wait(1)
	end
end)
if not ok then ck("test script", false, err) end
task.wait(0.5); game:GetService("StudioTestService"):EndTest("done")
