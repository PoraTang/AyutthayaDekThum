-- ธนู: V = ภาพท่า  B = ภาพธนูทั้ง 8  S = ยิงจริง แรงตามการง้าง ศัตรูหลบได้ หน้าไม้ขึ้นสาย
local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local W, E, F = require(S.Weapons), require(S.Enemies), require(S.Fight)
local G = require(RS.Shared.GameData)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local V3, bad = Vector3.new, 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); char:WaitForChild("HumanoidRootPart"); task.wait(4)
	require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(2)
	char = plr.Character; local root, hum = char.HumanoidRootPart, char.Humanoid; Lt.ClockTime = 9.4
	local function set(k, v) workspace:SetAttribute(k, v) end
	local function hold(id) hum:UnequipTools(); W.hand(plr, id); task.wait(0.15); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then hum:EquipTool(t) end end; task.wait(0.9) end
	local function act(v) set("CombatTest", nil); task.wait(0.06); set("CombatTest", v) end
	local HOME = V3(-60, 5, 136); local function home() char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))) end; home(); task.wait(1.5)
	local function cam(dx, dy, dz, ly) local p = root.Position; set("Cam", table.concat({ p.X + dx, p.Y + dy, p.Z + dz, p.X, p.Y + (ly or 0.6), p.Z - 0.6 }, ",")) end
	ck("start", true)
	if PART == "V" then
		set("Press", "nogui"); hold("royal_bow"); local p = root.Position; set("BowAim", p + V3(0, 1.2, -60)); set("Hot", true); cam(9, 2, -6)
		task.wait(1); mark("ready"); set("BowState", "ready"); task.wait(0.8); act("hold1"); task.wait(1.7); set("BowState", "full"); mark("full"); task.wait(0.9); cam(-9, 2, -5); task.wait(0.9); mark("full_l"); task.wait(0.8); cam(0.5, 1.6, -9); task.wait(0.9); mark("full_f"); task.wait(0.8)
		set("BowAim", p + V3(0, 34, -50)); cam(9, 2, -6); task.wait(0.9); mark("full_up"); task.wait(0.8); set("BowAim", p + V3(0, 1.2, -60)); task.wait(0.4)
		act("hold0"); task.wait(0.42); mark("loose"); set("BowState", "loose"); task.wait(1.4)
		set("Hot", nil); cam(7, 2, 9); task.wait(7); set("BowState", "stow"); mark("back"); task.wait(1); set("StTest", "walk"); set("Follow", V3(9, 2, 5)); task.wait(1.2); mark("walk"); task.wait(0.8); set("Hot", true); task.wait(1.2); mark("walkfight"); task.wait(0.7); set("StTest", "stop")
	elseif PART == "M" or PART == "U" then
		hold("crossbow"); RS.Event:FireClient(plr, "forge"); task.wait(3); mark("ui"); task.wait(0.8); if PART == "U" then return end set("Press", "nogui"); hold("royal_bow"); local p = root.Position; set("BowAim", p + V3(0, 1.2, -60)); set("Hot", true); cam(9, 2, -6); act("hold1"); task.wait(1.5); act("hold0"); task.wait(0.3); mark("loose"); task.wait(0.25); mark("loose2"); task.wait(1)
		local H, St = require(S.Mounts), require(S.Stable); H.mount(plr, St.current(plr)); task.wait(2.5); set("BowAim", root.Position + V3(0, 1.2, -60)); local q = root.Position; set("Cam", table.concat({ q.X + 13, q.Y + 3, q.Z - 9, q.X, q.Y, q.Z }, ","))
		task.wait(1); mark("m_ready"); task.wait(0.8); act("hold1"); task.wait(1.6); set("BowState", "mounted"); mark("m_full"); task.wait(0.8); act("hold0"); task.wait(1); H.dismount(plr)
	elseif PART == "B" then
		set("Press", "nogui"); set("Hot", true); local p = root.Position; set("BowAim", p + V3(0, 1.2, -60))
		for _, id in ipairs({ "bamboo_bow", "hunter_bow", "horn_bow", "fire_bow", "naga_bow", "thunder_bow" }) do hold(id); cam(9, 2, -5); act("hold1"); task.wait(1.5); mark("b_" .. id); task.wait(0.8); act("hold0"); task.wait(0.8) end
		hold("crossbow"); task.wait(0.6); mark("x_ready"); task.wait(0.8); act("hit1"); task.wait(1.1); mark("x_cock1"); task.wait(0.9); mark("x_cock2"); task.wait(2)
		set("Hot", nil); cam(7, 2, 9); task.wait(6.5); mark("x_back"); task.wait(0.8)
	else
		
		local foes = {}; for _, e in pairs(E.list) do if (e.root.Position - HOME).Magnitude < 140 then table.insert(foes, e) end end; for _, e in ipairs(foes) do E.list[e.model] = nil; e.model:Destroy() end
		local e = E.spawn("burma", root.Position.X, root.Position.Z - 45, 0, 30); e.busy = 1e12; e.hum.WalkSpeed = 0; e.hum.MaxHealth, e.hum.Health = 1e6, 1e6; task.wait(1.5); e.root.Anchored = true
		local spot = e.root.CFrame; set("BowAim", e.root.Position - V3(0, 0.6, 0))
		local function shot(id, t) local h = e.hum.Health; act("hold1"); task.wait(t); act("hold0"); task.wait(1.1); return h - e.hum.Health end
		local function base(id) return F.power(plr, G.weapons[id], id) end
		if PART == "X" then
			local PR = require(S.Profiles)
			for i = 1, 9 do
				hold("naga_bow"); shot("", 1.1); hold("crossbow"); local h = e.hum.Health; act("hit1"); task.wait(0.8); ck("first shot " .. i, h - e.hum.Health > 50, h - e.hum.Health)
				hum:UnequipTools(); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == "crossbow" then t:Destroy() end end; PR.get(plr).weapons.crossbow = nil; task.wait(0.3)
			end
			return
		end
		hold("royal_bow"); local full = shot("royal_bow", 1.5); ck("full draw", full > base("royal_bow") * 0.9, full .. " base " .. base("royal_bow")); mark("s_full")
		local tap = shot("royal_bow", 0.05); ck("quick tap is weak", tap > 0 and tap < base("royal_bow") * 0.95 and tap < full * 0.85, tap)
		set("BowAim", e.model.Head.Position + V3(0, 0.1, 0)); local head = shot("royal_bow", 1.4); ck("head", head > base("royal_bow") * 1.35, head); set("BowAim", spot.Position - V3(0, 0.6, 0))
		local h = e.hum.Health; act("hold1"); task.wait(1.4); act("hold0"); task.wait(0.1); e.root.CFrame = spot + V3(9, 0, 0); task.wait(1.2); ck("dodged arrow misses", e.hum.Health == h, h - e.hum.Health); e.root.CFrame = spot
		h = e.hum.Health; F.shoot(plr, spot.Position, 1); task.wait(0.8); ck("no shot without drawing", e.hum.Health == h, h - e.hum.Health)
		F.draw(plr); F.shoot(plr, spot.Position - V3(0, 0.6, 0), 1); task.wait(0.9); local cheat = h - e.hum.Health; ck("claimed full draw is cut", cheat < base("royal_bow") * 0.95, cheat); task.wait(0.4)
		act("hold1"); task.wait(0.5); act("roll1"); task.wait(1.2); set("BowState", "after roll"); act("hold0"); task.wait(0.6); home(); task.wait(0.5)
		hold("fire_bow"); h = e.hum.Health; shot("fire_bow", 1.4); local a1 = h - e.hum.Health; task.wait(1.6); ck("fire burns", h - e.hum.Health > a1, a1 .. " -> " .. h - e.hum.Health)
		hold("naga_bow"); shot("naga_bow", 1.4); ck("naga slows", (e.slowTill or 0) > os.clock(), e.slowTill)
		hold("crossbow"); h = e.hum.Health; act("hit1"); task.wait(0.9); local x = h - e.hum.Health; ck("crossbow", x > base("crossbow") * 0.9, x); act("hit1"); task.wait(0.8); ck("crossbow must re-cock", h - e.hum.Health == x, h - e.hum.Health); task.wait(2.4); act("hit1"); task.wait(0.9); ck("crossbow again", h - e.hum.Health > x * 1.7, h - e.hum.Health)
		set("BowAim", nil); hold("royal_bow"); set("CbTest", "chest"); act("aim1"); task.wait(1.2); act("hold1"); task.wait(1.3); mark("s_aim"); h = e.hum.Health; act("hold0"); task.wait(0.15); mark("s_fly"); task.wait(1); ck("aimed", e.hum.Health < h, h - e.hum.Health); act("aim0"); set("CbTest", "free"); task.wait(0.5)
	end
end)
if not ok then ck("test script", false, err) end
print("RESULT " .. (bad == 0 and "ok" or bad .. " failed")); game:GetService("StudioTestService"):EndTest("done")
