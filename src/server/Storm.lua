-- พายุ: มาเป็นรอบ ๆ แบบสุ่ม แต่ละรอบสุ่มว่าผีพายุตัวไหนจะโผล่ (ชื่อและค่าต่าง ๆ อยู่ใน GameData, ท่าอยู่ใน Enemies.lua)
local RS = game:GetService("ReplicatedStorage")
local Run = game:GetService("RunService")
local G = require(RS.Shared.GameData)
local E = require(script.Parent.Enemies)
local S = { on = false, id = 0 }
-- นาที: พายุลูกแรก, เว้นระหว่างลูก, ความยาวของพายุ   ใน Studio ลูกแรกมาเร็วเพื่อให้ลองได้เลย
local FIRST, GAP, LONG = Run:IsStudio() and { 1.5, 2 } or { 6, 10 }, { 11, 18 }, 5
local rng = Random.new()
local function tell(t, tone) RS.Event:FireAllClients("notify", t, tone) end
-- ส่วนใหญ่มา 1-2 ตัว นาน ๆ ครั้งมา 3 ตัว  ไม่ซ้ำกัน และไม่เอาชุดเดิมจากพายุลูกก่อน
local last = {}
local function pick()
	local pool, n, out = {}, ({ 1, 1, 1, 2, 2, 2, 3 })[rng:NextInteger(1, 7)], {}
	for _, k in ipairs(G.stormGhosts) do if not last[k] then table.insert(pool, k) end end
	for _ = 1, math.min(n, #pool) do table.insert(out, table.remove(pool, rng:NextInteger(1, #pool))) end
	last = {}; for _, k in ipairs(out) do last[k] = true end
	return out
end
local function hot() for _, e in ipairs(E.storms()) do if os.clock() - (e.hitAt or -99) < 20 then return true end end return false end
-- kinds = กำหนดตัวเองได้ (ใช้ตอนทดสอบ)
function S.start(kinds, secs)
	if S.on then return end
	S.on, S.id = true, S.id + 1; local id = S.id; kinds = kinds or pick()
	workspace:SetAttribute("Storm", true); tell("ลมแรงขึ้น ฟ้ามืดลง... พายุกำลังมา", "bad")
	task.wait(12); if S.id ~= id then return end
	for _, k in ipairs(kinds) do local e = E.haunt(k); RS.Event:FireAllClients("omen", k, e.root.Position) end
	local t0, all = os.clock(), nil; secs = secs or LONG * 60
	while S.id == id do
		task.wait(1); local t = os.clock() - t0
		if #E.storms() == 0 then all = all or t; if t - all > 25 then break end else all = nil end
		if t > secs and not hot() or t > secs + 300 then break end -- กำลังสู้กันอยู่ พายุรอให้อีกไม่เกิน 5 นาที
	end
	if S.id == id then S.stop() end
end
function S.stop()
	if not S.on then return end
	local left = #E.storms() > 0
	S.on, S.id = false, S.id + 1; workspace:SetAttribute("Storm", nil); E.stormEnd()
	tell(left and "พายุสงบแล้ว ผีพายุหายไปกับสายฝน" or "พายุสงบแล้ว", "good")
end
function S.run()
	task.spawn(function()
		task.wait(rng:NextNumber(FIRST[1], FIRST[2]) * 60)
		while true do
			while workspace:GetAttribute("Siege") do task.wait(10) end -- ไม่ให้ชนกับพม่าบุกกรุง
			if S.auto ~= false then S.start() end
			task.wait(rng:NextNumber(GAP[1], GAP[2]) * 60)
		end
	end)
end
return S
