-- เควสรายวัน: วันละ 3 งาน เหมือนกันทุกคนในช่วงเลเวลเดียวกัน เปลี่ยนตอนเที่ยงคืนเวลาไทย
-- แก้งานได้ที่ตาราง JOBS  n = จำนวนตามช่วงเลเวล (1-4, 5-9, 10-17, 18 ขึ้นไป) ใส่ 0 = ช่วงนั้นไม่สุ่มเจองานนี้
local G = require(script.Parent.GameData)
local D = { COUNT = 3 }
local JOBS = {
	{ -- งานที่ 1: ปราบโจร
		{ id = "d_burma", title = "กวาดล้างโจรพม่า", kind = "kill", target = "burma", n = { 5, 7, 10, 12 } },
		{ id = "d_khmer", title = "กวาดล้างโจรขเมร", kind = "kill", target = "khmer", n = { 5, 7, 10, 12 } },
		{ id = "d_lao", title = "กวาดล้างโจรลาว", kind = "kill", target = "lao", n = { 5, 7, 10, 12 } },
	},
	{ -- งานที่ 2: หาของ
		{ id = "d_herb", title = "เก็บยาให้หมอ", kind = "gather", target = "herb", n = { 5, 6, 8, 0 } },
		{ id = "d_copper", title = "ทองแดงเข้าโรงหล่อ", kind = "gather", target = "copper", n = { 6, 8, 0, 0 } },
		{ id = "d_coal", title = "ถ่านเข้าเตาหลอม", kind = "gather", target = "coal", n = { 6, 8, 10, 0 } },
		{ id = "d_iron", title = "เหล็กเข้าคลังหลวง", kind = "gather", target = "iron", n = { 0, 6, 9, 12 } },
		{ id = "d_silver", title = "เงินเข้าคลังหลวง", kind = "gather", target = "silver", n = { 0, 0, 5, 7 } },
		{ id = "d_gold", title = "ทองคำเข้าคลังหลวง", kind = "gather", target = "gold", n = { 0, 0, 5, 7 } },
	},
	{ -- งานที่ 3: งานเมือง
		{ id = "d_cannon", title = "ซ้อมยิงปืนใหญ่", kind = "cannon", n = { 3, 5, 7, 9 } },
		{ id = "d_ghost", title = "คืนนี้ผีออก", kind = "kill", target = "ghost", n = { 0, 3, 4, 6 } },
		{ id = "d_mix", title = "เวรยามรอบเมือง", kind = "kill", target = "bandit", n = { 7, 10, 13, 16 } },
	},
}
D.JOBS = JOBS
function D.today(t) return math.floor(((t or os.time()) + 7 * 3600) / 86400) end
function D.left(t) return 86400 - ((t or os.time()) + 7 * 3600) % 86400 end -- อีกกี่วินาทีเปลี่ยนวัน
function D.band(level) return level < 5 and 1 or level < 10 and 2 or level < 18 and 3 or 4 end
-- รางวัลระดับกลาง: งานละราว 1 ใน 4 ของเลเวล ทำครบ 3 งานได้โบนัสเพิ่ม
function D.reward(level) local l = math.min(level, 40); return { money = 50 + l * 8, xp = 25 + l * 11 } end
function D.bonus(level) local l = math.min(level, 40); return { money = 100 + l * 14, xp = 40 + l * 14, item = { tonic = 1 } } end
local seen, cache = nil, {}
-- งานของวันนั้น (level = เลเวลตอนเริ่มวัน จึงไม่เปลี่ยนกลางวันเมื่อเลเวลขึ้น)
function D.pick(day, level)
	if seen ~= day then seen, cache = day, {} end
	if cache[level] then return cache[level] end
	local band, out = D.band(level), {}
	for i, list in ipairs(JOBS) do
		local ok = {}; for _, j in ipairs(list) do if j.n[band] > 0 then table.insert(ok, j) end end
		-- เดินไล่ทีละงานตามวัน จึงไม่ได้งานเดิมสองวันติด
		local j = ok[(day + i) % #ok + 1]
		out[i] = { id = "daily" .. i, job = j.id, title = j.title, kind = j.kind, target = j.target, count = j.n[band], reward = D.reward(level), daily = true }
	end
	cache[level] = out
	return out
end
local BANDITS = { burma = true, khmer = true, lao = true }
function D.hits(q, kind, target)
	if q.kind ~= kind then return false end
	return q.target == nil or q.target == target or q.target == "bandit" and BANDITS[target] or q.target == "ghost" and G.enemies[target] ~= nil and G.enemies[target].ghost ~= nil
end
function D.what(q)
	if q.kind == "gather" then return (q.target == "herb" and "เก็บ" or "ขุด") .. G.items[q.target].name end
	if q.kind == "cannon" then return "ยิงแพเป้า" end
	return "ปราบ" .. (q.target == "ghost" and "ผี" or q.target == "bandit" and "โจรพวกไหนก็ได้" or G.enemies[q.target].name)
end
-- หาเควสจากรหัส ใช้ได้ทั้งเควสปกติและรายวัน: คืน เควส, ความคืบหน้า (nil = ไม่ได้ทำอยู่)
function D.find(id, s)
	local i = type(id) == "string" and tonumber(id:match("^daily(%d)$"))
	if not i then return G.questById[id], s.active[id] end
	local d = s.daily; local q = d and D.pick(d.day, d.lv)[i]
	if q and d.have[i] < q.count then return q, d.have[i] end
	return q, nil
end
return D
