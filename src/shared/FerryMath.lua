-- แพข้ามฟาก: ตำแหน่งแพคิดจากเวลาของเซิร์ฟเวอร์ ทุกเครื่องจึงเห็นแพตรงกัน
local M = { TIME = 12, WAIT = 2.5, HALF = Vector3.new(12, 0, 28) }
function M.moving(raft, now) local t = raft:GetAttribute("T0"); return t > 0 and now < t + M.TIME end
-- ระยะที่แพเลื่อนจากท่าแรก
function M.offset(raft, now)
	local side, t0 = raft:GetAttribute("Side"), raft:GetAttribute("T0")
	local k = side
	if t0 > 0 then
		local a = math.clamp((now - t0) / M.TIME, 0, 1); a = a * a * (3 - 2 * a)
		k = side == 0 and a or 1 - a
	end
	return Vector3.new(raft:GetAttribute("DX") * k, 0, raft:GetAttribute("DZ") * k)
end
-- อยู่บนแพไหม (cf = ตำแหน่งแพตอนนี้)
function M.on(cf, p, grow)
	local q = cf:PointToObjectSpace(p); local g = grow or 0
	return math.abs(q.X) < M.HALF.X + g and math.abs(q.Z) < M.HALF.Z + g and q.Y > -3 and q.Y < 24
end
return M
