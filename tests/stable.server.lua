-- ตรวจโรงม้านายม้า  R = กติกาซื้อ ลองขี่ เลือก  L = ภาพโรงม้าสองจุด  U = หน้าซื้อม้า
local S, RS, Players = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players")
local P, M, Q = require(S.Profiles), require(S.Mounts), require(S.Quests)
local St = require(S.Stable)
local G = require(RS.Shared.GameData)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3 = Vector3.new
local bad = 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(5)
	require(S.Dress).choose(plr, table.clone(require(RS.Shared.Wardrobe).default)); task.wait(2)
	char = plr.Character; local root, hum, d = char.HumanoidRootPart, char.Humanoid, P.get(plr)
	local function front(id, off) local n = Q.npcs[id]:GetPivot(); return n * CFrame.new(off or V3(0, 3, -7)) * CFrame.Angles(0, math.pi, 0) end
	local function visit(id) local c = front(id); pcall(plr.RequestStreamAroundAsync, plr, c.Position, 5); if M.riding[plr] then M.dismount(plr) end; char:PivotTo(c); task.wait(0.6) end
	if PART == "R" then
		P.FREE_UPGRADE_IN_STUDIO, P.TEST_ALL_IN_STUDIO = false, false; local tester = P.tester; P.tester = function() return false end
		d.horses, d.horse, d.money, d.level, d.done, d.count = {}, nil, 5000, 4, {}, {}
		ck("14 horses, all have models", #G.horses == 14 and (function() for _, h in ipairs(G.horses) do if not RS.Assets:FindFirstChild(h.id .. "Mount") then return false end end return true end)())
		ck("starts with the brown horse", St.has(plr, "Horse") and St.current(plr) == "Horse")
		ck("far away refused", not St.buy(plr, "Horse13") and d.money == 5000)
		for _, id in ipairs({ "stable", "stable2" }) do visit(id); ck("near " .. id, Q.near(plr, id, 30)) end
		ck("level needed", not St.buy(plr, "Horse5") and d.money == 5000)
		ck("bad ids refused", not St.buy(plr, "Elephant1") and not St.buy(plr, 5) and not St.buy(plr, nil) and not St.pick(plr, "Horse5") and not St.try(plr, "Buffalo1"))
		ck("mission horse not for sale", not St.buy(plr, "Horse12") and d.money == 5000)
		ck("buys", St.buy(plr, "Horse13") and d.money == 4750 and St.current(plr) == "Horse13", d.money); ck("no second payment", not St.buy(plr, "Horse13") and d.money == 4750)
		d.level = 10; d.money = 1499; ck("money needed", not St.buy(plr, "Horse5") and d.money == 1499); d.money = 1500; ck("exact money", St.buy(plr, "Horse5") and d.money == 0)
		ck("pick", St.pick(plr, "Horse13") and St.current(plr) == "Horse13")
		ck("map horse needs owner", M.allow(plr, "Horse") and M.allow(plr, "Horse5") and not M.allow(plr, "WarHorse") and M.allow(plr, "Elephant1") and M.allow(plr, "Buffalo2"))
		d.count.k_boss_giant = 1; d.done.set_samurai = true; local s = P.horseState(plr); ck("mission horses earned", s.own.Horse14 and s.own.Horse10 and not s.own.Horse12 and not s.own.Horse8 and d.horses.Horse14)
		d.horse = "Horse12"; ck("unowned pick falls back", St.current(plr) == "Horse"); d.horse = "Horse13"
		G.HORSE_TRY = 3; ck("test ride", St.try(plr, "Horse12") and char:GetAttribute("Mount") == "Horse12"); task.wait(1); ck("still riding", M.riding[plr] ~= nil); task.wait(2.8); ck("test ride ends", M.riding[plr] == nil and not St.has(plr, "Horse12"))
		visit("stable"); St.try(plr, "Horse12"); task.wait(1); M.dismount(plr); M.mount(plr, St.current(plr)); task.wait(3); ck("own horse not taken by the old timer", char:GetAttribute("Mount") == "Horse13"); M.dismount(plr)
		visit("stable"); ck("riding own horse has no timer", St.try(plr, "Horse5")); task.wait(4); ck("stays", char:GetAttribute("Mount") == "Horse5")
		char:PivotTo(CFrame.new(-60, 12, 136)); workspace:SetAttribute("TestRun", true); hum:Move(V3(0, 0, -1)); task.wait(0.2)
		ck("speeds", G.mounts.Horse5.speed == 48.3 and G.mounts.Horse12.jump == 62.6 and G.mounts.Horse.speed == 46, G.mounts.Horse5.speed); P.tester = tester
	elseif PART == "L" then
		plr:SetAttribute("x", 1); workspace:SetAttribute("Press", "nogui"); task.wait(0.5)
		for i, id in ipairs({ "stable", "stable2" }) do
			local c = Q.npcs[id]:GetPivot(); pcall(plr.RequestStreamAroundAsync, plr, c.Position, 8); char:PivotTo(c * CFrame.new(-6, 4, -14)); root.Anchored = true
			local function cam(e, l) e, l = c:PointToWorldSpace(e), c:PointToWorldSpace(l); workspace:SetAttribute("Cam", table.concat({ e.X, e.Y, e.Z, l.X, l.Y, l.Z }, ",")) end
			local mid = i == 1 and -18 or -11
			cam(V3(mid + 30, 22, -52), V3(mid, 5, 8)); task.wait(i == 1 and 6 or 5); mark(id .. "_wide"); task.wait(0.6)
			cam(V3(mid - 26, 12, -30), V3(mid, 5, 8)); task.wait(2.5); mark(id .. "_side"); task.wait(0.6)
			cam(V3(mid + 2, 7, -12), V3(mid + 2, 6, 14)); task.wait(2); mark(id .. "_stalls"); task.wait(0.6)
			cam(V3(-1.5, 5.5, -9), V3(0, 3, 0)); task.wait(2.5); mark(id .. "_man"); task.wait(0.6)
			cam(V3(mid + 10, 75, -70), V3(mid, 0, 8)); task.wait(2.5); mark(id .. "_top"); task.wait(0.6)
			root.Anchored = false
		end
	else
		visit("stable"); workspace:SetAttribute("Press", "prompt"); task.wait(3.5); mark("open"); task.wait(0.8)
		local function ui(v, n) workspace:SetAttribute("HsTest", v); task.wait(1.6); if n then mark(n); task.wait(0.7) end end
		ui("sel:Horse5", "grey"); ui("buy:Horse5", "bought"); ck("free in the test", P.horseState(plr).pick == "Horse5" and d.horses.Horse5 == nil); ui("sel:Horse14", "dragon"); ui("tab:mine", "mine")
		ui("pick:Horse"); ck("picked", St.current(plr) == "Horse"); ui("try:Horse12"); task.wait(1); mark("ride"); ck("rides, window closed", char:GetAttribute("Mount") == "Horse12" and plr:GetAttribute("Upgrading") == nil); task.wait(1)
	end
end)
if not ok then ck("script", false, err) end
task.wait(1); print("RESULT " .. (bad == 0 and "ok" or bad .. " failed"))
game:GetService("StudioTestService"):EndTest("done")
