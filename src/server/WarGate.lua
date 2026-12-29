-- ประตูศึก: รวมทีม 1-4 คน เข้าสนามส่วนตัว เผาธง เลือกพร สู้บอส 3 ช่วง แล้วรับรางวัล (ตัวเลขอยู่ที่ Shared/War.lua)
local RS, Players, CS, Storage = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("CollectionService"), game:GetService("ServerStorage")
local G, K, X = require(RS.Shared.GameData), require(RS.Shared.Classes), require(RS.Shared.War)
local P, E, F, S = require(script.Parent.Profiles), require(script.Parent.Enemies), require(script.Parent.Fight), require(script.Parent.Skills)
local M, C, W, T = require(script.Parent.Mounts), require(script.Parent.Cannons), require(script.Parent.Weapons), require(script.Parent.Party)
require(script.Parent.Yantra); require(script.Parent.Arts) -- ให้ครอบฟังก์ชันของ F กับ E ก่อน แล้วจึงครอบต่อ
local R = { on = {}, FAR = Vector3.new(6200, 0, 0), GAP = 700, pick = {} } -- R.on[plr] = ศึกที่อยู่
local V3, CF, rng = Vector3.new, CFrame.new, Random.new()
local folder = Instance.new("Folder"); folder.Name = "War"; folder.Parent = workspace
local slots, asks, gone = {}, {}, {}
local function flat(v) return V3(v.X, 0, v.Z) end
function R.send(plr, ...) RS.Event:FireClient(plr, "war", ...) end
local function live(plr) local c = plr.Character; local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid"); if r and h and h.Health > 0 then return c, r, h end end
local function all(s, ...) for _, p in ipairs(s.team) do R.send(p, ...) end end
local function say(s, top, text, sub, tone) all(s, "say", top, text, sub, tone) end

---------------- อาชีพและอาวุธในศึก ----------------
local class = P.class
function P.class(plr) return plr:GetAttribute("WarGate") and plr:GetAttribute("WarClass") or class(plr) end
local function lend(plr, id) -- ถ้าไม่มีอาวุธของสายนี้ ให้ยืม แล้วหยิบมาถือ
	local bag, char = plr:FindFirstChildOfClass("Backpack"), plr.Character; local arms, best = K.list[id].arms, nil
	for _, box in ipairs({ bag, char }) do for _, t in ipairs(box and box:GetChildren() or {}) do local w = t:GetAttribute("WeaponId"); if w and arms[w] and (not best or G.weapons[w].damage > G.weapons[best:GetAttribute("WeaponId")].damage) then best = t end end end
	if not best and bag then best = W.make(X.LEND[id], 0); best:SetAttribute("Lent", true); best.Parent = bag end
	local h = char and char:FindFirstChildOfClass("Humanoid"); if best and h then h:EquipTool(best) end
end
local function unlend(plr) for _, box in ipairs({ plr:FindFirstChildOfClass("Backpack") or false, plr.Character or false }) do for _, t in ipairs(box and box:GetChildren() or {}) do if t:GetAttribute("Lent") then t:Destroy() end end end end

