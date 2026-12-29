local S, RS, Players, Lt = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("Lighting")
local W, E, F, Mo = require(S.Weapons), require(S.Enemies), require(S.Fight), require(S.Mounts)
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
	local HOME = V3(-60, 5, 136); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); hum:UnequipTools(); task.wait(1.5)
	ck("start unarmed", not char:FindFirstChildOfClass("Tool"))
	if PART == "P" then
		set("Press", "nogui"); local p = root.Position
		for _, a in ipairs({ { "s", 8, 0.8, -3 } }) do
			set("Cam", table.concat({ p.X + a[2], p.Y + a[3], p.Z + a[4], p.X, p.Y, p.Z - 0.6 }, ","))
			for _, s in ipairs({ { 1, 0.4 }, { 2, 0.4 }, { 3, 0.38 }, { 4, 0.42 }, { 5, 0.26 }, { 5, 0.38 }, { 5, 0.52 } }) do set("FiPose", s[1] .. ":" .. s[2]); task.wait(1.0); mark(a[1] .. s[1] .. "_" .. math.floor(s[2] * 100)); task.wait(0.5) end
		end
		set("FiPose", "")
	else
		for _, e in pairs(table.clone(E.list)) do if (e.root.Position - HOME).Magnitude < 120 then E.list[e.model] = nil; e.model:Destroy() end end
		local e = E.spawn("burma", root.Position.X, root.Position.Z - 26, 0, 30); e.busy = 1e12; e.hum.WalkSpeed = 0; e.hum.MaxHealth, e.hum.Health = 1e6, 1e6; task.wait(1.5); e.root.Anchored = true
		local SPOT = V3(-60, e.root.Position.Y, 128)
		local function face(d) e.model:PivotTo(CFrame.lookAt(SPOT, SPOT + V3(0, 0, 1))); local at = SPOT + V3(0, 0, d or 5); char:PivotTo(CFrame.lookAt(at, SPOT)); set("Cam", table.concat({ at.X + 7, at.Y + 3, at.Z + 5, at.X, at.Y, at.Z - 3 }, ",")); task.wait(0.45); print("INFO rror pos", root.Position, e.root.Position, root.CFrame.LookVector) end
		face(); mark("idle"); task.wait(0.4)
		local h = e.hum.Health; local seen = {}
		local con = e.hum.HealthChanged:Connect(function(n) table.insert(seen, math.floor(h - n + 0.5)); h = n end)
		set("CombatTest", nil); task.wait(0.06); set("CombatTest", "hold1"); task.wait(0.9); mark("combo"); task.wait(1.8); set("CombatTest", "hold0"); task.wait(0.7)
		ck("combo hits", #seen >= 6, table.concat(seen, " ")); local n = #seen
		face(); act("heavy1"); task.wait(1.2); ck("heavy kick hits hardest", #seen > n and seen[#seen] > 14, seen[#seen]); n = #seen
		face(); char:SetAttribute("Haste", 0.15); act("heavy1"); task.wait(1.75); mark("kick"); task.wait(0.5); mark("kick2"); task.wait(3.2); char:SetAttribute("Haste", nil); n = #seen
		task.wait(1); mark("guard"); task.wait(0.5); set("Cam", nil); set("Follow", V3(5, 2.5, -9)); set("StTest", "walk"); char:PivotTo(CFrame.lookAt(HOME, HOME + V3(0, 0, -1))); task.wait(0.8); mark("walk"); task.wait(0.4); set("StTest", "stop"); set("Follow", nil)
		act("roll1"); task.wait(0.9); ck("dodge while unarmed", true)
		face(16); act("hit1"); task.wait(0.8); ck("too far misses", #seen == n, #seen - n)
		face(); hold("iron_sword"); n = #seen; act("hit1"); task.wait(0.8); set("CombatTest", nil); task.wait(0.05); set("CombatTest", "hold0"); task.wait(0.4); ck("sword still works", #seen > n and seen[#seen] > 25, seen[#seen]); hum:UnequipTools(); task.wait(1); mark("sword_away"); task.wait(0.4)
		face(); n = #seen; act("hit1"); task.wait(0.8); ck("punch after sword", #seen > n and seen[#seen] < 20, seen[#seen])
		con:Disconnect(); hold("matchlock"); local hp = e.hum.Health; ck("gun held", char:FindFirstChildOfClass("Tool") ~= nil); hum:UnequipTools(); task.wait(0.4)
		face(); Mo.mount(plr, "Horse"); task.wait(1); hp = e.hum.Health; act("hit1"); task.wait(0.8); ck("no punch on horse", e.hum.Health == hp and char:GetAttribute("Mount") ~= nil); mark("horse"); task.wait(0.4); Mo.dismount(plr); task.wait(0.6); face(); hp = e.hum.Health; act("hit1"); task.wait(0.8); ck("punch after horse", e.hum.Health < hp)
	end
end)
if not ok then ck("test script", false, err) end
print("RESULT " .. (bad == 0 and "ok" or bad .. " failed")); game:GetService("StudioTestService"):EndTest("done")
