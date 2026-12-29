-- ยันต์ฝั่งเซิร์ฟเวอร์: รับยันต์ สวม ผลติดตัว และท่าร่ายทั้ง 30 ลาย (ตัวเลขอยู่ใน shared/Yantra.lua ภาพอยู่ใน client/Yantra.client.lua)
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")
local G = require(RS.Shared.GameData)
local Nav = require(RS.Shared.Nav)
local L = require(RS.Shared.Yantra)
local P = require(script.Parent.Profiles)
require(script.Parent.Armor) -- ต้องโหลดก่อน เพราะ P.stats ตัวเต็มอยู่ในนั้น
local Q = require(script.Parent.Quests)
local E = require(script.Parent.Enemies)
local F = require(script.Parent.Fight)
local S = require(script.Parent.Skills)
local M = require(script.Parent.Mounts)
local Shop = require(script.Parent.Shop)
local T = S.tools
local live, floor, lane, flat = T.live, T.floor, T.lane, T.flat
local V3, rng, clock = Vector3.new, Random.new(), os.clock
local Y = {}
local st, trial = {}, setmetatable({}, { __mode = "k" })
local function get(plr) local s = st[plr]; if not s then s = { cd = {} }; st[plr] = s end; return s end
Players.PlayerRemoving:Connect(function(plr) st[plr] = nil end)
local zones = {} -- เขตแสงที่ยังอยู่: { kind, pos, r, till, v }
local function zone(kind, pos, r, t, v) table.insert(zones, { kind = kind, pos = pos, r = r, till = clock() + t, v = v }) end
local function inZone(kind, pos)
	for i = #zones, 1, -1 do local z = zones[i]; if clock() > z.till then table.remove(zones, i) elseif z.kind == kind and flat(pos - z.pos).Magnitude < z.r and math.abs(pos.Y - z.pos.Y) < 16 then return z end end
end
local KEYS = { "5", "6", "7", "8" }

---------------- เก็บและสวม ----------------
-- ตอนทดสอบใน Studio ลองได้ทุกลาย แยกจากข้อมูลจริงและไม่บันทึก
local function data(plr)
	if P.free(plr) then
		if not trial[plr] then local own = {}; for id in pairs(L.list) do own[id] = true end; trial[plr] = { own = own, wear = {} } end
		return trial[plr]
	end
	local d = P.get(plr); return d and d.yant
end
-- ลายที่ใช้ได้ตอนนี้: ต้องเป็นสายเดียวกับที่เป็นศิษย์อยู่
local function on(plr, key)
	local y, d = data(plr), P.get(plr); local def = y and L.list[y.wear[key] or ""]
	return def and y.own[def.id] and (P.free(plr) or d.path == def.path) and def or nil
end
function Y.has(plr, id) for _, k in ipairs(KEYS) do local def = on(plr, k); if def and def.id == id then return true end end return false end
local has = Y.has
-- พลังตามความขลังที่ทำได้ในมินิเกม และขนาดผลติดตัว (0 = ไม่ได้สวม)
function Y.mult(plr, id) local y = data(plr); return y and (L.grade(y.own[id])) or 1 end
local function amt(plr, id, n) return has(plr, id) and n * Y.mult(plr, id) or 0 end
function P.yantState(plr) local y = data(plr); local w = {}; for _, k in ipairs(KEYS) do local def = on(plr, k); w[k] = def and def.id or nil end; return { own = y.own, wear = w } end

local SPEED, JUMP = 16, 50
-- ความเร็ว การกระโดด และค่าที่หน้าจอต้องรู้
function Y.apply(plr)
	local s, now = get(plr), clock()
	local v = SPEED * (s.run and not M.riding[plr] and G.RUN or 1) * (1 + amt(plr, "w8", 0.1)) * (now < (s.fastTill or 0) and s.fast or 1) * (now < (s.dia or 0) and L.list.w9.p.slow or 1)
	local j = JUMP * (1 + amt(plr, "w7", 0.24))
	local c = plr.Character; local hum = c and c:FindFirstChildOfClass("Humanoid"); local r = M.riding[plr]
	if r then r.walk, r.jump = v, j elseif hum then hum.WalkSpeed, hum.JumpPower = v, j end
	if c then c:SetAttribute("Haste", has(plr, "d6") and 1 + amt(plr, "d6", 0.08) or nil) end
	plr:SetAttribute("StamRegen", has(plr, "w2") and 24 * (1 + amt(plr, "w2", 0.2)) or nil); plr:SetAttribute("Steady", has(plr, "w9") or nil)
	plr:SetAttribute("GhostEye", has(plr, "d1") or nil); plr:SetAttribute("Swim", has(plr, "d11") or nil)
