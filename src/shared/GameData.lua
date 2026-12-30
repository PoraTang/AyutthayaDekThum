-- ข้อมูลเกมทั้งหมดอยู่ไฟล์นี้: แร่ อาวุธ ศัตรู เควส ปรับตัวเลขและข้อความได้เลย
local G = {}

G.MONEY = "พดด้วง"
local C = Color3.fromRGB
-- ระดับความหายาก: name, สี, level = เลเวลที่ตีอาวุธระดับนั้นได้
G.tiers = {
	{ name = "ธรรมดา", color = C(196, 190, 180), level = 1 }, { name = "ดี", color = C(122, 200, 110), level = 3 }, { name = "หายาก", color = C(92, 164, 240), level = 5 },
	{ name = "ยอดฝีมือ", color = C(190, 120, 245), level = 8 }, { name = "วิเศษ", color = C(255, 170, 60), level = 11 }, { name = "ตำนาน", color = C(255, 92, 78), level = 15 },
}
-- kind: ore = ขุดในถ้ำ, mat = วัสดุ (ซื้อที่ตลาด/โจรดรอป), trophy = ของจากบอส   from = ที่มาที่แสดงให้ผู้เล่นอ่าน
G.items = {
	copper = { name = "แร่ทองแดง", tier = 1, kind = "ore", color = C(200, 116, 58), from = "ถ้ำลพบุรี" },
	coal = { name = "ถ่านหิน", tier = 1, kind = "ore", color = C(58, 56, 60), from = "ถ้ำลพบุรี" },
	tin = { name = "แร่ดีบุก", tier = 1, kind = "ore", color = C(213, 219, 224), from = "ถ้ำบางสะพาน" },
	iron = { name = "แร่เหล็ก", tier = 2, kind = "ore", color = C(160, 118, 96), from = "ถ้ำลพบุรี ห้องข้าง" },
	lead = { name = "แร่ตะกั่ว", tier = 2, kind = "ore", color = C(127, 135, 151), from = "ถ้ำบางสะพาน" },
	silver = { name = "แร่เงิน", tier = 3, kind = "ore", color = C(236, 242, 250), from = "ถ้ำลพบุรี ห้องในสุด" },
	gold = { name = "แร่ทองคำ", tier = 3, kind = "ore", color = C(255, 201, 60), from = "ถ้ำบางสะพาน ห้องลึก" },
	quartz = { name = "ผลึกแก้วขาว", tier = 3, kind = "ore", color = C(240, 226, 248), from = "ถ้ำนาคา" },
	ruby = { name = "ทับทิม", tier = 4, kind = "ore", color = C(224, 38, 60), from = "ถ้ำบางสะพาน ห้องลึก และถ้ำนาคา" },
	emerald = { name = "มรกต", tier = 4, kind = "ore", color = C(31, 191, 107), from = "ถ้ำนาคา ห้องผลึก" },
	topaz = { name = "บุษราคัม", tier = 4, kind = "ore", color = C(255, 176, 32), from = "ถ้ำนาคา ห้องผลึก" },
	namphi = { name = "เหล็กน้ำพี้", tier = 5, kind = "ore", color = C(93, 134, 200), from = "ถ้ำนาคา ริมทะเลสาบ" },
	leklai = { name = "เหล็กไหล", tier = 5, kind = "ore", color = C(110, 70, 160), from = "ถ้ำนาคา ห้องบัลลังก์" },
	star = { name = "สะเก็ดดาวตก", tier = 6, kind = "ore", color = C(159, 232, 255), from = "ถ้ำนาคา เกาะกลางทะเลสาบ" },
	wood = { name = "ไม้เนื้อแข็ง", tier = 1, kind = "mat", color = C(134, 88, 52), from = "ร้านยายจัน หรือโจรดรอป" },
	leather = { name = "หนังสัตว์", tier = 1, kind = "mat", color = C(156, 104, 66), from = "ร้านยายจัน หรือโจรดรอป" },
	cord = { name = "เชือกไหมถัก", tier = 2, kind = "mat", color = C(178, 44, 48), from = "ร้านยายจัน หรือโจรดรอป" },
	powder = { name = "ดินปืน", tier = 2, kind = "mat", color = C(70, 66, 62), from = "ร้านยายจัน หรือโจรพม่าดรอป" },
	lacquer = { name = "น้ำรักปิดทอง", tier = 3, kind = "mat", color = C(168, 72, 30), from = "ร้านยายจัน" },
	soul = { name = "เศษวิญญาณ", tier = 3, kind = "mat", color = C(150, 255, 200), from = "ผีตอนกลางคืน หรือทหารผีในถ้ำนาคา", enemy = "ghost" },
	t_tiger = { name = "เขี้ยวเสือสมิง", tier = 4, kind = "trophy", color = C(240, 214, 160), from = "บอส เสือคำ", enemy = "boss_tiger" },
	t_general = { name = "ตราแม่ทัพอังวะ", tier = 5, kind = "trophy", color = C(214, 72, 54), from = "บอส แม่ทัพอังวะ", enemy = "boss_general" },
	t_spirit = { name = "ดวงวิญญาณหลวง", tier = 5, kind = "trophy", color = C(160, 124, 255), from = "บอส ผีหลวงเฝ้ากรุ", enemy = "boss_spirit" },
	t_giant = { name = "หัวใจยักษ์นาคา", tier = 6, kind = "trophy", color = C(73, 232, 160), from = "บอส ยักษ์ถ้ำนาคา", enemy = "boss_giant" },
	herb = { name = "สมุนไพร", tier = 1, color = C(120, 200, 80), from = "ริมป่านอกเมือง" },
	-- heal = ฟื้นเลือดกี่ส่วนของเลือดเต็ม (0.4 = 40%)
	meal = { name = "ข้าวห่อใบบัว", tier = 1, color = C(240, 226, 180), heal = 0.4, from = "ร้านยายจัน" },
	turtle = { name = "เต่านา", tier = 1, color = C(110, 140, 70), use = "ปล่อยแม่น้ำ", from = "ร้านยายจัน เอาไปปล่อยที่ริมน้ำได้บุญ" },
	tonic = { name = "ยาหม้อ", tier = 1, color = C(150, 84, 48), heal = 1, from = "ร้านยายจัน" },
}
G.itemOrder = { "meal", "tonic", "turtle", "copper", "coal", "tin", "iron", "lead", "silver", "gold", "quartz", "ruby", "emerald", "topaz", "namphi", "leklai", "star", "wood", "leather", "cord", "powder", "lacquer", "soul", "t_tiger", "t_general", "t_spirit", "t_giant", "herb" }

-- ร้านยายจันที่ตลาด: buy = ราคาซื้อ, sell = ราคาขายต่อชิ้น (หน่วยพดด้วง)
G.shopNpc = "market"
G.shop = {
	{ id = "meal", buy = 12 }, { id = "tonic", buy = 35 }, { id = "turtle", buy = 25 },
	{ id = "wood", buy = 6, sell = 2 }, { id = "leather", buy = 9, sell = 3 }, { id = "cord", buy = 14, sell = 4 }, { id = "powder", buy = 16, sell = 5 }, { id = "lacquer", buy = 30, sell = 9 },
	{ id = "copper", buy = 18, sell = 5 }, { id = "coal", buy = 14, sell = 4 }, { id = "tin", buy = 28, sell = 8 }, { id = "iron", buy = 30, sell = 8 }, { id = "lead", sell = 9 },
	{ id = "silver", sell = 18 }, { id = "gold", sell = 25 }, { id = "quartz", sell = 20 }, { id = "ruby", sell = 45 }, { id = "emerald", sell = 45 }, { id = "topaz", sell = 45 }, { id = "namphi", sell = 60 }, { id = "leklai", sell = 80 }, { id = "herb", sell = 4 },
	{ id = "t_tiger", sell = 120 }, { id = "t_general", sell = 300 }, { id = "t_spirit", sell = 320 }, { id = "t_giant", sell = 600 }, -- ของจากบอส
}
G.USE_COOLDOWN = 6

