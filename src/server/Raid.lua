-- โจรบุกบ้านสีทา (เควสแรก): ลูกน้องมาก่อนสองชุด หมดแล้วโจรเขาควายจึงออกมา   ปราบได้ = เควสครบ
-- ผู้เล่นใหม่เกิดที่บ้านสีทา (d.home = "sita") จนกว่าจะเดินไปถึงกรุง   ล้มในศึกนี้ไม่ตาย ชาวบ้านพยุงขึ้นมาสู้ต่อ
local RS, Players = game:GetService("ReplicatedStorage"), game:GetService("Players")
local G, Map = require(RS.Shared.GameData), require(RS.Shared.MapData)
local P, Q, E, F = require(script.Parent.Profiles), require(script.Parent.Quests), require(script.Parent.Enemies), require(script.Parent.Fight)
local M, C = require(script.Parent.Mounts), require(script.Parent.Cannons)
require(script.Parent.Yantra); require(script.Parent.WarGate); require(script.Parent.Duel) -- ให้ครอบ F.last ก่อน แล้วจึงครอบต่อ
local V3, CF, rng = Vector3.new, CFrame.new, Random.new()
local S, ID = Map.sita, "sita_raid"
local R = { foes = {}, on = false }
R.WAVES = { 3, 4 } -- ลูกน้องชุดละกี่คน (คนช่วยเพิ่มหนึ่ง โจรเพิ่มหนึ่ง)
R.CAP, R.REST, R.EMPTY = 8, 2.5, 25 -- โจรพร้อมกันมากสุด, พักระหว่างชุด, ไม่มีใครอยู่กี่วินาทีแล้วเลิก
R.SCENE = { ["in"] = 3.6, boss = 4.4, win = 2.8 } -- ความยาวคัตซีน (วินาที)
local function flat(v) return V3(v.X, 0, v.Z) end
local function at(p, y) return V3(p[1], y or 0, p[2]) end
local CENTER, HALL, INN, OUT, RING = at(S.center), at(S.hall), at(S.inn), at(S.out), at(S.ring, 4.5)

local function live(plr)
	local c = plr.Character; local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid")
	if r and h and h.Health > 0 then return c, r, h end
end
local function near(plr)
	for _, k in ipairs({ "Dressing", "Intro", "WarGate", "Duel", "Trial", "Ritual" }) do if plr:GetAttribute(k) then return false end end
	local _, r = live(plr); return r ~= nil and flat(r.Position - CENTER).Magnitude < S.range
