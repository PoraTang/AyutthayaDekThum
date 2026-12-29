-- พม่าบุกกรุง: ศึกใหญ่ที่ทุกคนในเซิร์ฟเวอร์ช่วยกันรักษาด่านหน้ากรุง   ตัวเลขทั้งหมดอยู่ที่นี่ (ระบบอยู่ที่ server/Siege.lua, ตัวด่านอยู่ที่ tools/siege.py)
local X = {}
X.POST, X.YAW = Vector3.new(-862, 0, -371), 42 -- ต้องตรงกับ tools/siege.py
local a = math.rad(X.YAW)
X.FRONT, X.SIDE = Vector3.new(-math.sin(a), 0, -math.cos(a)), Vector3.new(math.cos(a), 0, -math.sin(a)) -- หน้าด่านหันไปทางทุ่งที่ทัพเดินมา
X.LANES = { Vector3.new(-1110, 0, -462), Vector3.new(-1010, 0, -525), Vector3.new(-905, 0, -585) } -- ที่ทัพโผล่ สามทาง
-- นาที: ครั้งแรกหลังเปิดเซิร์ฟเวอร์, เว้นระหว่างครั้ง   วินาที: เตือนก่อน, พักระหว่างระลอก, ระลอกหนึ่งนานสุด, ช่วงนายกองนานสุด
X.FIRST, X.FIRST_STUDIO, X.GAP = { 12, 16 }, { 4, 5 }, { 30, 40 }
X.WARN, X.REST, X.LONG, X.LAST = 75, 9, 75, 480
X.NEAR = 300 -- อยู่ในระยะนี้นับว่ามาช่วยรบ
X.WAVES = { { n = 5 }, { n = 6 }, { n = 8, lead = 1 }, { n = 9, lead = 1 }, { n = 4, boss = true } }
X.CAP = 26 -- ศัตรูพร้อมกันมากสุด
X.HP, X.HP_MORE = 1200, 400 -- เลือดด่าน และที่เพิ่มต่อคนที่มาช่วย
X.HIT = { foe = 9, lead = 18, boss = 42 } -- ศัตรูตีด่านทีละเท่าไร
X.FIX, X.FIX_HOLD, X.FIX_WAIT, X.FIX_POINTS = 60, 2.5, 6, 8 -- ซ่อมครั้งละ, กดค้าง, เว้น, ได้แต้มจากการซ่อมมากสุด
X.FULL = 12 -- แต้มผลงานที่ได้รางวัลเต็ม
function X.many(n, crowd) return math.floor(n * (1 + 0.55 * (crowd - 1)) + 0.5) end
function X.tough(level) return math.clamp(0.75 + level * 0.05, 0.8, 2.5), math.clamp(0.8 + level * 0.035, 0.85, 2) end -- เลือด, แรงตี ตามเลเวลเฉลี่ยของคนที่มาช่วย
-- รางวัลระดับกลาง: มาช่วยน้อยได้น้อย แต่ไม่ต่ำกว่าครึ่ง   แพ้ได้ส่วนหนึ่ง
function X.reward(level, points, won)
	local l = math.min(level, 40); local k = (0.5 + 0.5 * math.min(1, points / X.FULL)) * (won and 1 or 0.35)
	return { money = math.floor((150 + l * 14) * k), xp = math.floor((110 + l * 15) * k), item = won and { tonic = 1, iron = points >= X.FULL and 3 or 1 } or nil }
end
return X