-- damage = แรงต่อครั้ง, speed = ความเร็วท่า (1 ปกติ), range = ระยะตี, style = ชุดท่าใน Moves.lua, cost = ของที่ใช้ตี
-- fx = สีเส้นฟัน, effect = ผลพิเศษ (slow ช้าลง, burn ไหม้, chain สายฟ้าต่อตัว, drain ดูดเลือด, veil ตีแล้วโดนตียากขึ้น)
-- gun = { range ระยะยิง, reload วินาทีบรรจุ, shots นัดต่อการบรรจุ }   รูปร่างอาวุธอยู่ใน tools/weapons.py
-- มือเปล่า (มวยไทย): ไม่ใช่ไอเทม ใช้เมื่อไม่ได้ถืออาวุธ
G.fist = { name = "มือเปล่า", tier = 1, damage = 8, range = 6, speed = 1.1, style = "fist", fist = true }
G.weapons = {
	machete = { name = "มีดพร้า", tier = 1, damage = 12, range = 8, speed = 1.05, color = C(150, 150, 150) },
	spear = { name = "หอก", tier = 1, damage = 16, range = 12, speed = 1, style = "pole", color = C(200, 205, 210), cost = { wood = 4, copper = 3 } },
	copper_sword = { name = "ดาบทองแดง", tier = 1, damage = 20, range = 9, speed = 1, color = C(200, 116, 58), cost = { copper = 7, wood = 2, leather = 1 } },
	bronze_sword = { name = "ดาบสำริด", tier = 2, damage = 27, range = 9, speed = 1, color = C(176, 141, 68), cost = { copper = 8, tin = 4, coal = 3, wood = 2 } },
	twin_axes = { name = "ขวานคู่", tier = 2, damage = 25, range = 8.5, speed = 0.92, style = "axe", color = C(160, 150, 140), cost = { iron = 6, copper = 4, coal = 3, wood = 4, leather = 2 } },
	iron_sword = { name = "ดาบเหล็ก", tier = 2, damage = 34, range = 9.5, speed = 1, color = C(205, 210, 216), cost = { iron = 9, coal = 5, wood = 2, leather = 2 } },
	staff = { name = "ไม้เท้าอาคม", tier = 2, damage = 28, range = 11, speed = 1, style = "pole", color = C(255, 214, 110), fx = C(255, 226, 130), cost = { wood = 6, copper = 5, silver = 1, cord = 2 } },
	twin = { name = "ดาบคู่", tier = 3, damage = 32, range = 9, speed = 1.05, style = "twin", color = C(205, 210, 216), cost = { iron = 10, tin = 4, coal = 6, cord = 3, leather = 2 } },
	glaive = { name = "ง้าว", tier = 3, damage = 46, range = 14, speed = 0.95, style = "pole", color = C(215, 220, 226), cost = { iron = 12, copper = 6, coal = 6, wood = 5, cord = 2 } },
	matchlock = { name = "ปืนคาบชุด", tier = 3, damage = 78, speed = 1, range = 9, style = "rifle", gun = { range = 150, reload = 2.4, shots = 1 }, color = C(120, 96, 70), cost = { iron = 10, lead = 5, coal = 4, wood = 6, powder = 5 } },
	long_hilt = { name = "ดาบด้ามยาว", tier = 4, damage = 64, range = 11.5, speed = 0.98, style = "great", color = C(214, 220, 230), cost = { iron = 14, silver = 5, coal = 8, cord = 4, lacquer = 2 } },
	flintlock = { name = "ปืนคาบศิลา", tier = 4, damage = 112, speed = 1, range = 9, style = "rifle", gun = { range = 190, reload = 2, shots = 1 }, color = C(150, 112, 72), cost = { iron = 14, lead = 8, silver = 4, wood = 6, powder = 8 } },
	twin_pistols = { name = "ปืนพกคู่", tier = 4, damage = 46, speed = 1, range = 9, style = "pistol", gun = { range = 100, reload = 1.5, shots = 4 }, color = C(170, 130, 80), cost = { iron = 12, lead = 8, silver = 5, wood = 4, powder = 10 } },
	gold_sword = { name = "ดาบทองคำ", tier = 5, damage = 76, range = 10, speed = 1.08, color = C(255, 201, 60), fx = C(255, 214, 110), cost = { iron = 12, gold = 10, ruby = 2, topaz = 3, coal = 10, lacquer = 3 } },
	fa_fuen = { name = "ดาบฟ้าฟื้น", tier = 5, damage = 82, range = 10.5, speed = 1.1, color = C(150, 190, 255), fx = C(150, 200, 255), effect = "chain", cost = { namphi = 6, silver = 6, quartz = 4, soul = 8, leklai = 3, lacquer = 3, t_tiger = 1 } },
	-- ธนู: damage = แรงตอนง้างสุด, bow = { draw วินาทีที่ง้างจนสุด, speed ความเร็วลูกธนู }  หน้าไม้ (cross) ไม่ต้องง้าง แต่ต้องขึ้นสาย (reload)
	bamboo_bow = { name = "ธนูไม้ไผ่", tier = 1, damage = 20, speed = 1, range = 9, style = "archer", gun = { range = 90, reload = 0, shots = 1 }, bow = { draw = 0.7, speed = 150 }, color = C(194, 176, 98), cost = { wood = 6, leather = 2 } },
	hunter_bow = { name = "ธนูพราน", tier = 2, damage = 36, speed = 1, range = 9, style = "archer", gun = { range = 110, reload = 0, shots = 1 }, bow = { draw = 0.85, speed = 165 }, color = C(138, 88, 50), cost = { wood = 8, leather = 4, iron = 3, cord = 2 } },
	horn_bow = { name = "ธนูเขาควาย", tier = 3, damage = 58, speed = 1, range = 9, style = "archer", gun = { range = 120, reload = 0, shots = 1 }, bow = { draw = 1, speed = 180 }, color = C(120, 112, 104), cost = { wood = 8, leather = 5, iron = 6, silver = 2, cord = 3 } },
	crossbow = { name = "หน้าไม้", tier = 3, damage = 84, speed = 1, range = 9, style = "crossbow", gun = { range = 140, reload = 2.8, shots = 1 }, bow = { cross = true, speed = 230 }, color = C(122, 74, 40), cost = { wood = 12, iron = 10, copper = 4, leather = 3, cord = 4 } },
	royal_bow = { name = "ธนูทหารกรุงศรี", tier = 4, damage = 78, speed = 1, range = 9, style = "archer", gun = { range = 190, reload = 0, shots = 1 }, bow = { draw = 1, speed = 230 }, color = C(156, 31, 27), cost = { wood = 12, iron = 8, silver = 5, leather = 4, cord = 5, lacquer = 2 } },
	fire_bow = { name = "ธนูศรเพลิง", tier = 4, damage = 72, speed = 1, range = 9, style = "archer", gun = { range = 140, reload = 0, shots = 1 }, bow = { draw = 1, speed = 190 }, color = C(255, 122, 30), fx = C(255, 130, 50), effect = "burn", cost = { wood = 12, gold = 3, ruby = 2, powder = 8, cord = 5, lacquer = 2 } },
	naga_bow = { name = "ธนูนาคา", tier = 5, damage = 92, speed = 1, range = 9, style = "archer", gun = { range = 150, reload = 0, shots = 1 }, bow = { draw = 1, speed = 200 }, color = C(47, 138, 112), fx = C(110, 240, 190), effect = "slow", cost = { wood = 14, gold = 8, emerald = 4, namphi = 4, soul = 6, cord = 6 } },
	thunder_bow = { name = "ธนูอัสนี", tier = 5, damage = 90, speed = 1, range = 9, style = "archer", gun = { range = 150, reload = 0, shots = 1 }, bow = { draw = 1, speed = 220 }, color = C(232, 223, 200), fx = C(120, 200, 255), effect = "chain", cost = { wood = 14, gold = 8, silver = 8, topaz = 4, leklai = 3, cord = 6 } },
}
G.weaponOrder = { "spear", "bamboo_bow", "copper_sword", "bronze_sword", "twin_axes", "iron_sword", "hunter_bow", "staff", "twin", "glaive", "matchlock", "horn_bow", "crossbow", "long_hilt", "flintlock", "twin_pistols", "royal_bow", "fire_bow", "gold_sword", "naga_bow", "thunder_bow", "fa_fuen" }
G.effects = { slow = "ศัตรูช้าลง", burn = "ไฟไหม้ต่อเนื่อง", chain = "สายฟ้าต่อตัว", drain = "ดูดเลือดคืน", veil = "ตีโดนแล้วเบาแรงศัตรู" }

