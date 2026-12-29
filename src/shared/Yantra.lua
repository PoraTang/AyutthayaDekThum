-- ยันต์ 30 ลาย: ความสามารถ เงื่อนไข และตัวเลขทั้งหมด ปรับสมดุลได้ที่นี่ที่เดียว
-- pas = ผลติดตัว, cast = ท่าร่าย, cd = วินาทีที่ต้องรอ, big = ลายใหญ่ (สวมช่อง 8)
-- image = เลขรูปที่อัปโหลดขึ้น Roblox แล้ว (0 = วาดจากข้อมูลลายใน client/YantArt*.lua)
local C = Color3.fromRGB
local Y = { SLOTS = { "5", "6", "7" }, BIG = "8", list = {}, order = { white = {}, dark = {} }, TURTLE = 25 }
Y.teacher = { white = "monk", dark = "shaman" }
Y.teacherName = { white = "พระอาจารย์คง", dark = "หมอผีดำ" }
local function k(kind, n, text) return { t = "count", key = "k_" .. kind, n = n, text = text } end
local function c(key, n, text) return { t = "count", key = key, n = n, text = text } end
local function add(path, name, level, money, give, tasks, pas, cast, cd, color, p, big)
	local n = #Y.order[path] + 1
	local id = (path == "white" and "w" or "d") .. n
	Y.list[id] = { id = id, n = n, path = path, name = name, level = level, money = money, give = give, tasks = tasks, pas = pas, cast = cast, cd = cd, color = color, p = p, big = big or false, image = 0 }
	table.insert(Y.order[path], id)
