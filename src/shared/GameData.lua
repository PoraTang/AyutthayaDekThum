-- ข้อมูลเกมทั้งหมดอยู่ไฟล์นี้: แร่ อาวุธ ศัตรู เควส ปรับตัวเลขและข้อความได้เลย
local G = {}

G.MONEY = "พดด้วง"
G.items = {
	copper = { name = "แร่ทองแดง", color = Color3.fromRGB(200, 116, 58) },
	iron = { name = "แร่เหล็ก", color = Color3.fromRGB(160, 162, 172) },
	tin = { name = "แร่ดีบุก", color = Color3.fromRGB(213, 219, 224) },
	gold = { name = "แร่ทองคำ", color = Color3.fromRGB(255, 201, 60) },
	herb = { name = "สมุนไพร", color = Color3.fromRGB(120, 200, 80) },
}
G.itemOrder = { "copper", "iron", "tin", "gold", "herb" }

-- damage = แรง, cooldown = วินาทีต่อครั้ง, range = ระยะตี, cost = แร่ที่ใช้ตี
G.weapons = {
	machete = { name = "มีดพร้า", damage = 12, cooldown = 0.5, range = 8, blade = 2.6, color = Color3.fromRGB(150, 150, 150) },
	spear = { name = "หอก", damage = 16, cooldown = 0.7, range = 12, blade = 6, style = "pole", color = Color3.fromRGB(200, 205, 210), cost = { copper = 4 } },
	copper_sword = { name = "ดาบทองแดง", damage = 20, cooldown = 0.5, range = 9, blade = 3.6, color = Color3.fromRGB(200, 116, 58), cost = { copper = 7 } },
	bronze_sword = { name = "ดาบสำริด", damage = 28, cooldown = 0.5, range = 9, blade = 3.8, color = Color3.fromRGB(176, 141, 68), cost = { copper = 8, tin = 4 } },
	twin = { name = "ดาบคู่", damage = 24, cooldown = 0.3, range = 8.5, blade = 3.2, style = "twin", color = Color3.fromRGB(205, 210, 216), cost = { iron = 8, tin = 4 } },
	iron_sword = { name = "ดาบเหล็ก", damage = 36, cooldown = 0.5, range = 9.5, blade = 4, color = Color3.fromRGB(205, 210, 216), cost = { iron = 9, copper = 3 } },
	glaive = { name = "ง้าว", damage = 46, cooldown = 0.85, range = 14, blade = 7, style = "pole", color = Color3.fromRGB(215, 220, 226), cost = { iron = 12, copper = 6 } },
	gold_sword = { name = "ดาบทองคำ", damage = 56, cooldown = 0.45, range = 10, blade = 4.2, color = Color3.fromRGB(255, 201, 60), cost = { iron = 10, gold = 8 } },
}
G.weaponOrder = { "spear", "copper_sword", "bronze_sword", "twin", "iron_sword", "glaive", "gold_sword" }

local C = Color3.fromRGB
G.enemies = {
	burma = { name = "กองโจรพม่า", hp = 70, damage = 8, speed = 14, money = 12, xp = 18, shirt = C(170, 45, 38), pants = C(70, 50, 36), wrap = C(240, 232, 214), weapon = true },
	khmer = { name = "กองโจรขเมร", hp = 85, damage = 10, speed = 13, money = 15, xp = 22, shirt = C(45, 90, 138), pants = C(52, 60, 44), wrap = C(180, 40, 40), weapon = true },
	lao = { name = "กองโจรลาว", hp = 60, damage = 7, speed = 15, money = 11, xp = 16, shirt = C(217, 162, 51), pants = C(84, 48, 90), wrap = C(84, 48, 90), weapon = true },
	cave = { name = "โจรเฝ้าถ้ำ", hp = 130, damage = 13, speed = 14, money = 26, xp = 36, shirt = C(48, 44, 42), pants = C(34, 30, 28), wrap = C(120, 30, 26), weapon = true },
	krasue = { name = "กระสือ", ghost = true, hp = 80, damage = 10, speed = 17, money = 24, xp = 32 },
	krahang = { name = "กระหัง", ghost = true, hp = 95, damage = 11, speed = 18, money = 26, xp = 36 },
	tani = { name = "ผีตานี", ghost = true, hp = 110, damage = 12, speed = 13, money = 28, xp = 40 },
	takian = { name = "นางตะเคียน", ghost = true, hp = 140, damage = 14, speed = 13, money = 34, xp = 48 },
	pret = { name = "เปรต", ghost = true, hp = 240, damage = 20, speed = 11, money = 60, xp = 90 },
}