-- ชุดพิเศษ: hp เลือดเพิ่ม, guard ลดความเสียหาย (0.2 = 20%), stamina ความอึดเพิ่ม, power แรงตีเพิ่ม (0.15 = 15%)  รูปทรงอยู่ใน Armor.lua
G.armors = {
	tiger = { name = "ชุดเสือดำ", tier = 3, hp = 40, guard = 0.08, stamina = 15, power = 0.06, color = C(214, 140, 50), quest = "set_tiger", about = "หนังเสือและเกราะหนังของขุนโจร เบาและคล่องตัว" },
	samurai = { name = "ชุดอาสาญี่ปุ่น", tier = 4, hp = 65, guard = 0.12, stamina = 20, power = 0.08, color = C(150, 40, 44), quest = "set_samurai", about = "เกราะแผ่นร้อยเชือกของกรมอาสาญี่ปุ่นในกรุงศรีฯ" },
	naga = { name = "ชุดเกล็ดนาค", tier = 5, hp = 105, guard = 0.16, stamina = 30, power = 0.1, color = C(48, 178, 128), quest = "set_naga", about = "เกราะเกล็ดมรกตจากถ้ำนาคา หงอนทองบนบ่า" },
	spirit = { name = "ชุดอาคมผีหลวง", tier = 5, hp = 75, guard = 0.1, stamina = 65, power = 0.18, color = C(150, 116, 255), quest = "set_spirit", about = "ผ้ายันต์และเกราะกระดูก แรงตีสูงแต่กันได้น้อย" },
	war = { name = "ชุดออกรบ", tier = 5, hp = 150, guard = 0.22, stamina = 45, power = 0.15, color = C(196, 204, 214), quest = "set_war", about = "เกราะเหล็กสลักลายกนกของยอดนักรบอยุธยา" },
	royal = { name = "ชุดจอมทัพทองคำ", tier = 6, hp = 210, guard = 0.28, stamina = 65, power = 0.22, color = C(255, 201, 60), quest = "set_royal", about = "เกราะทองลงยาของจอมทัพ มีชุดเดียวต่อหนึ่งวีรชน" },
}
G.armorOrder = { "tiger", "samurai", "naga", "spirit", "war", "royal" }
G.STAMINA = 100 -- ความอึดพื้นฐาน ใช้กับการหลบและฟันหนัก

-- drops = { ของ, โอกาส 0-1, จำนวน }   arms = อาวุธที่ถือ (สุ่มหนึ่งอย่าง)   wind = วินาทีที่ง้างก่อนตี ให้ผู้เล่นหลบทัน
G.enemies = {
	burma = { name = "กองโจรพม่า", hp = 85, damage = 9, speed = 14, money = 12, xp = 18, shirt = C(170, 45, 38), pants = C(70, 50, 36), wrap = C(240, 232, 214), arms = { "iron_sword", "machete", "spear" }, drops = { { "powder", 0.45, 1 }, { "wood", 0.3, 1 }, { "leather", 0.25, 1 }, { "iron", 0.15, 1 } } },
	khmer = { name = "กองโจรขเมร", hp = 105, damage = 11, speed = 13, money = 15, xp = 22, shirt = C(45, 90, 138), pants = C(52, 60, 44), wrap = C(180, 40, 40), arms = { "twin_axes", "spear", "bronze_sword" }, drops = { { "cord", 0.4, 1 }, { "wood", 0.3, 1 }, { "leather", 0.3, 1 }, { "tin", 0.2, 1 } } },
	lao = { name = "กองโจรลาว", hp = 72, damage = 8, speed = 15, money = 11, xp = 16, shirt = C(217, 162, 51), pants = C(84, 48, 90), wrap = C(84, 48, 90), arms = { "machete", "copper_sword", "twin" }, drops = { { "leather", 0.45, 1 }, { "wood", 0.35, 1 }, { "coal", 0.2, 1 } } },
	croc = { name = "จระเข้", beast = true, hp = 190, damage = 16, speed = 13, money = 22, xp = 34, wind = 0.55, drops = { { "leather", 0.9, 1 }, { "leather", 0.35, 1 } } },
	cave = { name = "โจรเฝ้าถ้ำ", hp = 160, damage = 14, speed = 14, money = 26, xp = 36, shirt = C(48, 44, 42), pants = C(34, 30, 28), wrap = C(120, 30, 26), arms = { "iron_sword", "glaive", "twin_axes" }, drops = { { "gold", 0.3, 1 }, { "cord", 0.3, 1 }, { "lead", 0.4, 2 }, { "lacquer", 0.12, 1 } } },
	naga = { name = "ทหารผีเฝ้าถ้ำนาคา", hp = 320, damage = 22, speed = 14, money = 45, xp = 70, shirt = C(34, 84, 70), pants = C(28, 44, 46), wrap = C(214, 166, 54), skin = C(120, 176, 156), arms = { "glaive", "long_hilt", "twin" }, drops = { { "soul", 0.5, 1 }, { "quartz", 0.35, 1 }, { "emerald", 0.12, 1 }, { "namphi", 0.12, 1 } } },
	krasue = { name = "กระสือ", ghost = true, hp = 90, damage = 10, speed = 17, money = 24, xp = 32, drops = { { "soul", 0.7, 1 } } },
	krahang = { name = "กระหัง", ghost = true, hp = 110, damage = 11, speed = 18, money = 26, xp = 36, drops = { { "soul", 0.7, 1 } } },
	tani = { name = "ผีตานี", ghost = true, hp = 125, damage = 12, speed = 13, money = 28, xp = 40, drops = { { "soul", 0.8, 1 } } },
	takian = { name = "นางตะเคียน", ghost = true, hp = 160, damage = 14, speed = 13, money = 34, xp = 48, drops = { { "soul", 0.9, 1 }, { "wood", 1, 2 } } },
	-- เปรตยักษ์: มีตัวเดียว ออกตอนกลางคืนไกลเมือง   roam = สุ่มที่เกิด, size = ตัวคูณระยะท่า (ไม่ใช้ความสูงจริงเพราะสูงเกินไป)
	pret = { name = "เปรตยักษ์", title = "ออกเฉพาะกลางคืน ไกลเมือง", ghost = true, boss = true, roam = true, size = 2.6, level = 8, hp = 9000, damage = 38, speed = 14, money = 620, xp = 900, moves = { "swing", "slam", "wail" }, drops = { { "soul", 1, 6 }, { "gold", 0.8, 2 } } },
	-- ผีพายุ: ออกเฉพาะตอนพายุ (Storm.lua สุ่มว่าตัวไหนจะมา) ท่าพิเศษอยู่ใน Enemies.lua   frenzy = คลั่งเร็วขึ้นเมื่อเลือดเหลือน้อย
	s_bolt = { name = "ผีฟ้าผ่า", title = "ผีพายุ", ghost = true, boss = true, storm = true, roam = true, size = 1.6, level = 10, hp = 13000, damage = 38, speed = 17, money = 760, xp = 1150, moves = { "swing", "blink", "zap", "thunder" }, drops = { { "soul", 1, 5 }, { "topaz", 0.8, 1 }, { "silver", 0.8, 3 } } },
	s_rain = { name = "พรายสายฝน", title = "ผีพายุ", ghost = true, boss = true, storm = true, roam = true, size = 1.7, level = 9, hp = 12000, damage = 35, speed = 15, money = 700, xp = 1050, moves = { "swing", "pull", "pool" }, drops = { { "soul", 1, 5 }, { "emerald", 0.8, 1 }, { "quartz", 0.8, 2 } } },
	s_lord = { name = "ขุนศึกหัวขาด", title = "ผีพายุ", ghost = true, boss = true, storm = true, roam = true, size = 1.7, level = 11, hp = 16000, damage = 44, speed = 17, money = 900, xp = 1350, moves = { "combo", "charge", "spin" }, drops = { { "soul", 1, 6 }, { "ruby", 0.8, 1 }, { "iron", 1, 5 } } },
	s_pob = { name = "ปอบคลั่ง", title = "ผีพายุ", ghost = true, boss = true, storm = true, roam = true, size = 1.7, level = 9, hp = 11000, damage = 33, speed = 21, frenzy = true, money = 680, xp = 1000, moves = { "swing", "leap", "combo" }, drops = { { "soul", 1, 5 }, { "gold", 0.9, 2 }, { "leather", 1, 5 } } },
	s_hop = { name = "กองกอยพายุ", title = "ผีพายุ", ghost = true, boss = true, storm = true, roam = true, size = 1.6, level = 10, hp = 12500, damage = 38, speed = 19, money = 740, xp = 1100, moves = { "swing", "hop", "slam" }, drops = { { "soul", 1, 5 }, { "wood", 1, 8 }, { "namphi", 0.5, 1 } } },
	s_rama = { name = "รามสูร", title = "เจ้าพายุ", ghost = true, boss = true, storm = true, roam = true, size = 2.2, level = 14, hp = 26000, damage = 56, speed = 15, money = 1700, xp = 2600, moves = { "swing", "axe", "thunder", "zap", "slam" }, drops = { { "soul", 1, 10 }, { "leklai", 0.8, 1 }, { "gold", 1, 4 }, { "topaz", 1, 2 } } },
	-- บอส: model = ชื่อไฟล์ใน models/bosses (ถ้าไม่มีไฟล์จะใช้ร่างชั่วคราว)  moves = ท่าที่ใช้  back = วินาทีที่เกิดใหม่
	boss_tiger = { name = "เสือคำ", title = "หัวหน้ากองโจรลาว", boss = true, level = 5, hp = 2600, damage = 20, speed = 19, money = 220, xp = 320, scale = 1.35, shirt = C(196, 118, 40), pants = C(40, 30, 28), wrap = C(24, 20, 20), arms = { "twin_axes" }, moves = { "swing", "charge", "spin" }, back = 240, drops = { { "t_tiger", 1, 1 }, { "leather", 1, 4 }, { "cord", 1, 2 } } },
	boss_general = { name = "แม่ทัพอังวะ", title = "ผู้คุมทัพล้อมกรุง", boss = true, level = 10, hp = 7000, damage = 32, speed = 16, money = 520, xp = 800, scale = 1.5, shirt = C(150, 30, 28), pants = C(52, 34, 30), wrap = C(224, 176, 64), arms = { "glaive" }, moves = { "swing", "slam", "charge", "call" }, calls = "burma", back = 420, drops = { { "t_general", 1, 1 }, { "powder", 1, 6 }, { "gold", 1, 3 }, { "lacquer", 1, 2 } } },
	boss_spirit = { name = "ผีหลวงเฝ้ากรุ", title = "ออกเฉพาะกลางคืน", boss = true, night = true, level = 11, hp = 8000, damage = 34, speed = 18, money = 560, xp = 950, scale = 1.6, shirt = C(58, 44, 92), pants = C(34, 28, 56), wrap = C(150, 116, 255), skin = C(168, 156, 206), arms = { "long_hilt" }, moves = { "swing", "blink", "orbs", "slam" }, back = 420, drops = { { "t_spirit", 1, 1 }, { "soul", 1, 6 }, { "silver", 1, 4 } } },
	boss_giant = { name = "ยักษ์ถ้ำนาคา", title = "ผู้เฝ้าบัลลังก์นาค", boss = true, level = 15, hp = 16000, damage = 46, speed = 15, money = 1200, xp = 1900, scale = 2.8, shirt = C(30, 92, 74), pants = C(120, 34, 36), wrap = C(240, 186, 60), skin = C(66, 140, 104), arms = { "long_hilt" }, moves = { "swing", "slam", "rocks", "charge", "call" }, calls = "naga", back = 600, drops = { { "t_giant", 1, 1 }, { "star", 0.35, 1 }, { "leklai", 1, 2 }, { "ruby", 1, 2 } } },
}

