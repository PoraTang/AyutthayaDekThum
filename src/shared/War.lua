-- ประตูศึก: รายชื่อศึก ความยาก พรศึก และรางวัล ปรับตัวเลขที่ไฟล์นี้ที่เดียว
local W = {}
W.LEVEL = 3 -- เลเวลต่ำสุดที่เข้าได้
W.LIVES = 3 -- ชีวิตสำรองของทั้งทีม
W.DOWN = 20 -- ล้มแล้วเพื่อนมีเวลาช่วยกี่วินาที
W.HELP = 2.5 -- กดค้างช่วยเพื่อนกี่วินาที
W.PICK = 20 -- เวลาเลือกพร
W.ASK = 20 -- เวลาตอบรับเข้าศึก
W.BACK = 120 -- หลุดแล้วกลับเข้าศึกได้ภายในกี่วินาที
W.LEND = { tank = "iron_sword", blade = "twin", gunner = "matchlock", mage = "staff" } -- อาวุธที่ยืมให้เมื่อไม่มีของสายนั้น
W.battles = {
	{ id = "tiger", name = "ตีค่ายผาเสือดำ", level = 5, line = "เผาธงค่าย 3 จุด แล้วโค่นเสือคำ", boss = "w_tiger", par = 300, special = "เผาธงครบภายใน 5 นาที" },
	{ id = "city", name = "ป้องกันกรุงศรีฯ", level = 10, line = "กันประตูเมือง 10 ระลอก", soon = true },
	{ id = "ghost", name = "คืนผีแตกกรุ", level = 11, line = "รักษาตะเกียง 4 ดวงไม่ให้ดับ", soon = true },
	{ id = "elephant", name = "ศึกยุทธหัตถี", level = 13, line = "ขี่ช้างบุกฝ่าทัพ", soon = true },
	{ id = "naga", name = "บุกบัลลังก์นาคา", level = 15, line = "แยกสองฝั่งเปิดกลไก", soon = true },
}
-- hp, damage = คูณค่าศัตรู   more = ศัตรูเพิ่มต่อจุด   pay = คูณรางวัล
W.modes = {
	{ id = "easy", name = "ไพร่พล", line = "เรียนรู้ด่าน", hp = 1, damage = 0.85, more = 0, pay = 1, seal = 2 },
	{ id = "hard", name = "ขุนศึก", line = "ศัตรูมากขึ้น มีหัวหน้าหมู่ บอสมีท่าใหม่", hp = 1.6, damage = 1.25, more = 1, pay = 1.7, seal = 4, lead = true },
	{ id = "epic", name = "มหาศึก", line = "กติกาพิเศษ เปลี่ยนทุกสัปดาห์", soon = true },
}
-- จำนวนคนในทีม: เลือดศัตรูทั่วไปและเลือดบอสคูณเท่าไร
W.crowd = { { foe = 1, boss = 1 }, { foe = 1.25, boss = 1.75 }, { foe = 1.45, boss = 2.45 }, { foe = 1.6, boss = 3.1 } }
W.flags = {
	{ name = "ธงหอธนู", about = "ยังมีพลธนูยิงจากหอ", done = "หอธนูล้มแล้ว" },
	{ name = "ธงกองหนุน", about = "ยังมีกองหนุนวิ่งมาเรื่อย ๆ", done = "กองหนุนหยุดแล้ว" },
	{ name = "ธงเสบียงยา", about = "ศัตรูยังฟื้นเลือดได้", done = "ศัตรูไม่ฟื้นเลือดแล้ว" },
}
W.boons = {
	fire = { name = "คมเพลิง", about = "ตีโดนมีโอกาสติดไฟ 30%", icon = "flame" },
	burst = { name = "ล้มแล้วระเบิด", about = "ศัตรูที่เราล้มระเบิดใส่พวกมันเอง", icon = "star" },
	blood = { name = "เลือดนักรบ", about = "ล้มศัตรูฟื้นเลือด 6% ตีบอสฟื้นทีละนิด", icon = "lotus" },
	skin = { name = "หนังเหนียว", about = "เจ็บน้อยลง 25%", icon = "shield" },
	brave = { name = "ขวัญกล้า", about = "ตีแรงขึ้น 25%", icon = "class" },
	quick = { name = "มือไว", about = "รอใช้ท่าน้อยลง 30%", icon = "spin" },
	mate = { name = "ไม่ทิ้งกัน", about = "ช่วยเพื่อนเร็วขึ้นสามเท่า แล้วแรงขึ้นทั้งคู่ 12 วินาที", icon = "party", team = true },
}
W.boonOrder = { "fire", "burst", "blood", "skin", "brave", "quick", "mate" }
function W.of(id) for _, b in ipairs(W.battles) do if b.id == id then return b end end end
function W.mode(id) for _, m in ipairs(W.modes) do if m.id == id then return m end end end
-- รางวัลระดับกลาง   stars 1-3 เมื่อชนะ   แพ้ได้บางส่วนตามธงที่เผาได้
function W.reward(level, mode, stars, flags)
	local l = math.min(level, 40)
	if stars > 0 then local k = mode.pay * (1 + 0.15 * (stars - 1)); return { money = math.floor((160 + l * 12) * k), xp = math.floor((120 + l * 14) * k) }, mode.seal + stars - 1 end
	return { xp = math.floor((30 + l * 4) * flags) }, flags > 0 and 1 or 0
end
return W
