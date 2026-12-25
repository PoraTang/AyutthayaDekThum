-- เก็บข้อมูลผู้เล่น (บันทึกจริงเมื่อเผยแพร่เกมและเปิด Studio Access to API Services)
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local G = require(RS.Shared.GameData)
local Event = RS.Event
local P = { data = {}, onChange = {} }
local store
pcall(function() store = game:GetService("DataStoreService"):GetDataStore("AyutthayaRPG_v1") end)

local function fresh()
	return { money = 20, xp = 0, level = 1, merit = 0, karma = 0, path = nil, items = {}, weapons = { machete = true }, active = {}, done = {} }
end
function P.get(plr) return P.data[plr] end
function P.notify(plr, text, tone) Event:FireClient(plr, "notify", text, tone) end
function P.push(plr)
	local d = P.data[plr]
	if not d then return end
	local markers = P.markers and P.markers(plr) or {}
	Event:FireClient(plr, "state", { money = d.money, xp = d.xp, need = G.xpFor(d.level), level = d.level, merit = d.merit, karma = d.karma, path = d.path, items = d.items, weapons = d.weapons, active = d.active, markers = markers })
	local ls = plr:FindFirstChild("leaderstats")
	if ls then ls["เลเวล"].Value = d.level; ls[G.MONEY].Value = d.money end
end
function P.addItem(plr, id, n)
	local d = P.data[plr]
	if not d then return end
	d.items[id] = math.max(0, (d.items[id] or 0) + n)
end
function P.applyLevel(plr, heal)
	local d, char = P.data[plr], plr.Character
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	if d and hum then
		hum.MaxHealth = 100 + (d.level - 1) * 12
		if heal then hum.Health = hum.MaxHealth end
	end
end
function P.reward(plr, r)
	local d = P.data[plr]
	if not d then return end
	local msg = {}
	if r.money then d.money = d.money + r.money; table.insert(msg, "+" .. r.money .. " " .. G.MONEY) end
	if r.merit then d.merit = d.merit + r.merit; table.insert(msg, "+" .. r.merit .. " แต้มบุญ") end
	if r.karma then d.karma = d.karma + r.karma; table.insert(msg, "+" .. r.karma .. " แต้มกรรม") end
	for id, n in pairs(r.item or {}) do P.addItem(plr, id, n); table.insert(msg, "+" .. n .. " " .. G.items[id].name) end
	if r.weapon then P.giveWeapon(plr, r.weapon); table.insert(msg, "ได้ " .. G.weapons[r.weapon].name) end
	if r.xp then
		d.xp = d.xp + r.xp
		table.insert(msg, "+" .. r.xp .. " XP")
		while d.xp >= G.xpFor(d.level) do
			d.xp = d.xp - G.xpFor(d.level)
			d.level = d.level + 1
			P.applyLevel(plr, true)
			P.notify(plr, "เลเวลอัป! ตอนนี้เลเวล " .. d.level, "good")
		end
	end
	if #msg > 0 then P.notify(plr, table.concat(msg, "   "), "good") end
	P.push(plr)
end

local function save(plr)
	local d = P.data[plr]
	if not (store and d and d.loaded) then return end
	local copy = {}
	for k, v in pairs(d) do if k ~= "loaded" then copy[k] = v end end
	pcall(function() store:UpdateAsync("p_" .. plr.UserId, function() return copy end) end)
end
function P.join(plr)
	if P.data[plr] then return end
	local d = fresh()
	P.data[plr] = d
	local ls = Instance.new("Folder"); ls.Name = "leaderstats"
	for _, n in ipairs({ "เลเวล", G.MONEY }) do local v = Instance.new("IntValue"); v.Name = n; v.Parent = ls end
	ls.Parent = plr
	if store then
		local ok, saved = pcall(function() return store:GetAsync("p_" .. plr.UserId) end)
		if ok then
			if type(saved) == "table" then for k, v in pairs(saved) do d[k] = v end end
			d.loaded = true -- บันทึกทับเฉพาะเมื่อโหลดของเดิมสำเร็จ
		end
	end
end
function P.leave(plr) save(plr); P.data[plr] = nil end
task.spawn(function()
	while true do task.wait(120); for _, plr in ipairs(Players:GetPlayers()) do save(plr) end end
end)
game:BindToClose(function() for _, plr in ipairs(Players:GetPlayers()) do save(plr) end end)
return P