-- อาวุธที่มีแต่ศัตรูถือ (model = ยืมรูปจากอาวุธอื่น, style = ชุดท่า)
G.foeArms = {
	foe_axe = { style = "pole", reach = 9.5 }, foe_hatchet = { reach = 8 }, foe_machete = { reach = 8 }, foe_knife = { reach = 8 }, foe_pestle = { style = "pole", reach = 9.5 }, foe_mace = { style = "pole", reach = 9.5 }, foe_club = { style = "pole", reach = 8.5 }, foe_sling = { style = "bow", fx = C(150, 142, 130) }, foe_trident = { style = "pole", reach = 10.5, fx = C(90, 240, 180) }, foe_jade_spear = { style = "pole", reach = 10, fx = C(90, 240, 180) },
	foe_jade_sword = { fx = C(120, 255, 200) }, foe_bow = { style = "bow", fx = C(90, 240, 180) }, foe_pike = { model = "spear", reach = 8.5 }, foe_halberd = { model = "glaive", reach = 9 },
}
-- แบบย่อยของศัตรูแต่ละกลุ่ม: art = หน้าตาใน FoeArt, w = โอกาสออก (มากกว่า = บ่อยกว่า), hp damage money xp = คูณจากค่าของกลุ่ม
-- lead = หัวหน้า ค่ายละหนึ่งคน (เกิดใหม่ช้ากว่า มีท่าทุบพื้น)  guard = โล่กันฟันเบาจากด้านหน้าได้ครึ่งหนึ่ง  shoot = ระยะยิง  extra = ของที่ดรอปเพิ่ม
local LEAD = { lead = true, w = 0, hp = 2.6, damage = 1.35, money = 3, xp = 2.5, scale = 1.14 }
local function lead(t) for k, v in pairs(LEAD) do if t[k] == nil then t[k] = v end end; return t end
-- เสือคำในประตูศึก: ใช้ร่างเดียวกับบอสนอกเมือง แต่เลือด ท่า และของรางวัลแยกกัน
G.enemies.w_tiger = table.clone(G.enemies.boss_tiger); G.enemies.w_tiger.body, G.enemies.w_tiger.back, G.enemies.w_tiger.title, G.enemies.w_tiger.drops = "boss_tiger", nil, "หัวหน้าค่ายผาเสือดำ", { { "t_tiger", 0.5, 1 }, { "leather", 1, 2 } }
-- นายกองหน้าในศึกพม่าบุกกรุง (Siege.lua)
G.enemies.sg_lead = { name = "นายกองหน้าอังวะ", title = "ผู้นำทัพบุกกรุง", boss = true, level = 6, hp = 1900, damage = 17, speed = 16, money = 160, xp = 220, moves = { "swing", "slam", "charge", "spin" }, drops = { { "powder", 1, 3 }, { "iron", 1, 2 }, { "leather", 0.6, 2 } } }
-- โจรบุกบ้านสีทา เควสแรก (Raid.lua): เลือดน้อย ตีเบา ให้มือใหม่ชนะได้
G.enemies.sita_bandit = { name = "ลูกน้องโจรเขาควาย", hp = 28, damage = 6, speed = 17, money = 3, xp = 6, wind = 0.6, arms = { "machete" }, drops = {} }
G.enemies.boss_buffalo = { name = "โจรเขาควาย", title = "หัวหน้าโจรปล้นหมู่บ้าน", boss = true, level = 1, hp = 300, damage = 9, speed = 15, money = 30, xp = 40, moves = { "swing", "slam", "charge" }, drops = {} }
-- รังโจรลิงก่อนถึงลพบุรี (เควส monkey_den): มือใหม่ถือดาบทองแดง   minor = ประกาศล้มบอสเฉพาะคนที่ช่วยตี
G.enemies.monkey = { name = "โจรลิง", hp = 46, damage = 5, speed = 18, money = 5, xp = 10, wind = 0.6, arms = { "machete" }, drops = { { "wood", 0.3, 1 }, { "leather", 0.15, 1 } } }
G.enemies.boss_monkey = { name = "จ่าฝูงลิง", title = "หัวหน้ารังโจรลิง", boss = true, minor = true, level = 3, hp = 600, damage = 10, speed = 18, money = 60, xp = 60, moves = { "swing", "slam", "pounce", "loot", "call" }, calls = "monkey", back = 75, drops = { { "leather", 1, 1 }, { "wood", 1, 2 }, { "copper", 1, 2 } } }
G.enemies.m_fist = { name = "ครูหมัดเหล็ก", hp = 100, damage = 10, speed = 0, money = 0, xp = 0, wind = 0.6, arms = { "fist" }, drops = {} } -- คู่ซ้อมในด่านต่อยบนเสา
G.forms = {
	sg_lead = { { art = "e3", name = "นายกองหน้าอังวะ", arm = "glaive", w = 1, scale = 1.45 } },
	sita_bandit = {
		{ art = "sb1", name = "ลูกน้องโจร", arm = "foe_machete", w = 3 },
		{ art = "sb2", name = "โจรขวาน", arm = "foe_hatchet", w = 1, hp = 1.4, damage = 1.2, speed = 0.92, scale = 1.06 },
	},
	boss_buffalo = { { art = "buffalo", name = "โจรเขาควาย", arm = "foe_pestle", w = 1, scale = 1.45 } },
	monkey = {
		{ art = "mk2", name = "ลิงมีดพร้า", arm = "foe_knife", w = 3 },
		{ art = "mk3", name = "ลิงไม้พลอง", arm = "foe_club", w = 2, hp = 1.2, speed = 0.94 },
		{ art = "mk1", name = "ลิงหนังสติ๊ก", arm = "foe_sling", w = 2, hp = 0.7, damage = 0.8, shoot = 38, stone = true },
	},
	boss_monkey = { { art = "kong", name = "จ่าฝูงลิง", arm = "foe_mace", w = 1, scale = 1.5 } },
	m_fist = { { art = "m_fist", name = "ครูหมัดเหล็ก", w = 1 } },
	burma = {
		{ art = "e1", name = "พลดาบพม่า", arm = "iron_sword", w = 3 },
		{ art = "e2", name = "พลหอกพม่า", arm = "spear", w = 3, hp = 0.9, damage = 1.1 },
		lead { art = "e3", name = "หัวหน้าโจรพม่า", arm = "glaive", extra = { { "powder", 0.8, 2 }, { "iron", 0.6, 2 } } },
	},
	khmer = {
		{ art = "e4", name = "พลขวานคู่ขเมร", arm = "twin_axes", w = 3, damage = 1.1, hp = 0.9 },
		{ art = "e5", name = "พลโล่ขเมร", arm = "foe_pike", w = 3, hp = 1.1, damage = 0.9, speed = 0.92, guard = true },
		lead { art = "e6", name = "หัวหน้าโจรขเมร", arm = "foe_axe", extra = { { "cord", 0.8, 2 }, { "tin", 0.7, 2 } } },
	},
	lao = {
		{ art = "e7", name = "พลพร้าลาว", arm = "machete", w = 3 },
		{ art = "e8", name = "ดาบคู่ลาว", arm = "twin", w = 3, damage = 1.15, speed = 1.05, hp = 0.95 },
		lead { art = "e9", name = "หัวหน้าโจรลาว", arm = "glaive", extra = { { "leather", 0.9, 2 }, { "coal", 0.7, 2 } } },
	},
	cave = {
		{ art = "e10", name = "โจรเฝ้าถ้ำ", arm = "iron_sword", w = 3 },
		{ art = "e11", name = "โจรถ้ำขวานคู่", arm = "twin_axes", w = 2, hp = 1.15, damage = 1.1, speed = 0.95 },
		lead { art = "e12", name = "หัวหน้าโจรถ้ำ", arm = "foe_halberd", extra = { { "gold", 0.8, 1 }, { "lacquer", 0.4, 1 } } },
	},
	naga = {
		{ art = "e13", name = "ผีนาคาถือหอก", arm = "foe_jade_spear", w = 3, scale = 1.08 },
		{ art = "e14", name = "ผีนาคาดาบโล่", arm = "foe_jade_sword", w = 3, scale = 1.08, damage = 0.9, guard = true },
		{ art = "e15", name = "ผีนาคาธนู", arm = "foe_bow", w = 2, scale = 1.04, hp = 0.7, damage = 0.8, shoot = 42 },
		lead { art = "e16", name = "แม่ทัพผีนาคา", arm = "foe_trident", scale = 1.24, extra = { { "emerald", 0.5, 1 }, { "namphi", 0.4, 1 }, { "soul", 1, 1 } } },
	},
	krasue = { { art = "x1", name = "กระสือสาว", w = 3, scale = 1.3 }, { art = "x2", name = "กระสือเฒ่า", w = 1, scale = 1.4, hp = 1.5, damage = 1.25, money = 1.5, xp = 1.5, extra = { { "soul", 0.5, 1 } } } },
	krahang = { { art = "x3", name = "กระหัง", w = 1, scale = 1.4 } },
	tani = { { art = "x4", name = "ผีตานี", w = 3, scale = 1.45 }, { art = "x5", name = "นางพญาตานี", w = 1, hp = 1.8, damage = 1.3, money = 2, xp = 1.8, scale = 1.75, extra = { { "soul", 0.8, 1 } } } },
	takian = { { art = "x6", name = "นางตะเคียน", w = 1, scale = 1.6 } },
	pret = { { art = "x9", name = "เปรตยักษ์", w = 1, scale = 6 } },
	s_bolt = { { art = "x10", name = "ผีฟ้าผ่า", w = 1, scale = 1.55 } }, s_rain = { { art = "x11", name = "พรายสายฝน", w = 1, scale = 1.6 } }, s_lord = { { art = "x12", name = "ขุนศึกหัวขาด", w = 1, scale = 1.6 } },
	s_pob = { { art = "x13", name = "ปอบคลั่ง", w = 1, scale = 1.6 } }, s_hop = { { art = "x14", name = "กองกอยพายุ", w = 1, scale = 1.55 } }, s_rama = { { art = "x15", name = "รามสูร", w = 1, scale = 2.1 } },
}

