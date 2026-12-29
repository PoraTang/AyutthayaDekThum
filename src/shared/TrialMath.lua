-- สูตรของด่านอาจารย์ คิดจากเวลาของเซิร์ฟเวอร์ ทุกเครื่องจึงเห็นไฟ ซุง จระเข้ และเป้าตรงกัน
local M, V3 = {}, Vector3.new
local function rnd(n) local s = math.sin(n * 127.1 + 11.7) * 43758.5453; return s - math.floor(s) end
M.rnd = rnd
-- ช่องไฟ (ฤๅษีตาไฟ): สลับกันพุ่งทุก 1.6 วินาที
M.FIRE, M.WARN = 1.8, 0.6 -- WARN = เตือนก่อนไฟพุ่ง
function M.fireOn(i, j, t) local n = math.floor(t / M.FIRE); return (i + j + n) % 2 == 0 and t % M.FIRE > M.WARN end
function M.fireSoon(i, j, t) return (i + j + math.floor(t / M.FIRE)) % 2 == 0 and t % M.FIRE <= M.WARN end
-- ซุงกลิ้ง (ครูเสือผา): คืน x, y เทียบกลางหน้าผา หรือ nil เมื่อยังไม่ตก
M.LOGS, M.LOG_EVERY = 3, 4.8
function M.log(k, t)
	local q = t + k * M.LOG_EVERY / M.LOGS; local n, u = math.floor(q / M.LOG_EVERY), q % M.LOG_EVERY
	local y = 56 - 8 * u - 7 * u * u
	if y < -2 then return nil end
	return (rnd(n * 7 + k * 31) - 0.5) * 48, y, u
end
-- จระเข้ในบ่อนาคา: c = กลางบ่อ rx rz = รัศมีบ่อ
M.CROCS = 2
function M.croc(k, t, c, rx, rz)
	local s = k == 1 and 1 or -1; local a = k * math.pi + t * 0.42 * s
	return V3(c.X + math.cos(a) * rx * 0.62, c.Y - 5.5 + math.sin(t * 0.7 + k) * 2.4, c.Z + math.sin(a) * rz * 0.62), V3(-math.sin(a) * rx * s, 0, math.cos(a) * rz * s).Unit
end
-- เป้าบนสะพานเหว: เป้าที่ i แกว่งไปมา c = กลางสะพาน
M.TARGET_LIFE, M.TARGET_R = 5, 3
function M.target(seed, i, t, c)
	local side = (i + seed) % 2 == 0 and 1 or -1; local a, b, d = rnd(seed + i * 3), rnd(seed + i * 5 + 1), rnd(seed + i * 11 + 2)
	return c + V3(side * (34 + a * 22), 4 + b * 9 + math.sin(t * 1.6 + d * 6) * 2, (d - 0.5) * 16 + math.sin(t * (0.9 + b * 0.6) + a * 6) * 7), side
end
return M
