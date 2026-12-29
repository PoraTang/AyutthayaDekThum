-- สร้างอาวุธจากข้อมูล และแจกให้ผู้เล่น
local RS = game:GetService("ReplicatedStorage")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local N = require(RS.Shared.Upgrade)
local W = {}
local rng = Random.new()
function W.roll() return rng:NextNumber(0, 100) end
-- ตัวดาบที่เห็นถูกวาดฝั่งผู้เล่นจาก Assets/Weapons (ดู Fighter.lua) เครื่องมือนี้จึงไม่มีชิ้นส่วน
local function mark(tool, id, lv)
	tool:SetAttribute("Plus", lv)
	tool.ToolTip = G.tiers[G.weapons[id].tier].name .. "  แรง " .. N.damage(id, lv)
end
function W.make(id, lv)
	local s = G.weapons[id]
	local tool = Instance.new("Tool")
	tool.Name, tool.CanBeDropped, tool.ManualActivationOnly = s.name, false, true
	tool:SetAttribute("WeaponId", id); mark(tool, id, lv or 0)
	tool.RequiresHandle = false -- ถ้ามีชิ้น Handle ระบบของ Roblox จะยกแขนขวาค้างไว้
	return tool
end
function P.giveWeapon(plr, id)
	local d = P.get(plr)
	if not d then return end
	d.weapons[id] = true
	W.hand(plr, id)
end
function W.hand(plr, id)
	local bag = plr:FindFirstChildOfClass("Backpack")
	if not bag then return end
	for _, c in ipairs({ bag, plr.Character }) do
		for _, t in ipairs(c and c:GetChildren() or {}) do if t:GetAttribute("WeaponId") == id then return end end
	end
	W.make(id, P.plus(plr, id)).Parent = bag
end
P.handWeapon = W.hand
function W.giveAll(plr)
	local d = P.get(plr)
	if not d then return end
	local all = P.tester(plr)
	if d.weapons.machete then W.hand(plr, "machete") end
	-- อาวุธแรงสุดอยู่ช่องแรก ๆ
	for i = #G.weaponOrder, 1, -1 do local id = G.weaponOrder[i]; if all or d.weapons[id] then W.hand(plr, id) end end
end
function W.craft(plr, id)
	local s, d = G.weapons[id], P.get(plr)
	if not (s and s.cost and d) then return end
	if d.weapons[id] then P.notify(plr, "มี" .. s.name .. "อยู่แล้ว"); return end
	local need = G.tiers[s.tier].level
	if d.level < need then P.notify(plr, "อาวุธระดับ" .. G.tiers[s.tier].name .. "ต้องเลเวล " .. need .. " ขึ้นไป", "bad"); return end
	for item, n in pairs(s.cost) do
		if (d.items[item] or 0) < n then P.notify(plr, "ของไม่พอ: ต้องใช้" .. G.items[item].name .. " " .. n .. " (หาได้ที่ " .. (G.items[item].from or "ตลาด") .. ")", "bad"); return end
	end
	for item, n in pairs(s.cost) do P.addItem(plr, item, -n) end
	P.giveWeapon(plr, id)
	P.notify(plr, "ตี" .. s.name .. "สำเร็จ!", "good")
	RS.Event:FireClient(plr, "forged", id)
	P.push(plr)
	return true
end
-- ตีบวก: aim = เข็มห่างจากกลางแถบเท่าไร (0 = ตรงพอดี) พลาดแล้วเสียแค่ของกับเงิน ระดับไม่ลด
local last = setmetatable({}, { __mode = "k" })
function W.upgrade(plr, id, aim)
	local s, d = G.weapons[id], P.get(plr)
	if not (s and d) then return end
	local free = P.free(plr)
	if not (d.weapons[id] or free) then P.notify(plr, "ยังไม่มี" .. s.name, "bad"); return end
	if os.clock() - (last[plr] or -9) < 0.8 then return end
	local ups = P.ups(plr); local u = ups[id] or { lv = 0, f = 0 }
	local lv = u.lv + 1
	if lv > N.MAX then P.notify(plr, s.name .. "ตีบวกเต็มแล้ว"); return end
	local cost, money = N.cost(id, lv)
	if not free then
		for item, n in pairs(cost) do if (d.items[item] or 0) < n then P.notify(plr, "ของไม่พอ: ต้องใช้" .. G.items[item].name .. " " .. n .. " (หาได้ที่ " .. G.items[item].from .. ")", "bad"); return end end
		if d.money < money then P.notify(plr, G.MONEY .. "ไม่พอ ต้องใช้ " .. money, "bad"); return end
		for item, n in pairs(cost) do P.addItem(plr, item, -n) end
		d.money = d.money - money
	end
	last[plr] = os.clock()
	aim = type(aim) == "number" and aim == aim and aim or 1
	local ok = W.roll() < N.chance(lv, u.f, N.bonus(aim))
	if ok then u.lv, u.f = lv, 0 else u.f = u.f + 1 end
	ups[id] = u
	if ok then
		for _, c in ipairs({ plr:FindFirstChildOfClass("Backpack") or false, plr.Character or false }) do
			for _, t in ipairs(c and c:GetChildren() or {}) do if t:GetAttribute("WeaponId") == id then mark(t, id, lv) end end
		end
	end
	P.push(plr)
	RS.Event:FireClient(plr, "upgraded", id, ok, u.lv)
	return ok, true
end
return W