end
local W, D = "white", "dark"
---------------- สายขาว ----------------
add(W, "เก้ายอด", 1, 0, {}, { { t = "done", id = "learn_white", text = "จบเควสศิษย์สายขาว" } }, "รับแรงตีน้อยลง 8%", "เกราะแสงเก้าชั้น กันได้ 9 ครั้งใน 15 วิ", 32, C(255, 206, 84), { hits = 9, time = 15 })
add(W, "ห้าแถว", 3, 60, { meal = 3 }, {}, "พลังเหนื่อยฟื้นไวขึ้น 20%", "เสาแสงห้าสี เพื่อนในวงแรงขึ้นและวิ่งไวขึ้น 20% 10 วิ", 36, C(255, 170, 70), { r = 16, time = 10, more = 0.2 })
add(W, "บัวบาน", 4, 80, { herb = 15 }, { c("tonic", 3, "กินยาหม้อรักษาตัว") }, "ยาและการรักษาแรงขึ้น 25%", "บัวยักษ์บานใต้เท้า ฟื้นเลือดทั้งทีม 40% ใน 4 วิ", 36, C(255, 150, 190), { r = 16, time = 4, heal = 0.4 })
add(W, "แปดทิศ", 6, 150, { lead = 8 }, { c("cannon", 8, "ยิงเป้าปืนใหญ่โดน") }, "โดนกระสุนและของขว้างเบาลง 15%", "รั้วแสงแปดทิศ กันกระสุนและของขว้าง 5 วิ ศัตรูในรั้วช้าลง", 30, C(255, 220, 120), { r = 13, time = 5 })
add(W, "ตะวันทรงกลด", 13, 1000, { t_spirit = 1 }, { c("ghost", 30, "ปราบผี"), k("boss_spirit", 1, "ล้มผีหลวงเฝ้ากรุ") }, "ตีผีแรงขึ้น 30%", "ท่าใหญ่: แสงตะวันลงจากฟ้า เผาผีทั้งวง", 90, C(255, 190, 40), { r = 22, power = 2.4, ghost = 6 }, true)
add(W, "ปลาตะเพียนคู่", 5, 100, { silver = 3 }, { c("sold", 500, "ขายของที่ตลาดรวมเป็นเงิน") }, "ได้เงินจากศัตรูเพิ่ม 15%", "ฝนเงินฝนทอง ศัตรูที่ล้มใน 10 วิ ให้เงินและของเพิ่ม", 60, C(255, 200, 60), { r = 20, time = 10 })
add(W, "หงส์ทอง", 7, 220, { gold = 4 }, { c("chedi", 5, "ไหว้พระเจดีย์ไม่ซ้ำองค์") }, "กระโดดสูงขึ้น", "กางปีกแสง พาทีมร่อนข้ามที่สูง 5 วิ", 28, C(255, 214, 90), { r = 14, time = 5 })
add(W, "หนุมาน", 8, 280, { cord = 6 }, { c("run", 1, "วิ่งส่งสารถึงป้อมเพชรทันเวลา") }, "วิ่งไวขึ้น 10%", "กระโจนไกล แล้วทุบพื้นให้ศัตรูล้ม", 18, C(244, 244, 250), { r = 11, far = 34, power = 2.6, stun = 1.4 })
add(W, "เกราะเพชร", 10, 450, { quartz = 10 }, { k("cave", 12, "ปราบโจรเฝ้าถ้ำ") }, "โดนตีแล้วไม่เซ และเจ็บน้อยลง 5%", "ร่างเพชร ไม่เจ็บเลย 4 วิ แต่เดินช้า", 42, C(170, 226, 255), { time = 4, slow = 0.6 })
add(W, "พญาครุฑ", 15, 1200, { t_giant = 1 }, { k("naga", 20, "ปราบทหารผีเฝ้าถ้ำนาคา"), k("boss_giant", 1, "ล้มยักษ์ถ้ำนาคา") }, "พลังอาคมทุกท่าแรงขึ้น 10%", "ท่าใหญ่: ครุฑกางปีก ลมพัดศัตรูกระเด็นหมด", 90, C(255, 120, 50), { r = 26, power = 4.5, naga = 9 }, true)
add(W, "สิงห์คำราม", 9, 350, { iron = 10 }, { k("khmer", 20, "ปราบกองโจรขเมร") }, "ศัตรูรอบตัวตีเบาลง 8%", "สิงห์แสงคำราม ศัตรูกระเด็นและกลัว 3 วิ", 28, C(255, 176, 60), { r = 17, power = 1.2, time = 3 })
add(W, "เต่าเรือน", 7, 200, { meal = 5 }, { c("turtle", 5, "ซื้อเต่าที่ตลาดไปปล่อยแม่น้ำ") }, "เลือดสูงสุดเพิ่ม 8%", "กระดองแสงครอบทั้งทีม กันทุกอย่าง 4 วิ", 48, C(120, 230, 150), { r = 13, time = 4 })
add(W, "สาริกาคู่", 4, 80, { lacquer = 2 }, { { t = "folk", n = 6, text = "จบเควสชาวเมือง" } }, "ซื้อของในตลาดถูกลง 5%", "นกคู่ร้องเพลง ศัตรูเคลิ้มหยุดตี 4 วิ", 32, C(255, 226, 130), { r = 18, time = 4 })
add(W, "ฉัตรเพชร", 11, 500, { topaz = 3 }, { c("ore", 50, "ขุดแร่รวม") }, "มีโอกาส 5% ขุดได้แร่สองเท่า", "ฉัตรแสงคลุมทีม โดนตีเบาลง 30% 8 วิ", 36, C(255, 232, 170), { r = 16, time = 8, guard = 0.3 })
add(W, "โสฬสมงคล", 16, 1500, { star = 1 }, { { t = "own", n = 10, text = "มียันต์สายขาว" } }, "ได้ประสบการณ์เพิ่ม 10%", "ท่าใหญ่: ตาราง 16 ช่อง ฟื้นเลือดครึ่งหนึ่ง และชุบเพื่อนที่ล้มให้ลุก", 120, C(255, 210, 90), { r = 24, heal = 0.5 }, true)
---------------- สายดำ ----------------
add(D, "พรายกระซิบ", 1, 0, {}, { { t = "done", id = "learn_dark", text = "จบเควสศิษย์สายดำ" } }, "เห็นผีและศัตรูที่ซ่อนอยู่หลังสิ่งกีดขวาง", "ปล่อยพราย 5 ตน ลอยตามศัตรูเอง", 14, C(150, 255, 190), { r = 48, n = 5, power = 0.8 })
add(D, "หุ่นพยนต์", 3, 60, { soul = 4, wood = 6 }, { c("ghost", 5, "ปราบผี") }, "ล้มแล้วมีหุ่นรับแทน 1 ครั้งต่อ 10 นาที", "เสกหุ่นฟาง 3 ตัวสู้แทน 15 วิ", 42, C(226, 190, 110), { n = 3, time = 15, power = 0.45, hp = 160, save = 600 })
add(D, "อีกาพันตัว", 4, 80, { cord = 4 }, { k("krasue", 5, "ปราบกระสือ"), k("krahang", 5, "ปราบกระหัง") }, "ศัตรูมองเห็นเราช้าลง", "ฝูงกาบังตา ศัตรูตีพลาด 6 วิ", 32, C(150, 110, 230), { r = 18, time = 6 })
add(D, "ตรวนยมบาล", 7, 220, { iron = 8 }, { k("pret", 1, "ปราบเปรตยักษ์") }, "ตีแล้วศัตรูช้าลงเล็กน้อย", "โซ่ผุดจากดินล่ามศัตรู 3 วิ", 24, C(255, 90, 60), { r = 15, time = 3, power = 1.2 })
add(D, "ราหูอมจันทร์", 13, 1000, { t_spirit = 1 }, { k("boss_spirit", 1, "ล้มผีหลวงเฝ้ากรุ"), { t = "night", text = "มาลงยันต์ตอนกลางคืน" } }, "กลางคืนแรงขึ้น 15%", "ท่าใหญ่: ฟ้ามืด ดูดเลือดทุกตัวในวง", 90, C(190, 70, 255), { r = 23, power = 4.2, heal = 0.08, cap = 0.6 }, true)
add(D, "เสือสมิง", 6, 180, { t_tiger = 1 }, { k("boss_tiger", 1, "ล้มเสือคำ") }, "ตีเร็วขึ้น 8%", "แปลงเป็นเสือ 12 วิ ตะปบแรงและวิ่งไว", 46, C(255, 150, 40), { time = 12, more = 0.35, speed = 1.3 })
add(D, "นาคพิษ", 11, 500, { emerald = 3 }, { k("naga", 20, "ปราบทหารผีเฝ้าถ้ำนาคา") }, "อาวุธมีโอกาส 12% ติดพิษ", "เรียกงูยักษ์พ่นพิษเป็นทางยาว", 22, C(110, 240, 90), { far = 42, wide = 6, power = 1.4, dot = 0.35, ticks = 6 })
add(D, "ตะขาบไฟ", 5, 120, { coal = 10, powder = 5 }, { k("burma", 12, "ปราบกองโจรพม่า") }, "ไฟเผาศัตรูนานขึ้น", "ตะขาบไฟวิ่งเป็นแนว เผาทุกตัวที่ผ่าน", 20, C(255, 110, 40), { far = 46, wide = 5, power = 1.6, dot = 0.25, ticks = 5 })
add(D, "หนังเหนียว", 10, 450, { leklai = 1 }, { c("low", 10, "ล้มศัตรูตอนเลือดต่ำกว่าครึ่ง") }, "เลือดยิ่งน้อย ยิ่งตีแรง สูงสุด 30%", "แลกเลือด 20% ดาบฟันไม่เข้า 5 วิ", 38, C(255, 80, 70), { pay = 0.2, time = 5 })
add(D, "ควายธนู", 15, 1200, { t_general = 1, lacquer = 4 }, { k("boss_general", 1, "ล้มแม่ทัพอังวะ") }, "พลังอาคมทุกท่าแรงขึ้น 10%", "ท่าใหญ่: ควายไฟพุ่งชนเป็นทางยาว", 90, C(255, 96, 40), { far = 72, wide = 8, power = 6 }, true)
add(D, "จระเข้", 8, 280, { leather = 8 }, { k("croc", 8, "ล่าจระเข้ริมแม่น้ำ") }, "ว่ายน้ำไวขึ้น โดนดาบเบาลง 6%", "จระเข้ผุดจากดิน งับศัตรูแล้วเหวี่ยง", 18, C(130, 190, 90), { r = 32, power = 3.2, stun = 2 })
add(D, "แมงมุม", 5, 100, { cord = 10 }, { k("lao", 12, "ปราบกองโจรลาว") }, "ศัตรูดรอปวัตถุดิบเพิ่ม 10%", "ใยยักษ์ดักศัตรูทั้งวง 4 วิ", 30, C(226, 220, 240), { r = 16, time = 4 })
add(D, "เสือคู่", 9, 350, { t_tiger = 2 }, { k("boss_tiger", 2, "ล้มเสือคำ") }, "ตีจากด้านหลังแรงขึ้น 15%", "เสือวิญญาณสองตัวรุมเป้าเดียว", 22, C(255, 170, 60), { r = 45, hits = 8, power = 0.6 })
add(D, "มหาอุด", 8, 300, { lead = 8, powder = 8 }, { k("burma", 20, "ปราบกองโจรพม่า") }, "กระสุนที่ยิงเรามีโอกาสด้าน 10%", "ปืนและของขว้างของศัตรูในวงด้านหมด และตีเบาลง 5 วิ", 32, C(200, 120, 255), { r = 22, time = 5 })
add(D, "ท้าวเวสสุวรรณ", 16, 1500, { star = 1 }, { { t = "own", n = 10, text = "มียันต์สายดำ" }, c("ghost", 100, "ปราบผี") }, "ผีตีเราเบาลง 25%", "ท่าใหญ่: ยักษ์ทุบกระบอง ผีสลายทั้งวง", 100, C(120, 255, 150), { r = 24, power = 4.5, ghost = 10 }, true)

