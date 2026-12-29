-- เควสที่กำลังนำทาง ใช้ร่วมกันระหว่าง HUD, แผนที่ และเส้นนำทาง
local RS = game:GetService("ReplicatedStorage")
local Shared = RS:WaitForChild("Shared")
local G = require(Shared:WaitForChild("GameData"))
local D = require(Shared:WaitForChild("Daily"))
local T = { id = nil, state = nil, target = nil, route = nil, distance = 0 }
local changed = Instance.new("BindableEvent")
T.changed = changed.Event
-- id = เควส, "find" = หาผู้ให้เควสที่ใกล้ที่สุด, nil = ปิด
function T.set(id) T.id = id; T.target, T.route = nil, nil; changed:Fire() end
function T.toggle(id) T.set(T.id ~= id and id or nil) end
function T.setState(s)
	local before = T.state
	T.state = s
	if T.id and T.id ~= "find" and select(2, D.find(T.id, s)) == nil then
		-- เควสนี้จบแล้ว: นำทางเควสถัดไปที่ค้างอยู่
		local nxt
		for _, q in ipairs(G.quests) do if s.active[q.id] then nxt = q.id; break end end
		if not nxt and T.id:find("^daily") then for i = 1, D.COUNT do if select(2, D.find("daily" .. i, s)) then nxt = "daily" .. i; break end end end
		if not nxt and (T.id == "sita_raid" or T.id == "blade" or T.id == "first_horse" or T.id == "monkey_den") then nxt = "find" end -- บทเริ่มต้น: จบแล้วพาไปหาเควสต่อไป
		T.set(nxt)
	elseif not before and not T.id then
		for _, q in ipairs(G.quests) do if s.active[q.id] then T.set(q.id); return end end
		if s.level == 1 then T.set("find") end -- ผู้เล่นใหม่: พาไปหาเควสแรก
	end
end
return T
