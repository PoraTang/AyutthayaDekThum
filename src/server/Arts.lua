-- ใช้วิชาจากอาจารย์: ช่อง 1-4 เริ่มว่าง ใส่ได้เฉพาะวิชาที่เรียนแล้ว · ท่าอาชีพใช้เฉพาะในประตูศึก (ผู้เล่นมีค่า WarGate) (ตัวเลขอยู่ที่ Shared/Arts.lua)
local RS, Players = game:GetService("ReplicatedStorage"), game:GetService("Players")
local X = require(RS.Shared.Arts)
local G = require(RS.Shared.GameData)
local P, F, E, S = require(script.Parent.Profiles), require(script.Parent.Fight), require(script.Parent.Enemies), require(script.Parent.Skills)
require(script.Parent.Yantra) -- ให้ยันต์ครอบ F.block กับ E.veil ก่อน แล้วจึงครอบต่อ
local A = {}
local T, V3 = S.tools, Vector3.new
local flat = T.flat
local st = {}
local function get(plr) local s = st[plr]; if not s then s = { cd = {} }; st[plr] = s end; return s end
Players.PlayerRemoving:Connect(function(plr) st[plr] = nil end)
local function show(plr, id, data) RS.Event:FireAllClients("art", plr, id, data or {}) end

---------------- วิชาที่เรียนแล้ว และช่องที่ใส่ ----------------
local try = setmetatable({}, { __mode = "k" }) -- โหมดทดสอบใน Studio ใส่ได้ทุกท่า ไม่บันทึก
local function save(plr) local d = P.get(plr); if not d then return end; d.arts = d.arts or {}; d.arts.own = d.arts.own or {}; d.arts.wear = d.arts.wear or {}; return d.arts end
function A.own(plr, id) local a = save(plr); return a and (a.own[id] == true) end
local function wear(plr) if P.free(plr) then try[plr] = try[plr] or table.clone(save(plr).wear); return try[plr] end; local a = save(plr); return a and a.wear or {} end
function P.artState(plr) local a = save(plr); return a and { own = a.own, wear = wear(plr) } or nil end
function A.wear(plr, slot, id)
	if type(slot) ~= "number" or slot % 1 ~= 0 or slot < 1 or slot > X.SLOTS or not save(plr) then return end
	if os.clock() - (get(plr).fight or -9) < 5 then P.notify(plr, "กำลังสู้อยู่ พัก 5 วินาทีแล้วค่อยเปลี่ยนท่า", "bad"); return end
	local w = wear(plr)
	if id == nil or id == false then w[tostring(slot)] = nil; P.push(plr); return true end
	if type(id) ~= "string" or not X.list[id] or not (P.free(plr) or A.own(plr, id)) then return end
	for i = 1, X.SLOTS do if w[tostring(i)] == id then w[tostring(i)] = nil end end
	w[tostring(slot)] = id; P.push(plr); return true
end
-- ผ่านด่านแล้วได้วิชา ใส่ช่องว่างให้เอง
function A.learn(plr, id)
	local a = save(plr); if not (a and X.list[id]) or a.own[id] then return end
	a.own[id] = true
	local w = wear(plr); local on; for i = 1, X.SLOTS do if w[tostring(i)] == id then on = true end end
	if not on then for i = 1, X.SLOTS do if not w[tostring(i)] then w[tostring(i)] = id; break end end end
	RS.Event:FireClient(plr, "artgot", id); P.push(plr)
	return true
end

---------------- ท่า ----------------
local CAST = {}
function CAST.fist(c, k)
	F.hold(c.plr, 0.7); show(c.plr, "fist", { dir = c.dir, r = k.r })
	task.delay(0.26, function() local _, r = T.live(c.plr); if not r then return end; c.pos = r.Position; for _, e in ipairs(E.within(c.pos, c.dir, k.r, k.arc, c.plr)) do T.hit(c, e, k.power, { heavy = true, stun = k.stun }) end end)
end
function CAST.tiger(c, k)
	local d = math.min(k.dist, math.max(8, flat(c.at - c.pos).Magnitude))
	F.hold(c.plr, 0.8); F.guardTime(c.plr, 0.5); show(c.plr, "tiger", { dir = c.dir, dist = d, r = k.r })
	task.delay(0.5, function() local _, r = T.live(c.plr); if not r then return end; c.pos = r.Position + c.dir * 3; for _, e in ipairs(E.within(c.pos, c.dir, k.r, 360, c.plr)) do T.hit(c, e, k.power, { heavy = true }) end end)
end
function CAST.fire(c, k)
	F.hold(c.plr, 0.9); show(c.plr, "fire", { dir = c.dir, r = k.r })
	for i = 1, 3 do
		task.delay(0.1 + i * 0.2, function()
			local _, r = T.live(c.plr); if not r then return end; c.pos = r.Position
			for _, e in ipairs(E.within(c.pos, c.dir, k.r, k.arc, c.plr)) do
				T.hit(c, e, k.power / 3, { push = false, heavy = i == 3 })
				local till = os.clock() + k.time; local on = (e.flameTill or 0) > os.clock(); e.flameTill = till
				if not on then
					show(c.plr, "fire", { foe = e.model, t = k.time })
					task.spawn(function() while os.clock() < e.flameTill do task.wait(0.5); if e.hum.Health <= 0 or not c.plr.Parent then return end; E.damage(c.plr, e, math.max(1, math.floor(c.base * k.burn / 2 + 0.5)), { dot = true }) end end)
				end
			end
		end)
	end
end
local function unveil(plr) local s = get(plr); if s.hide then s.hide = nil; show(plr, "shade", { off = true }) end end
function CAST.shade(c, k)
	local s = get(c.plr); local mark = { till = os.clock() + k.time }; s.hide = mark
	for _, e in pairs(E.list) do if e.target == c.plr and not e.data.boss then e.target = nil end end
	show(c.plr, "shade", { t = k.time }); task.delay(k.time, function() if get(c.plr).hide == mark then unveil(c.plr) end end)
