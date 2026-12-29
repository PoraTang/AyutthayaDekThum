-- ตรวจระบบตีบวก  ส่วน 1 = กติกา  2 = หน้าจอและแสงอาวุธ   (python tools/build.py build/test.rbxlx tests/upgrade.server.lua แล้ว playtest.py Y1 หรือ Y2)
local S, RS, Players, L = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local P, W, F, G, N = require(S.Profiles), require(S.Weapons), require(S.Fight), require(RS.Shared.GameData), require(RS.Shared.Upgrade)
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local bad = 0
local function ck(n, ok, info) if not ok then bad = bad + 1 end; print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
local function shot(n) print("SHOT " .. n .. " " .. DateTime.now().UnixTimestampMillis); task.wait(1.3) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(2)
	local d, forge = P.get(plr), game:GetService("CollectionService"):GetTagged("Forge")[1]
	local function go(p) pcall(plr.RequestStreamAroundAsync, plr, p, 6); char:PivotTo(CFrame.new(p)); task.wait(1.2) end
	local function rich() for _, i in ipairs(G.itemOrder) do d.items[i] = 500 end; d.money = 50000 end
	if PART == "Y1" then
		P.FREE_UPGRADE_IN_STUDIO = false
		local want, real = { 100, 100, 90, 80, 70, 55, 45, 30, 20, 10 }, W.roll
		for i, r in ipairs(want) do if N.rate[i] ~= r then ck("rate +" .. i, false, N.rate[i]) end end
		ck("damage as designed", N.damage("iron_sword", 3) == 41 and N.damage("iron_sword", 4) == 44 and N.damage("iron_sword", 5) == 46 and N.damage("iron_sword", 7) == 52 and N.damage("iron_sword", 10) == 61)
		ck("not owned refused", W.upgrade(plr, "iron_sword", 0) == nil and d.up.iron_sword == nil)
		d.weapons.iron_sword = true; d.items = {}; d.money = 5000
		ck("no materials refused", W.upgrade(plr, "iron_sword", 0) == nil and d.money == 5000)
		rich(); d.money = 10; ck("no money refused", W.upgrade(plr, "iron_sword", 0) == nil and d.items.iron == 500)
		rich(); W.roll = function() return 99.99 end
		ck("+1 always works", W.upgrade(plr, "iron_sword", 9) == true and P.plus(plr, "iron_sword") == 1)
		local c, m = N.cost("iron_sword", 1); ck("cost taken once", d.items.iron == 500 - c.iron and d.items.coal == 500 - c.coal and d.money == 50000 - m)
		ck("too fast refused", W.upgrade(plr, "iron_sword", 0) == nil and P.plus(plr, "iron_sword") == 1); task.wait(0.85)
		W.upgrade(plr, "iron_sword", 0); task.wait(0.85); ck("+2 always works", P.plus(plr, "iron_sword") == 2)
		-- พลาด: ระดับไม่ลด ของหาย โอกาสเพิ่ม
		rich(); local r = W.upgrade(plr, "iron_sword", 1); local u = d.up.iron_sword
		ck("fail keeps level", r == false and u.lv == 2 and u.f == 1 and d.items.iron < 500 and d.money < 50000); ck("fail raises chance", N.chance(3, u.f) == 100 and N.chance(9, 2) == 30 and N.chance(10, 18) == 100 and N.chance(7, 2) == 65)
		task.wait(0.85); W.upgrade(plr, "iron_sword", 1); ck("reset on success", u.lv == 3 and u.f == 0)
		-- โบนัสจังหวะ: ที่ +4 (80%) ทอยได้ 85 ผ่านเฉพาะเมื่อตรงกลาง
		W.roll = function() return 85 end
		task.wait(0.85); ck("off beat no bonus", W.upgrade(plr, "iron_sword", 0.3) == false); u.f = 0; task.wait(0.85); ck("half bonus not enough", W.upgrade(plr, "iron_sword", 0.08) == false); u.f = 0
		task.wait(0.85); ck("perfect beat", W.upgrade(plr, "iron_sword", 0) == true and u.lv == 4)
		for i, v in ipairs({ "x", {}, 0 / 0, math.huge, -math.huge }) do u.f = 0; task.wait(0.82); if W.upgrade(plr, "iron_sword", v) ~= false then ck("bad aim " .. i, false) end end; ck("bad aim gives nothing", u.lv == 4)
		ck("unknown weapon", W.upgrade(plr, "nope", 0) == nil and W.upgrade(plr, nil, 0) == nil)
		-- แรงตีจริงของเซิร์ฟเวอร์
		local w = G.weapons.iron_sword; ck("hits harder", math.abs(F.power(plr, w, "iron_sword") / F.power(plr, w) - 1.29) < 1e-6)
		u.lv = 10; ck("stops at +10", W.upgrade(plr, "iron_sword", 0) == nil and u.lv == 10)
		-- ทอยจริงหนึ่งหมื่นครั้งต่อระดับ
		W.roll = real; local t = {}
		for lv = 1, 10 do local n = 0; for _ = 1, 10000 do if real() < N.chance(lv, 0) then n = n + 1 end end; table.insert(t, math.floor(n / 10) / 10); if math.abs(n / 100 - want[lv]) > 2 then ck("measured rate +" .. lv, false, n / 100) end end
		ck("measured rates", true, table.concat(t, " "))
		-- ผ่านปุ่มจริง: ไกลทั่งต้องถูกปฏิเสธ
		u.lv = 1; u.f = 0; rich(); go(Vector3.new(-40, 5, 118)); workspace:SetAttribute("UpTest", "send:iron_sword"); task.wait(1); ck("far from anvil refused", u.lv == 1 and u.f == 0 and d.items.iron == 500)
		go(forge.Position + Vector3.new(0, 3, 9)); workspace:SetAttribute("UpTest", "send2:iron_sword"); task.wait(1); ck("near anvil works", u.lv == 2 and d.items.iron < 500, u.lv)
		-- ทดสอบฟรีใน Studio ต้องไม่ปนข้อมูลจริง
		P.FREE_UPGRADE_IN_STUDIO = true; local n = d.items.iron; ck("trial starts at 0", P.plus(plr, "fa_fuen") == 0 and P.plus(plr, "iron_sword") == 0); W.upgrade(plr, "fa_fuen", 0); ck("trial is free and separate", P.plus(plr, "fa_fuen") == 1 and d.up.fa_fuen == nil and d.items.iron == n)
		plr:LoadCharacter(); task.wait(4); local tool; for _, x in ipairs(plr.Backpack:GetChildren()) do if x:GetAttribute("WeaponId") == "fa_fuen" then tool = x end end; ck("kept after respawn", tool and tool:GetAttribute("Plus") == 1, tool and tool.ToolTip)
	else
		L.ClockTime = 15; P.FREE_UPGRADE_IN_STUDIO = false; for _, i in ipairs(G.weaponOrder) do d.weapons[i] = true end
		rich(); d.level = 12; d.items.silver = 1; d.up.iron_sword = { lv = 4, f = 0 }; go(forge.Position + Vector3.new(0, 3, 9)); P.push(plr); task.wait(0.5)
		local function up(v) workspace:SetAttribute("UpTest", nil); task.wait(0.1); workspace:SetAttribute("UpTest", v); task.wait(1.2) end
		up("open:iron_sword"); shot("up_short"); d.items.silver = 500; P.push(plr); task.wait(0.4); shot("up_ready")
		W.roll = function() return 0 end; up("strike"); task.wait(0.6); shot("up_win"); ck("button upgrades", P.plus(plr, "iron_sword") == 5, P.plus(plr, "iron_sword"))
		W.roll = function() return 99.9 end; task.wait(0.8); up("strike"); task.wait(0.6); shot("up_fail"); ck("fail by button", d.up.iron_sword.lv == 5 and d.up.iron_sword.f == 1)
		d.up.glaive = { lv = 9, f = 3 }; P.push(plr); up("open:glaive"); shot("up_glaive"); d.up.gold_sword = { lv = 10, f = 0 }; P.push(plr); up("open:gold_sword"); shot("up_full"); up("close")
		d.up.twin, d.up.matchlock, d.up.spear = { lv = 7, f = 0 }, { lv = 10, f = 0 }, { lv = 3, f = 0 }; P.push(plr)
		workspace:SetAttribute("UITest", "open:bag"); task.wait(1.6); workspace:SetAttribute("UITest", "pick:อาวุธwiron_sword"); task.wait(1); workspace:SetAttribute("UITest", "scroll:330"); task.wait(0.8); shot("up_bag"); workspace:SetAttribute("UITest", "close"); task.wait(1)
		-- แสงในมือ
		go(Vector3.new(-40, 5, 118)); root.Anchored = true; workspace:SetAttribute("Press", "nogui"); hum:UnequipTools(); plr.Backpack:ClearAllChildren(); W.giveAll(plr); task.wait(0.3)
		local p = root.Position; local r = root.CFrame.RightVector; local f = root.CFrame.LookVector; local at = p + r * 5 + f * 5 + Vector3.new(0, 1, 0)
		workspace:SetAttribute("Cam", table.concat({ at.X, at.Y, at.Z, p.X + f.X, p.Y, p.Z + f.Z }, ","))
		for _, s in ipairs({ { "spear", "g3" }, { "iron_sword", "g5" }, { "twin", "g7" }, { "gold_sword", "g10" }, { "matchlock", "g10gun" } }) do
			for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == s[1] then hum:EquipTool(t) end end; task.wait(1.3); shot(s[2])
		end
	end
end)
game:GetService("StudioTestService"):EndTest((ok and bad == 0 and "PASS upgrade" or "FAIL upgrade " .. bad .. " " .. tostring(err)))
