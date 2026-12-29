-- ตรวจปาร์ตี้ด้วยเพื่อนจำลอง 4 คน (Studio เปิดได้ทีละเครื่อง)  R = กติกา  U = หน้าจอ
local S, RS, Players = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function mark(n, ahead) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750 + math.floor((ahead or 0) * 1000))) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(1)
	char = plr.Character; local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	local P, E, T = require(S.Profiles), require(S.Enemies), require(S.Party)
	-- เพื่อนจำลอง: มีตัว มีข้อมูล แต่ไม่มีเครื่องเล่น
	local fake, box, by = {}, {}, {}; local send, find = T.send, T.find; local real = P.push; P.push = function(x) if x == plr then real(x) end end; local rn = P.notify; P.notify = function(x, t, k) if x == plr then rn(x, t, k) else table.insert(box, x.Name .. ": " .. t) end end; local rew = P.reward
	T.send = function(x, k, ...) if x == plr then send(x, k, ...) else table.insert(box, x.Name .. ": " .. k .. " " .. tostring((...))) end end
	T.uid = function(x) return x == plr and x.UserId or x:GetAttribute("Uid") end; T.name = function(x) return x == plr and x.DisplayName or x.Name end; T.find = function(u) return by[u] or find(u) end
	P.reward = function(x, r) if x == plr then rew(x, r) else local d = P.data[x]; d.money = d.money + (r.money or 0); d.xp = d.xp + (r.xp or 0) end end
	for i, n in ipairs({ "ขวัญเมือง", "ทองดี", "บุญมา", "แก้วตา" }) do
		local f = Instance.new("Model"); f.Name = n; f:SetAttribute("Uid", 100 + i); by[100 + i] = f; local d = {}; for k, v in pairs(P.get(plr)) do d[k] = type(v) == "table" and table.clone(v) or v end; d.level, d.money, d.xp, d.active, d.done = i * 3, 0, 0, { ghosts = 0 }, {}; P.data[f] = d
		char.Archivable = true; local c = char:Clone(); for _, x in ipairs(c:GetDescendants()) do if x:IsA("LuaSourceContainer") then x:Destroy() end end; c.Name = n; c.Parent = workspace; c:PivotTo(char:GetPivot() * CFrame.new(i * 5 - 12, 0, -10)); c.HumanoidRootPart.Anchored = true; fake[i] = setmetatable({}, {}); fake[i] = f; f:SetAttribute("Has", true); by[f] = c
	end
	-- plr.Character ของตัวจำลอง: Model ไม่มีคุณสมบัตินี้ จึงห่อด้วยตารางแทน
	for i, f in ipairs(fake) do
		local d, c = P.data[f], by[f]; P.data[f] = nil; local at = {}
		local w = { Name = f.Name, Character = c, Parent = Players, UserId = 100 + i, DisplayName = f.Name, FindFirstChild = function() return nil end, GetAttribute = function(_, k) return k == "Uid" and 100 + i or at[k] end, SetAttribute = function(_, k, v) at[k] = v end }
		fake[i] = w; by[100 + i] = w; P.data[w] = d
	end
	local a, b, c, d = table.unpack(fake); local me = plr.UserId
	if PART == "R" then
		ck("alone", #T.members(plr) == 1 and T.lead(plr) == plr); ck("cannot invite self", not T.invite(plr, me)); ck("bad input", not T.invite(plr, "x") and not T.invite(plr, 9999) and not T.answer(a, me, true) and not T.leave(plr) and not T.kick(plr, 101))
		ck("invite", T.invite(plr, 101)); ck("no double invite", not T.invite(plr, 101)); ck("refuse", not T.answer(a, me, false) and #T.members(plr) == 1)
		T.invite(plr, 101); ck("join", T.answer(a, me, true) and T.same(a, plr) and T.lead(a) == plr); ck("only lead invites", not T.invite(a, 102)); T.invite(plr, 102); T.answer(b, me, true); T.invite(plr, 103); T.answer(c, me, true); ck("four", #T.members(plr) == 4); ck("full", not T.invite(plr, 104))
		ck("not lead cannot kick", not T.kick(a, 102)); ck("lead kicks", T.kick(plr, 103) and #T.members(plr) == 3 and not T.same(c, plr))
		-- แบ่งผลงาน
		for _, m in ipairs({ a, b, c }) do m.Character:PivotTo(root.CFrame * CFrame.new(6, 0, 6)) end; b.Character:PivotTo(root.CFrame * CFrame.new(400, 0, 0))
		local my = P.get(plr); my.active.ghosts = 0; local m0 = my.money; local e = E.spawn("tani", root.Position.X + 14, root.Position.Z, 0, nil, nil, "x4"); E.damage(plr, e, 1e4, {}); task.wait(0.4)
		ck("hitter gets full", my.money - m0 == e.data.money, my.money - m0); ck("near mate shares", P.data[a].money == math.floor(e.data.money * 0.6) and P.data[a].active.ghosts == 1, P.data[a].money .. " " .. tostring(P.data[a].active.ghosts)); ck("far mate gets nothing", P.data[b].money == 0 and P.data[b].active.ghosts == 0); ck("outsider gets nothing", P.data[c].money == 0)
		-- หัวหน้าออก, หลุดแล้วกลับ
		T.leave(plr); ck("lead passes on", #T.members(a) == 2 and T.lead(a) == a and #T.members(plr) == 1); T.left(b); ck("dropped mate keeps place", #T.members(a) == 1); ck("comes back", T.back(b) and T.same(a, b)); ck("not twice", not T.back(b)); T.leave(b); ck("last one is free", #T.members(a) == 1 and T.invite(plr, 101) and T.answer(a, me, true))
		T.BACK = 1; T.left(a); task.wait(2.6); ck("place is given up in time", not T.back(a) and not plr:GetAttribute("Party"), plr:GetAttribute("Party"))
		T.WAIT = 1; T.invite(plr, 102); task.wait(1.3); ck("invite runs out", not T.answer(b, me, true))
	else
		game:GetService("Lighting").ClockTime = 14; T.WAIT = 30; T.invite(a, me); task.wait(1); mark("p_ask", 0); task.wait(1); workspace:SetAttribute("PtTest", "yes"); task.wait(1); ck("button joins", T.same(plr, a)); T.invite(a, 102); T.answer(b, a.UserId, true); T.invite(a, 103); T.answer(c, a.UserId, true)
		a.Character.Humanoid.Health = 60; b.Character.Humanoid.Health = 0; c.Character:PivotTo(root.CFrame * CFrame.new(90, 0, -40)); task.wait(1.5); mark("p_bars", 0); task.wait(1); workspace:SetAttribute("PtTest", "open"); task.wait(1); mark("p_window", 0); task.wait(1); workspace:SetAttribute("PtTest", "leave"); task.wait(1); ck("button leaves", not T.same(plr, a)); mark("p_alone", 0); task.wait(1); workspace:SetAttribute("PtTest", "close"); task.wait(1); mark("p_done", 0); task.wait(0.8)
	end
end)
if not ok then ck("test script", false, err) end
task.wait(0.5); game:GetService("StudioTestService"):EndTest("done")