G.mounts = {
	Horse = { name = "ม้า", speed = 46, jump = 58, lift = 4.9 },
	Elephant = { name = "ช้าง", speed = 27, jump = 0, lift = 12.8 },
}
G.vehicles = {
	Boat = { name = "เรือพาย", speed = 38, turn = 1.5, water = true, length = 12 },
	BigBoat = { name = "เรือสำเภา", speed = 46, turn = 0.9, water = true, length = 22 },
	Carriage = { name = "รถม้า", speed = 42, turn = 1.5, length = 15 },
	Cart = { name = "เกวียน", speed = 20, turn = 1.2, length = 12 },
}

-- kind: talk = ไปหา NPC, collect = เก็บของมาส่ง, kill = กำจัด (target "ghost" = ผีทุกชนิด), cannon = ยิงเป้า, ride = ขี่สัตว์
G.quests = {
	{ id = "rice", npc = "market", title = "ข้าวห่อถึงป้อมเพชร", kind = "talk", target = "fort", count = 1,
		offer = "ทหารที่ป้อมเพชรยังไม่ได้กินข้าวกันเลย ช่วยเอาข้าวห่อไปให้ขุนศรปืนไฟที่ปลายเกาะทิศใต้หน่อยสิ", finish = "ข้าวห่อจากยายจันนี่เอง กำลังหิวพอดี ขอบใจมาก!", reward = { money = 40, xp = 40, merit = 2 } },
	{ id = "blade", npc = "smith", title = "ดาบเล่มแรก", kind = "collect", items = { copper = 5 },
		offer = "มีดพร้านั่นสู้ใครไม่ได้หรอก ขี่ม้าออกประตูเหนือไปถ้ำลพบุรี ขุดแร่ทองแดงมา 5 ก้อน ข้าจะตีดาบให้", finish = "แร่เนื้อดี! เอ้า ดาบทองแดงของเอ็ง", reward = { xp = 80, weapon = "copper_sword" } },
	{ id = "burma", npc = "palace", title = "ปราบกองโจรพม่า", kind = "kill", target = "burma", count = 5,
		offer = "กองโจรพม่าตั้งค่ายอยู่นอกเมืองทางตะวันตก ปล้นชาวบ้านมาหลายวันแล้ว จงไปปราบมา 5 คน", finish = "ฝีมือสมคำร่ำลือ วังหลวงจะจดจำความชอบนี้ไว้", reward = { money = 150, xp = 130 } },
	{ id = "learn_white", npc = "monk", title = "ศิษย์สายขาว", kind = "collect", items = { herb = 5 }, path = "white",
		offer = "อาคมสายขาวมีไว้ปกป้องผู้คน จงเก็บสมุนไพรมา 5 ต้นเพื่อทำยาให้ชาวบ้าน แล้วอาตมาจะรับเป็นศิษย์", finish = "ใจเจ้ามีเมตตา จากนี้เจ้าคือศิษย์สายขาว", reward = { xp = 120, merit = 10 } },
	{ id = "cannon", npc = "fort", title = "ฝึกยิงปืนใหญ่", kind = "cannon", count = 3,
		offer = "อยากลองปืนใหญ่ไหม แพเป้าลอยอยู่ในแม่น้ำ ยิงให้โดน 3 ครั้ง", finish = "แม่นดี! ข้าศึกเห็นคงไม่กล้าเข้าใกล้", reward = { money = 100, xp = 90 } },
	{ id = "japan_iron", npc = "japan", title = "เหล็กของช่างดาบ", kind = "collect", items = { iron = 6 },
		offer = "ดาบดีต้องเริ่มจากเหล็กดี ในถ้ำลพบุรีห้องลึกมีแร่เหล็ก นำมา 6 ก้อน ข้าจะตีดาบคู่ให้", finish = "เหล็กนี้มีวิญญาณ... รับดาบคู่ไป ใช้ให้คู่ควร", reward = { xp = 160, weapon = "twin" } },
	{ id = "dutch_goods", npc = "dutch", title = "ผ้าแพรถึงตลาด", kind = "talk", target = "market", count = 1,
		offer = "ผ้าแพรมัดนี้ลูกค้าคือยายจันที่ตลาดกลางเมือง ใช้เรือหรือรถม้าไปส่งให้ที เรามีค่าจ้าง", finish = "ผ้าแพรมาแล้ว สวยจริง ๆ ฝากขอบใจพ่อค้าฮอลันดาด้วยนะ", reward = { money = 120, xp = 70 } },
	{ id = "cast", npc = "portugal", title = "หล่อปืนใหญ่", kind = "collect", items = { copper = 3, tin = 3 },
		offer = "ปืนใหญ่สำริดต้องใช้ทองแดง 3 ก้อนกับดีบุก 3 ก้อน ดีบุกหาได้ที่ถ้ำบางสะพานทางตะวันตกเฉียงใต้", finish = "พอดีเลย ปืนกระบอกนี้จะตั้งชื่อตามท่าน!", reward = { money = 180, xp = 150 } },
	{ id = "ghosts", npc = "priest", title = "เสียงร้องยามค่ำ", kind = "kill", target = "ghost", count = 3,
		offer = "ทุกค่ำคืนมีเสียงร้องรอบหมู่บ้าน ชาวบ้านกลัวมาก ช่วยไล่ผีให้ได้ 3 ตนหลังตะวันตกดิน", finish = "คืนนี้คงหลับสบาย ขอพระเจ้าคุ้มครองท่าน", reward = { money = 180, xp = 140, merit = 6 } },
	{ id = "lao", npc = "lopburi", title = "ทางเหมืองปลอดภัย", kind = "kill", target = "lao", count = 5,
		offer = "กองโจรลาวตั้งค่ายข้างทางไปเหมือง คนงานไม่กล้าเดินทาง ช่วยปราบสัก 5 คน", finish = "ขุดแร่กันได้สบายใจแล้ว ขอบใจพ่อหนุ่มแม่สาวมาก", reward = { money = 130, xp = 110 } },
	{ id = "cave", npc = "bang", title = "ทวงคืนถ้ำทอง", kind = "kill", target = "cave", count = 4,
		offer = "ในถ้ำบางสะพานมีทอง แต่โจรยึดห้องลึกไว้ ปราบมันสัก 4 คน แล้วเราแบ่งทองกัน", finish = "ทองส่วนของเอ็ง เอาไปตีดาบงาม ๆ เถอะ", reward = { money = 200, xp = 220, item = { gold = 4 } } },
	{ id = "elephant", npc = "mahout", title = "ขึ้นหลังช้าง", kind = "ride", target = "Elephant", count = 1,
		offer = "ช้างฉลาดกว่าคนอีกนะ ลองขึ้นขี่ช้างในเพนียดดูสักเชือกสิ", finish = "ช้างยอมให้ขี่ แสดงว่าใจเอ็งใช้ได้", reward = { money = 60, xp = 50 } },
	{ id = "khmer", npc = "north", title = "โจรที่โบราณสถาน", kind = "kill", target = "khmer", count = 5,
		offer = "กองโจรขเมรซ่องสุมอยู่เหนือโบราณสถานฝั่งตะวันออก ช่วยปราบ 5 คนที", finish = "ชาวบ้านฝั่งเหนือเป็นหนี้บุญคุณเอ็งแล้ว", reward = { money = 150, xp = 130 } },
	{ id = "learn_dark", npc = "shaman", title = "ศิษย์สายดำ", kind = "kill", target = "ghost", count = 3, path = "dark", night = true,
		offer = "เหอะ ๆ กล้ามาถึงป่าช้ายามค่ำ... ไปสยบผีมา 3 ตน ให้ข้าเห็นว่าเอ็งไม่กลัวมัน แล้วข้าจะสอนสายดำให้", finish = "ดี... วิญญาณพวกนั้นจำกลิ่นเอ็งได้แล้ว จากนี้เอ็งคือศิษย์สายดำ", reward = { xp = 120, karma = 10 } },
}
G.questById = {}
for _, q in ipairs(G.quests) do G.questById[q.id] = q end

