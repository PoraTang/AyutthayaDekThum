-- เควสรายวันฝั่งเซิร์ฟเวอร์: นับผลงาน จ่ายรางวัลทันทีที่ครบ และเปลี่ยนงานเมื่อขึ้นวันใหม่
local RS, Players = game:GetService("ReplicatedStorage"), game:GetService("Players")
local D = require(RS.Shared.Daily)
local P, Q = require(script.Parent.Profiles), require(script.Parent.Quests)
local R = {}
function R.now() return os.time() end -- ไฟล์ทดสอบเปลี่ยนวันตรงนี้
-- d.daily = { day = วันที่, lv = เลเวลตอนเริ่มวัน, have = { 0, 0, 0 }, all = ได้โบนัสแล้ว }
function R.state(d)
	local day, s = D.today(R.now()), d.daily
	if type(s) ~= "table" or s.day ~= day or type(s.have) ~= "table" or #s.have ~= D.COUNT then
		s = { day = day, lv = d.level, have = {} }; for i = 1, D.COUNT do s.have[i] = 0 end
		d.daily = s; return s, true
	end
	return s
end
function P.dailyState(plr) local d = P.get(plr); return d and (R.state(d)) end
function R.progress(plr, kind, target, n)
	local d = P.get(plr); if not d then return end
	local s = R.state(d); local list, paid, moved = D.pick(s.day, s.lv), {}, false
	for i, q in ipairs(list) do
		if s.have[i] < q.count and D.hits(q, kind, target) then
			s.have[i] = math.min(q.count, s.have[i] + (n or 1)); moved = true
			if s.have[i] >= q.count then table.insert(paid, i) end
		end
	end
	if not moved then return end
	for _, i in ipairs(paid) do RS.Event:FireClient(plr, "daily", i, list[i].title, list[i].reward); P.reward(plr, list[i].reward) end
	if #paid > 0 and not s.all then
		local all = true; for i, q in ipairs(list) do if s.have[i] < q.count then all = false end end
		if all then s.all = true; local b = D.bonus(s.lv); RS.Event:FireClient(plr, "daily", 0, nil, b); P.reward(plr, b) end
	end
	P.push(plr)
end
local base = Q.progress
function Q.progress(plr, kind, target, n) base(plr, kind, target, n); R.progress(plr, kind, target, n) end
-- ขึ้นวันใหม่ระหว่างเล่นอยู่
function R.tick()
	for _, plr in ipairs(Players:GetPlayers()) do
		local d = P.get(plr)
		if d and d.daily and select(2, R.state(d)) then P.notify(plr, "วันใหม่แล้ว มีเควสรายวันชุดใหม่ กด J ดูได้", "good"); P.push(plr) end
	end
end
function R.start() task.spawn(function() while true do task.wait(20); R.tick() end end) end
return R