---------------- วางคน ----------------
local function point(s, name) return s.map:FindFirstChild("At_" .. name).CFrame end
local function put(plr, cf) local c, r = live(plr); if r then r.Anchored = false; r.AssemblyLinearVelocity = Vector3.zero; c:PivotTo(cf); R.send(plr, "look", cf.LookVector) end end
local function camp(s, i) local at = point(s, (s.stage == "flags" or s.stage == "start") and "Start" or "Inner"); if s.stage == "boss" then return CF(s.at + V3((i - 2.5) * 5, 3.5, -58)) end; return CF(at.Position + V3((i - 2.5) * 5, 0.5, 0)) end -- จุดเริ่ม หน้าตรงไปทางบอส (-Z)
function R.home(plr) local g = CS:GetTagged("WarGate")[1]; local a = g and g:FindFirstChild("Enter", true); return a and a.CFrame * CF(rng:NextNumber(-4, 4), 0.4, -11) or CF(-125, 4, 22) end
local function heal(plr, k) local _, _, h = live(plr); if h then h.Health = math.max(h.Health, h.MaxHealth * (k or 1)) end end
-- วางทันทีครั้งเดียวไม่พอถ้าเครื่องผู้เล่นยังโหลดสนามไม่เสร็จ จึงตรึงไว้ก่อนแล้วค่อยปล่อย
local function carry(plr, cf, map)
	if map and map.ModelStreamingMode == Enum.ModelStreamingMode.PersistentPerPlayer then pcall(map.AddPersistentPlayer, map, plr) end
	M.dismount(plr); C.release(plr)
	local _, r, h = live(plr); if not r then return end
	if h.SeatPart then h.Sit = false; task.wait(0.15) end
	put(plr, cf); r.Anchored = true; R.send(plr, "veil", 1.4)
	task.spawn(function() pcall(plr.RequestStreamAroundAsync, plr, cf.Position, 4) end)
	task.delay(1.2, function() if r.Parent and not plr:GetAttribute("Down") then r.Anchored = false end end)
end
local function arm(s, plr)
	plr:SetAttribute("WarClass", R.class(plr)); plr:SetAttribute("WarGate", true); R.on[plr] = s
	carry(plr, camp(s, table.find(s.team, plr) or 1), s.map); heal(plr); S.reset(plr); P.push(plr)
	task.delay(1.4, function() if R.on[plr] == s then lend(plr, R.class(plr)) end end)
end
function R.class(plr) return R.pick[plr] or class(plr) or "tank" end
local function free(plr, home)
	R.on[plr] = nil; for _, a in ipairs({ "WarGate", "WarClass", "Down", "Boons" }) do plr:SetAttribute(a, nil) end
	unlend(plr); R.send(plr, "off"); if home and live(plr) then carry(plr, R.home(plr)); heal(plr); S.reset(plr) end; P.push(plr)
end