-- สัตว์ขี่: ปกติเดิน กดค้าง Shift เพื่อวิ่ง (speed = ความเร็วตอนวิ่ง) แรงหมดแล้วเดินได้อย่างเดียวจนกว่าจะพักถึง ready (ช้างเดินอย่างเดียว ไม่ใช้แรง)
G.MOUNT_WALK = 16
G.RUN = 1.6 -- กด Shift วิ่ง: เร็วกว่าเดินกี่เท่า
G.mountStamina = { max = 100, run = 7, walk = 9, rest = 17, ready = 40 } -- ลดต่อวินาทีตอนวิ่ง / ฟื้นตอนเดิน / ฟื้นตอนหยุดหรือลงจากหลัง
G.mounts = {
	Horse = { name = "ม้า", speed = 46, jump = 58, lift = 5.2 },
	WarHorse = { name = "ม้าศึก", family = "Horse", speed = 49.2, jump = 60.9, stam = 1.15, lift = 5.2 },
	-- แบบทั้งหมดอยู่ใน tools/animals.py; family = ชนิดที่เควสและระบบอื่นมองเห็น
	Horse3 = { name = "ม้าขาวอานหนัง", family = "Horse", speed = 47.4, jump = 58, stam = 1.05, lift = 5.2 },
	Horse4 = { name = "ม้าขุนนาง", family = "Horse", speed = 49.7, jump = 60.9, stam = 1.2, lift = 5.2 },
	Horse5 = { name = "ม้าสีหมอก", family = "Horse", speed = 48.3, jump = 58, stam = 1.15, lift = 5.2 },
	Horse6 = { name = "ม้าทองชาวบ้าน", family = "Horse", speed = 47.4, jump = 58, stam = 1.1, lift = 5.2 },
	Horse7 = { name = "ม้าด่าง", family = "Horse", speed = 46.9, jump = 58, stam = 1.05, lift = 5.25 },
	Horse8 = { name = "ม้าเกราะเหล็ก", family = "Horse", speed = 48.8, jump = 58, stam = 1.35, lift = 5.2 },
	Horse9 = { name = "ม้าบรรทุก", family = "Horse", speed = 46, jump = 58, stam = 1.2, lift = 6.05 },
	Horse10 = { name = "ม้าซามูไร", family = "Horse", speed = 49.7, jump = 62.6, stam = 1.15, lift = 5.2 },
	Horse11 = { name = "ม้าหมอผี", family = "Horse", speed = 50.6, jump = 60.9, stam = 1.15, lift = 5.2 },
	Horse12 = { name = "ม้าทรงหลวง", family = "Horse", speed = 51.5, jump = 62.6, stam = 1.3, lift = 5.2 },
	Horse13 = { name = "ม้าแกลบ", family = "Horse", speed = 46, jump = 58, stam = 1.05, lift = 4 },
	Horse14 = { name = "ม้านิลมังกร", family = "Horse", speed = 50.6, jump = 63.8, stam = 1.25, lift = 5.2 },
	Elephant1 = { name = "ช้างบ้าน", family = "Elephant", walk = 12.6, speed = 30, stam = 1.3, jump = 0, lift = 11.55 },
	Elephant2 = { name = "ช้างศึก", family = "Elephant", walk = 12.6, speed = 30, stam = 1.3, jump = 0, lift = 11.95 },
	Elephant3 = { name = "ช้างเผือกหลวง", family = "Elephant", walk = 12.6, speed = 30, stam = 1.3, jump = 0, lift = 11.95 },
	Elephant4 = { name = "ช้างลากซุง", family = "Elephant", walk = 12.6, speed = 30, stam = 1.3, jump = 0, lift = 11.2 },
	Elephant5 = { name = "ช้างเกราะเหล็ก", family = "Elephant", walk = 12.6, speed = 30, stam = 1.3, jump = 0, lift = 12.05 },
	Elephant6 = { name = "ช้างเอราวัณ", family = "Elephant", walk = 12.6, speed = 30, stam = 1.3, jump = 0, lift = 11.95 },
	Elephant7 = { name = "ลูกช้าง", family = "Elephant", walk = 12.6, speed = 30, stam = 1.3, jump = 0, lift = 6.3 },
	Elephant8 = { name = "ช้างอาคม", family = "Elephant", walk = 12.6, speed = 30, stam = 1.3, jump = 0, lift = 11.7 },
	Buffalo1 = { name = "ควายนา", family = "Buffalo", walk = 12.5, speed = 32, jump = 46, lift = 4.8 },
	Buffalo2 = { name = "ควายเผือก", family = "Buffalo", walk = 12.5, speed = 32, jump = 46, lift = 4.95 },
	Buffalo3 = { name = "ควายไถนา", family = "Buffalo", walk = 12.5, speed = 32, jump = 46, lift = 4.7 },
	Buffalo4 = { name = "ควายธนู", family = "Buffalo", walk = 12.5, speed = 32, jump = 46, lift = 4.85 },
	Buffalo5 = { name = "ควายศึก", family = "Buffalo", walk = 12.5, speed = 32, jump = 46, lift = 4.95 },
	Buffalo6 = { name = "ควายป่า", family = "Buffalo", walk = 12.5, speed = 32, jump = 46, lift = 4.9 },
	Buffalo7 = { name = "ควายแข่ง", family = "Buffalo", walk = 12.5, speed = 32, jump = 46, lift = 4.95 },
	Buffalo8 = { name = "ทรพี", family = "Buffalo", walk = 12.5, speed = 32, jump = 46, lift = 4.95 },
}
G.vehicles = {
	Boat = { name = "เรือพาย", speed = 38, turn = 1.5, water = true, length = 12 },
	BigBoat = { name = "เรือสำเภา", speed = 46, turn = 0.9, water = true, length = 22 },
	Carriage = { name = "รถม้า", speed = 42, turn = 1.5, length = 15 },
	Cart = { name = "เกวียน", speed = 20, turn = 1.2, length = 12 },
}

