-- ชุดพิเศษ: เพิ่มเลือด ความอึด พลัง และลดความเสียหาย
local RS = game:GetService("ReplicatedStorage")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local A = {}
local NONE = { hp = 0, guard = 0, stamina = 0, power = 0 }
function A.worn(plr)
	local d = P.get(plr)
	local id = d and d.armor
	return id and G.armors[id] and (d.armors[id] or P.tester(plr)) and id or nil
end
P.armor = A.worn
function P.stats(plr) return G.armors[A.worn(plr) or ""] or NONE end
function P.giveArmor(plr, id)
	local d = P.get(plr)
	if not d or not G.armors[id] then return end
	d.armors[id] = true
	A.wear(plr, id)
end
-- id = nil คือถอดกลับเป็นชุดปกติ
function A.wear(plr, id)
	local d = P.get(plr)
	if not d or id ~= nil and not (type(id) == "string" and G.armors[id]) then return end
	if id and not (d.armors[id] or P.tester(plr)) then P.notify(plr, "ยังไม่ได้ชุดนี้ ต้องทำเควส " .. G.questById[G.armors[id].quest].title, "bad"); return end
	d.armor = id
	P.applyLevel(plr)
	if A.dress then A.dress(plr) end
	P.notify(plr, id and "สวม" .. G.armors[id].name .. "แล้ว" or "กลับเป็นชุดปกติแล้ว", "good")
	P.push(plr)
	return true
end
return A