---------------- ศัตรูในศึก ----------------
local function foe(s, kind, at, radius, want, o)
	o = o or {}; local e = E.spawn(kind, at.X, at.Z, radius, at.Y + 6, nil, want); local boss = e.data.boss
	local crowd = X.crowd[math.clamp(#s.team, 1, 4)]
	e.data = table.clone(e.data); e.data.damage = e.data.damage * s.mode.damage; e.war = s; e.data.money, e.data.xp = math.floor(e.data.money * 0.5), math.floor(e.data.xp * 0.5) -- รางวัลหลักอยู่ตอนชนะ
	local hp = math.floor(e.hum.MaxHealth * s.mode.hp * (boss and crowd.boss or crowd.foe)); e.hum.MaxHealth, e.hum.Health = hp, hp
	e.model:SetAttribute("War", true); if o.home then e.home = o.home end; if o.still then e.root.Anchored = true end
	if o.shoot then e.data.shoot = o.shoot; e.model:SetAttribute("Weapon", "foe_bow") end
	table.insert(s.foes, e); return e
end
local function wipe(e) if E.list[e.model] then E.list[e.model] = nil; e.model:Destroy() end end
local function alive(s) local n = 0; for i = #s.foes, 1, -1 do local e = s.foes[i]; if e.hum.Health <= 0 or not e.model.Parent then table.remove(s.foes, i) else n = n + 1 end end; return n end
local function guard(s, i)
	local f = s.flags[i]; f.guards = {}; local n = 3 + s.mode.more + (#s.team > 2 and 1 or 0)
	for k = 1, n do local a = k / n * 6.283; table.insert(f.guards, foe(s, "lao", f.at + V3(math.cos(a) * 9, 3, math.sin(a) * 9), 1, k == 1 and s.mode.lead and "lead" or k % 2 == 0 and "e8" or "e7")) end
end
local function left(f) local n = 0; for _, e in ipairs(f.guards) do if e.hum.Health > 0 and e.model.Parent then n = n + 1 end end; return n end

---------------- ช่วยเพื่อนที่ล้ม ----------------
local function stand(s, plr, hp)
	local d = s.down[plr]; if not d then return end
	s.down[plr] = nil; if d.prompt then d.prompt:Destroy() end; plr:SetAttribute("Down", nil)
	local _, r, h = live(plr); if r then r.CFrame = CF(r.Position + V3(0, 2.4, 0)) * CFrame.Angles(0, d.yaw, 0); r.Anchored = false; h.Health = h.MaxHealth * hp; F.guardTime(plr, 2) end
end
local function fall(s, plr)
	local c, r, h = live(plr); if not r or s.down[plr] then return end
	h.Health = 1; plr:SetAttribute("Down", true); local _, yaw = r.CFrame:ToOrientation(); local d = { till = os.clock() + X.DOWN, yaw = yaw }; s.down[plr] = d; s.fell = s.fell + 1
	r.AssemblyLinearVelocity = Vector3.zero; r.Anchored = true; r.CFrame = CF(r.Position - V3(0, 2.4, 0)) * CFrame.Angles(0, yaw, 0) * CFrame.Angles(math.pi / 2, 0, 0)
	local p = Instance.new("ProximityPrompt"); p.Name, p.ActionText, p.ObjectText, p.HoldDuration, p.MaxActivationDistance, p.RequiresLineOfSight = "Help", "กดค้างช่วยเพื่อน", T.name(plr), X.HELP, 11, false; p.Parent = r; d.prompt = p
	p.PromptButtonHoldBegan:Connect(function(who) local fast = R.has(who, "mate") or R.has(plr, "mate"); d.fast = fast and os.clock() or nil end)
	local function help(who)
		if who == plr or R.on[who] ~= s or s.down[who] or not s.down[plr] then return end
		if R.has(who, "mate") or R.has(plr, "mate") then s.rage[who], s.rage[plr] = os.clock() + 12, os.clock() + 12 end
		stand(s, plr, 0.45); all(s, "say", nil, T.name(who) .. " ช่วย " .. T.name(plr) .. " ลุกขึ้นแล้ว", nil, "good")
	end
	d.help = help; p.Triggered:Connect(help); for _, m in ipairs(s.team) do if R.has(m, "mate") then p.HoldDuration = X.HELP / 3 end end
	say(s, nil, T.name(plr) .. " ล้มแล้ว รีบไปช่วย", nil, "bad"); R.send(plr, "down", X.DOWN)
end
function R.has(plr, id) local s = R.on[plr]; local b = s and s.boons[plr]; return b and b[id] or false end
local function standing(s) local n = 0; for _, p in ipairs(s.team) do if live(p) and not s.down[p] then n = n + 1 end end; return n end
local function useLife(s, who)
	s.lives = s.lives - 1; s.used = s.used + 1
	for i, p in ipairs(s.team) do if who == nil or p == who then if s.down[p] then stand(s, p, 1); put(p, camp(s, i)) end end end
	say(s, nil, "ใช้ชีวิตสำรอง เหลือ " .. s.lives, nil, "bad")
end
-- จุดต่อกับระบบสู้
local last = F.last
function F.last(plr, hum) if last(plr, hum) then return true end; local s = R.on[plr]; if s and not s.over then fall(s, plr); return true end end
local veil = E.veil
function E.veil(plr) if plr:GetAttribute("Down") then return math.huge end; return veil(plr) end
local boost = E.boost
function E.boost(plr, e, n, opt)
	n = boost(plr, e, n, opt); local s = R.on[plr]; if not s then return n end
	if R.has(plr, "brave") then n = math.floor(n * 1.25 + 0.5) end; if os.clock() < (s.rage[plr] or 0) then n = math.floor(n * 1.3 + 0.5) end
	if not (opt and opt.dot) and R.has(plr, "fire") and not e.burning and rng:NextNumber() < 0.3 then task.defer(function() if e.hum.Health > 0 then E.effect(plr, e, "burn", n, select(3, live(plr))) end end) end
	if e.data.boss and R.has(plr, "blood") then local _, _, h = live(plr); if h then h.Health = math.min(h.MaxHealth, h.Health + h.MaxHealth * 0.006) end end
	return n
end
local soak = F.soak
function F.soak(plr, n, e, far) n = soak(plr, n, e, far); return R.has(plr, "skin") and n * 0.75 or n end
function S.quick(plr) return R.has(plr, "quick") and 0.7 or 1 end
local share = E.share
function E.share(e, kind)
	share(e, kind); if not e.war then return end
	for plr in pairs(e.hurt) do
		if R.has(plr, "blood") then local _, _, h = live(plr); if h then h.Health = math.min(h.MaxHealth, h.Health + h.MaxHealth * 0.06) end end
		if R.has(plr, "burst") and e.target == plr and not e.data.boss then local at, n = e.root.Position, e.hum.MaxHealth * 0.45; RS.Event:FireAllClients("quake", at - V3(0, 3, 0), 10); task.delay(0.15, function() for _, o in pairs(E.list) do if o ~= e and o.war == e.war and o.hum.Health > 0 and (o.root.Position - at).Magnitude < 10 + o.size * 2 then E.damage(plr, o, math.floor(n), { dot = true }) end end end) end
	end
end

---------------- พรศึก ----------------
local function offer(s)
	s.offers, s.pickTill = {}, os.clock() + X.PICK
	for _, p in ipairs(s.team) do
		local bag, got = {}, {}; for _, id in ipairs(X.boonOrder) do if not (s.boons[p] or {})[id] and not (X.boons[id].team and #s.team < 2) then table.insert(bag, id) end end
		for _ = 1, 3 do if #bag > 0 then table.insert(got, table.remove(bag, rng:NextInteger(1, #bag))) end end
		s.offers[p] = got; R.send(p, "boons", got, X.PICK)
	end
end
function R.boon(plr, i)
	local s = R.on[plr]; local o = s and s.offers and s.offers[plr]; local id = o and type(i) == "number" and o[i]; if not id then return end
	s.offers[plr] = nil; s.boons[plr] = s.boons[plr] or {}; s.boons[plr][id] = true
	local l = {}; for _, k in ipairs(X.boonOrder) do if s.boons[plr][k] then table.insert(l, k) end end; plr:SetAttribute("Boons", table.concat(l, ",")); R.send(plr, "boons"); return id
end
local function offering(s) if not s.offers then return false end; if os.clock() > s.pickTill then for _, p in ipairs(s.team) do R.boon(p, 1) end; s.offers = {} end; if next(s.offers) then return true end; s.offers = nil; return false end

---------------- ขั้นของศึก ----------------
local function burn(s, i, plr)
	local f = s.flags[i]; if f.done or left(f) > 0 then return end
	f.done = true; f.prompt:Destroy(); s.burnt = s.burnt + 1; local m = f.model
	for _, p in ipairs(m:GetDescendants()) do if p:IsA("BasePart") and p.Name == "Cloth" then p.Color = Color3.fromRGB(50, 34, 28); local x = Instance.new("Fire"); x.Size, x.Heat, x.Parent = 7, 12, p end end
	RS.Event:FireAllClients("quake", f.at, 12); say(s, "เผาธงแล้ว " .. s.burnt .. "/3", X.flags[i].name, X.flags[i].done, "good")
	if i == 1 then for _, e in ipairs(s.archers) do if e.hum.Health > 0 then e.hurt = {}; e.hum.Health = 0 end end; for _, t in ipairs(s.map:GetChildren()) do if t.Name == "Tower" then local d = t:FindFirstChild("Deck"); if d then local x = Instance.new("Fire"); x.Size, x.Heat, x.Parent = 14, 14, d end end end end
	if s.burnt == 3 then s.flagTime = os.clock() - s.t0; s.stage = "rest"; s.restAt = os.clock() + 2.5; for _, e in ipairs(s.foes) do wipe(e) end; s.foes = {}; for _, p in ipairs(s.team) do stand(s, p, 0.6); heal(p, 0.6) end end
end
local function openDoor(s)
	for _, p in ipairs(s.map.Door:GetChildren()) do p.CanCollide = false; p.Transparency = 1 end
	s.stage = "yard"; say(s, "ประตูค่ายในเปิดแล้ว", "บุกลานผาเสือดำ", "เสือคำรออยู่ข้างใน", "gold")
end
local function wake(s)
	s.stage = "boss"; s.phase = 1; local at = point(s, "Boss").Position; local b = foe(s, "w_tiger", at, 0); s.boss = b; b.home = point(s, "Yard").Position; b.root.CFrame = CFrame.lookAt(b.root.Position, b.root.Position + V3(0, 0, 1)); b.nextHit = os.clock() + 2
	b.data.moves = s.mode.lead and { "swing", "charge", "spin", "leap" } or { "swing", "charge", "spin" }
	for _, p in ipairs(s.map.Door:GetChildren()) do p.CanCollide = true; p.Transparency = 0 end -- ปิดประตู ทุกคนที่ยังอยู่ข้างนอกถูกพาเข้าไป
	for i, p in ipairs(s.team) do local _, r = live(p); if r and r.Position.Z > s.at.Z - 42 then put(p, CF(s.at + V3((i - 2.5) * 5, 3.5, -50))) end end
	s.stageCamp = true; say(s, "หัวหน้าค่าย", G.enemies.w_tiger.name, "ช่วงที่ 1  ดวลดาบ", "bad")
end
local function boss(s, dt)
	local b = s.boss; if b.hum.Health <= 0 or not b.model.Parent then return "win" end
	local v = b.hum.Health / b.hum.MaxHealth; local c = point(s, "Yard").Position
	if s.phase == 1 and v < 0.66 then
		s.phase = 2; say(s, "ช่วงที่ 2", "เสือคำเรียกลูกน้อง", "จัดการลูกน้องก่อน บอสจะตีเบาลง", "bad"); table.insert(b.data.moves, "slam"); E.stagger(b, 1.2)
		for i = 1, 2 + #s.team + s.mode.more do foe(s, "lao", c + V3((i - 3) * 7, 3, -22), 3, i % 2 == 0 and "e8" or "e7", { home = c }) end
	elseif s.phase == 2 and v < 0.33 then
		s.phase = 3; s.ring = 46; say(s, "ช่วงสุดท้าย", "เสือคำคลั่งในวงไฟ", "อย่าออกนอกวง วงจะแคบลงเรื่อย ๆ", "bad"); b.data.frenzy = true; table.insert(b.data.moves, s.mode.lead and "combo" or "leap"); E.stagger(b, 1.6)
	end
	b.data.damage = G.enemies.w_tiger.damage * s.mode.damage * (s.phase == 2 and alive(s) > 1 and 1.15 or 1)
	if s.phase == 3 then
		s.ring = math.max(24, s.ring - dt * 0.35); s.ringAt = c
		if (flat(b.root.Position - c)).Magnitude > s.ring and os.clock() > b.busy then b.hum:MoveTo(c) end
		for _, p in ipairs(s.team) do local _, r, h = live(p); if r and not s.down[p] and flat(r.Position - c).Magnitude > s.ring and os.clock() > (s.burnAt[p] or 0) then s.burnAt[p] = os.clock() + 0.6; local n = h.MaxHealth * 0.07; if n >= h.Health then fall(s, p) else h:TakeDamage(n); RS.Event:FireClient(p, "hurt", math.floor(n), c, false) end end end
	end
end
local function finish(s, won)
	if s.over then return end
	s.over, s.overAt = won and "win" or "lose", os.clock(); s.ring = nil; for _, e in ipairs(s.foes) do if e ~= s.boss then wipe(e) end end; if not won and s.boss then wipe(s.boss) end
	local stars = won and 1 + (s.used == 0 and 1 or 0) + ((s.flagTime or 1e9) <= s.battle.par and 1 or 0) or 0
	for _, p in ipairs(s.team) do
		stand(s, p, 1); heal(p); local d = P.get(p)
		if d then
			local r, seal = X.reward(d.level, s.mode, stars, s.burnt); d.seal = (d.seal or 0) + seal; d.war = d.war or {}; local key = s.battle.id .. "_" .. s.mode.id; d.war[key] = math.max(d.war[key] or 0, stars)
			P.tally(p, won and "war" or "warlost"); P.reward(p, r); R.send(p, "result", { won = won, stars = stars, noLife = s.used == 0, fast = (s.flagTime or 1e9) <= s.battle.par, time = os.clock() - s.t0, money = r.money, xp = r.xp, seal = seal, seals = d.seal, name = s.battle.name, mode = s.mode.name, special = s.battle.special, burnt = s.burnt })
		end
	end
	if won then local c = Storage.War.Chest:Clone(); c:PivotTo(CF(point(s, "Yard").Position - V3(0, 3, 0)) * CFrame.Angles(0, math.pi, 0)); c.Parent = s.map end
end
local function close(s)
	s.dead = true; for _, e in ipairs(s.foes) do wipe(e) end; if s.boss then wipe(s.boss) end
	for _, p in ipairs(table.clone(s.team)) do if p.Parent then free(p, true) end end
	slots[s.slot] = nil; task.delay(3, function() s.map:Destroy() end)
end
local function info(s)
	local fl = {}; for i, f in ipairs(s.flags) do fl[i] = { at = f.at, done = f.done, left = f.done and 0 or left(f) } end
	local down = {}; for p, d in pairs(s.down) do down[tostring(T.uid(p))] = math.max(0, math.ceil(d.till - os.clock())) end
	local waiting = 0; for _ in pairs(s.offers or {}) do waiting = waiting + 1 end
	all(s, "info", { stage = s.over or s.stage, flags = fl, lives = s.lives, t = math.floor((s.over and s.overAt or os.clock()) - s.t0), phase = s.phase, down = down, ring = s.ring, ringAt = s.ringAt, wait = waiting, door = point(s, "Inner").Position - V3(0, 0, 10), yard = point(s, "Yard").Position, foes = alive(s), mode = s.mode.name, name = s.battle.name })
end
local function step(s, dt)
	local now = os.clock()
	for i = #s.team, 1, -1 do if not s.team[i].Parent then table.remove(s.team, i) end end
	if #s.team == 0 then if now > (s.emptyAt or now + 1) then close(s) else s.emptyAt = s.emptyAt or now + X.BACK end; return end
	s.emptyAt = nil
	if s.over then if now - s.overAt > 45 then close(s) end; return end
	-- คนล้ม
	for p, d in pairs(s.down) do local _, _, h = live(p); if h then h.Health = 1 else s.down[p] = nil end; if now > d.till and s.lives > 0 and standing(s) > 0 and s.down[p] then useLife(s, p) end end
	if standing(s) == 0 then
		for _, p in ipairs(s.team) do if not live(p) then s.wipeAt = nil; return end end -- กำลังเกิดใหม่ รอก่อน
		s.wipeAt = s.wipeAt or now + 3
		if now > s.wipeAt then s.wipeAt = nil; if s.lives > 0 then useLife(s) else finish(s, false) end end; return
	end
	s.wipeAt = nil
	if s.stage == "start" then if not offering(s) then s.stage = "flags"; s.t0 = now; say(s, s.battle.name, "เผาธงค่ายให้ครบ 3 จุด", "ล้มคนเฝ้าธงก่อน แล้วกดค้างที่ธง", "gold") end
	elseif s.stage == "flags" then
		for _, f in ipairs(s.flags) do if not f.done then f.prompt.Enabled = left(f) == 0 end end
		if not s.flags[2].done and now > s.nextHelp then
			s.nextHelp = now + (s.mode.lead and 20 or 26)
			if alive(s) < 12 + #s.team * 2 then for i = 1, 1 + math.ceil(#s.team / 2) + s.mode.more do local e = foe(s, "lao", point(s, "Tent_" .. (i % 2 + 1)).Position, 3, i % 2 == 0 and "e8" or "e7"); local who = s.team[rng:NextInteger(1, #s.team)]; e.target = who; local _, r = live(who); if r then e.home = r.Position end end end
		end
		for _, e in ipairs(s.archers) do if not (e.target and live(e.target)) or s.down[e.target] then e.target = s.team[rng:NextInteger(1, #s.team)] end end
		if not s.flags[3].done and now > s.nextHeal then s.nextHeal = now + 1; for _, e in ipairs(s.foes) do if e.hum.Health > 0 and e.hum.Health < e.hum.MaxHealth then e.hum.Health = math.min(e.hum.MaxHealth, e.hum.Health + e.hum.MaxHealth * 0.03) end end end
		alive(s)
	elseif s.stage == "rest" then if now > s.restAt then if not s.offered then s.offered = true; offer(s) elseif not offering(s) then openDoor(s) end end
	elseif s.stage == "yard" then for _, p in ipairs(s.team) do local _, r = live(p); if r and r.Position.Z < s.at.Z - 50 then wake(s); break end end
	elseif s.stage == "boss" then if boss(s, dt) == "win" then finish(s, true) end end
end
function R.begin(team, id, mode)
	local battle, m = X.of(id), X.mode(mode); local n = 1; while slots[n] do n = n + 1 end
	local at = R.FAR + V3(0, 0, (n - 1) * R.GAP); local map = Storage.War.Battle1:Clone(); map.Name = "Battle" .. n; map.ModelStreamingMode = Enum.ModelStreamingMode.PersistentPerPlayer; map:PivotTo(CF(at)); map.Parent = folder
	local s = { slot = n, map = map, at = at, battle = battle, mode = m, team = team, size = #team, foes = {}, archers = {}, flags = {}, down = {}, boons = {}, rage = {}, burnAt = {}, lives = X.LIVES, used = 0, fell = 0, burnt = 0, t0 = os.clock(), nextHelp = os.clock() + 45, nextHeal = 0, stage = "flags" }
	slots[n] = s
	for i = 1, 3 do
		local f = { model = map["Flag_" .. i], at = point(s, "Flag_" .. i).Position }; s.flags[i] = f
		local p = Instance.new("ProximityPrompt"); p.ActionText, p.ObjectText, p.HoldDuration, p.MaxActivationDistance, p.RequiresLineOfSight, p.Enabled = "กดค้างเพื่อเผา", X.flags[i].name, 2.5, 13, false, false; p.Parent = f.model.Pole; f.prompt = p
		p.Triggered:Connect(function(who) if R.on[who] == s and not s.down[who] then burn(s, i, who) end end); guard(s, i)
	end
	for i = 1, 2 do local a = point(s, "Tower_" .. i).Position; local e = foe(s, "lao", a, 0, "e7", { still = true, shoot = 85 }); e.root.CFrame = CF(a + V3(0, e.stand, 0)); e.home = e.root.Position; table.insert(s.archers, e) end
	for i = 1, 4 do foe(s, "lao", point(s, "Field_" .. i).Position, 2, i % 2 == 0 and "e8" or "e7") end
	for _, p in ipairs(team) do arm(s, p) end
	s.stage = "start"; s.offers, s.pickTill = { wait = true }, os.clock() + 60; task.delay(1.6, function() if not s.dead then offer(s) end end) -- รอภาพโหลดก่อนแล้วค่อยให้เลือกพร
	return s
end

---------------- รวมทีม ----------------
local function fit(plr) local d = P.get(plr); return d and not R.on[plr] and live(plr) and (P.free(plr) or d.level >= X.LEVEL) and not plr:GetAttribute("Dressing") and not plr:GetAttribute("Duel") end
function R.start(plr, id, mode)
	local b, m = X.of(id), X.mode(mode); if not (b and m) or b.soon or m.soon or R.on[plr] or asks[plr] then return end
	if T.lead(plr) ~= plr then P.notify(plr, "หัวหน้าปาร์ตี้เป็นคนเริ่มศึก", "bad"); return end
	if not fit(plr) then P.notify(plr, "ต้องเลเวล " .. X.LEVEL .. " ขึ้นไป จึงเข้าประตูศึกได้", "bad"); return end
	local mates = {}; for _, p in ipairs(T.members(plr)) do if p ~= plr then if fit(p) then table.insert(mates, p) else P.notify(plr, T.name(p) .. " ยังเข้าศึกไม่ได้ตอนนี้", "bad") end end end
	if #mates == 0 then return R.begin({ plr }, id, mode) end
	local a = { lead = plr, yes = {}, wait = {}, id = id, mode = mode, till = os.clock() + X.ASK }; asks[plr] = a
	for _, p in ipairs(mates) do a.wait[p] = true; R.send(p, "ask", T.uid(plr), T.name(plr), b.name, m.name, X.ASK) end; R.send(plr, "wait", X.ASK)
	task.spawn(function()
		while next(a.wait) and os.clock() < a.till and plr.Parent do task.wait(0.2) end
		asks[plr] = nil; if not plr.Parent or not fit(plr) then return end
		local team = { plr }; for _, p in ipairs(a.yes) do if p.Parent and fit(p) then table.insert(team, p) end end; R.begin(team, id, mode)
	end)
	return a
end
function R.answer(plr, uid, yes)
	for lead, a in pairs(asks) do if a.wait[plr] and T.uid(lead) == uid then a.wait[plr] = nil; if yes == true then table.insert(a.yes, plr) end; P.notify(lead, T.name(plr) .. (yes == true and " พร้อมแล้ว" or " ยังไม่ไป"), yes == true and "good" or "bad"); return true end end
end
function R.choose(plr, id) if type(id) == "string" and K.list[id] and not R.on[plr] then R.pick[plr] = id; return true end end
function R.quit(plr)
	local s = R.on[plr]; if not s then return end
	local i = table.find(s.team, plr); if i then table.remove(s.team, i) end; stand(s, plr, 1); s.down[plr] = nil; if s.offers then s.offers[plr] = nil end; free(plr, true)
	if #s.team == 0 then close(s) end; return true
end
function R.runs() return slots end

---------------- หลุดแล้วกลับ / ล้มจริง ----------------
function R.character(plr) -- เกิดใหม่ระหว่างศึก (ตกน้ำ หรือกดรีเซ็ต) = ใช้ชีวิตสำรอง
	local s = R.on[plr]; if not s then local g = gone[plr.UserId]; if g and os.clock() < g.till and not g.s.over and not g.s.dead then gone[plr.UserId] = nil; R.pick[plr] = g.class; table.insert(g.s.team, plr); g.s.boons[plr] = g.boons; arm(g.s, plr); say(g.s, nil, T.name(plr) .. " กลับเข้าศึกแล้ว", nil, "good") end; return end
	if s.over then return end
	s.down[plr] = nil; plr:SetAttribute("Down", nil); s.used = s.used + 1; if s.lives > 0 then s.lives = s.lives - 1; arm(s, plr) else R.quit(plr) end
end
function R.open(prompt)
	local g = CS:GetTagged("WarGate")[1]; if not g then return end
	prompt(g:FindFirstChild("Enter", true), "เข้าประตู", "ประตูศึก", 0, 16, function(plr) if P.get(plr) and not R.on[plr] then R.send(plr, "open") end end)
	Players.PlayerRemoving:Connect(function(plr)
		local s = R.on[plr]; if s then gone[plr.UserId] = { s = s, till = os.clock() + X.BACK, class = R.class(plr), boons = s.boons[plr] }; R.on[plr] = nil; s.down[plr] = nil; if s.offers then s.offers[plr] = nil end; local i = table.find(s.team, plr); if i then table.remove(s.team, i) end end
		R.pick[plr] = nil
	end)
	task.spawn(function()
		local t0, tick = os.clock(), 0
		while true do
			task.wait(0.1); local now = os.clock(); local dt = now - t0; t0 = now; tick = tick + 1
			for _, s in pairs(slots) do if not s.dead then local ok, err = pcall(step, s, dt); if not ok then warn("ประตูศึก: " .. tostring(err)) end; if tick % 4 == 0 and not s.dead then pcall(info, s) end end end
		end
	end)
end
return R
