-- ร้านค้าที่ตลาด และการใช้ของกิน
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local Q = require(script.Parent.Quests)
local S = {}
local goods, lastUse = {}, {}
for _, g in ipairs(G.shop) do goods[g.id] = g end

local function good(plr, id)
	local g = type(id) == "string" and goods[id]
	if g and not Q.near(plr, G.shopNpc, 30) then P.notify(plr, "ต้องอยู่ใกล้ร้านยายจัน", "bad"); return end
	return g
end
function S.buy(plr, id)
	local g, d = good(plr, id), P.get(plr)
	if not (g and g.buy and d) then return end
	local cost = P.price(plr, g)
	if d.money < cost then P.notify(plr, G.MONEY .. "ไม่พอ", "bad"); return end
	d.money = d.money - cost
	P.addItem(plr, id, 1)
	P.notify(plr, "ซื้อ" .. G.items[id].name .. "แล้ว", "good")
	P.push(plr)
	return true
end
function S.sell(plr, id)
	local g, d = good(plr, id), P.get(plr)
	if not (g and g.sell and d) or (d.items[id] or 0) < 1 then return end
	P.addItem(plr, id, -1)
	d.money = d.money + g.sell
	P.tally(plr, "sold", g.sell)
	P.push(plr)
	return true
end
function S.use(plr, id)
	if id == "turtle" then return S.turtle and S.turtle(plr) end -- ปล่อยเต่า อยู่ใน Yantra.lua
	local item, d = type(id) == "string" and G.items[id], P.get(plr)
	local hum = plr.Character and plr.Character:FindFirstChildOfClass("Humanoid")
	if not (item and item.heal and d and hum) or hum.Health <= 0 or (d.items[id] or 0) < 1 then return end
	if hum.Health >= hum.MaxHealth then P.notify(plr, "เลือดเต็มอยู่แล้ว"); return end
	if os.clock() - (lastUse[plr] or -99) < G.USE_COOLDOWN then P.notify(plr, "รอสักครู่ก่อนกินอีก"); return end
	lastUse[plr] = os.clock()
	P.addItem(plr, id, -1)
	hum.Health = math.min(hum.MaxHealth, hum.Health + hum.MaxHealth * item.heal * P.healMult(plr))
	P.tally(plr, id)
	P.notify(plr, "กิน" .. item.name .. " ฟื้นเลือดแล้ว", "good")
	P.push(plr)
	return true
end
Players.PlayerRemoving:Connect(function(plr) lastUse[plr] = nil end)
return S
