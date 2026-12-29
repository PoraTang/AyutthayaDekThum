-- บอกว่าเควสแต่ละอันต้องไปที่ไหนต่อ (ใช้กับเส้นนำทาง แผนที่ และบทสนทนา)
local G = require(script.Parent.GameData)
local Map = require(script.Parent.MapData)
local Q = { npc = {} }
for _, n in ipairs(Map.npcs) do Q.npc[n[1]] = { name = n[2], pos = Vector3.new(n[4], n[5], n[6]) } end

local DIRS = { "ตะวันออก", "ตะวันออกเฉียงใต้", "ใต้", "ตะวันตกเฉียงใต้", "ตะวันตก", "ตะวันตกเฉียงเหนือ", "เหนือ", "ตะวันออกเฉียงเหนือ" }
function Q.direction(from, to)
	return DIRS[math.floor(math.deg(math.atan2(to.Z - from.Z, to.X - from.X)) / 45 + 0.5) % 8 + 1]
end
function Q.meters(studs) return math.max(1, math.floor(studs * 0.28 + 0.5)) end
-- ชื่อสถานที่ที่ใกล้ที่สุด
function Q.place(pos)
	local best, bd = nil, 420
	for _, l in ipairs(Map.labels) do
		if not l[1]:find("แม่น้ำ", 1, true) then
			local d = math.sqrt((l[2] - pos.X) ^ 2 + (l[3] - pos.Z) ^ 2)
			if d < bd then best, bd = l[1], d end
		end
	end
	return best or "นอกเมือง"
end
local function nearest(list, from, skip)
	local best, bd
	for i, p in ipairs(list) do
		local d = (p - from).Magnitude
		if not (skip and skip(i)) and (not bd or d < bd) then best, bd = p, d end
	end
	return best
end
local function flat(list, y)
	local t = {}
	for i, p in ipairs(list) do t[i] = Vector3.new(p[1], y or 0, p[2]) end
	return t
end
local ores, oreIndex = {}, {}
for i, o in ipairs(Map.ores) do
	ores[o[1]] = ores[o[1]] or {}; oreIndex[o[1]] = oreIndex[o[1]] or {}
	table.insert(ores[o[1]], Vector3.new(o[2], 0, o[3])); table.insert(oreIndex[o[1]], i - 1)
end
local herbs, elephants, cannons, haunts = flat(Map.herbs), flat(Map.elephants), {}, {}
for i, c in ipairs(Map.cannons) do cannons[i] = Vector3.new(c[1], c[2], c[3]) end
for i, g in ipairs(Map.ghosts) do haunts[i] = Vector3.new(g[1], 0, g[2]) end
-- ผีสุ่มที่เกิด: ใช้ตำแหน่งจริงที่เซิร์ฟเวอร์บอก (Haunts)
local function ghostsNow()
	local t = {}; for x, z in (workspace:GetAttribute("Haunts") or ""):gmatch("(%-?%d+),(%-?%d+)") do table.insert(t, Vector3.new(tonumber(x), 0, tonumber(z))) end
	return t
end
local lairs = {}
for _, b in ipairs(Map.bosses) do lairs[b[1]] = Vector3.new(b[2], 0, b[3]) end
Q.lairs = lairs

local function npcTarget(id, text)
	local n = Q.npc[id]
	return { pos = n.pos, text = (text or "ไปหา") .. n.name, place = Q.place(n.pos), npc = id }
end
function Q.isReady(q, active, items)
	if q.kind == "multi" then
		for i, t in ipairs(q.tasks) do if G.taskHave(q, i, active, items) < t.count then return false end end
		return true
	end
	if q.kind == "collect" then
		for id, n in pairs(q.items) do if (items[id] or 0) < n then return false end end
		return true
	end
	return q.kind ~= "talk" and (type(active) == "number" and active or 0) >= q.count
