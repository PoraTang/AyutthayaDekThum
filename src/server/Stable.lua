-- โรงม้านายม้า: ซื้อ ลองขี่ เลือกม้าที่จะเรียกด้วยปุ่ม H  (รายชื่อ ราคา และเงื่อนไขอยู่ใน G.horses)
local RS = game:GetService("ReplicatedStorage")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local M = require(script.Parent.Mounts)
local Q = require(script.Parent.Quests)
local S = {}

-- ตอนกด Play ใน Studio ซื้อฟรีทุกตัว แยกจากข้อมูลจริงและไม่บันทึก
local trial = setmetatable({}, { __mode = "k" })
local function data(plr)
	if P.free(plr) then trial[plr] = trial[plr] or { horses = {} }; return trial[plr] end
	return P.get(plr)
end
-- ผู้เล่นใหม่ยังไม่มีม้าบ้านจนกว่าจะจับม้าที่โจรทิ้งไว้ได้ (งานของลุงเส็ง)
function S.locked(plr) local d = P.get(plr); return d ~= nil and P.foal(d) end
function S.has(plr, id)
	local h, d = G.horseById[id], data(plr)
	if not (h and d) then return false end
	if id == "Horse" then return not S.locked(plr) end
	return d.horses[id] == true or (P.tester(plr) and not P.free(plr))
end
function S.current(plr)
	local d = data(plr); local id = d and d.horse
	return id and S.has(plr, id) and id or S.has(plr, "Horse") and "Horse" or nil
end
-- ม้าจากภารกิจ: ครบเงื่อนไขเมื่อไรได้เลย
local function earn(plr)
	local d, own = P.get(plr), data(plr).horses
	for _, h in ipairs(G.horses) do
		if not own[h.id] and (h.quest and d.done[h.quest] or h.boss and (d.count["k_" .. h.boss] or 0) > 0) then
			own[h.id] = true
			task.defer(P.notify, plr, "ได้ " .. h.name .. " แล้ว ไปเลือกที่โรงม้านายม้า", "good")
		end
	end
end
function P.horseState(plr)
	earn(plr)
	local own = {}
	for _, h in ipairs(G.horses) do if S.has(plr, h.id) then own[h.id] = true end end
	return { own = own, pick = S.current(plr) or "Horse" }
end
local function near(plr)
	for id in pairs(G.stableNpc) do if Q.near(plr, id, 30) then return true end end
	P.notify(plr, "ต้องอยู่ใกล้นายม้า", "bad")
	return false
end
function S.open(plr, npc) if P.get(plr) then P.push(plr); RS.Event:FireClient(plr, "horseshop", npc) end end
function S.buy(plr, id)
	local h, d = type(id) == "string" and G.horseById[id], P.get(plr)
	if not (h and d) or not near(plr) then return false end
	local function no(t) P.notify(plr, t, "bad"); return false end
	if S.has(plr, id) then return no("มี" .. h.name .. "อยู่แล้ว") end
	if id == "Horse" then return no("ม้าบ้านได้จาก" .. h.note) end
	if not h.price then return no(h.name .. "ไม่ได้ขาย: " .. h.note) end
	if not P.free(plr) then
		if h.level and d.level < h.level then return no("ต้องเลเวล " .. h.level .. " ขึ้นไป") end
		if d.money < h.price then return no(G.MONEY .. "ไม่พอ ขาดอีก " .. h.price - d.money) end
		d.money = d.money - h.price
	end
	local o = data(plr); o.horses[id] = true; o.horse = id
	P.notify(plr, "ได้ " .. h.name .. " แล้ว กด H เพื่อเรียก", "good")
	P.push(plr)
	return true
end
function S.pick(plr, id)
	if type(id) ~= "string" or not S.has(plr, id) or not near(plr) then return false end
	data(plr).horse = id
	P.notify(plr, "กด H จะเรียก" .. G.horseById[id].name, "good")
	P.push(plr)
	return true
end
function S.try(plr, id)
	local h = type(id) == "string" and G.horseById[id]
	if not (h and P.get(plr)) or not near(plr) then return false end
	M.mount(plr, id)
	local r = M.riding[plr]
	if not r or r.kind ~= id then return false end
	if S.has(plr, id) then return true end
	RS.Event:FireClient(plr, "horsetry", id, G.HORSE_TRY)
	task.delay(G.HORSE_TRY, function()
		if M.riding[plr] == r then M.dismount(plr); P.notify(plr, "หมดเวลาลองขี่ ถูกใจ" .. h.name .. "ก็กลับไปหานายม้า") end
	end)
	return true
end
-- ม้าที่ผูกไว้ในแมพ: ม้าบ้านขี่ได้ทุกคน ม้าอื่นต้องเป็นเจ้าของ (คนทดสอบขี่ได้หมด)
function M.allow(plr, kind)
	local h = G.horseById[kind]
	if not h or S.has(plr, kind) or kind ~= "Horse" and P.tester(plr) then return true end
	if kind == "Horse" then P.notify(plr, "ม้าตัวนี้มีเจ้าของแล้ว ม้าตัวแรกได้จาก" .. h.note, "bad"); return false end
	P.notify(plr, "ยังไม่มี" .. h.name .. " " .. (h.price and "ซื้อได้ที่โรงม้านายม้า" or "ได้จาก" .. h.note), "bad")
	return false
end
return S