end
function M.onFoot(plr) Y.apply(plr) end
function Y.sprint(plr, on) local s = get(plr); if s.run ~= on then s.run = on; Y.apply(plr) end end
local function refresh(plr) P.applyLevel(plr); Y.apply(plr); P.push(plr) end
local function fast(plr, mult, t) local s = get(plr); s.fast, s.fastTill = mult, clock() + t; Y.apply(plr); task.delay(t + 0.05, function() if plr.Parent then Y.apply(plr) end end) end

function Y.wear(plr, id)
	local y, d, def = data(plr), P.get(plr), type(id) == "string" and L.list[id]
	if not (y and d and def) then return end
	for _, k in ipairs(KEYS) do if y.wear[k] == id then y.wear[k] = nil; refresh(plr); return true end end
	if not y.own[id] then P.notify(plr, "ยังไม่ได้ลงยันต์" .. def.name, "bad"); return end
	if P.free(plr) then for _, k in ipairs(KEYS) do local o = L.list[y.wear[k] or ""]; if o and o.path ~= def.path then y.wear[k] = nil end end
	elseif d.path ~= def.path then P.notify(plr, "ใช้ได้เฉพาะตอนเป็นศิษย์" .. G.pathNames[def.path], "bad"); return end
	-- ลายของอีกสายที่ค้างอยู่ในช่อง ให้หลีกทาง
	for _, k in ipairs(KEYS) do local o = L.list[y.wear[k] or ""]; if o and o.path ~= def.path then y.wear[k] = nil end end
	local key
	if def.big then key = L.BIG else for _, k in ipairs(L.SLOTS) do if not key and not y.wear[k] then key = k end end end
	if not key then P.notify(plr, "สวมลายปกติได้ 3 ลาย ถอดลายอื่นออกก่อน", "bad"); return end
	y.wear[key] = id; refresh(plr)
	return true
end
-- ลงยันต์ลายนี้ได้ไหม (บอกเหตุผลให้ผู้เล่นถ้าไม่ได้)  night = เวลาตอนเริ่มพิธี
function Y.may(plr, id, night)
	local d, def = P.get(plr), type(id) == "string" and L.list[id]
	if not (d and def) then return end
	if P.free(plr) then return true end -- โหมดทดสอบใน Studio ลองพิธีได้ทุกลาย ทุกที่
	if d.path ~= def.path then P.notify(plr, "ต้องเป็นศิษย์" .. G.pathNames[def.path] .. "ก่อน", "bad"); return end
	if not Q.near(plr, L.teacher[def.path], 30) then P.notify(plr, "ต้องไปหา" .. L.teacherName[def.path], "bad"); return end
	if d.yant.own[id] then
		if d.money < L.fee(id) then P.notify(plr, "ค่าครูลงซ้ำ " .. L.fee(id) .. " เงินไม่พอ", "bad"); return end
		return true
	end
	if night == nil then night = G.isNight(Lighting.ClockTime) end
	local rows, ok = L.check(G, id, d, d.yant.own, night)
	if not ok then for _, r in ipairs(rows) do if not r.ok then P.notify(plr, "ยังขาด: " .. r.text .. " " .. r.have .. "/" .. r.need, "bad"); break end end; return end
	return true
end
-- รับยันต์ (score = ความขลังจากมินิเกม)  หักของและเงินที่นี่ที่เดียว หลังผ่านครบทุกข้อแล้วเท่านั้น
function Y.take(plr, id, score, night)
	local d, def = P.get(plr), type(id) == "string" and L.list[id]
	if not (d and def) then return end
	if score then
		if not Y.may(plr, id, night) then return end
		local y = data(plr); local old = y.own[id]
		if old then
			if not P.free(plr) then d.money = d.money - L.fee(id) end
			y.own[id] = P.free(plr) and score or math.max(score, L.score(old)); refresh(plr); return true
		end
	elseif P.free(plr) or d.yant.own[id] or not Y.may(plr, id) then return end
	for item, n in pairs(def.give) do P.addItem(plr, item, -n) end
	d.money = d.money - def.money
	d.yant.own[id] = score or true
	if not def.big or not d.yant.wear[L.BIG] then local free = def.big; for _, k in ipairs(L.SLOTS) do if not d.yant.wear[k] then free = true end end; if free then Y.wear(plr, id) end end
	if not score then RS.Event:FireClient(plr, "yantgot", id) end
	refresh(plr)
	return true
end

---------------- ผลติดตัว ----------------
local base = P.stats
function P.stats(plr)
	local s = base(plr); local x, now = st[plr], clock()
	local hp = has(plr, "w12") and P.get(plr) and math.floor((100 + (P.get(plr).level - 1) * 12 + s.hp) * amt(plr, "w12", 0.08) + 0.5) or 0
	local pow = x and now < (x.powTill or 0) and x.pow or 0
	if hp == 0 and pow == 0 then return s end
	return { hp = s.hp + hp, guard = s.guard, stamina = s.stamina, power = s.power + pow }