---------------- ความขลังจากมินิเกมลงยันต์ ----------------
-- คะแนน 0-100 -> พลังของผลติดตัวและท่าร่าย  ลายที่ได้มาก่อนมีมินิเกม (ค่า true) นับเป็น 75
Y.GRADES = { { 0, 0.8, "เส้นจาง" }, { 60, 1, "เส้นคม" }, { 90, 1.1, "ขลัง" } }
function Y.score(v) return v == true and 75 or tonumber(v) or 0 end
function Y.grade(v) local s, g = Y.score(v), 1; for i, x in ipairs(Y.GRADES) do if s >= x[1] then g = i end end; return Y.GRADES[g][2], g end
-- ลงซ้ำให้คมขึ้น เสียค่าครูครึ่งเดียว และเก็บคะแนนที่ดีที่สุดไว้
function Y.fee(id) return math.floor(Y.list[id].money / 2) end
-- ตัวเลขของท่าร่ายที่แรงขึ้นหรือเบาลงตามความขลัง (ระยะ จำนวน และราคาที่ต้องจ่ายไม่เปลี่ยน)
local GROW = { power = true, ghost = true, naga = true, heal = true, cap = true, more = true, time = true, guard = true, stun = true, dot = true, hp = true }
function Y.scaled(id, k)
	local p = Y.list[id].p; if k == 1 then return p end
	local o = table.clone(p); for n in pairs(GROW) do if o[n] then o[n] = o[n] * k end end
	if o.speed then o.speed = 1 + (o.speed - 1) * k end
	if o.hits and not o.power then o.hits = math.floor(o.hits * k + 0.5) end
	return o