end
function CAST.stone(c, k) local s = get(c.plr); s.stone = os.clock() + k.time; show(c.plr, "stone", { t = k.time }) end
function CAST.hawk(c, k)
	local list = T.nearest(c, k.r, 8); local best, score
	for _, e in ipairs(list) do local n = (e.root.Position - c.at).Magnitude; if not score or n < score then best, score = e, n end end
	F.hold(c.plr, 0.4); show(c.plr, "hawk", { foe = best and best.model, at = best and best.root.Position or c.at, t = k.time })
	if best then task.delay(0.55, function()
		if best.hum.Health <= 0 then return end
		T.hit(c, best, k.power, { heavy = true }); best.curse, best.curseTill = k.more, os.clock() + k.time
	end) end
end
function CAST.naga(c, k)
	F.hold(c.plr, 0.7); show(c.plr, "naga", { dir = c.dir, dist = k.dist, wide = k.wide, t = 0.8 })
	local done = {}
	for i = 1, 4 do task.delay(0.1 + i * 0.16, function()
		for _, e in ipairs(T.lane(c.pos, c.dir, k.dist * i / 4, k.wide, c.plr)) do
			if not done[e] then
				done[e] = true; T.hit(c, e, k.power, { push = false, heavy = true })
				if not e.data.boss and e.hum.Health > 0 then E.stagger(e, 0.9); e.root.AssemblyLinearVelocity = c.dir * 62 + V3(0, 26, 0) end
			end
		end
	end) end
end
function CAST.bolt(c, k)
	F.hold(c.plr, 0.6)
	local list, used, from = {}, {}, nil
	for i = 1, k.n do
		local best, score
		for _, e in ipairs(i == 1 and T.nearest(c, k.r, 12) or E.within(from, c.dir, k.jump, 360, c.plr)) do
			local d = i == 1 and (e.root.Position - c.at).Magnitude or (e.root.Position - from).Magnitude
			if not used[e] and e.hum.Health > 0 and (not score or d < score) then best, score = e, d end
		end
		if not best then break end
		used[best] = true; from = best.root.Position; table.insert(list, best)
	end
	local seen = {}; for i, e in ipairs(list) do seen[i] = { e.model, e.root.Position } end
	show(c.plr, "bolt", { list = seen, at = c.at })
	for i, e in ipairs(list) do task.delay(0.35 + i * 0.22, function() T.hit(c, e, k.power * (1 - (i - 1) * 0.15), { heavy = true, stun = k.stun, push = false }) end) end
end

---------------- ผลที่ติดตัว ----------------
local block = F.block
function F.block(plr, hum, n, e, far)
	n = block(plr, hum, n, e, far); get(plr).fight = os.clock()
	local s = st[plr]; if s and os.clock() < (s.stone or 0) then return n * (1 - X.list.stone.guard) end
	return n
end
local veil = E.veil
function E.veil(plr) local s = st[plr]; return s and s.hide and math.huge or veil(plr) end -- หายตัว: ศัตรูไม่เลือกเป็นเป้า
local boost = E.boost
function E.boost(plr, e, n, opt)
	n = boost(plr, e, n, opt); if not opt.dot then get(plr).fight = os.clock() end
	local s = st[plr]; if s and s.hide and not opt.dot then unveil(plr); return n * X.list.shade.first end
	return n
end

function A.inSlot(plr, slot) return save(plr) and wear(plr)[tostring(slot)] end
function A.cast(plr, slot, id, at)
	local k = X.list[id]; local char, root, hum = T.live(plr); if not (k and char) then return end
	local function no(text) RS.Event:FireClient(plr, "cool", slot, 0); if text then P.notify(plr, text, "bad") end end
	if plr:GetAttribute("Dressing") or (plr:GetAttribute("Trial") or "fist") ~= "fist" or root.Anchored or hum.SeatPart then return no() end
	if char:GetAttribute("Mount") then return no("ลงจากหลังสัตว์ก่อน จึงใช้ท่าได้") end
	local w, wid = F.held(char); w = w or G.fist
	local s, now = get(plr), os.clock()
	if now < (s.cd[id] or 0) - 0.15 then RS.Event:FireClient(plr, "cool", slot, s.cd[id] - now); return end
	s.cd[id] = now + k.cd
	if typeof(at) ~= "Vector3" or at ~= at or at.Magnitude > 1e5 then at = root.Position + root.CFrame.LookVector * 20 end
	local dir = flat(at - root.Position); dir = dir.Magnitude > 0.5 and dir.Unit or flat(root.CFrame.LookVector).Unit
	CAST[id]({ plr = plr, char = char, class = "art", s = s, pos = root.Position, dir = dir, at = at, w = w, base = F.power(plr, w, wid) }, k)
	RS.Event:FireClient(plr, "cool", slot, k.cd)
	return true
end
function A.reset(plr) local s = get(plr); s.cd, s.fight = {}, nil end -- ใช้ตอนทดสอบ
local cast = S.cast
function S.cast(plr, slot, at)
	if plr:GetAttribute("WarGate") then return cast(plr, slot, at) end
	local id = type(slot) == "number" and A.inSlot(plr, slot); if id then return A.cast(plr, slot, id, at) end
	if type(slot) == "number" and slot >= 1 and slot <= X.SLOTS then RS.Event:FireClient(plr, "cool", slot, 0); P.notify(plr, "ช่องนี้ยังว่าง ไปเรียนกับอาจารย์ แล้วเลือกท่าใส่ช่อง (ปุ่ม U)", "bad") end
end
return A