end
function P.healMult(plr) return 1 + amt(plr, "w3", 0.25) end
function P.spell(plr) return 1 + math.max(amt(plr, "w10", 0.1), amt(plr, "d10", 0.1)) end
function P.price(plr, g) return has(plr, "w13") and math.floor(g.buy * (1 - amt(plr, "w13", 0.05)) + 1e-6) or g.buy end
function P.xpUp(plr, n) return math.floor(n * (1 + amt(plr, "w15", 0.1)) + 0.5) end
function Y.oreLuck(plr) return rng:NextNumber() < amt(plr, "w14", 0.05) and 2 or 1 end
function E.veil(plr) return 1 + amt(plr, "d3", 0.45) end
function E.burnMore(plr) return math.floor(amt(plr, "d8", 3) + 0.5) end
local function ghostly(e) return e.data.ghost or e.kind == "boss_spirit" or e.kind == "naga" end
-- พิษหรือไฟ: เจ็บต่อเนื่อง n ครั้ง
local function dot(plr, e, n, ticks, kind)
	if e[kind] then return end
	e[kind] = true; RS.Event:FireAllClients("yantfx", kind, e.model, ticks * 0.6)
	task.spawn(function() for _ = 1, ticks do task.wait(0.6); if e.hum.Health <= 0 or not plr.Parent then break end; E.damage(plr, e, math.max(1, math.floor(n + 0.5)), { dot = true }) end; e[kind] = nil end)
end
function E.boost(plr, e, n, opt)
	if opt.dot then return n end
	local c, r, h = live(plr); local m = 1
	if has(plr, "w5") and ghostly(e) then m = m * (1 + amt(plr, "w5", 0.3)) end
	if has(plr, "d5") and G.isNight(Lighting.ClockTime) then m = m * (1 + amt(plr, "d5", 0.15)) end
	if h and has(plr, "d9") then m = m * (1 + amt(plr, "d9", 0.3) * (1 - math.clamp(h.Health / h.MaxHealth, 0, 1))) end
	if r and has(plr, "d13") then local d = flat(r.Position - e.root.Position); if d.Magnitude > 0.5 and d.Unit:Dot(flat(e.root.CFrame.LookVector).Unit) < -0.3 then m = m * (1 + amt(plr, "d13", 0.15)) end end
	if has(plr, "d4") then e.dragTill = clock() + 1.5 end
	if has(plr, "d7") and not e.poison and rng:NextNumber() < amt(plr, "d7", 0.12) then dot(plr, e, n * 0.12, 5, "poison") end
	return math.floor(n * m + 0.5)
end
-- ศัตรูล้ม: นับผลงาน แต้ม และของที่ได้เพิ่ม
function E.loot(plr, e, got)
	local d, s = P.get(plr), get(plr); if not d then return got end
	P.tally(plr, "k_" .. e.kind)
	if e.data.ghost then
		P.tally(plr, "ghost")
		if d.path then got.xp = (got.xp or 0) + 5 end -- ศิษย์มีครูปราบผีได้ประสบการณ์เพิ่ม
	end
	local _, _, h = live(plr); if h and h.Health < h.MaxHealth * 0.5 then P.tally(plr, "low") end
	local rich = clock() < (s.rich or 0)
	if has(plr, "w6") then got.money = got.money * (1 + amt(plr, "w6", 0.15)) end
	if rich then got.money = got.money * 1.5 end
	got.money = math.floor(got.money + 0.5)
	if rich then for _, l in ipairs(e.data.drops or {}) do if rng:NextNumber() < l[2] * 0.5 then got.item[l[1]] = (got.item[l[1]] or 0) + l[3] end end end
	if has(plr, "d12") then for id in pairs(got.item) do if rng:NextNumber() < amt(plr, "d12", 0.1) then got.item[id] = got.item[id] + 1 end end end
	return got
end
local block = F.block
function F.block(plr, hum, n, e, far)
	local s, now = get(plr), clock(); local r = hum.RootPart
	if now < (s.dia or 0) then return 0 end
	if not far and now < (s.tough or 0) then return 0 end
	if r and (inZone("shell", r.Position) or far and inZone("fence", r.Position)) then return 0 end
	n = block(plr, hum, n, e, far)
	if n > 0 and now < (s.nineTill or 0) and (s.nine or 0) > 0 then s.nine = s.nine - 1; RS.Event:FireAllClients("yant", plr, "w1", { left = s.nine }); return 0 end
	return n