G.idle = {
	market = "ผักสด ปลาสด เลือกดูก่อนได้จ้ะ ท่าเรืออยู่ริมประตูน้ำ", smith = "มีแร่เมื่อไหร่ก็มาใช้เตาข้าง ๆ ข้าได้", palace = "เขตพระราชฐาน สำรวมด้วย",
	monk = "ทำดีไว้เถิดโยม", fort = "ปืนทุกกระบอกพร้อมยิงเสมอ", japan = "ดาบคือใจของผู้ถือ", dutch = "สินค้าจากบาตาเวียเพิ่งขึ้นท่า", portugal = "ระวังน้ำโลหะร้อน ๆ ด้วย",
	priest = "ขอให้เดินทางปลอดภัย", lopburi = "ถ้ำอยู่ทางเหนือ เดินตามทางไป", bang = "ถ้ำอยู่ตีนเขาทางตะวันตกเฉียงใต้", mahout = "ช้างวิ่งชนโจรกระเด็นเลยนะ", north = "ลมแม่น้ำเย็นดีนะวันนี้",
	shaman = "เงากำลังมองเอ็งอยู่...",
}
G.pathNames = { white = "สายขาว", dark = "สายดำ" }
-- ท่าอาคมยังไม่ได้ออกแบบ ใส่ชื่อและผลลัพธ์ทีหลังตรงนี้
G.skills = { white = { "ท่า 1", "ท่า 2", "ท่า 3", "ท่าใหญ่" }, dark = { "ท่า 1", "ท่า 2", "ท่า 3", "ท่าใหญ่" } }

function G.xpFor(level) return 60 + level * 45 end
function G.isNight(t) return t >= 18.5 or t < 5.5 end
return G
