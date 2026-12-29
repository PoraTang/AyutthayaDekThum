-- ตรวจการดวล  R = กติกา  U = หน้าจอและตีจริง   คู่ดวลเป็นผู้เล่นจำลอง
local S, RS, Players = script.Parent, game:GetService("ReplicatedStorage"), game:GetService("Players")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)); task.wait(1) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait(); local char = plr.Character or plr.CharacterAdded:Wait(); task.wait(5); require(S.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(1)
	char = plr.Character; local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid"); game:GetService("Lighting").ClockTime = 14
	local P, E, F, D, T, G, Sk, M, R = require(S.Profiles), require(S.Enemies), require(S.Fight), require(S.Duel), require(S.Party), require(RS.Shared.GameData), require(S.Skills), require(S.Mounts), require(S.WarGate); local V3 = Vector3.new
	local d = P.get(plr); d.level = 4; P.applyLevel(plr, true); P.push(plr)
	char.Archivable = true; local c = char:Clone(); for _, x in ipairs(c:GetDescendants()) do if x:IsA("LuaSourceContainer") then x:Destroy() end end; c.Name = "Rival"; c.Parent = workspace
	local at, box = {}, {}; local foe = { Name = "Rival", DisplayName = "RivalTest", UserId = 101, Parent = Players, Character = c, GetAttribute = function(_, k) return at[k] end, SetAttribute = function(_, k, v) at[k] = v end, IsA = function() return true end }
	local q = {}; for k, v in pairs(d) do q[k] = type(v) == "table" and table.clone(v) or v end; q.level = 20; P.data[foe] = q
	local send, find = T.send, T.find; T.send = function(x, ...) if x == foe then table.insert(box, { ... }) else send(x, ...) end end; T.find = function(u) return u == 101 and foe or find(u) end
	local real = P.push; P.push = function(x) if x ~= foe then real(x) end end; local hp = E.hurtPlayer; E.hurtPlayer = function(x, ...) if x == foe then pcall(hp, x, ...) else return hp(x, ...) end end
	local fh, fr = c.Humanoid, c.HumanoidRootPart; local function face(n) root.Anchored = false; char:PivotTo(CFrame.new(20, root.Position.Y, 250)); fr.Anchored = true; c:PivotTo(CFrame.new(20, root.Position.Y, 250 - n)); task.wait(0.4) end
	local function heal() fh.Health, hum.Health = fh.MaxHealth, hum.MaxHealth end; local me = plr.UserId
	local function start() T.WAIT = 30; D.ask(plr, 101); return D.answer(foe, me, true) end
	face(5)
	if PART == "R" then
		ck("bad asks", D.ask(plr, 5) == nil and D.ask(plr, me) == nil and D.ask(plr, "x") == nil); face(200); ck("too far", not D.ask(plr, 101)); face(5)
		ck("ask", D.ask(plr, 101) == true); ck("not twice", not D.ask(plr, 101)); D.answer(foe, me, false); ck("refused", not D.on[plr]); ck("answer once", not D.answer(foe, me, true))
		local w = G.weapons; ck("nobody hits before a duel", #E.within(root.Position, V3(0, 0, -1), 20, 360, plr) == 0)
		local s = start(); ck("both accept starts it", s ~= nil and D.on[plr] == s and D.on[foe] == s and plr:GetAttribute("Duel") == 101); local ea, eb = s.body[foe], s.body[plr]
		ck("no hits while counting", (function() E.damage(plr, ea, 50, {}); return fh.Health == fh.MaxHealth end)()); ck("cannot ask while in a duel", not D.ask(plr, 101)); ck("no war", R.start(plr, "tiger", "easy") == nil); task.wait(3.3); ck("starts", s.go == true)
		ck("sees the rival only", #E.within(root.Position, V3(0, 0, -1), 20, 360, plr) == 1 and #E.within(root.Position, V3(0, 0, -1), 20, 360, {}) == 0); ck("mobs cannot see them", E.veil(plr) == math.huge)
		E.hurtPlayer(plr, hum, 50, { root = fr, data = {} }); ck("mobs cannot hurt them", hum.Health == hum.MaxHealth); E.damage({}, ea, 500, {}); ck("others cannot hurt them", fh.Health == fh.MaxHealth)
		local l = {}; for _, id in ipairs({ "machete", "glaive", "twin", "matchlock" }) do local n = D.beat(w[id]); table.insert(l, id .. " " .. math.floor(n * 100) / 100) end; print("INFO beat " .. table.concat(l, ", "))
		E.attack(plr); task.wait(0.8); local lost = 1 - fh.Health / fh.MaxHealth; ck("a punch takes a small part, level does not matter", lost > 0.01 and lost < 0.12, lost); heal()
		ck("stays in list after ticks", E.list[c] == ea and c.Parent ~= nil); E.stagger(ea, 1); ck("stagger is safe", true)
		local n = 0; while not s.over and n < 80 do n = n + 1; E.damage(plr, ea, F.power(plr, G.fist), {}); task.wait(0.02) end; ck("win when rival has no health", s.over and D.on[plr] == nil and D.on[foe] == nil, n); ck("nobody dies", fh.Health >= 1 and hum.Health > 0, fh.Health); task.wait(2); ck("healed after", fh.Health == fh.MaxHealth and hum.Health == hum.MaxHealth); ck("ring gone", #workspace.Duels:GetChildren() == 0); ck("list is clean", E.list[c] == nil and E.list[char] == nil); ck("counted", (d.count.duelwin or 0) == 1 and d.count.duellose == nil, d.count.duelwin)
		E.damage(plr, ea, 900, {}); ck("no hits after the end", fh.Health == fh.MaxHealth)
		s = start(); task.wait(3.3); eb = s.body[plr]; for _ = 1, 90 do if s.over then break end; E.damage(foe, eb, F.power(foe, G.fist), {}); task.wait(0.02) end; ck("lose", s.over and (d.count.duellose or 0) == 1 and hum.Health > 0, hum.Health); task.wait(3)
		D.OUT = 1; s = start(); task.wait(3.3); char:PivotTo(CFrame.new(20, root.Position.Y, 250 + 60)); task.wait(2); ck("out of the ring loses", s.over and d.count.duellose == 2); task.wait(1.6); face(5)
		D.LONG = 1; s = start(); task.wait(4.8); ck("time out is a draw", s.over and d.count.duellose == 2 and d.count.duelwin == 1); task.wait(1.6); D.LONG = 120
		s = start(); task.wait(3.2); foe.Parent = nil; task.wait(0.5); ck("rival leaves", s.over and d.count.duelwin == 2); foe.Parent = Players; task.wait(1.6)
		s = start(); task.wait(3.2); char:BreakJoints(); hum.Health = 0; task.wait(0.6); ck("real death ends it", s.over, d.count.duellose); D.ASK = 1; task.wait(5)
	else
		face(-5); workspace:SetAttribute("PtTest", "open"); task.wait(1.2); mark("d_page"); workspace:SetAttribute("PtTest", "close"); task.wait(0.8)
		D.ask(foe, me); task.wait(1); mark("d_ask"); workspace:SetAttribute("PtTest", "yes"); task.wait(0.6); local s = D.on[plr]; ck("button accepts the duel", s ~= nil); task.wait(0.8); mark("d_count"); task.wait(1.6)
		require(S.Weapons).giveAll(plr); local h0 = fh.Health; for i = 1, 3 do workspace:SetAttribute("CombatTest", "hit" .. i); task.wait(0.5) end; task.wait(0.5); ck("real click hits the rival", fh.Health < h0, h0 - fh.Health); fh.Health = fh.MaxHealth * 0.55; hum.Health = hum.MaxHealth * 0.8; workspace:SetAttribute("CombatTest", "hit7"); task.wait(0.3); mark("d_fight")
		local p = root.Position; workspace:SetAttribute("Cam", ("%f,%f,%f,%f,%f,%f"):format(p.X + 40, p.Y + 34, p.Z + 34, p.X, p.Y, p.Z - 4)); task.wait(1.2); mark("d_ring"); workspace:SetAttribute("Cam", nil); char:PivotTo(CFrame.new(20, p.Y, 250 + 36)); task.wait(0.6); mark("d_out"); char:PivotTo(CFrame.new(20, p.Y, 250)); task.wait(0.5)
		while not s.over do E.damage(plr, s.body[foe], 60, {}); task.wait(0.05) end; task.wait(0.9); mark("d_win")
	end
end)
if not ok then print("FAIL script " .. tostring(err)) end
task.wait(0.3); game:GetService("StudioTestService"):EndTest(true)