end
function F.soak(plr, n, e, far)
	local r = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart")
	if far and rng:NextNumber() < amt(plr, "d14", 0.1) then return 0 end
	n = n * (1 - amt(plr, "w1", 0.08))
	if far then n = n * (1 - amt(plr, "w4", 0.15)) end
	n = n * (1 - amt(plr, "w9", 0.05))
	if not far then n = n * (1 - amt(plr, "d11", 0.06)) end
	if e and ghostly(e) then n = n * (1 - amt(plr, "d15", 0.25)) end
	if e and e.root and r and has(plr, "w11") and (e.root.Position - r.Position).Magnitude < 16 * math.max(1, e.size) then n = n * (1 - amt(plr, "w11", 0.08)) end
	local z = r and inZone("umbrella", r.Position); if z then n = n * (1 - z.v) end
	return n
end
function F.last(plr, hum)
	local s, p = get(plr), L.list.d2.p
	if not has(plr, "d2") or clock() - (s.doll or -1e9) < p.save then return end
	s.doll = clock(); hum.Health = hum.MaxHealth * amt(plr, "d2", 0.35); F.guardTime(plr, 1.5)
	RS.Event:FireAllClients("yant", plr, "d2", { save = true }); P.notify(plr, "หุ่นพยนต์รับแทนแล้ว", "good")
	return true
end
function Y.hook(plr, char, hum)
	Y.apply(plr)
	hum.Died:Connect(function() local s = get(plr); s.nine, s.dia, s.tough, s.powTill, s.fastTill, s.rich = nil, nil, nil, nil, nil, nil; Y.stopRun(plr, "ล้มกลางทาง สารส่งไม่ถึง") end)
end

---------------- ท่าร่าย ----------------
local CAST = {}
local function show(c, d) d = d or {}; d.hot = c.hot; RS.Event:FireAllClients("yant", c.plr, c.id, d) end -- hot = ขลัง 90 ขึ้นไป ลายเรืองแสง
local function hit(c, e, power, opt) T.hit(c, e, power, opt) end
local function around(c, r, at) return E.within(at or c.pos, c.dir, r, 360, c.plr) end
-- ผู้เล่นที่ยังยืนอยู่ในวง
local function team(at, r) local o = {}; for _, p in ipairs(Players:GetPlayers()) do local ch, root, h = live(p); if root and flat(root.Position - at).Magnitude < r and math.abs(root.Position.Y - at.Y) < 16 then table.insert(o, { plr = p, root = root, hum = h }) end end; return o end
local function heal(c, a, part) a.hum.Health = math.min(a.hum.MaxHealth, a.hum.Health + a.hum.MaxHealth * part * P.healMult(c.plr)) end
local function boost(plr, more, t) local s = get(plr); s.pow, s.powTill = more, clock() + t; task.delay(t + 0.05, function() if plr.Parent then P.push(plr) end end) end
local function models(list) local m = {}; for _, e in ipairs(list) do table.insert(m, e.model) end; return m end
local function still(e, t) if e.data.boss then e.slowTill = clock() + t else e.rootTill = clock() + t; e.hum:MoveTo(e.root.Position) end end

function CAST.w1(c, p) c.s.nine, c.s.nineTill = p.hits, clock() + p.time; show(c, { t = p.time, n = p.hits }) end
function CAST.w2(c, p) for _, a in ipairs(team(c.pos, p.r)) do boost(a.plr, p.more, p.time); fast(a.plr, 1 + p.more, p.time) end; show(c, { at = floor(c.pos), r = p.r, t = p.time }) end
function CAST.w3(c, p)
	local at = floor(c.pos); show(c, { at = at, r = p.r, t = p.time })
	task.spawn(function() for _ = 1, 8 do task.wait(p.time / 8); for _, a in ipairs(team(c.pos, p.r)) do heal(c, a, p.heal / 8) end end end)
end
function CAST.w4(c, p)
	zone("fence", c.pos, p.r, p.time); show(c, { at = floor(c.pos), r = p.r, t = p.time })
	task.spawn(function() for _ = 1, p.time * 4 do for _, e in ipairs(around(c, p.r)) do e.slowTill = math.max(e.slowTill or 0, clock() + 0.5) end; task.wait(0.25) end end)
end
function CAST.w5(c, p)
	F.hold(c.plr, 0.9); show(c, { at = floor(c.pos), r = p.r })
	task.delay(0.8, function() for _, e in ipairs(around(c, p.r)) do hit(c, e, ghostly(e) and p.ghost or p.power, { heavy = true, stun = 1 }); dot(c.plr, e, c.base * 0.2, 4 + E.burnMore(c.plr), "burnt") end end)
