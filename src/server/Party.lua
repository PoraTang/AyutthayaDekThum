-- ปาร์ตี้: ชวนกันได้สูงสุด 4 คน อยู่ใกล้กันตอนปราบศัตรูได้ผลงานเควสด้วยกัน คนที่ไม่ได้ลงมือตีได้ส่วนแบ่ง
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local Q = require(script.Parent.Quests)
local E = require(script.Parent.Enemies)
local T = { MAX = 4, NEAR = 170, SHARE = 0.6, WAIT = 30, BACK = 120 } -- NEAR = ระยะแบ่งผลงาน, SHARE = ส่วนแบ่งของคนที่ไม่ได้ตี, WAIT = คำชวนอยู่กี่วินาที, BACK = หลุดแล้วกลับเข้าทีมเดิมได้กี่วินาที
-- แยกไว้ให้ไฟล์ทดสอบใส่ผู้เล่นจำลองแทนได้
function T.send(plr, ...) RS.Event:FireClient(plr, ...) end
function T.uid(plr) return plr.UserId end
function T.name(plr) return plr.DisplayName end
function T.find(uid) return Players:GetPlayerByUserId(uid) end
local of, asked, gone, serial = {}, {}, {}, 0 -- of[plr] = ทีม, asked[ผู้ถูกชวน][รหัสผู้ชวน] = หมดเวลาเมื่อไร, gone[รหัส] = ทีมที่หลุดออกมา
local function note(plr, text, tone) T.send(plr, "notify", text, tone or "good") end
function T.members(plr) local t = of[plr]; return t and t.list or { plr } end
function T.lead(plr) local t = of[plr]; return t and t.list[1] or plr end
function T.same(a, b) return of[a] ~= nil and of[a] == of[b] end
local function live(plr)
	local c = plr.Character; local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid"); return r, h
end
-- ส่งรายชื่อ เลือด และตำแหน่งให้ทุกคนในทีม (nil = ไม่มีทีมแล้ว)
local function push(t)
	local rows = {}
	for i, m in ipairs(t.list) do
		local r, h = live(m); local d = P.get(m)
		rows[i] = { id = T.uid(m), name = T.name(m), level = d and d.level or 1, hp = h and not m:GetAttribute("Down") and math.floor(h.Health + 0.5) or 0, max = h and math.floor(h.MaxHealth + 0.5) or 1, pos = r and r.Position or nil }
	end
	for _, m in ipairs(t.list) do T.send(m, "party", rows) end
end
local function tell(t, text, tone, skip) for _, m in ipairs(t.list) do if m ~= skip then note(m, text, tone) end end end
local function drop(plr, quiet)
	local t = of[plr]; if not t then return end
	local i = table.find(t.list, plr); local wasLead = i == 1
	table.remove(t.list, i); of[plr] = nil; if not quiet then T.send(plr, "party", nil) end; if plr.Parent then plr:SetAttribute("Party", nil) end
	if #t.list <= 1 and not (quiet and #t.list == 1) then -- เหลือคนเดียว เลิกทีม (ถ้าหลุดจากเกม รอให้กลับก่อน)
		for _, m in ipairs(t.list) do of[m] = nil; T.send(m, "party", nil); m:SetAttribute("Party", nil); note(m, "เหลือคนเดียวแล้ว ปาร์ตี้ยุบ", "bad") end
		t.dead = true; t.list = {}
	else if wasLead and t.list[1] then tell(t, T.name(t.list[1]) .. " เป็นหัวหน้าปาร์ตี้แล้ว") end; push(t) end
	return t
end
local function add(t, plr)
	table.insert(t.list, plr); of[plr] = t; plr:SetAttribute("Party", t.id); asked[plr] = nil; gone[T.uid(plr)] = nil; push(t)
end
function T.invite(plr, uid)
	local who = type(uid) == "number" and T.find(uid); local t = of[plr]
	if not who or who == plr or not P.get(who) then return end
	if t and t.list[1] ~= plr then note(plr, "หัวหน้าปาร์ตี้เท่านั้นที่ชวนเพิ่มได้", "bad"); return end
	if t and #t.list >= T.MAX then note(plr, "ปาร์ตี้เต็มแล้ว (สูงสุด " .. T.MAX .. " คน)", "bad"); return end
	if of[who] and #of[who].list > 1 then note(plr, T.name(who) .. " มีปาร์ตี้อยู่แล้ว", "bad"); return end
	local a = asked[who] or {}; asked[who] = a; local id, now = T.uid(plr), os.clock()
	if a[id] and now < a[id] then note(plr, "ชวน " .. T.name(who) .. " ไปแล้ว รอคำตอบอยู่", "bad"); return end
	a[id] = now + T.WAIT; note(plr, "ชวน " .. T.name(who) .. " เข้าปาร์ตี้แล้ว"); T.send(who, "partyAsk", id, T.name(plr), T.WAIT)
	return true