end
-- สำนักที่ทำพิธีให้แต่ละลาย
Y.schools = {
	kong = { name = "สำนักพระอาจารย์คง", sub = "เข็มไม้ไผ่ปลายทอง ยันต์สว่างแล้วกลีบบัวโปรย" }, hermit = { name = "สำนักฤๅษีถ้ำแก้ว", sub = "ตัวลอยในถ้ำผลึก แสงจากแก้วเขียนลายให้เอง" },
	shaman = { name = "สำนักหมอผีดำ", sub = "หมึกดำไหลจากป่าช้า พรายลอยวนแล้วพุ่งเข้าตัว" }, tiger = { name = "สำนักพ่อครูเสือ", sub = "เหล็กเผาไฟตอกทีละครั้ง เงาเสือผงาดเหนือหัว" },
}
local AT = { w6 = "hermit", w7 = "hermit", w9 = "hermit", w10 = "hermit", w12 = "hermit", w13 = "hermit", w14 = "hermit", d6 = "tiger", d8 = "tiger", d9 = "tiger", d10 = "tiger", d11 = "tiger", d13 = "tiger", d14 = "tiger" }
function Y.school(id) return AT[id] or (Y.list[id].path == "white" and "kong" or "shaman") end

-- เควสชาวเมือง = เควสที่ไม่ใช่เควสศิษย์และไม่ใช่เควสชุดพิเศษ
function Y.folk(G, done) local n = 0; for _, q in ipairs(G.quests) do if done[q.id] and not q.path and q.kind ~= "multi" then n = n + 1 end end; return n end
function Y.owned(own, path) local n = 0; for id in pairs(own or {}) do if Y.list[id] and Y.list[id].path == path then n = n + 1 end end; return n end
-- เงื่อนไขทีละข้อ: s = ข้อมูลผู้เล่น (ใช้ได้ทั้งเซิร์ฟเวอร์และหน้าจอ) คืนรายการ { text, have, need, ok } และครบหรือยัง
function Y.check(G, id, s, own, night)
	local y, rows, all = Y.list[id], {}, true
	local function row(kind, text, have, need) local ok = have >= need; all = all and ok; table.insert(rows, { kind = kind, text = text, have = math.min(have, need), need = need, ok = ok }) end
	row("level", "เลเวล", s.level, y.level)
	for _, t in ipairs(y.tasks) do
		if t.t == "count" then row("task", t.text, (s.count or {})[t.key] or 0, t.n)
		elseif t.t == "done" then row("task", t.text, s.done[t.id] and 1 or 0, 1)
		elseif t.t == "folk" then row("task", t.text, Y.folk(G, s.done), t.n)
		elseif t.t == "own" then row("task", t.text, Y.owned(own, y.path), t.n)
		elseif t.t == "night" then row("task", t.text, night and 1 or 0, 1) end
	end
	for _, i in ipairs(G.itemOrder) do if y.give[i] then row("give", "ถวาย" .. G.items[i].name, s.items[i] or 0, y.give[i]) end end
	if y.money > 0 then row("give", "ค่าครู", s.money, y.money) end
	return rows, all
end
return Y
