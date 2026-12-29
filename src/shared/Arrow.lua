-- ลูกธนู: เซิร์ฟเวอร์กับหน้าจอใช้สูตรเดียวกัน ลูกธนูที่เห็นจึงตรงกับที่โดนจริง
local A = {}
local V3 = Vector3.new
A.G = 58 -- น้ำหนักลูกธนู มาก = โค้งมาก
A.MIN = 0.25 -- ง้างน้อยสุดก่อนปล่อย (0-1)
A.LATE = 0.35 -- เวลาพักหลังปล่อย ก่อนง้างนัดต่อไป (วินาที)
-- q = ง้างแค่ไหน (0-1): ความเร็ว ระยะ และความแรง
function A.speed(w, q) return w.bow.speed * (0.55 + 0.45 * q) end
function A.range(w, q) return w.gun.range * (0.45 + 0.55 * q) end
function A.power(q) return 0.35 + 0.65 * q end
function A.from(root) return root.Position + V3(0, 1.35, 0) end
-- ความเร็วต้นที่ทำให้ลูกธนูตกลงจุด at พอดี (ไกลเกินไปจะยิงโค้งสุดแล้วตกก่อน)
function A.launch(from, at, v)
	local d = at - from; local flat = V3(d.X, 0, d.Z); local x, y, g = flat.Magnitude, d.Y, A.G
	if x < 0.5 then return V3(0, d.Y >= 0 and v or -v, 0) end
	local s = v ^ 4 - g * (g * x * x + 2 * y * v * v)
	local a = s >= 0 and math.atan((v * v - math.sqrt(s)) / (g * x)) or math.rad(40)
	return flat.Unit * math.cos(a) * v + V3(0, math.sin(a) * v, 0)
end
function A.at(from, vel, t) return from + vel * t - V3(0, A.G / 2 * t * t, 0) end
function A.dir(vel, t) return (vel - V3(0, A.G * t, 0)).Unit end
return A