-- kind: talk = ไปหา NPC, collect = เก็บของมาส่ง, kill = กำจัด (target "ghost" = ผีทุกชนิด), cannon = ยิงเป้า, ride = ขี่สัตว์, tame = จับม้า
G.quests = {
	-- เควสแรกของเกม: ผู้เล่นใหม่ได้เองไม่ต้องไปรับ (Raid.lua)
	{ id = "sita_raid", npc = "bua", title = "โจรบุกบ้านสีทา", kind = "raid", target = "sita", count = 1,
		offer = "โจรเขาควายพาพวกมาปล้นหมู่บ้านเราอีกแล้ว! คนหนุ่มออกไปนากันหมด หลานช่วยยายไล่มันไปทีเถิด", finish = "ขอบใจมากหลานเอ๊ย บ้านสีทารอดเพราะหลานแท้ ๆ เอาเงินนี่ไว้ใช้เถอะ แต่จะไปไหนมือเปล่าไม่ได้หรอก ไปหาลุงเส็งที่โรงตีเหล็กสิ แกเห็นหลานสู้แล้วอยากตีดาบให้", reward = { money = 60, xp = 110 } },
	{ id = "rice", npc = "market", title = "ข้าวห่อถึงป้อมเพชร", kind = "talk", target = "fort", count = 1,
		offer = "ทหารที่ป้อมเพชรยังไม่ได้กินข้าวกันเลย ช่วยเอาข้าวห่อไปให้ขุนศรปืนไฟที่ปลายเกาะทิศใต้หน่อยสิ", finish = "ข้าวห่อจากยายจันนี่เอง กำลังหิวพอดี ขอบใจมาก!", reward = { money = 40, xp = 50 } },
	-- ลุงเส็ง บ้านสีทา: ดาบเล่มแรก แล้วม้าตัวแรก   forge = ตีเสร็จแล้วใส่มือให้เลย  foal = รับได้เฉพาะคนที่ยังไม่มีม้าบ้าน (WildHorse.lua)
	{ id = "blade", npc = "seng", title = "ดาบเล่มแรก", kind = "collect", items = { copper = 5 }, after = "sita_raid", forge = true,
		offer = "เอ็งสู้โจรมือเปล่างั้นรึ บ้าดีเดือดนัก! ออกประตูหมู่บ้านไปหน่อยมีหินทองแดงอยู่ ขุดแร่มา 5 ก้อน ข้าจะตีดาบให้สักเล่ม", finish = "แร่ใช้ได้ เอ้า ดาบทองแดงของเอ็ง ข้าตีเป็นแค่นี้ล่ะ อยากได้ดีกว่านี้ต้องไปหาช่างในกรุง... อ้อ มีอีกเรื่อง เดี๋ยวมาคุยกับข้าใหม่", reward = { xp = 80, weapon = "copper_sword" } },
	{ id = "first_horse", npc = "seng", title = "ม้าที่โจรทิ้งไว้", kind = "tame", target = "horse", count = 1, after = "blade", foal = true,
		offer = "ตอนโจรหนี ม้ามันเตลิดเข้าทุ่งไปตัวหนึ่ง จับได้ก็เป็นของเอ็งไปเลย ตามรอยกีบหน้าประตูไป ค่อย ๆ เดินเข้าหา อย่าวิ่ง แล้วป้อนหญ้าให้มันไว้ใจ", finish = "ฮ่า ๆ มันยอมให้เอ็งขี่จริง ๆ! มีดาบมีม้าแล้ว ออกเดินทางได้ ขี่ตามถนนไปลพบุรีนะ กลางทางช่วยดูลุงแช่มพ่อค้าหาบของด้วย ได้ยินว่าแกโดนลิงปล้น", reward = { xp = 40 } },
	{ id = "monkey_den", npc = "cham", title = "รังโจรลิง", kind = "multi", after = "blade", tasks = { { kind = "kill", target = "monkey", count = 5 }, { kind = "kill", target = "boss_monkey", count = 1 } },
		offer = "ช่วยด้วยพ่อหนุ่มแม่สาว! ฝูงลิงลงมาแย่งหาบข้าไปหมดเลย มันขนไปไว้ที่ปรางค์ร้างหลังทุ่งนี่เอง จ่าฝูงหงอนทองตัวเบ้อเริ่ม ใครผ่านทางไปลพบุรีก็โดนทุกคน", finish = "ได้ของคืนแล้ว ขอบใจจริง ๆ! เอ้า เงินนี่ข้าให้ จากนี้ทางไปลพบุรีก็โล่งแล้ว ตามถนนไปเลย ผู้ใหญ่ทองหัวหน้าเหมืองกำลังหาคนเก่งแบบเอ็งอยู่", reward = { xp = 70, money = 60 } },
	{ id = "burma", npc = "palace", title = "ปราบกองโจรพม่า", kind = "kill", target = "burma", count = 5,
		offer = "กองโจรพม่าตั้งค่ายอยู่นอกเมืองทางตะวันตก ปล้นชาวบ้านมาหลายวันแล้ว จงไปปราบมา 5 คน", finish = "ฝีมือสมคำร่ำลือ วังหลวงจะจดจำความชอบนี้ไว้", reward = { money = 150, xp = 130 } },
	{ id = "learn_white", npc = "monk", title = "ศิษย์สายขาว", kind = "collect", items = { herb = 5 }, path = "white",
		offer = "อาคมสายขาวมีไว้ปกป้องผู้คน จงเก็บสมุนไพรมา 5 ต้นเพื่อทำยาให้ชาวบ้าน แล้วอาตมาจะรับเป็นศิษย์", finish = "ใจเจ้ามีเมตตา จากนี้เจ้าคือศิษย์สายขาว", reward = { xp = 170 } },
	{ id = "cannon", npc = "fort", title = "ฝึกยิงปืนใหญ่", kind = "cannon", count = 3,
		offer = "อยากลองปืนใหญ่ไหม แพเป้าลอยอยู่ในแม่น้ำ ยิงให้โดน 3 ครั้ง", finish = "แม่นดี! ข้าศึกเห็นคงไม่กล้าเข้าใกล้", reward = { money = 100, xp = 90 } },
	{ id = "japan_iron", npc = "japan", title = "เหล็กของช่างดาบ", kind = "collect", items = { iron = 6 },
		offer = "ดาบดีต้องเริ่มจากเหล็กดี ในถ้ำลพบุรีห้องลึกมีแร่เหล็ก นำมา 6 ก้อน ข้าจะตีดาบคู่ให้", finish = "เหล็กนี้มีวิญญาณ... รับดาบคู่ไป ใช้ให้คู่ควร", reward = { xp = 160, weapon = "twin" } },
	{ id = "dutch_goods", npc = "dutch", title = "ผ้าแพรถึงตลาด", kind = "talk", target = "market", count = 1,
		offer = "ผ้าแพรมัดนี้ลูกค้าคือยายจันที่ตลาดกลางเมือง ใช้เรือหรือรถม้าไปส่งให้ที เรามีค่าจ้าง", finish = "ผ้าแพรมาแล้ว สวยจริง ๆ ฝากขอบใจพ่อค้าฮอลันดาด้วยนะ", reward = { money = 120, xp = 70 } },
	{ id = "cast", npc = "portugal", title = "หล่อปืนใหญ่", kind = "collect", items = { copper = 3, tin = 3 },
		offer = "ปืนใหญ่สำริดต้องใช้ทองแดง 3 ก้อนกับดีบุก 3 ก้อน ดีบุกหาได้ที่ถ้ำบางสะพานทางตะวันตกเฉียงใต้", finish = "พอดีเลย ปืนกระบอกนี้จะตั้งชื่อตามท่าน!", reward = { money = 180, xp = 150 } },
	{ id = "ghosts", npc = "priest", title = "เสียงร้องยามค่ำ", kind = "kill", target = "ghost", count = 3,
		offer = "ทุกค่ำคืนมีเสียงร้องรอบหมู่บ้าน ชาวบ้านกลัวมาก ช่วยไล่ผีให้ได้ 3 ตนหลังตะวันตกดิน", finish = "คืนนี้คงหลับสบาย ขอพระเจ้าคุ้มครองท่าน", reward = { money = 180, xp = 170 } },
	{ id = "lao", npc = "lopburi", title = "ทางเหมืองปลอดภัย", kind = "kill", target = "lao", count = 5,
		offer = "กองโจรลาวตั้งค่ายข้างทางไปเหมือง คนงานไม่กล้าเดินทาง ช่วยปราบสัก 5 คน", finish = "ขุดแร่กันได้สบายใจแล้ว ขอบใจพ่อหนุ่มแม่สาวมาก", reward = { money = 130, xp = 110 } },
	{ id = "cave", npc = "bang", title = "ทวงคืนถ้ำทอง", kind = "kill", target = "cave", count = 4,
		offer = "ในถ้ำบางสะพานมีทอง แต่โจรยึดห้องลึกไว้ ปราบมันสัก 4 คน แล้วเราแบ่งทองกัน", finish = "ทองส่วนของเอ็ง เอาไปตีดาบงาม ๆ เถอะ", reward = { money = 200, xp = 220, item = { gold = 4 } } },
	{ id = "elephant", npc = "mahout", title = "ขึ้นหลังช้าง", kind = "ride", target = "Elephant", count = 1,
		offer = "ช้างฉลาดกว่าคนอีกนะ ลองขึ้นขี่ช้างในเพนียดดูสักเชือกสิ", finish = "ช้างยอมให้ขี่ แสดงว่าใจเอ็งใช้ได้", reward = { money = 60, xp = 50 } },
	-- lead = พาสัตว์กลับ, haul = ขนของด้วยเกวียน  deliver = คนรับงานปลายทาง (ไม่ใส่ = กลับไปหาคนให้เควส)
	{ id = "cargo", npc = "port", title = "ขนของขึ้นตลาด", kind = "haul", target = "market", deliver = "market", count = 1, level = 2,
		offer = "ของลงจากสำเภาเต็มท่าแล้ว ขึ้นเกวียนที่จอดข้างท่า แล้วขับเอาไปส่งยายจันที่ตลาดกลางเมืองที", finish = "ของจากท่าสำเภามาถึงแล้ว ไม่แตกสักชิ้น เก่งจริง ๆ", reward = { money = 180, xp = 100 } },
	{ id = "stray", npc = "herder", title = "ตามช้างหลงป่า", kind = "lead", target = "herd", count = 1, level = 3,
		offer = "ช้างของข้าหายไปในป่าตั้งแต่เมื่อคืน ช่วยไปตามหา แล้วขี่มันกลับมาที่คอกให้ที", finish = "โธ่ ลูกพ่อ กลับมาแล้ว! ขอบใจมาก รับนี่ไว้เถอะ", reward = { money = 160, xp = 150 } },
	{ id = "khmer", npc = "north", title = "โจรที่โบราณสถาน", kind = "kill", target = "khmer", count = 5,
		offer = "กองโจรขเมรซ่องสุมอยู่เหนือโบราณสถานฝั่งตะวันออก ช่วยปราบ 5 คนที", finish = "ชาวบ้านฝั่งเหนือเป็นหนี้บุญคุณเอ็งแล้ว", reward = { money = 150, xp = 130 } },
	{ id = "learn_dark", npc = "shaman", title = "ศิษย์สายดำ", kind = "kill", target = "ghost", count = 3, path = "dark", night = true,
		offer = "เหอะ ๆ กล้ามาถึงป่าช้ายามค่ำ... ไปสยบผีมา 3 ตน ให้ข้าเห็นว่าเอ็งไม่กลัวมัน แล้วข้าจะสอนสายดำให้", finish = "ดี... วิญญาณพวกนั้นจำกลิ่นเอ็งได้แล้ว จากนี้เอ็งคือศิษย์สายดำ", reward = { xp = 170 } },
	-- เควสชุดพิเศษ: kind = multi มีหลายงานในเควสเดียว  level = เลเวลขั้นต่ำ  after = ต้องผ่านเควสนี้ก่อน
	{ id = "set_tiger", npc = "lopburi", title = "ล่าเสือคำ", kind = "multi", level = 4, after = "lao", tasks = { { kind = "kill", target = "lao", count = 8 }, { kind = "kill", target = "boss_tiger", count = 1 }, { kind = "item", id = "leather", count = 6 } },
		offer = "หัวหน้ากองโจรลาวชื่อเสือคำ ซ่อนตัวที่ผาเสือดำทางตะวันออกของค่าย ใครล้มมันได้ ข้าจะเย็บหนังเสือของมันเป็นเกราะให้", finish = "เสือคำสิ้นชื่อแล้ว! ชุดเสือดำนี้เป็นของเอ็ง", reward = { armor = "tiger", money = 150, xp = 220 } },
	{ id = "set_samurai", npc = "japan", title = "เกราะอาสาญี่ปุ่น", kind = "multi", level = 7, after = "japan_iron", tasks = { { kind = "kill", target = "cave", count = 8 }, { kind = "item", id = "iron", count = 15 }, { kind = "item", id = "silver", count = 6 }, { kind = "item", id = "cord", count = 6 }, { kind = "item", id = "lacquer", count = 3 } },
		offer = "กรมอาสาของเราเคยสวมเกราะร้อยเชือกออกรบเคียงทหารสยาม หากเจ้าพิสูจน์ฝีมือในถ้ำบางสะพานและหาวัสดุมาครบ ข้าจะร้อยเกราะให้หนึ่งชุด", finish = "สมเป็นสหายร่วมรบ สวมมันด้วยเกียรติ", reward = { armor = "samurai", money = 250, xp = 380 } },
	{ id = "set_naga", npc = "bang", title = "เกล็ดนาคในถ้ำลึก", kind = "multi", level = 9, after = "cave", tasks = { { kind = "kill", target = "naga", count = 10 }, { kind = "item", id = "emerald", count = 6 }, { kind = "item", id = "quartz", count = 8 }, { kind = "item", id = "namphi", count = 3 } },
		offer = "ทางตะวันออกเฉียงใต้มีถ้ำนาคา ลึกและงามกว่าที่นี่มาก แต่มีทหารผีเฝ้าอยู่ เอามรกตกับผลึกมาให้ข้า ข้ารู้วิธีเรียงมันเป็นเกราะเกล็ดนาค", finish = "งามเหลือเกิน เกล็ดทุกแผ่นมีแสงของนาค", reward = { armor = "naga", money = 400, xp = 600 } },
	{ id = "set_spirit", npc = "shaman", title = "สยบผีหลวง", kind = "multi", level = 10, after = "learn_dark", tasks = { { kind = "kill", target = "ghost", count = 15 }, { kind = "kill", target = "boss_spirit", count = 1 }, { kind = "item", id = "soul", count = 12 } },
		offer = "หลุมเก่าทางตะวันตกของป่าช้าฝังขุนนางที่ตายทั้งแค้น มันออกมาทุกคืน... สยบมันให้ได้ แล้วข้าจะลงอาคมชุดของมันให้เอ็งสวม", finish = "มันยอมเอ็งแล้ว... สวมชุดนี้แล้วแรงเอ็งจะไม่ใช่แรงคน", reward = { armor = "spirit", money = 400, xp = 710 } },
	{ id = "set_war", npc = "palace", title = "ยอดนักรบแห่งกรุงศรีฯ", kind = "multi", level = 12, after = "burma", tasks = { { kind = "kill", target = "burma", count = 20 }, { kind = "kill", target = "boss_general", count = 1 }, { kind = "item", id = "iron", count = 20 }, { kind = "item", id = "namphi", count = 8 }, { kind = "item", id = "gold", count = 6 }, { kind = "item", id = "leather", count = 10 } },
		offer = "ทัพหลวงพม่าตั้งอยู่หลังค่ายโจรทางตะวันตก แม่ทัพอังวะคุมเอง ผู้ใดตัดทัพนั้นได้และนำเหล็กน้ำพี้มาครบ ช่างหลวงจะตีชุดออกรบให้ ชุดนี้มีแต่ยอดนักรบเท่านั้นที่ได้สวม", finish = "กรุงศรีฯ รอดเพราะเจ้า! จงสวมชุดออกรบนี้ และยืนแถวหน้าของกองทัพ", reward = { armor = "war", money = 800, xp = 1200 } },
	{ id = "set_royal", npc = "palace", title = "จอมทัพทองคำ", kind = "multi", level = 16, after = "set_war", tasks = { { kind = "kill", target = "boss_tiger", count = 1 }, { kind = "kill", target = "boss_general", count = 1 }, { kind = "kill", target = "boss_spirit", count = 1 }, { kind = "kill", target = "boss_giant", count = 1 }, { kind = "item", id = "gold", count = 20 }, { kind = "item", id = "ruby", count = 6 }, { kind = "item", id = "star", count = 1 } },
		offer = "เหลือเพียงตำแหน่งเดียวในกรุงศรีฯ ที่ยังว่าง คือจอมทัพ จงปราบสี่จอมภัยแห่งแผ่นดิน รวมถึงยักษ์ในถ้ำนาคา แล้วกลับมารับเกราะทองคำ", finish = "ทั้งแผ่นดินรู้จักชื่อเจ้าแล้ว จอมทัพแห่งกรุงศรีอยุธยา!", reward = { armor = "royal", money = 2500, xp = 3000 } },
}
G.questById = {}
for _, q in ipairs(G.quests) do G.questById[q.id] = q end

