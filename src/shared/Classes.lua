-- อาชีพ 4 สาย: ชื่อท่า เวลารอ แรง และระดับที่ปลดท่า ปรับตัวเลขที่ไฟล์นี้ที่เดียว
local K = {}
K.LEVEL = 3 -- เลเวลที่เริ่มเรียนอาชีพได้
K.unlock = { 3, 5, 7, 10 } -- เลเวลที่ใช้ท่า 1 2 3 และท่าไม้ตายได้
K.CHANGE = 300 -- ค่าเปลี่ยนอาชีพ (พดด้วง) เรียนครั้งแรกฟรี
K.GHOST = 1.5 -- หมออาคมตีผีแรงขึ้นกี่เท่า
K.order = { "tank", "blade", "gunner", "mage" }
-- power = แรงเทียบกับแรงตีปกติของอาวุธที่ถือ   cd = วินาทีที่ต้องรอ
K.list = {
	tank = { name = "ขุนโล่", line = "รับแทนเพื่อน ยืนหน้าสุด", use = "ดาบ หอก ง้าว", teacher = "ออกญาเสนา", npcs = { "palace" }, color = Color3.fromRGB(255, 201, 60),
		arms = { machete = true, copper_sword = true, bronze_sword = true, iron_sword = true, gold_sword = true, fa_fuen = true, spear = true, glaive = true },
		skills = {
			{ name = "ตั้งโล่", about = "กันแรงตีจากด้านหน้า 80% นาน 4 วินาที", icon = "shield", cd = 10, time = 4, guard = 0.8, arc = 150 },
			{ name = "กระแทกโล่", about = "พุ่งชน ศัตรูมึน 2 วินาที", icon = "bash", cd = 8, power = 1.6, dist = 14, stun = 2 },
			{ name = "ท้ารบ", about = "ศัตรูรอบตัวหันมาตีเรา 6 วินาที", icon = "taunt", cd = 14, r = 24, time = 6 },
			{ name = "กำแพงกรุงศรี", about = "กำแพงแสงกันทั้งทีม 6 วินาที", icon = "wall", cd = 60, r = 14, time = 6 } } },
	blade = { name = "จอมดาบ", line = "ตีเร็ว พุ่งเข้าออก", use = "ดาบคู่ ขวานคู่ ดาบด้ามยาว", teacher = "มาซามูเนะ เคน", npcs = { "japan" }, color = Color3.fromRGB(100, 220, 255),
		arms = { twin = true, twin_axes = true, long_hilt = true },
		skills = {
			{ name = "พุ่งฟัน", about = "พุ่งผ่านศัตรูแล้วฟันทุกตัวที่ผ่าน", icon = "dash", cd = 6, power = 2, dist = 20 },
			{ name = "ฟันหมุน", about = "หมุนฟันทุกตัวรอบตัว 2 ครั้ง", icon = "spin", cd = 8, power = 1.1, r = 12 },
			{ name = "ดาบสวน", about = "ปัดให้ตรงจังหวะ แล้วสวนแรงสองเท่า", icon = "counter", cd = 7, power = 2, time = 0.8, stun = 1.2 },
			{ name = "พายุพันดาบ", about = "พายุคมดาบดูดศัตรูเข้ามา 4 วินาที", icon = "storm", cd = 60, power = 0.7, r = 18, time = 4 } } },
	gunner = { name = "พรานปืน", line = "ยิงไกล วางกับดัก", use = "ปืนหรือธนูทุกแบบ", teacher = "ขุนศรปืนไฟ", npcs = { "fort" }, color = Color3.fromRGB(255, 190, 80),
		arms = { matchlock = true, flintlock = true, twin_pistols = true, bamboo_bow = true, hunter_bow = true, horn_bow = true, crossbow = true, royal_bow = true, fire_bow = true, naga_bow = true, thunder_bow = true },
		skills = {
			{ name = "ยิงทะลุ", about = "นัดเดียวทะลุทั้งแถว", icon = "pierce", cd = 7, power = 2 },
			{ name = "กับดักเหล็ก", about = "ศัตรูที่เหยียบขยับไม่ได้ 3 วินาที วางได้ 3 อัน", icon = "trap", cd = 6, power = 0.8, max = 3, life = 40, stun = 3 },
			{ name = "ถอยยิง", about = "กระโดดถอยแล้วยิงสวน", icon = "retreat", cd = 7, power = 1.5, dist = 16 },
			{ name = "ฝนเพลิง", about = "เรียกปืนใหญ่ยิงถล่มทั้งวง", icon = "rain", cd = 60, power = 1.2, r = 14, shells = 10, far = 90 } } },
	mage = { name = "หมออาคม", line = "รักษาเพื่อน ปราบผี", use = "ไม้เท้าอาคม", teacher = "พระอาจารย์คง หรือหมอผีดำ", npcs = { "monk", "shaman" }, color = Color3.fromRGB(110, 240, 220),
		arms = { staff = true }, gift = "staff",
		skills = {
			{ name = "ลูกแก้วอาคม", about = "ลูกแสง 3 ลูกลอยตามศัตรูเอง", icon = "orb", cd = 5, power = 1.1, r = 60, n = 3 },
			{ name = "วงบัวรักษา", about = "เพื่อนในวงค่อย ๆ ฟื้นเลือด 6 วินาที", icon = "lotus", cd = 16, r = 12, time = 6, heal = 0.03 },
			{ name = "แปะยันต์", about = "ศัตรูช้าลงและโดนแรงขึ้น 30% นาน 5 วินาที", icon = "talisman", cd = 12, r = 40, n = 5, time = 5, more = 1.3 },
			{ name = "มหาอาคม", about = "สายขาวฟื้นเพื่อนที่ล้ม สายดำระเบิดศัตรู", icon = "star", cd = 70, power = 5, r = 24, heal = 0.6 } } },
}
K.teach = {}
for _, id in ipairs(K.order) do for _, n in ipairs(K.list[id].npcs) do K.teach[n] = id end end
K.teachPath = { monk = "white", shaman = "dark" } -- ครูสองคนนี้สอนเฉพาะศิษย์สายของตัวเอง
return K