end
-- active = ความคืบหน้า, items = ของในกระเป๋า, from = ตำแหน่งผู้เล่น
-- empty(kind, index) = ฟังก์ชันบอกว่าแร่/สมุนไพรลูกนั้นหมดอยู่ไหม (ไม่ใส่ก็ได้)
function Q.target(q, active, items, from, night, empty)
	if q.kind == "talk" then return npcTarget(q.target) end
	-- เควสรายวัน: ไปที่แร่หรือสมุนไพรที่ใกล้ที่สุด / ค่ายโจรที่ใกล้ที่สุด
	if q.kind == "gather" then return Q.target({ kind = "collect", items = { [q.target] = 1e9 } }, 0, {}, from, night, empty) end
	if q.target == "bandit" then
		local best, bd; for _, c in ipairs(Map.camps) do local d = (Vector3.new(c.pos[1], 0, c.pos[2]) - from).Magnitude; if (c.kind == "burma" or c.kind == "khmer" or c.kind == "lao") and (not bd or d < bd) then best, bd = c.kind, d end end
		return Q.target({ kind = "kill", target = best, count = 1 }, 0, items, from, night, empty)
	end
	if Q.isReady(q, active, items) then return npcTarget(q.deliver or q.npc, q.deliver and "ไปหา" or "กลับไปส่งเควสกับ") end
	local t
	if q.kind == "multi" then
		-- พาไปงานย่อยแรกที่ยังไม่เสร็จ
		for i, w in ipairs(q.tasks) do
			local have = G.taskHave(q, i, active, items)
			if have < w.count then
				if w.kind == "item" then return Q.target({ kind = "collect", npc = q.npc, items = { [w.id] = w.count } }, 0, items, from, night, empty) end
				return Q.target({ kind = w.kind, npc = q.npc, target = w.target, count = w.count }, have, items, from, night, empty)
			end
		end
	end
	if q.kind == "collect" then
		for _, id in ipairs(G.itemOrder) do
			local need = q.items[id]
			local item = G.items[id]
			if need and (items[id] or 0) < need and id ~= "herb" and not ores[id] then
				-- ของที่ไม่ได้ขุด: ซื้อที่ตลาด หรือได้จากศัตรู
				if item.enemy then return Q.target({ kind = "kill", npc = q.npc, target = item.enemy, count = 1 }, 0, items, from, night, empty) end
				return npcTarget(G.shopNpc, "ซื้อ" .. item.name .. "กับ")
			elseif need and (items[id] or 0) < need then
				local list = id == "herb" and herbs or ores[id]
				local skip = empty and function(i) return empty(id, id == "herb" and i - 1 or oreIndex[id][i]) end
				t = { pos = nearest(list, from, skip) or nearest(list, from), text = (id == "herb" and "เก็บ" or "ขุด") .. G.items[id].name, resource = true }
				break
			end
		end
	elseif q.kind == "kill" and q.target == "ghost" then
		t = { pos = night and nearest(ghostsNow(), from) or nearest(haunts, from), text = night and "ปราบผีที่ใกล้ที่สุด" or "ปราบผี", enemy = "ghost" }
		if not night then t.note = "ผีออกเฉพาะกลางคืน (18:30 น. เป็นต้นไป)" end
	elseif q.kind == "kill" and lairs[q.target] then
		local e = G.enemies[q.target]
		t = { pos = lairs[q.target], text = "ล้มบอส " .. e.name, enemy = q.target }
		if e.night and not night then t.note = "บอสตัวนี้ออกเฉพาะกลางคืน (18:30 น. เป็นต้นไป)" end
	elseif q.kind == "kill" then
		for _, c in ipairs(Map.camps) do
			if c.kind == q.target then t = { pos = Vector3.new(c.pos[1], 0, c.pos[2]), text = "ปราบ" .. G.enemies[q.target].name, enemy = q.target } end
		end
	elseif q.kind == "raid" then t = { pos = Vector3.new(Map[q.target].hall[1], 0, Map[q.target].hall[2]), text = "ป้องกันบ้านสีทา", enemy = "raid" }
	elseif q.kind == "cannon" then t = { pos = nearest(cannons, from), text = "ขึ้นยิงปืนใหญ่" }
	elseif q.kind == "ride" then t = { pos = nearest(elephants, from), text = "ขึ้นขี่ช้าง" }
	elseif q.kind == "lead" then -- ตำแหน่งช้างที่หลงมาจากเซิร์ฟเวอร์ (LeadSpot) ถ้าขี่อยู่ให้พากลับคอก
		local me = game:GetService("Players").LocalPlayer; local s = me and me:GetAttribute("LeadSpot")
		t = s and { pos = s, text = "ตามหาช้างที่หลงป่า" } or { pos = Vector3.new(Map.herd[1], 0, Map.herd[2]), text = "ขี่ช้างกลับคอก" }
	elseif q.kind == "tame" then -- ม้าอยู่ตรงไหนเซิร์ฟเวอร์เป็นคนบอก (HorseSpot)
		local me = game:GetService("Players").LocalPlayer; local s = me and me:GetAttribute("HorseSpot")
		t = { pos = s or Vector3.new(Map.sita.out[1], 0, Map.sita.out[2]), text = "ตามรอยกีบไปหาม้า" }
	elseif q.kind == "haul" then
		local me = game:GetService("Players").LocalPlayer
		if me and me:GetAttribute("Loaded") then t = { pos = Vector3.new(Map.spawn[1], 0, Map.spawn[2]), text = "ขับเกวียนไปตลาดกลางเมือง" }
		else t = { pos = Vector3.new(Map.cartSpot[1], 0, Map.cartSpot[2]), text = "ขึ้นเกวียนที่ท่าสำเภา" } end
	end
	t.place = Q.place(t.pos)
	return t
end
function Q.rewardText(q)
	local r, t = q.reward, {}
	if r.money then table.insert(t, r.money .. " " .. G.MONEY) end
	if r.xp then table.insert(t, r.xp .. " XP") end
	if r.armor then local a = G.armors[r.armor]; table.insert(t, a.name .. " (เลือด +" .. a.hp .. " ความอึด +" .. a.stamina .. " พลัง +" .. math.floor(a.power * 100 + 0.5) .. "%)") end
	if r.weapon then table.insert(t, G.weapons[r.weapon].name) end
	for id, n in pairs(r.item or {}) do table.insert(t, G.items[id].name .. " x" .. n) end
	return table.concat(t, "  ·  ")
end
return Q
