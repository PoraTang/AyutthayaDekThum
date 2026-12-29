-- กล้องสู้ เล็งปืน และท่าหลบตามทิศ  D1 = ภาพท่าหลบทีละจังหวะ  D2 = หลบจริง 4 ทิศ  A1 = เล็งและยิงจริง
local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local W, E, F = require(S.Weapons), require(S.Enemies), require(S.Fight)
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
	local function hold(id) hum:UnequipTools(); W.hand(plr, id); task.wait(0.15); for _, t in ipairs(plr.Backpack:GetChildren()) do if t:GetAttribute("WeaponId") == id then hum:EquipTool(t) end end; task.wait(0.8) end
	local function act(v) set("CombatTest", nil); task.wait(0.06); set("CombatTest", v) end
	local HOME = V3(-60, 5, 136); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); task.wait(1.5)
	ck("start", true)
	if PART == "D1" then
		set("Press", "nogui"); hold("iron_sword"); root.Anchored = false
		local p = root.Position; set("Cam", table.concat({ p.X + 11, p.Y + 1.6, p.Z - 2, p.X, p.Y - 0.2, p.Z }, ","))
		for _, s in ipairs({ { "front", 0.18 }, { "front", 0.32 }, { "front", 0.42 }, { "front", 0.55 }, { "right", 0.2 }, { "right", 0.35 }, { "right", 0.5 }, { "right", 0.72 }, { "back", 0.15 }, { "back", 0.34 }, { "back", 0.45 }, { "back", 0.6 } }) do
			set("CbPose", s[1] .. ":" .. s[2]); task.wait(1.1); mark(s[1] .. math.floor(s[2] * 100)); task.wait(0.6)
		end
		set("CbPose", "")
	elseif PART == "D2" then
		hold("iron_sword"); act("hit1"); task.wait(1)
		set("StTest", "walk")
		for _, s in ipairs({ { "front", V3(0, 3, 12) }, { "right", V3(12, 3, 0) }, { "left", V3(-12, 3, 0) }, { "back", V3(0, 3, -12) } }) do
			char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); set("Follow", s[2]); task.wait(0.8); local a = root.Position; act("roll1"); task.wait(0.12); set("CbTest", "state:" .. s[1])
			task.wait(0.1); mark("d2" .. s[1]); local y0, y1 = 1e9, -1e9; for _ = 1, 20 do y0, y1 = math.min(y0, root.Position.Y), math.max(y1, root.Position.Y); task.wait() end
			ck("dash " .. s[1], (a.Z - root.Position.Z) > 12, ("moved %.1f"):format(a.Z - root.Position.Z)); task.wait(1.6)
		end
		set("StTest", "stop"); set("Follow", nil); task.wait(0.5)
	else
		local foes = {}; for _, e in pairs(E.list) do if (e.root.Position - HOME).Magnitude < 120 then table.insert(foes, e) end end; for _, e in ipairs(foes) do E.list[e.model] = nil; e.model:Destroy() end
		local e = E.spawn("burma", root.Position.X, root.Position.Z - 26, 0, 30); e.busy = 1e12; e.hum.WalkSpeed = 0; e.hum.MaxHealth, e.hum.Health = 1e6, 1e6; task.wait(1.5); e.root.Anchored = true
		local p = root.Position; set("Cam", table.concat({ p.X, p.Y + 5, p.Z + 12, p.X, p.Y, p.Z - 26 }, ",")); hold("iron_sword"); set("Cam", nil)
		char:PivotTo(CFrame.lookAt(e.root.Position + V3(0, 0, 5), e.root.Position)); act("hit1"); task.wait(1.2); set("CbTest", "state:sword"); mark("f_sword"); act("heavy1"); task.wait(0.75); mark("f_heavy"); task.wait(1)
		char:PivotTo(CFrame.lookAt(p, p + V3(0, 0, -1))); hold("matchlock"); set("CbTest", "state:before")
		act("aim1"); task.wait(0.1); set("CbTest", "state:raise"); set("CbTest", "chest"); task.wait(1.1); set("CbTest", "state:chest"); mark("a_chest"); task.wait(0.5)
		local base = F.power(plr, require(RS.Shared.GameData).weapons.matchlock, "matchlock"); local h = e.hum.Health; act("hit1"); task.wait(0.3); mark("a_fire"); task.wait(0.3); local chest = h - e.hum.Health; ck("aimed shot hits", chest > base * 0.8, chest .. " base " .. base)
		task.wait(0.8); mark("a_reload"); set("CbTest", "head"); task.wait(1.9); set("CbTest", "state:head"); mark("a_head"); task.wait(0.5); h = e.hum.Health; act("hit1"); task.wait(0.12); mark("a_skull"); task.wait(0.5); local skull = h - e.hum.Health
		ck("head shot hurts more", skull > base * 1.35, skull .. " base " .. base)
		set("CbTest", "free"); set("StTest", "walk"); task.wait(0.8); set("CbTest", "state:walk"); mark("a_walk"); task.wait(0.4); set("StTest", "stop"); act("aim0"); task.wait(1); set("CbTest", "state:after"); task.wait(0.2)
		char:PivotTo(CFrame.lookAt(p, p + V3(0, 0, -1))); hold("twin_pistols"); act("aim1"); set("CbTest", "chest"); task.wait(1); mark("a_twin"); h = e.hum.Health; act("hit1"); task.wait(0.6); ck("pistol hits", e.hum.Health < h, h - e.hum.Health); hum:UnequipTools(); task.wait(0.8); set("CbTest", "state:unequip"); task.wait(0.3)
	end
end)
if not ok then ck("test script", false, err) end
print("RESULT " .. (bad == 0 and "ok" or bad .. " failed")); game:GetService("StudioTestService"):EndTest("done")