end
local function holder(plr) local d = P.get(plr); return d ~= nil and d.active[ID] ~= nil and d.active[ID] < G.questById[ID].count end
function R.team() local t = {}; for _, plr in ipairs(Players:GetPlayers()) do if holder(plr) and near(plr) then table.insert(t, plr) end end; return t end
local function tell(...) for _, plr in ipairs(R.team()) do RS.Event:FireClient(plr, ...) end end
local function scene(name, ...) for _, plr in ipairs(R.team()) do F.guardTime(plr, R.SCENE[name] + 0.6); RS.Event:FireClient(plr, "raid", name, R.SCENE[name], ...) end end
local function left() local n = 0; for _, e in ipairs(R.foes) do if e.hum.Health > 0 and e.model.Parent then n = n + 1 end end; return n end
-- บอกเครื่องผู้เล่น: ชุดที่;ชุดทั้งหมด;เหลือกี่คน  หรือ boss
local function show(wave) workspace:SetAttribute("SitaRaid", wave and (wave == "boss" and "boss" or wave .. ";" .. #R.WAVES .. ";" .. left()) or nil) end

---------------- เกิดที่บ้านสีทา ----------------
-- ตอนกด Play ใน Studio เริ่มที่บ้านสีทาจนกว่าจะผ่านเควสแรก แม้มีข้อมูลเก่าอยู่แล้ว (เกมที่เผยแพร่ไม่มีผล)
local function newbie(d) return not workspace:GetAttribute("NoSita") and (d.home == "sita" or game:GetService("RunService"):IsStudio() and not d.done[ID]) end
R.newbie, R.near = newbie, near
local placed = {} -- วางตัวที่หมู่บ้านแล้วเมื่อไร
function R.place(plr, char)
	placed[plr] = nil; local d = P.get(plr); if not d or not newbie(d) then return end
	while plr.Character == char and not char:IsDescendantOf(workspace) do task.wait() end
	task.wait(0.15) -- รอให้เกมวางตัวที่จุดเกิดเดิมให้เสร็จก่อน
	local root = char:FindFirstChild("HumanoidRootPart"); if plr.Character ~= char or not root then return end
	local to = RING + V3(rng:NextNumber(-3, 3), 0, rng:NextNumber(-3, 3))
	root.Anchored = true; root.AssemblyLinearVelocity = Vector3.zero; char:PivotTo(CFrame.lookAt(to, at(S.look, to.Y))); placed[plr] = os.clock()
	task.spawn(function() pcall(plr.RequestStreamAroundAsync, plr, to, 4) end)
	task.delay(1.2, function() if root.Parent and not plr:GetAttribute("Dressing") and not plr:GetAttribute("Intro") then root.Anchored = false end end)
end

---------------- โจร ----------------
-- เดินไปยังจุดที่สั่ง ไม่สนใจคนไกลจนกว่าจะถึง (Enemies เรียกให้)
local function march(e, now)
	e.home = e.root.Position
	if flat(e.spot - e.root.Position).Magnitude < 6 or now > e.till then e.march = nil else e.hum:MoveTo(e.spot) end
end
local function go(e, to, t) e.spot, e.till, e.march = to, os.clock() + (t or 12), march end
local function foe(kind, want)
	local e = E.spawn(kind, OUT.X, OUT.Z, kind == "boss_buffalo" and 1 or 7, nil, nil, want)
	e.war, e.raid = "raid", true; e.model:SetAttribute("Raid", true); table.insert(R.foes, e); return e
end
local function put(e, to) e.root.AssemblyLinearVelocity = Vector3.zero; e.root.CFrame = CF(to.X, E.groundAt(to.X, to.Z) + e.stand + 0.5, to.Z) end
-- ทุกวินาที: หลงออกนอกหมู่บ้านให้กลับมา ไม่มีคนใกล้ให้เดินไปหา จะได้ไม่ต้องตามหาตัวสุดท้าย
local function tend(team)
	for _, e in ipairs(R.foes) do
		if e.hum.Health > 0 and e.model.Parent and not e.data.boss then
			local p = e.root.Position; local best, bd
			for _, plr in ipairs(team) do local _, r = live(plr); local d = r and (r.Position - p).Magnitude; if d and (not bd or d < bd) then best, bd = r, d end end
			if flat(p - CENTER).Magnitude > S.range + 45 or p.Y < -12 then put(e, INN); e.home = INN
			elseif e.march and os.clock() > e.till then put(e, HALL); e.march = nil; e.home = HALL
			elseif e.hunt and e.march and bd and bd < 30 then e.march, e.hunt = nil, nil
			elseif not e.march and bd and bd > 46 then e.hunt = true; go(e, best.Position, 15) end
		end
	end
end
local function clear() for _, e in ipairs(R.foes) do if E.list[e.model] then E.list[e.model] = nil; e.model:Destroy() end end; R.foes = {}; show(nil) end

---------------- ลำดับการบุก ----------------
-- รอจน done() จริง คืน false ถ้าไม่มีใครอยู่สู้แล้ว
local function wait_(wave, done)
	local gone, tick = 0, 0
	while not done() do
		task.wait(0.25); tick = tick + 1
		if tick % 4 == 0 then
			local team = R.team(); gone = #team == 0 and gone + 1 or 0
			if gone >= R.EMPTY then return false end
			tend(team); show(wave)
		end
	end
	return true
end
function R.fight()
	R.on = true; R.foes = {}
	for w, n in ipairs(R.WAVES) do
		n = math.min(R.CAP, n + math.max(0, #R.team() - 1))
		for i = 1, n do local e = foe("sita_bandit", i % 3 == 0 and "sb2" or "sb1"); go(e, HALL + V3(rng:NextNumber(-7, 7), 0, rng:NextNumber(-7, 7))) end
		show(w)
		if w == 1 then scene("in", at(S.gate), INN); task.delay(R.SCENE["in"], tell, "war", "say", "โจรบุกบ้านสีทา", "ปราบลูกน้องโจร", "ตีให้หมดทุกคน", "bad") else tell("war", "say", nil, "โจรมาอีกชุดแล้ว!", nil, "bad") end
		if not wait_(w, function() return left() == 0 end) then return false end
		task.wait(R.REST)
	end
	if #R.team() == 0 and not wait_("boss", function() return #R.team() > 0 end) then return false end
	local boss
	local function enter()
		local n = math.max(1, #R.team()); boss = foe("boss_buffalo"); local hp = math.floor(boss.hum.MaxHealth * (0.6 + 0.4 * n)); boss.hum.MaxHealth, boss.hum.Health = hp, hp
		boss.busy = os.clock() + R.SCENE.boss + 0.4; boss.home = HALL; boss.hum:MoveTo(INN); return boss
	end
	enter(); show("boss"); scene("boss", at(S.gate), INN, boss.model)
	task.delay(2.4, function() if boss.hum.Health > 0 and boss.model.Parent then E.act(boss, "slam", 0.9, 1.4, function() RS.Event:FireAllClients("quake", boss.root.Position - V3(0, boss.stand, 0), 10) end) end end)
	local done = wait_("boss", function()
		if boss.hum.Health > 0 and not boss.model.Parent then enter(); go(boss, INN, 1) end -- ตกแมพ: กลับมาใหม่ที่ประตู
		return boss.hum.Health <= 0
	end)
	if not done then return false end
	local team = R.team(); scene("win", boss.root.Position); show(nil); task.wait(R.SCENE.win) -- จบฉากก่อนค่อยขึ้นป้ายเควส
	for _, plr in ipairs(team) do local _, _, h = live(plr); if h then h.Health = h.MaxHealth end; Q.progress(plr, "raid", "sita") end
	return true
end

---------------- ล้มแล้วลุกได้ ----------------
local last = F.last
function F.last(plr, hum)
	if last(plr, hum) then return true end
	if not (R.on and holder(plr) and near(plr)) then return end
	local c = live(plr); if not c then return end
	hum.Health = hum.MaxHealth; F.guardTime(plr, 3); M.dismount(plr); C.release(plr)
	RS.Event:FireClient(plr, "war", "veil", 0.4); c:PivotTo(CFrame.lookAt(RING, at(S.look, RING.Y)))
	P.notify(plr, "ชาวบ้านช่วยพยุงขึ้นมา สู้ต่อได้เลย!", "good"); return true
end

---------------- วนดูผู้เล่น ----------------
local stay, given = {}, {}
local CITY = V3(Map.spawn[1], 0, Map.spawn[2]) -- กลางเมือง
local function look(plr)
	local d = P.get(plr); local _, r = live(plr); if not (d and r) then return end
	if d.home and flat(r.Position - CITY).Magnitude < 450 and not plr:GetAttribute("Dressing") and os.clock() - (placed[plr] or math.huge) > 5 then d.home = nil end -- ถึงกรุงแล้ว ต่อไปเกิดที่เมือง
	stay[plr] = d.look and near(plr) and (stay[plr] or 0) + 1 or 0
	-- ผู้เล่นใหม่ไม่ต้องไปรับเควสเอง โจรมาถึงก่อน
	if newbie(d) and stay[plr] >= 5 and not given[plr] and not d.done[ID] and d.active[ID] == nil then
		given[plr] = true; d.active[ID] = 0; RS.Event:FireClient(plr, "quest", "new", ID); P.push(plr)
	end
end
function R.start()
	Players.PlayerRemoving:Connect(function(plr) stay[plr], given[plr], placed[plr] = nil, nil, nil end)
	task.spawn(function() while true do task.wait(1); for _, plr in ipairs(Players:GetPlayers()) do look(plr) end end end)
	task.spawn(function()
		while true do
			task.wait(1)
			if #R.team() > 0 then
				task.wait(2.5) -- ให้อ่านป้ายเควสก่อน
				if #R.team() > 0 then
					local ok, won = pcall(R.fight); if not ok then warn("โจรบุกบ้านสีทา: " .. tostring(won)) end
					R.on = false
					if ok and won then show(nil); R.foes = {}; task.wait(6) else clear(); task.wait(ok and 1 or 10) end
				end
			end
		end
	end)
end
return R