end
function T.answer(plr, uid, yes)
	local a = asked[plr]; if type(uid) ~= "number" or not (a and a[uid] and os.clock() < a[uid]) then if yes then note(plr, "คำชวนหมดเวลาแล้ว", "bad") end; return end
	a[uid] = nil; local from = T.find(uid); if not from then return end
	if yes ~= true then note(from, T.name(plr) .. " ยังไม่เข้าปาร์ตี้ตอนนี้", "bad"); return end
	if of[plr] then if #of[plr].list > 1 then note(plr, "ต้องออกจากปาร์ตี้เดิมก่อน", "bad"); return end; drop(plr) end
	local t = of[from]
	if t and #t.list >= T.MAX then note(plr, "ปาร์ตี้เต็มแล้ว", "bad"); return end
	if not t then serial = serial + 1; t = { id = serial, list = {} }; add(t, from) end
	add(t, plr); tell(t, T.name(plr) .. " เข้าปาร์ตี้แล้ว"); return true
end
function T.leave(plr) local t = of[plr]; if not t then return end; drop(plr); note(plr, "ออกจากปาร์ตี้แล้ว"); tell(t, T.name(plr) .. " ออกจากปาร์ตี้", "bad"); return true end
function T.kick(plr, uid)
	local t = of[plr]; if not t or t.list[1] ~= plr then return end
	for _, m in ipairs(t.list) do if T.uid(m) == uid and m ~= plr then drop(m); note(m, "หัวหน้านำคุณออกจากปาร์ตี้", "bad"); tell(t, T.name(m) .. " ออกจากปาร์ตี้", "bad"); return true end end
end
-- หลุดจากเกม: เก็บที่ไว้ให้ กลับมาภายใน 2 นาทีเข้าทีมเดิมเอง
function T.left(plr)
	asked[plr] = nil; local uid, name = T.uid(plr), T.name(plr); local t = drop(plr, true); if not t or t.dead then return end
	gone[uid] = { t = t, till = os.clock() + T.BACK }; tell(t, name .. " หลุดจากเกม", "bad")
	task.delay(T.BACK + 1, function() if gone[uid] and gone[uid].t == t then gone[uid] = nil; if #t.list == 1 then local m = t.list[1]; of[m] = nil; t.dead = true; t.list = {}; T.send(m, "party", nil); m:SetAttribute("Party", nil) end end end)
end
function T.back(plr)
	local g = gone[T.uid(plr)]; if not g or os.clock() > g.till or g.t.dead or #g.t.list >= T.MAX or of[plr] then return end
	add(g.t, plr); tell(g.t, T.name(plr) .. " กลับเข้าปาร์ตี้แล้ว"); return true
end
-- คนในทีมที่อยู่ใกล้แต่ไม่ได้ตี ได้ผลงานเควสเต็ม กับเงินและประสบการณ์ส่วนหนึ่ง (คนที่ตีได้เต็มเหมือนเดิม)
function E.share(e, kind)
	local got = {}
	for plr in pairs(e.hurt) do
		local t = of[plr]
		for _, m in ipairs(t and t.list or {}) do
			if not e.hurt[m] and not got[m] and P.get(m) then
				local r, h = live(m)
				if r and h and h.Health > 0 and (r.Position - e.root.Position).Magnitude < T.NEAR then
					got[m] = true; P.reward(m, E.loot(m, e, { money = math.floor((e.data.money or 0) * T.SHARE), xp = math.floor((e.data.xp or 0) * T.SHARE) })); Q.progress(m, "kill", kind)
				end
			end
		end
	end
end
function T.start()
	Players.PlayerRemoving:Connect(T.left)
	Players.PlayerAdded:Connect(function(plr) local t0 = os.clock(); while not P.get(plr) and plr.Parent and os.clock() - t0 < 60 do task.wait(0.5) end; if plr.Parent then task.wait(2); T.back(plr) end end)
	task.spawn(function() while true do task.wait(0.6); local seen = {}; for _, t in pairs(of) do if not seen[t] and #t.list > 0 then seen[t] = true; push(t) end end end end)
end
return T
