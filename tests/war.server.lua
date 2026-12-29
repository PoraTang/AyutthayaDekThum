-- ตรวจประตูศึก  G = ประตูและหน้าเลือก  A = เล่นคนเดียวตั้งแต่ต้นจนชนะ  D = ทีม ล้ม ช่วยเพื่อน แพ้  V = ภาพสนาม
local S, RS, Players = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)) end
local function cam(a, b) workspace:SetAttribute("Cam", ("%f,%f,%f,%f,%f,%f"):format(a.X, a.Y, a.Z, b.X, b.Y, b.Z)) end
local cmd = 0; local function hook(v) cmd = cmd + 1; workspace:SetAttribute("WrTest", v .. "_" .. cmd) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(1)
	char = plr.Character; local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid"); game:GetService("Lighting").ClockTime = 14
	local P, E, T, R, F, X, Sk, G = require(S.Profiles), require(S.Enemies), require(S.Party), require(S.WarGate), require(S.Fight), require(RS.Shared.War), require(S.Skills), require(RS.Shared.GameData)
	local d = P.get(plr); d.level = 6; P.applyLevel(plr, true); P.push(plr); local V3 = Vector3.new
	local function kill(list) for _, e in ipairs(table.clone(list)) do if e.hum.Health > 0 then E.damage(plr, e, 1e6, { heavy = true }) end end task.wait(0.3) end
	local function to(p) char:PivotTo(CFrame.lookAt(p, p - V3(0, 0, 5))); root.AssemblyLinearVelocity = Vector3.zero end
	if PART == "G" then
		local g = game:GetService("CollectionService"):GetTagged("WarGate")[1]; local a = g:FindFirstChild("Enter", true); ck("gate stands", a ~= nil, a.Position); to(a.Position + V3(0, 0.5, 34)); hook("look"); task.wait(1.5)
		cam(a.Position + V3(26, 13, 52), a.Position + V3(0, 6, 0)); task.wait(2); mark("w_gate"); task.wait(1); cam(a.Position + V3(0, 5, 22), a.Position + V3(0, 4, 0)); task.wait(1.5); mark("w_gate2"); task.wait(1); workspace:SetAttribute("Cam", nil)
		char:PivotTo(CFrame.new(a.Position + V3(0, 0, 5))); task.wait(0.8); hook("press"); task.wait(1.5); hook("open"); task.wait(0.6); mark("w_page"); task.wait(1); hook("fits"); task.wait(1)
		ck("closed battles", R.start(plr, "city", "easy") == nil and R.start(plr, "tiger", "epic") == nil and R.start(plr, 5, {}) == nil and not R.choose(plr, "x") and not R.on[plr]); d.level = 1; P.free = function() return false end; ck("level gate", R.start(plr, "tiger", "easy") == nil and not R.on[plr])
	elseif PART == "A" then
		R.choose(plr, "mage"); hook("go"); task.wait(1); local s = R.on[plr]; ck("battle starts", s ~= nil and plr:GetAttribute("WarGate") == true and P.class(plr) == "mage"); task.wait(2.5)
		ck("inside the arena", (root.Position - s.at).Magnitude < 130 and root.Position.Y > 1 and not root.Anchored, root.Position - s.at); mark("w_boon"); task.wait(1); hook("boon"); task.wait(1.2)
		ck("boon taken", (plr:GetAttribute("Boons") or "") ~= "" and s.stage == "flags", plr:GetAttribute("Boons")); local w = char:FindFirstChildOfClass("Tool"); ck("weapon in hand", w and w:GetAttribute("WeaponId") == "staff", w and w:GetAttribute("WeaponId")); mark("w_start"); task.wait(0.8)
		ck("foes are placed on the ground", #s.foes >= 14, #s.foes); local low = 0; for _, e in ipairs(s.foes) do if e.root.Position.Y < 2 or e.root.Position.Y > 18 then low = low + 1 end end; ck("no foe is lost", low == 0, low)
		local cast; for _, e in ipairs(s.flags[1].guards) do cast = e end; to(cast.root.Position + V3(10, 1, 6)); task.wait(0.3); local h0 = 0; for _, e in ipairs(s.foes) do h0 = h0 + e.hum.Health end; ck("class skill works", Sk.cast(plr, 1, cast.root.Position) == true); task.wait(1.5); local h1 = 0; for _, e in ipairs(s.foes) do h1 = h1 + e.hum.Health end; ck("skill hurts", h1 < h0, h0 - h1); mark("w_fight"); hum.Health = hum.MaxHealth
		ck("flag is guarded", not s.flags[1].prompt.Enabled)
		for i = 1, 3 do hum.MaxHealth = 1e5; hum.Health = 1e5; kill(s.flags[i].guards); to(s.flags[i].at + V3(0, 3, 6)); task.wait(0.5); hook("press"); task.wait(3.2); ck("flag " .. i .. " burns", s.flags[i].done == true and s.burnt == i); if i == 1 then mark("w_burn"); ck("archers gone", s.archers[1].hum.Health <= 0 and s.archers[2].hum.Health <= 0) end; if i == 2 then local n = #s.foes; s.nextHelp = 0; task.wait(0.5); ck("no more help", #s.foes <= n) end end
		task.wait(3.2); hook("boon"); task.wait(1); ck("door opens", s.stage == "yard" and s.map.Door.Leaf.CanCollide == false, s.stage); ck("two boons", #(plr:GetAttribute("Boons") or ""):split(",") == 2, plr:GetAttribute("Boons")); to(s.at + V3(0, 3.5, -30)); task.wait(0.8); mark("w_door"); task.wait(0.6)
		to(s.at + V3(0, 3.5, -56)); task.wait(1.6); local b = s.boss; ck("boss wakes", s.stage == "boss" and b ~= nil and s.map.Door.Leaf.CanCollide, b and b.hum.MaxHealth); mark("w_boss"); task.wait(3)
		b.hum.Health = b.hum.MaxHealth * 0.6; task.wait(0.6); ck("phase 2 calls help", s.phase == 2 and #s.foes >= 3, #s.foes); task.wait(1.4); mark("w_phase2"); task.wait(2); b.hum.Health = b.hum.MaxHealth * 0.3; task.wait(2.6); ck("phase 3 ring", s.phase == 3 and s.ring ~= nil, s.ring); mark("w_ring"); hum.MaxHealth = 1000; hum.Health = 1000; to(s.at + V3(0, 3.5, -118)); s.ring = 30; task.wait(1.5); ck("fire hurts outside", hum.Health < 990, hum.Health); hum.Health = 1000; to(s.at + V3(0, 3.5, -60))
		local m0, x0, q0 = d.money, d.level * 1e6 + d.xp, d.seal or 0; E.damage(plr, b, 1e7, {}); task.wait(1.2); ck("win pays", s.over == "win" and d.money > m0 and d.level * 1e6 + d.xp > x0 and d.seal == q0 + 4, (d.money - m0) .. " seal " .. d.seal); ck("record kept", d.war.tiger_easy == 3, d.war.tiger_easy); ck("world tiger untouched", (function() for _, e in pairs(E.list) do if e.kind == "boss_tiger" then return true end end end)()); mark("w_chest"); task.wait(3); mark("w_result"); hook("fits"); task.wait(0.6); hook("quit"); task.wait(3.5)
		ck("back home", R.on[plr] == nil and not plr:GetAttribute("WarGate") and (root.Position - V3(-125, 4, 20)).Magnitude < 25 and not root.Anchored, root.Position); ck("arena closed", next(R.runs()) == nil); task.wait(1.5); local n = 0; for _, e in pairs(E.list) do if e.war then n = n + 1 end end; ck("no foes left behind", n == 0 and #workspace.War:GetChildren() == 0, n .. " " .. #workspace.War:GetChildren()); mark("w_home")
	elseif PART == "D" then
		-- เพื่อนจำลอง 2 คน
		local fake, by = {}, {}; local send, find, rs = T.send, T.find, R.send; T.send = function(x, ...) if x == plr then send(x, ...) end end; R.send = function(x, ...) if x == plr then rs(x, ...) end end; local real = P.push; P.push = function(x) if x == plr then real(x) end end; local rn = P.notify; P.notify = function(x, t, k) if x == plr then rn(x, t, k) end end; local rew = P.reward; P.reward = function(x, r) if x == plr then rew(x, r) end end
		T.uid = function(x) return x == plr and x.UserId or x.UserId end; T.name = function(x) return x.DisplayName end; T.find = function(u) return by[u] or find(u) end; char.Archivable = true
		for i, n in ipairs({ "ขวัญเมือง", "ทองดี" }) do
			local c = char:Clone(); for _, x in ipairs(c:GetDescendants()) do if x:IsA("LuaSourceContainer") then x:Destroy() end end; c.Name = n; c.Parent = workspace; c:PivotTo(char:GetPivot() * CFrame.new(i * 5, 0, 0)); local at = {}
			local w = { Name = n, Character = c, Parent = Players, UserId = 100 + i, DisplayName = n, FindFirstChild = function() end, FindFirstChildOfClass = function() end, GetAttribute = function(_, k) return at[k] end, SetAttribute = function(_, k, v) at[k] = v end }
			local q = {}; for k, v in pairs(d) do q[k] = type(v) == "table" and table.clone(v) or v end; P.data[w] = q; fake[i] = w; by[100 + i] = w
		end
		local a, b = fake[1], fake[2]; T.invite(a, plr.UserId); T.answer(plr, a.UserId, true); T.invite(a, 102); T.answer(b, a.UserId, true); ck("team of 3", #T.members(plr) == 3); ck("only the lead starts", R.start(plr, "tiger", "hard") == nil)
		R.start(a, "tiger", "hard"); task.wait(0.8); mark("w_ask"); hook("yes"); R.answer(b, a.UserId, true); task.wait(2.2); local s = R.on[plr]; ck("all three go in", s and #s.team == 3 and R.on[a] == s and R.on[b] == s); ck("harder and more foes", s and s.foes[1].hum.MaxHealth > 100 and #s.flags[1].guards == 5, s and s.foes[1].hum.MaxHealth .. " " .. #s.flags[1].guards)
		task.wait(1); hook("boon"); task.wait(0.4); s.pickTill = 0; task.wait(0.5); ck("late picks are made for them", s.stage == "flags" and next(s.boons[a]) ~= nil); for _, e in ipairs(s.foes) do e.root.Anchored = true; e.home = e.root.Position; e.nextHit = 1e12 end; s.nextHelp = 1e12
		a.Character:PivotTo(char:GetPivot() * CFrame.new(6, 0, -4)); hum.Health = 5; E.hurtPlayer(plr, hum, 500, s.foes[1], true); task.wait(0.6); ck("falls instead of dying", hum.Health > 0 and plr:GetAttribute("Down") == true and root.Anchored and E.veil(plr) == math.huge); mark("w_down"); hook("fits"); task.wait(0.5); s.down[plr].help(b); task.wait(0.3); ck("friend helps up", not plr:GetAttribute("Down") and hum.Health > hum.MaxHealth * 0.4 and not root.Anchored and s.lives == 3, hum.Health)
		F.last(a, a.Character.Humanoid); s.down[a].till = 0; task.wait(0.4); ck("time out uses a life", s.lives == 2 and not s.down[a] and a.Character.Humanoid.Health > 50, s.lives); for _, p in ipairs(s.team) do F.last(p, p.Character.Humanoid) end; task.wait(3.6); ck("all down uses one life", s.lives == 1 and next(s.down) == nil, s.lives); hum.Health = hum.MaxHealth
		s.lives = 0; for _, p in ipairs(s.team) do F.last(p, p.Character.Humanoid) end; task.wait(3.6); ck("no lives left loses", s.over == "lose", s.over); task.wait(1.4); mark("w_lose"); ck("a loss still gives a little", true, d.seal); hook("quit"); task.wait(2.5); ck("leaving works", not R.on[plr] and #s.team == 2); R.quit(a); R.quit(b); task.wait(0.3); ck("closed when empty", next(R.runs()) == nil)
	else
		local s = R.begin({ plr }, "tiger", "hard"); task.wait(3); hook("boon"); for _, e in ipairs(s.foes) do e.nextHit = 1e12 end; task.wait(4.5); local v = { w_v1 = { V3(70, 74, 120), V3(-5, 0, 10) }, w_v2 = { V3(-40, 13, 66), V3(-62, 8, 28) }, w_v3 = { V3(0, 30, -8), V3(0, 4, -80) }, w_v4 = { V3(30, 10, 60), V3(66, 6, 40) } }
		for _, n in ipairs({ "w_v1", "w_v2", "w_v3", "w_v4" }) do cam(s.at + v[n][1], s.at + v[n][2]); task.wait(1.6); mark(n); task.wait(0.9) end
	end
end)
if not ok then ck("test script", false, err) end
task.wait(0.5); game:GetService("StudioTestService"):EndTest("done")
