-- ระบบเควสและบทสนทนา NPC
local RS = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local K = require(RS.Shared.Classes)
local YT = require(RS.Shared.Yantra)
local Q = { npcs = {} }

local function available(d, q)
	if d.active[q.id] or q.after and not d.done[q.after] or q.level and d.level < q.level or q.foal and not P.foal(d) then return false end
	if q.path then return d.path ~= q.path end -- เควสเรียนอาคมทำซ้ำได้เพื่อเปลี่ยนสาย
	return not d.done[q.id]
end
function Q.ready(d, q)
	if q.kind == "collect" then
		for id, n in pairs(q.items) do if (d.items[id] or 0) < n then return false end end
		return true
	end
	if q.kind == "multi" then
		for i, t in ipairs(q.tasks) do if G.taskHave(q, i, d.active[q.id], d.items) < t.count then return false end end
		return true
	end
	return (d.active[q.id] or 0) >= q.count
end
local function hits(kind, t, target) return t.kind == kind and (t.target == nil or t.target == target or (t.target == "ghost" and G.enemies[target] and G.enemies[target].ghost)) end
function P.markers(plr)
	local d, m = P.get(plr), {}
	for _, q in ipairs(G.quests) do
		if d.active[q.id] then
			if q.kind == "talk" then m[q.target] = "?" elseif Q.ready(d, q) then m[q.deliver or q.npc] = "?" end
		elseif available(d, q) and not m[q.npc] then m[q.npc] = "!" end
	end
	return m
end
local function finish(plr, q)
	local d = P.get(plr)
	for id, n in pairs(q.items or {}) do P.addItem(plr, id, -n) end
	for _, t in ipairs(q.tasks or {}) do if t.kind == "item" then P.addItem(plr, t.id, -t.count) end end
	d.active[q.id] = nil
	d.done[q.id] = true
	if q.path then
		local old = d.path
		d.path = q.path
		if old and old ~= q.path then P.notify(plr, "ล้างวิชา" .. G.pathNames[old] .. "เดิมแล้ว", "bad") end
		P.notify(plr, "ตอนนี้คุณเป็นศิษย์" .. G.pathNames[q.path], "good")
	end
	local r = q.reward
	if r.weapon and d.weapons[r.weapon] then
		r = table.clone(r)
		r.weapon, r.money = nil, (r.money or 0) + G.duplicateWeaponMoney
		P.notify(plr, "มี" .. G.weapons[q.reward.weapon].name .. "อยู่แล้ว รับเป็นเงินแทน")
	end
	RS.Event:FireClient(plr, "quest", "done", q.id, r)
	P.reward(plr, r)
	if q.forge and q.reward.weapon then Q.arm(plr, q.reward.weapon) end
end
-- ช่างยื่นอาวุธให้ถึงมือ
function Q.arm(plr, id)
	local h, bag = plr.Character and plr.Character:FindFirstChildOfClass("Humanoid"), plr:FindFirstChildOfClass("Backpack")
	if not (h and bag) or h.Health <= 0 or h.SeatPart then return end
	for _, t in ipairs(bag:GetChildren()) do if t:GetAttribute("WeaponId") == id then h:EquipTool(t); return end end
end
function Q.progress(plr, kind, target, n)
	local d = P.get(plr)
	if not d then return end
	local changed
	for id, have in pairs(d.active) do
		local q = G.questById[id]
		if q and q.kind == "multi" then
			if type(have) ~= "table" then have = {}; for i in ipairs(q.tasks) do have[i] = 0 end; d.active[id] = have end
			for i, t in ipairs(q.tasks) do
				if hits(kind, t, target) and (have[i] or 0) < t.count then
					have[i] = math.min(t.count, (have[i] or 0) + (n or 1)); changed = true
					if Q.ready(d, q) then RS.Event:FireClient(plr, "quest", "ready", id) end
				end
			end
		elseif q and q.kind == kind and have < q.count and (q.target == nil or q.target == target or (q.target == "ghost" and G.enemies[target] and G.enemies[target].ghost)) then
			d.active[id] = math.min(q.count, have + (n or 1)); changed = true
			if d.active[id] >= q.count then RS.Event:FireClient(plr, "quest", "ready", id) end
		end
	end
	if changed then P.push(plr) end
end
function Q.near(plr, id, dist)
	local npc, char = Q.npcs[id], plr.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	return npc and root and (root.Position - npc:GetPivot().Position).Magnitude <= dist
