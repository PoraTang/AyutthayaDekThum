-- ตีบวกอาวุธ: เรท ราคา และแรงที่เพิ่ม ปรับตัวเลขที่ไฟล์นี้ที่เดียว (ทั้งเซิร์ฟเวอร์และหน้าจอใช้ร่วมกัน)
local G = require(script.Parent:WaitForChild("GameData"))
local N = { MAX = 10 }
N.rate = { 100, 100, 90, 80, 70, 55, 45, 30, 20, 10 } -- โอกาสสำเร็จของการตีขึ้น +1 ถึง +10 (%)
N.power = { 1.06, 1.13, 1.2, 1.29, 1.35, 1.44, 1.53, 1.62, 1.71, 1.8 } -- แรงตีเทียบกับ +0
N.BONUS = 10 -- ตีตรงจังหวะพอดีได้เพิ่มกี่ %
N.ZONE, N.EDGE = 0.034, 0.1 -- ครึ่งความกว้างของช่องกลาง (ได้เต็ม) และช่องนอก (ได้ครึ่ง) บนแถบยาว 1
-- พลาดหนึ่งครั้ง โอกาสครั้งต่อไปเพิ่มกี่ %
function N.pity(lv) return lv >= 8 and 5 or 10 end
-- โอกาสตีขึ้นเป็นระดับ lv เมื่อพลาดมาแล้ว fails ครั้ง
function N.chance(lv, fails, bonus) return math.min(100, N.rate[lv] + (fails or 0) * N.pity(lv) + (bonus or 0)) end
function N.bonus(off) off = math.abs(off); return off <= N.ZONE and N.BONUS or off <= N.EDGE and N.BONUS / 2 or 0 end
function N.mult(lv) return lv and N.power[lv] or 1 end
function N.damage(id, lv) return math.floor(G.weapons[id].damage * N.mult(lv) + 0.5) end
-- ของและเงินที่ใช้ตีขึ้นเป็นระดับ lv
function N.cost(id, lv)
	local tier = G.weapons[id].tier
	local c = { [tier == 1 and "copper" or "iron"] = 3 + lv, coal = lv }
	if lv >= 4 then c.silver = lv - 3 end
	if lv >= 7 then c.ruby = lv >= 9 and 2 or 1 end
	if lv >= 9 then c.namphi = lv - 8 end
	return c, 18 * tier * lv
end
-- หน้าตา: +3 ลายทอง, +5 คมสีฟ้า, +7 วงอาคมม่วง, +10 สายฟ้าทอง
function N.look(lv)
	lv = lv or 0
	if lv >= 10 then return 4, Color3.fromRGB(255, 214, 90), "สายฟ้าทอง" elseif lv >= 7 then return 3, Color3.fromRGB(164, 76, 255), "วงอาคมม่วง"
	elseif lv >= 5 then return 2, Color3.fromRGB(100, 220, 255), "คมเรืองแสงสีฟ้า" elseif lv >= 3 then return 1, Color3.fromRGB(255, 201, 60), "ลายทองบนตัวอาวุธ" end
	return 0
end
function N.name(id, lv) return G.weapons[id].name .. ((lv or 0) > 0 and " +" .. lv or "") end
return N