G.idle = {
	cham = "ลิงแถวลพบุรีน่ะ มือไวกว่าโจรคนอีก มีของกินอย่าถือให้มันเห็นเชียว",
	market = "ผักสด ปลาสด เลือกดูก่อนได้จ้ะ ท่าเรืออยู่ริมประตูน้ำ", smith = "มีแร่เมื่อไหร่ก็มาใช้เตาข้าง ๆ ข้าได้", palace = "เขตพระราชฐาน สำรวมด้วย",
	monk = "ทำดีไว้เถิดโยม", fort = "ปืนทุกกระบอกพร้อมยิงเสมอ", japan = "ดาบคือใจของผู้ถือ", dutch = "สินค้าจากบาตาเวียเพิ่งขึ้นท่า", portugal = "ระวังน้ำโลหะร้อน ๆ ด้วย",
	priest = "ขอให้เดินทางปลอดภัย", lopburi = "ถ้ำอยู่ทางเหนือ เดินตามทางไป", bang = "ถ้ำอยู่ตีนเขาทางตะวันตกเฉียงใต้", mahout = "ช้างวิ่งชนโจรกระเด็นเลยนะ", north = "ลมแม่น้ำเย็นดีนะวันนี้",
	bua = "อยู่บ้านสีทานี่ร่มเย็นดี เหนื่อยเมื่อไรก็กลับมาพักนะหลาน", seng = "ข้าชื่อเส็ง ตีเหล็กอยู่บ้านสีทามาทั้งชีวิต ดาบหมั่นเช็ดหมั่นลับ มันจะได้ไม่ทิ้งเอ็ง",
	shaman = "เงากำลังมองเอ็งอยู่...", herder = "ช้างจำคนใจดีได้เสมอ", port = "ลมดีเมื่อไหร่ สำเภาก็เข้าท่าเมื่อนั้น",
}
-- เงินที่ได้แทน เมื่อรางวัลเควสเป็นอาวุธที่มีอยู่แล้ว
G.duplicateWeaponMoney = 120
G.MAX_QUESTS = 6
-- งานย่อยของเควส multi: คืนจำนวนที่ทำแล้วของงานที่ i
function G.taskHave(q, i, active, items)
	local t = q.tasks[i]
	return t.kind == "item" and math.min(items[t.id] or 0, t.count) or math.min(type(active) == "table" and active[i] or 0, t.count)