end
function CAST.w6(c, p) for _, a in ipairs(team(c.pos, p.r)) do get(a.plr).rich = clock() + p.time end; show(c, { at = floor(c.pos), r = p.r, t = p.time }) end
function CAST.w7(c, p) for _, a in ipairs(team(c.pos, p.r)) do RS.Event:FireClient(a.plr, "yantglide", p.time); RS.Event:FireAllClients("yant", a.plr, "w7", { t = p.time }) end end
function CAST.w8(c, p)
	F.hold(c.plr, 1); F.guardTime(c.plr, 0.75); local d = flat(c.at - c.pos).Magnitude
	show(c, { dir = c.dir, dist = math.clamp(d, 8, p.far), t = 0.75, r = p.r })
	task.delay(0.8, function() local _, r = live(c.plr); if r then c.pos = r.Position; for _, e in ipairs(around(c, p.r)) do hit(c, e, p.power, { heavy = true, stun = p.stun }) end end end)
end
function CAST.w9(c, p) c.s.dia = clock() + p.time; Y.apply(c.plr); task.delay(p.time + 0.05, function() if c.plr.Parent then Y.apply(c.plr) end end); show(c, { t = p.time }) end
function CAST.w10(c, p)
	F.hold(c.plr, 1); show(c, { at = floor(c.pos), r = p.r })
	task.delay(0.7, function() for _, e in ipairs(around(c, p.r)) do hit(c, e, e.kind == "naga" and p.naga or p.power, { heavy = true, stun = 1.2 }); if not e.data.boss and e.hum.Health > 0 then local d = flat(e.root.Position - c.pos); e.root.AssemblyLinearVelocity = (d.Magnitude > 0.5 and d.Unit or c.dir) * 80 + V3(0, 34, 0) end end end)
end
function CAST.w11(c, p)
	F.hold(c.plr, 0.6); local list = around(c, p.r); show(c, { at = floor(c.pos), r = p.r, list = models(list), t = p.time })
	task.delay(0.25, function() for _, e in ipairs(list) do hit(c, e, p.power, { heavy = true }); if e.data.boss then e.weakTill = clock() + p.time else e.fearTill, e.nextHit = clock() + p.time, clock() + p.time end end end)
end
function CAST.w12(c, p) zone("shell", c.pos, p.r, p.time); show(c, { at = floor(c.pos), r = p.r, t = p.time }) end
function CAST.w13(c, p)
	local list = around(c, p.r); show(c, { at = floor(c.pos), r = p.r, list = models(list), t = p.time })
	for _, e in ipairs(list) do if e.data.boss then e.slowTill = clock() + p.time; e.nextHit = math.max(e.nextHit, clock() + 1.5) else E.stagger(e, p.time) end end
end
function CAST.w14(c, p)
	show(c, { t = p.time, r = p.r })
	-- ฉัตรเดินตามคนร่าย
	task.spawn(function() local t0 = clock(); while clock() - t0 < p.time do local _, r = live(c.plr); if not r then return end; zone("umbrella", r.Position, p.r, 0.3, p.guard); task.wait(0.2) end end)
end
function CAST.w15(c, p)
	F.hold(c.plr, 1); local at = floor(c.pos); show(c, { at = at, r = p.r })
	task.delay(0.8, function() for _, a in ipairs(team(c.pos, p.r)) do heal(c, a, p.heal) end; for _, o in ipairs(Players:GetPlayers()) do T.raise(o, c.plr, at, p.r * 1.5) end end)
end