end
local function say(plr, id, text, options, quest)
	local npc = Q.npcs[id]
	options = options or {}
	-- ครูอาชีพ
	local class = K.teach[id]
	if class and P.class(plr) ~= class and P.get(plr).level >= K.LEVEL and (not K.teachPath[id] or P.get(plr).path == K.teachPath[id]) then
		if #options == 0 then options = { { id = "close", label = "ไว้ก่อน" } } end
		table.insert(options, { id = "class:" .. class, label = "ฝึก" .. K.list[class].name })
		text = text .. "\n\n(ฝึกอาชีพ" .. K.list[class].name .. "ได้ที่นี่ " .. (P.get(plr).class and "ค่าเปลี่ยนอาชีพ " .. K.CHANGE .. " " .. G.MONEY or "ครั้งแรกฟรี") .. ")"
	end
	if (id == YT.teacher.white or id == YT.teacher.dark) and (P.free(plr) or P.get(plr).path and YT.teacher[P.get(plr).path] == id) then
		if #options == 0 then options = { { id = "close", label = "ไว้ก่อน" } } end
		table.insert(options, { id = "yant", label = "ลงยันต์" })
	end
	if id == G.shopNpc then
		if #options == 0 then options = { { id = "close", label = "ตกลง" } } end
		table.insert(options, { id = "shop", label = "ดูสินค้า" })
	end
	RS.Event:FireClient(plr, "dialog", { npc = id, name = npc:GetAttribute("DisplayName"), title = npc:GetAttribute("Title"), text = text, options = options, quest = quest })
end
function Q.talk(plr, id)
	local d = P.get(plr)
	if not d then return end
	for _, q in ipairs(G.quests) do
		if d.active[q.id] and q.kind == "talk" and q.target == id then finish(plr, q); say(plr, id, q.finish); return end
	end
	for _, q in ipairs(G.quests) do
		if (q.deliver or q.npc) == id and d.active[q.id] and q.kind ~= "talk" and Q.ready(d, q) then finish(plr, q); say(plr, id, q.finish); return end
	end
	for _, q in ipairs(G.quests) do
		if q.npc == id and available(d, q) then
			if q.night and not G.isNight(Lighting.ClockTime) then say(plr, id, "กลางวันแสก ๆ แบบนี้ไม่มีอะไรให้สอน... กลับมาตอนกลางคืน"); return end
			local text = q.offer
			if q.path and d.path then text = text .. "\n\n(คุณอยู่" .. G.pathNames[d.path] .. " ถ้าเปลี่ยนสายจะเสียวิชาเดิม)" end
			say(plr, id, text, { { id = "accept:" .. q.id, label = "รับเควส" }, { id = "close", label = "ไว้ก่อน" } }, q.id)
			return
		end
	end
	for _, q in ipairs(G.quests) do
		if q.npc == id and d.active[q.id] then say(plr, id, "เรื่องที่ฝากไว้เป็นอย่างไรบ้าง: " .. q.title .. "\n\n" .. q.offer, { { id = "drop:" .. q.id, label = "ยกเลิกเควส" }, { id = "close", label = "ไปทำต่อ" } }, q.id); return end
	end
	-- เควสชุดพิเศษที่ยังรับไม่ได้: บอกว่าขาดอะไร
	for _, q in ipairs(G.quests) do
		if q.npc == id and q.level and not d.done[q.id] and not d.active[q.id] then
			local why = d.level < q.level and "ต้องเลเวล " .. q.level .. " ขึ้นไป" or "ต้องทำเควส " .. G.questById[q.after].title .. " ให้สำเร็จก่อน"
			say(plr, id, (G.idle[id] or "สวัสดี") .. "\n\n(ข้ายังมีงานใหญ่ชื่อ " .. q.title .. " แต่เจ้า" .. why .. ")"); return
		end
	end
	say(plr, id, G.idle[id] or "สวัสดี", id == "bua" and { { id = "intro", label = "เล่าเรื่องคืนนั้นให้ฟังหน่อย" }, { id = "close", label = "ไว้ก่อน" } } or nil)
end
function Q.choose(plr, npcId, option)
	local d = P.get(plr)
	if not d or type(npcId) ~= "string" or type(option) ~= "string" or not Q.near(plr, npcId, 26) then return end
	if option == "yant" then
		if npcId == YT.teacher.white or npcId == YT.teacher.dark then RS.Event:FireClient(plr, "yantopen") end
		return
	end
	if option == "shop" then
		if npcId == G.shopNpc then RS.Event:FireClient(plr, "shop") end
		return
	end
	if option == "intro" then if npcId == "bua" and Q.film then Q.film(plr) end; return end -- ดูฉากเปิดเรื่องอีกครั้ง
	local verb, id = option:match("^(%a+):([%w_]+)$")
	if verb == "class" then if K.teach[npcId] == id then Q.learn(plr, npcId) end; return end
	local q = id and G.questById[id]
	if not q or q.npc ~= npcId then return end
	if verb == "accept" and available(d, q) and (not q.night or G.isNight(Lighting.ClockTime)) then
		local n = 0
		for _ in pairs(d.active) do n = n + 1 end
		if n >= G.MAX_QUESTS then P.notify(plr, "รับเควสพร้อมกันได้ไม่เกิน " .. G.MAX_QUESTS .. " เควส", "bad"); return end
		d.active[id] = 0
		if q.kind == "multi" then d.active[id] = {}; for i in ipairs(q.tasks) do d.active[id][i] = 0 end end
		RS.Event:FireClient(plr, "quest", "new", id)
	elseif verb == "drop" then d.active[id] = nil end
	P.push(plr)
end
return Q