end
G.pathNames = { white = "สายขาว", dark = "สายดำ" }

-- ม้าของนายม้า: ซื้อด้วยเงิน (price, level) หรือได้จากภารกิจ (quest = ทำเควสสำเร็จ, boss = เคยชนะบอส)
-- ความเร็ว ความอึด (stam) และกระโดด แก้ที่ G.mounts
G.horses = {
	{ id = "Horse", name = "ม้าบ้าน", price = 0, note = "เควสม้าที่โจรทิ้งไว้ ของลุงเส็ง บ้านสีทา", desc = "ม้าน้ำตาลเชื่อง ตัวแรกของทุกคน" },
	{ id = "Horse13", price = 250, desc = "ม้าไทยตัวเล็ก คล่องและกินน้อย" },
	{ id = "Horse9", price = 400, desc = "แบกของหนักได้ทั้งวัน ไม่เร็วแต่ทนมาก" },
	{ id = "Horse7", price = 600, desc = "ขาวแต้มน้ำตาล ผ้ารองอานลายสด" },
	{ id = "Horse3", price = 800, desc = "ขาวทั้งตัว อานหนังเย็บมือ" },
	{ id = "Horse6", price = 1000, desc = "ขนสีทอง แผงคอขาว ชาวบ้านชอบ" },
	{ id = "Horse5", price = 1500, level = 5, desc = "เทาลายจุด ตาฟ้า วิ่งทนกว่าม้าบ้าน" },
	{ id = "WarHorse", price = 2500, level = 8, desc = "ฝึกมาเพื่อออกศึก เร็วและไม่ตื่นเสียงปืน" },
	{ id = "Horse4", price = 3500, level = 10, desc = "เครื่องประดับทอง ม้าของขุนนาง" },
	{ id = "Horse10", quest = "set_samurai", note = "เควสหมู่บ้านญี่ปุ่น", desc = "เกราะญี่ปุ่นผูกเชือกคราม" },
	{ id = "Horse11", quest = "set_spirit", note = "เควสสยบผีหลวง", desc = "ม้าดำลงอาคม มีแสงเขียวตามตัว" },
	{ id = "Horse8", boss = "boss_general", note = "ชนะแม่ทัพอังวะ", desc = "เกราะเหล็กทั้งตัว อึดที่สุด" },
	{ id = "Horse14", boss = "boss_giant", note = "ชนะยักษ์ถ้ำนาคา", desc = "เกล็ดมังกร เขาทอง กระโดดสูงที่สุด" },
	{ id = "Horse12", quest = "set_royal", note = "เควสจอมทัพทองคำ", desc = "ม้าทรงเครื่องทอง เร็วที่สุด" },
}
G.horseById = {}
for _, h in ipairs(G.horses) do h.name = h.name or G.mounts[h.id].name; G.horseById[h.id] = h end
G.stableNpc = { stable = true, stable2 = true }
G.HORSE_TRY = 60 -- ลองขี่กี่วินาที

function G.xpFor(level) return 60 + level * 45 end
-- จำนวนผีที่ออกคืนหนึ่ง (สุ่มที่เกิดทุกตัว)  และรายชื่อผีพายุ
G.nightGhosts = { krasue = 6, krahang = 5, tani = 6, takian = 5, pret = 1 }
G.stormGhosts = { "s_bolt", "s_rain", "s_lord", "s_pob", "s_hop", "s_rama" }
function G.isNight(t) return t >= 18.5 or t < 5.5 end
return G