function CAST.d1(c, p)
	local foes, list = T.nearest(c, p.r, p.n), {}
	for i = 1, p.n do local e = foes[(i - 1) % math.max(1, #foes) + 1]; local t = 0.6 + i * 0.16; list[i] = { e and e.model or false, t }; if e then task.delay(t, function() hit(c, e, p.power, { heavy = i == p.n }) end) end end
	show(c, { list = list, dir = c.dir })
end
local dolls = Instance.new("Folder"); dolls.Name = "Dolls"; dolls.Parent = workspace
local function doll(at, look)
	local m = Instance.new("Model"); m.Name = "Doll"
	local straw, tie, dark = Color3.fromRGB(214, 178, 96), Color3.fromRGB(150, 34, 28), Color3.fromRGB(40, 26, 18)
	local function q(size, cf, color, mat) local x = Instance.new("Part"); x.Anchored, x.CanCollide, x.CanQuery, x.CanTouch, x.Size, x.CFrame, x.Color, x.Material, x.Parent = true, false, false, false, size, cf, color or straw, mat or Enum.Material.Grass, m; return x end
	local root = q(V3(1.7, 2.2, 1.1), CFrame.new(0, 3, 0)); m.PrimaryPart = root
	q(V3(1.3, 1.3, 1.2), CFrame.new(0, 4.9, 0)); q(V3(1.75, 0.3, 1.15), CFrame.new(0, 2.6, 0), tie, Enum.Material.Fabric); q(V3(1.34, 0.26, 1.24), CFrame.new(0, 4.35, 0), tie, Enum.Material.Fabric)
	for _, x in ipairs({ -1, 1 }) do q(V3(0.6, 2.1, 0.6), CFrame.new(x * 0.5, 1.05, 0)); q(V3(2, 0.6, 0.6), CFrame.new(x * 1.7, 3.6, 0) * CFrame.Angles(0, 0, x * 0.3)); q(V3(0.22, 0.22, 0.1), CFrame.new(x * 0.3, 5, -0.62), Color3.fromRGB(255, 70, 40), Enum.Material.Neon) end
	q(V3(0.9, 1.2, 0.08), CFrame.new(0, 3.2, -0.6), Color3.fromRGB(250, 226, 140), Enum.Material.SmoothPlastic); for i = -1, 1 do q(V3(0.6, 0.1, 0.1), CFrame.new(0, 3.2 + i * 0.3, -0.62), dark, Enum.Material.SmoothPlastic) end
	m:PivotTo(CFrame.lookAt(at + V3(0, 3, 0), at + V3(0, 3, 0) + look)); m.Parent = dolls
	return m, root
end
function CAST.d2(c, p)
	show(c, { at = floor(c.pos) })
	for i = 1, p.n do
		local a = CFrame.lookAt(c.pos, c.pos + c.dir) * CFrame.new((i - 2) * 6, 0, -7 + math.abs(i - 2) * 2)
		local m, root = doll(floor(a.Position), c.dir); local home = m:GetPivot()
		local x = { decoy = true, plr = m, root = root, hum = { Health = p.hp + P.get(c.plr).level * 15 }, lift = 0, veil = 0.4 }
		table.insert(E.decoys, x)
		task.spawn(function()
			local t0 = clock()
			while clock() - t0 < p.time and x.hum.Health > 0 and c.plr.Parent do
				task.wait(0.9 + i * 0.05)
				local best, bd; for _, e in ipairs(E.within(home.Position, c.dir, 11, 360, c.plr)) do local d = (e.root.Position - home.Position).Magnitude; if not bd or d < bd then best, bd = e, d end end
				if best then
					local face = CFrame.lookAt(home.Position, home.Position + flat(best.root.Position - home.Position) + V3(0, 0, 0.001))
					m:PivotTo(face * CFrame.new(0, 0.3, -1.4) * CFrame.Angles(-0.35, 0, 0)); task.wait(0.12); hit({ plr = c.plr, class = "yant", base = c.base, pos = home.Position, dir = c.dir }, best, p.power, { push = false }); m:PivotTo(face); home = face
				end
			end
			x.hum.Health = 0; local k = table.find(E.decoys, x); if k then table.remove(E.decoys, k) end
			RS.Event:FireAllClients("yantfx", "straw", root.Position); m:Destroy()
		end)
	end
end
function CAST.d3(c, p) local list = around(c, p.r); for _, e in ipairs(list) do e.missTill = clock() + p.time end; show(c, { at = floor(c.pos), r = p.r, list = models(list), t = p.time }) end
function CAST.d4(c, p) F.hold(c.plr, 0.4); local list = around(c, p.r); show(c, { at = floor(c.pos), r = p.r, list = models(list), t = p.time }); for _, e in ipairs(list) do hit(c, e, p.power, { push = false }); still(e, p.time) end end
function CAST.d5(c, p)
	F.hold(c.plr, 1); show(c, { at = floor(c.pos), r = p.r })
	task.delay(0.8, function()
		local n = 0; for _, e in ipairs(around(c, p.r)) do n = n + 1; hit(c, e, p.power, { heavy = true, stun = 1 }) end
		local _, _, h = live(c.plr); if h then heal(c, { hum = h }, math.min(p.cap, n * p.heal)) end
	end)
end
function CAST.d6(c, p) boost(c.plr, p.more, p.time); fast(c.plr, p.speed, p.time); show(c, { t = p.time }) end
local function trail(c, p, kind, wait)
	F.hold(c.plr, 0.5); show(c, { from = floor(c.pos), dir = c.dir, far = p.far, wide = p.wide })
	for _, e in ipairs(lane(c.pos, c.dir, p.far, p.wide, c.plr)) do
		task.delay(wait + math.max(0, flat(e.root.Position - c.pos):Dot(c.dir)) / p.far * 0.5, function() hit(c, e, p.power, { heavy = true }); if p.dot and e.hum.Health > 0 then dot(c.plr, e, c.base * p.dot, p.ticks + (kind == "burnt" and E.burnMore(c.plr) or 0), kind) end end)
	end
end
function CAST.d7(c, p) trail(c, p, "poison", 0.4) end
function CAST.d8(c, p) trail(c, p, "burnt", 0.2) end
function CAST.d9(c, p) c.hum.Health = math.max(1, c.hum.Health - c.hum.MaxHealth * p.pay); c.s.tough = clock() + p.time; show(c, { t = p.time }) end
function CAST.d10(c, p) trail(c, p, nil, 0.45) end
function CAST.d11(c, p)
	local e = T.nearest(c, p.r, 1)[1]; F.hold(c.plr, 0.4)
	show(c, { at = e and floor(e.root.Position) or floor(c.pos + c.dir * 10), foe = e and e.model })
	if e then still(e, 0.6); task.delay(0.45, function() hit(c, e, p.power, { push = false, stun = p.stun }); if not e.data.boss and e.hum.Health > 0 then e.root.AssemblyLinearVelocity = V3(rng:NextNumber(-14, 14), 46, rng:NextNumber(-14, 14)) end end) end
end
function CAST.d12(c, p) local list = around(c, p.r); show(c, { at = floor(c.pos), r = p.r, list = models(list), t = p.time }); for _, e in ipairs(list) do e.hurt[c.plr] = true; still(e, p.time); if not e.data.boss then e.nextHit = clock() + p.time end end end
function CAST.d13(c, p)
	local e = T.nearest(c, p.r, 1)[1]; show(c, { foe = e and e.model, dir = c.dir, n = p.hits })
	if e then for i = 1, p.hits do task.delay(0.35 + i * 0.22, function() hit(c, e, p.power, { push = false, stun = i % 4 == 0 and 0.6 or nil }) end) end end
end
function CAST.d14(c, p) local list = around(c, p.r); for _, e in ipairs(list) do e.jamTill, e.weakTill = clock() + p.time, clock() + p.time end; show(c, { at = floor(c.pos), r = p.r, list = models(list), t = p.time }) end
function CAST.d15(c, p)
	F.hold(c.plr, 1.1); show(c, { at = floor(c.pos), dir = c.dir, r = p.r })
	task.delay(0.95, function() for _, e in ipairs(around(c, p.r)) do if e.data.ghost then E.damage(c.plr, e, math.ceil(e.hum.Health), { dot = true }) else hit(c, e, ghostly(e) and p.ghost or p.power, { heavy = true, stun = 1.2 }) end end end)
end

function Y.cast(plr, key, at)
	if type(key) ~= "string" or not table.find(KEYS, key) then return end
	local char, root, hum = live(plr); if not char or not P.get(plr) then return end
	local function no(text) RS.Event:FireClient(plr, "yantcool", key, 0); if text then P.notify(plr, text, "bad") end end
	local def = on(plr, key)
	if not def then return no(key == L.BIG and "ช่อง 8 ไว้สวมยันต์ลายใหญ่ (ปุ่ม L)" or "ยังไม่ได้สวมยันต์ช่องนี้ (ปุ่ม L)") end
	if plr:GetAttribute("Dressing") or root.Anchored or hum.SeatPart then return no() end
	if char:GetAttribute("Mount") then return no("ลงจากหลังสัตว์ก่อน จึงร่ายได้") end
	local s, now = get(plr), clock()
	if now < (s.cd[def.id] or 0) - 0.15 then RS.Event:FireClient(plr, "yantcool", key, s.cd[def.id] - now, def.cd); return end
	if def.id == "d9" and hum.Health <= hum.MaxHealth * def.p.pay + 1 then return no("เลือดน้อยเกินไป แลกเลือดไม่ได้") end
	s.cd[def.id] = now + def.cd
	if typeof(at) ~= "Vector3" or at ~= at or at.Magnitude > 1e5 then at = root.Position + root.CFrame.LookVector * 20 end
	local dir = flat(at - root.Position); dir = dir.Magnitude > 0.5 and dir.Unit or flat(root.CFrame.LookVector).Unit
	local w, id = F.held(char); if not id then w, id = G.weapons.machete, nil end
	local k = Y.mult(plr, def.id)
	CAST[def.id]({ plr = plr, id = def.id, char = char, hum = hum, class = "yant", s = s, pos = root.Position, dir = dir, at = at, base = F.power(plr, w, id) * P.spell(plr), hot = k > 1 or nil }, L.scaled(def.id, k))
	RS.Event:FireClient(plr, "yantcool", key, def.cd, def.cd)
	return true
end
function Y.reset(plr) st[plr] = { cd = {}, run = get(plr).run }; table.clear(zones) end -- ใช้ตอนทดสอบ

---------------- งานใหม่: ไหว้เจดีย์ ปล่อยเต่า วิ่งส่งสาร ----------------
function Y.worship(plr, key)
	local d = P.get(plr); if not d then return end
	d.count.chedis = d.count.chedis or {}
	if d.count.chedis[key] then P.notify(plr, "ไหว้องค์นี้แล้ว ลองไปองค์อื่น"); return end
	d.count.chedis[key] = true; P.tally(plr, "chedi")
	P.notify(plr, "ไหว้พระเจดีย์แล้ว " .. d.count.chedi .. " องค์", "good"); P.reward(plr, { xp = 10 })
	return true
end
local function wet(pos)
	local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { workspace.Terrain }; rp.IgnoreWater = false
	for r = 0, 24, 8 do for i = 0, 7 do
		local h = workspace:Raycast(pos + V3(math.cos(i * math.pi / 4) * r, 6, math.sin(i * math.pi / 4) * r), V3(0, -40, 0), rp)
		if h and h.Material == Enum.Material.Water then return h.Position end
	end end
end
function Shop.turtle(plr)
	local d = P.get(plr); local _, r = live(plr); if not (d and r) or (d.items.turtle or 0) < 1 then return end
	local at = wet(r.Position); if not at then P.notify(plr, "ต้องไปยืนริมแม่น้ำหรือคลองก่อน", "bad"); return end
	P.addItem(plr, "turtle", -1); P.tally(plr, "turtle"); RS.Event:FireAllClients("yantfx", "turtle", at, flat(at - r.Position))
	P.notify(plr, "ปล่อยเต่าแล้ว " .. d.count.turtle .. " ตัว", "good"); P.reward(plr, { xp = 8 })
	return true
end
local runs = {}
function Y.stopRun(plr, text) if runs[plr] then runs[plr] = nil; RS.Event:FireClient(plr, "yantrun"); if text then P.notify(plr, text, "bad") end end end
function Y.runTime() local a, b = Q.npcs.monk:GetPivot().Position, Q.npcs.fort:GetPivot().Position; local ok, _, far = pcall(Nav.route, Vector2.new(a.X, a.Z), Vector2.new(b.X, b.Z)); return math.ceil((ok and far or (a - b).Magnitude * 1.4) / (SPEED * G.RUN) * 1.25 + 8), far end
function Y.run(plr)
	local d = P.get(plr); if not (d and live(plr)) or runs[plr] then return end
	if not P.free(plr) and d.path ~= "white" then return end
	if not Q.near(plr, "monk", 30) then P.notify(plr, "รับสารได้ที่พระอาจารย์คง", "bad"); return end
	if M.riding[plr] then P.notify(plr, "ต้องวิ่งด้วยเท้า ลงจากหลังสัตว์ก่อน", "bad"); return end
	local t = Y.runTime(); local job = { till = clock() + t }; runs[plr] = job
	RS.Event:FireClient(plr, "yantrun", t, Q.npcs.fort:GetPivot().Position); P.notify(plr, "นำสารไปให้ขุนศรปืนไฟที่ป้อมเพชร ห้ามขี่สัตว์หรือยานพาหนะ", "good")
	task.spawn(function()
		while runs[plr] == job do
			task.wait(0.25); if not plr.Parent then runs[plr] = nil; return end
			local _, _, h = live(plr)
			if M.riding[plr] or h and h.SeatPart then Y.stopRun(plr, "ขี่ยานหรือสัตว์ระหว่างทาง ต้องเริ่มใหม่")
			elseif clock() > job.till then Y.stopRun(plr, "หมดเวลา กลับไปรับสารใหม่ได้ที่พระอาจารย์คง")
			elseif Q.near(plr, "fort", 16) then Y.stopRun(plr); P.tally(plr, "run"); P.notify(plr, "ส่งสารทันเวลา กลับไปหาพระอาจารย์คงได้เลย", "good"); P.push(plr) end
		end
	end)
	return true
end
function Y.start(prompt)
	local n, seen = 0, {}
	for _, m in ipairs(workspace.Map:GetDescendants()) do
		if m:IsA("Model") and (m.Name == "Chedi" or m.Name == "Prang") then
			local cf, size = m:GetBoundingBox()
			if size.X > 20 and size.Y > 24 then
				local at = V3(cf.Position.X, E.groundAt(cf.Position.X + size.X / 2 + 3, cf.Position.Z, cf.Position.Y + size.Y) , cf.Position.Z)
				local key = math.floor(at.X + 0.5) .. "_" .. math.floor(at.Z + 0.5)
				if not seen[key] then
					seen[key] = true; n = n + 1
					local a = Instance.new("Part"); a.Name, a.Anchored, a.CanCollide, a.CanQuery, a.CanTouch, a.Transparency, a.Size, a.CFrame, a.Parent = "Worship", true, false, false, false, 1, V3(1, 1, 1), CFrame.new(at.X, cf.Position.Y - size.Y / 2 + 4, at.Z), m
					local p = prompt(a, "ไหว้", m.Name == "Prang" and "พระปรางค์" or "พระเจดีย์", 1.2, size.X / 2 + 12, function(plr) Y.worship(plr, key) end)
					p.UIOffset = Vector2.new(0, -40)
				end
			end
		end
	end
	Y.temples = n
end
return Y
