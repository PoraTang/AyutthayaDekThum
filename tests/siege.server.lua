-- ตรวจพม่าบุกกรุง  V = ภาพด่านและทัพเดิน  A = เล่นจนชนะ  L = ปล่อยให้แพ้  C = ปืนใหญ่ ซ่อม
local S, RS, Players = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)); task.wait(1) end
local function cam(a, b) workspace:SetAttribute("Cam", ("%f,%f,%f,%f,%f,%f"):format(a.X, a.Y, a.Z, b.X, b.Y, b.Z)); task.wait(1.2) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait(); local char = plr.Character or plr.CharacterAdded:Wait(); task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(1)
	char = plr.Character; local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid"); local L = game:GetService("Lighting"); L.ClockTime = 15
	local P, E, Z, X, C, W = require(S.Profiles), require(S.Enemies), require(S.Siege), require(RS.Shared.Siege), require(S.Cannons), require(S.Weapons)
	local d = P.get(plr); d.level = 5; P.applyLevel(plr, true); P.push(plr); local V3 = Vector3.new; local at, F, R = X.POST, X.FRONT, X.SIDE
	local function to(f, r, y) local p = at + F * f + R * r + V3(0, y or 3.5, 0); pcall(plr.RequestStreamAroundAsync, plr, p, 5); char:PivotTo(CFrame.lookAt(p, p + F)); root.AssemblyLinearVelocity = Vector3.zero; task.wait(0.4) end
	local function look(f, r, y, f2, r2, y2) cam(at + F * f + R * r + V3(0, y, 0), at + F * f2 + R * r2 + V3(0, y2, 0)) end
	local function up() hum.MaxHealth = 1e6; hum.Health = 1e6 end
	local function killAll() for _, e in ipairs(table.clone(Z.foes)) do if e.hum.Health > 0 then E.damage(plr, e, 1e7, { heavy = true }) end end end
	local function till(f, t) local t0 = os.clock(); while not f() and os.clock() - t0 < t do task.wait(0.2) end; return f() and true or false, math.floor((os.clock() - t0) * 10) / 10 end
	if PART == "V" then
		workspace:SetAttribute("Cam", nil); task.spawn(Z.start, { warn = 6 }); task.wait(1.4); mark("s_far"); up(); to(-14, 0); look(44, 26, 15, 0, 0, 8); mark("s_post"); look(-26, -20, 9, 6, 0, 8); mark("s_back"); look(60, 0, 70, 0, 0, 0); mark("s_top")
		ck("fighting", till(function() return Z.stage == "fight" and #Z.foes >= 5 end, 8), #Z.foes); local bad = 0; for _, e in ipairs(Z.foes) do local y = E.groundAt(e.root.Position.X, e.root.Position.Z); if math.abs(e.root.Position.Y - y - 3) > 3 then bad = bad + 1 end end; ck("foes on the ground", bad == 0, bad)
		local ok1, t = till(function() local n = 0; for _, e in ipairs(Z.foes) do if e.there then n = n + 1 end end; return n >= 5 end, 40); ck("all walk to the post alone", ok1, t); workspace:SetAttribute("Cam", nil); look(34, 20, 8, 4, 0, 5); mark("s_hit"); ck("post is damaged", Z.hp < Z.max, Z.hp .. "/" .. Z.max)
		workspace:SetAttribute("Cam", nil); to(24, 4); task.wait(1); mark("s_play"); L.ClockTime = 20; Z.hp = Z.max * 0.4; task.wait(1.2); look(48, -24, 13, 0, 0, 9); mark("s_night"); workspace:SetAttribute("Cam", nil)
	elseif PART == "A" then
		task.spawn(Z.start, { warn = 2 }); X.REST = 3; up(); to(30, 0); local m0, x0, l0 = d.money, d.xp, d.level; local seen = 0
		ck("warning first", Z.stage == "warn" and workspace:GetAttribute("Siege"):sub(1, 4) == "warn", workspace:GetAttribute("Siege"))
		for w = 1, 4 do ck("wave " .. w, till(function() return Z.stage == "fight" and Z.wave == w end, 14), #Z.foes); local r = till(function() killAll(); return Z.stage == "rest" end, 40); ck("wave " .. w .. " cleared", r, Z.points[plr]) end
		ck("captain wave", till(function() return Z.stage == "boss" and #Z.foes >= 4 end, 14)); local b; for _, e in ipairs(Z.foes) do if e.data.boss then b = e end end; ck("captain", b and b.model:GetAttribute("Boss") == true and b.hum.MaxHealth > 1500, b and b.hum.MaxHealth); up()
		to(60, 0); till(function() up(); return (b.root.Position - root.Position).Magnitude < 24 end, 25); mark("s_boss"); task.wait(3); up(); mark("s_boss2")
		ck("no stuck foes", #Z.foes < 12, #Z.foes); E.damage(plr, b, 1e7, { heavy = true }); ck("won", till(function() return Z.stage == "won" end, 4)); task.wait(0.8); mark("s_won"); ck("paid", d.level > l0 or d.xp > x0 and d.money > m0, d.level .. " " .. d.money - m0)
		ck("points", (Z.points[plr] or 0) >= 28, Z.points[plr]); ck("ended", till(function() return Z.stage == nil and workspace:GetAttribute("Siege") == nil end, 18)); local n = 0; for _, e in pairs(E.list) do if e.siege then n = n + 1 end end; ck("army gone", n == 0, n); ck("camp soldiers stay", next(E.list) ~= nil)
	elseif PART == "L" then
		X.HP = 120; task.spawn(Z.start, { warn = 1 }); up(); to(-60, 0); local m0 = d.money; ck("post falls when nobody helps", till(function() return Z.stage == "lost" end, 60), Z.wave); look(44, 26, 15, 0, 0, 8); mark("s_lost"); ck("no pay without helping", d.money == m0, d.money - m0); ck("can start again", till(function() return Z.stage == nil end, 18)); task.spawn(Z.start, { warn = 1 }); task.wait(3); ck("second time", Z.stage == "fight", Z.stage); Z.stop(); task.wait(1); ck("stop", Z.stage == nil)
	elseif PART == "C" then
		workspace:SetAttribute("Cam", nil); task.spawn(Z.start, { warn = 2 }); up(); local m, md; for _, q in ipairs(game:GetService("CollectionService"):GetTagged("Cannon")) do local k = (q.PrimaryPart.Position - at).Magnitude; if not md or k < md then m, md = q, k end end
		ck("cannon at the post", md < 30, md); ck("two cannons aim at the field", C.base(m).LookVector:Dot(F) > 0.95, C.base(m).LookVector:Dot(F)); to(-4, 17 * ((m.PrimaryPart.Position - at):Dot(R) > 0 and 1 or -1)); task.wait(5)
		local hit = 0; C.users[plr] = { model = m, root = root, base = C.base(m), last = 0 }; for i = 1, 8 do local e = Z.foes[1]; if e then local b = C.base(m); local v = b:PointToObjectSpace(e.root.Position); C.fire(plr, math.atan2(-v.X, -v.Z), v.Magnitude * 0.5 * 70 / (230 * 230) - 0.01); if i == 2 then mark("s_cannon") end end; task.wait(1.4) end; C.users[plr] = nil; ck("cannon kills soldiers", (Z.points[plr] or 0) >= 1, Z.points[plr])
		Z.hp = 500; ck("repair", Z.fix(plr) == true and Z.hp >= 550, Z.hp); ck("repair waits", not Z.fix(plr)); task.wait(0.5); local p = game:GetService("CollectionService"):GetTagged("SiegePost")[1]:FindFirstChild("Repair", true):FindFirstChildOfClass("ProximityPrompt"); ck("repair prompt on", p.Enabled); Z.stop(); task.wait(0.5); ck("repair prompt off", not p.Enabled)
	end
end)
if not ok then print("FAIL script " .. tostring(err)) end
game:GetService("StudioTestService"):EndTest(true)
