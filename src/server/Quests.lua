-- ระบบเควสและบทสนทนา NPC
local RS = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local Q = { npcs = {} }

local function available(d, q)
	if d.active[q.id] then return false end
	if q.path then return d.path ~= q.path end -- เควสเรียนอาคมทำซ้ำได้เพื่อเปลี่ยนสาย
	return not d.done[q.id]
end
function Q.ready(d, q)
	if q.kind == "collect" then
		for id, n in pairs(q.items) do if (d.items[id] or 0) < n then return false end end
		return true
	end
	return (d.active[q.id] or 0) >= q.count
end
function P.markers(plr)
	local d, m = P.get(plr), {}
	for _, q in ipairs(G.quests) do
		if d.active[q.id] then
			if q.kind == "talk" then m[q.target] = "?" elseif Q.ready(d, q) then m[q.npc] = "?" end
		elseif available(d, q) and not m[q.npc] then m[q.npc] = "!" end
	end
	return m
end
local function finish(plr, q)
	local d = P.get(plr)
	for id, n in pairs(q.items or {}) do P.addItem(plr, id, -n) end
	d.active[q.id] = nil
	d.done[q.id] = true
	if q.path then
		local old = d.path
		d.path = q.path
		if old and old ~= q.path then P.notify(plr, "ล้างวิชา" .. G.pathNames[old] .. "เดิมแล้ว", "bad") end
		P.notify(plr, "ตอนนี้คุณเป็นศิษย์" .. G.pathNames[q.path], "good")
	end
	P.reward(plr, q.reward)
end
function Q.progress(plr, kind, target, n)
	local d = P.get(plr)
	if not d then return end
	local changed
	for id, have in pairs(d.active) do
		local q = G.questById[id]
		if q and q.kind == kind and have < q.count and (q.target == nil or q.target == target or (q.target == "ghost" and G.enemies[target] and G.enemies[target].ghost)) then
			d.active[id] = math.min(q.count, have + (n or 1)); changed = true
			if d.active[id] >= q.count then P.notify(plr, "เควสครบแล้ว กลับไปส่ง: " .. q.title, "good") end
		end
	end
	if changed then P.push(plr) end
end
local function near(plr, id, dist)
	local npc, char = Q.npcs[id], plr.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	return npc and root and (root.Position - npc:GetPivot().Position).Magnitude <= dist
end
local function say(plr, id, text, options)
	local npc = Q.npcs[id]
	RS.Event:FireClient(plr, "dialog", { npc = id, name = npc:GetAttribute("DisplayName"), title = npc:GetAttribute("Title"), text = text, options = options or {} })
end
function Q.talk(plr, id)
	local d = P.get(plr)
	if not d then return end
	for _, q in ipairs(G.quests) do
		if d.active[q.id] and q.kind == "talk" and q.target == id then finish(plr, q); say(plr, id, q.finish); return end
	end
	for _, q in ipairs(G.quests) do
		if q.npc == id and d.active[q.id] and q.kind ~= "talk" and Q.ready(d, q) then finish(plr, q); say(plr, id, q.finish); return end
	end
	for _, q in ipairs(G.quests) do
		if q.npc == id and available(d, q) then
			if q.night and not G.isNight(Lighting.ClockTime) then say(plr, id, "กลางวันแสก ๆ แบบนี้ไม่มีอะไรให้สอน... กลับมาตอนกลางคืน"); return end
			local text = q.offer
			if q.path and d.path then text = text .. "\n\n(คุณอยู่" .. G.pathNames[d.path] .. " ถ้าเปลี่ยนสายจะเสียวิชาเดิม)" end
			say(plr, id, text, { { id = "accept:" .. q.id, label = "รับเควส" }, { id = "close", label = "ไว้ก่อน" } })
			return
		end
	end
	for _, q in ipairs(G.quests) do
		if q.npc == id and d.active[q.id] then say(plr, id, "เรื่องที่ฝากไว้เป็นอย่างไรบ้าง: " .. q.title .. "\n\n" .. q.offer, { { id = "drop:" .. q.id, label = "ยกเลิกเควส" }, { id = "close", label = "ไปทำต่อ" } }); return end
	end
	say(plr, id, G.idle[id] or "สวัสดี")
end
function Q.choose(plr, npcId, option)
	local d = P.get(plr)
	if not d or type(npcId) ~= "string" or type(option) ~= "string" or not near(plr, npcId, 26) then return end
	local verb, id = option:match("^(%a+):([%w_]+)$")
	local q = id and G.questById[id]
	if not q or q.npc ~= npcId then return end
	if verb == "accept" and available(d, q) and (not q.night or G.isNight(Lighting.ClockTime)) then
		local n = 0
		for _ in pairs(d.active) do n = n + 1 end
		if n >= 6 then P.notify(plr, "รับเควสพร้อมกันได้ไม่เกิน 6 เควส", "bad"); return end
		d.active[id] = 0
		P.notify(plr, "รับเควส: " .. q.title, "good")
	elseif verb == "drop" then d.active[id] = nil end
	P.push(plr)
end
return Q
