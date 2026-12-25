-- จุดเริ่มฝั่งเซิร์ฟเวอร์: รวมทุกระบบเข้าด้วยกัน
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local CS = game:GetService("CollectionService")
local Lighting = game:GetService("Lighting")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local W = require(script.Parent.Weapons)
local Q = require(script.Parent.Quests)
local E = require(script.Parent.Enemies)
local M = require(script.Parent.Mounts)
local V = require(script.Parent.Vehicles)
local C = require(script.Parent.Cannons)
local rng = Random.new()
local DAY_MINUTES, NIGHT_MINUTES = 8, 4

local function prompt(part, action, object, hold, dist, fn)
	local p = Instance.new("ProximityPrompt")
	p.ActionText, p.ObjectText, p.HoldDuration, p.MaxActivationDistance, p.RequiresLineOfSight = action, object, hold, dist, false
	p.Parent = part
	p.Triggered:Connect(fn)
	return p
end

for _, npc in ipairs(CS:GetTagged("NPC")) do
	local id = npc:GetAttribute("NpcId")
	Q.npcs[id] = npc
	prompt(npc.PrimaryPart, "คุย", npc:GetAttribute("DisplayName"), 0, 12, function(plr) Q.talk(plr, id) end)
end
for _, ore in ipairs(CS:GetTagged("Ore")) do
	local kind, left = ore:GetAttribute("Ore"), 3
	local pr
	pr = prompt(ore.PrimaryPart, "ขุด", G.items[kind].name, 1.2, 13, function(plr)
		if left <= 0 or not P.get(plr) then return end
		left = left - 1
		local n = rng:NextInteger(1, 2)
		P.addItem(plr, kind, n)
		P.reward(plr, { xp = kind == "gold" and 12 or 6 })
		P.notify(plr, "+" .. n .. " " .. G.items[kind].name, "good")
		RS.Event:FireClient(plr, "mined", ore.PrimaryPart.Position, G.items[kind].color)
		if left == 0 then
			pr.Enabled = false
			for _, v in ipairs(ore:GetChildren()) do if v.Name == "Vein" then v.Transparency = 1 end end
			task.delay(35, function() left = 3; pr.Enabled = true; for _, v in ipairs(ore:GetChildren()) do if v.Name == "Vein" then v.Transparency = 0 end end end)
		end
	end)
end
for _, herb in ipairs(CS:GetTagged("Herb")) do
	local pr
	pr = prompt(herb.PrimaryPart, "เก็บ", G.items.herb.name, 0.4, 12, function(plr)
		if not pr.Enabled then return end
		pr.Enabled = false
		P.addItem(plr, "herb", 1)
		P.reward(plr, { xp = 3 })
		P.notify(plr, "+1 " .. G.items.herb.name, "good")
		for _, v in ipairs(herb:GetChildren()) do v.Transparency = 1 end
		task.delay(45, function() pr.Enabled = true; for _, v in ipairs(herb:GetChildren()) do v.Transparency = 0 end end)
	end)
end
local forges = CS:GetTagged("Forge")
for _, f in ipairs(forges) do prompt(f, "ตีอาวุธ", "ทั่งตีเหล็ก", 0, 14, function(plr) RS.Event:FireClient(plr, "forge") end) end
M.start(prompt); V.start(prompt); C.start(prompt); E.start()

local handlers = {
	ready = function(plr) P.push(plr) end,
	attack = function(plr) E.attack(plr) end,
	dialog = function(plr, npc, opt) Q.choose(plr, npc, opt) end,
	craft = function(plr, id)
		local root = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart")
		if not root or type(id) ~= "string" then return end
		for _, f in ipairs(forges) do if (f.Position - root.Position).Magnitude < 30 then W.craft(plr, id); return end end
		P.notify(plr, "ต้องอยู่ใกล้เตาตีเหล็ก", "bad")
	end,
	horse = function(plr) if M.riding[plr] then M.dismount(plr) else M.mount(plr, "Horse") end end,
	dismount = function(plr) M.dismount(plr) end,
	fire = function(plr, yaw, pitch) C.fire(plr, yaw, pitch) end,
	leaveCannon = function(plr) C.release(plr) end,
	skill = function(plr, slot)
		local d = P.get(plr)
		if type(slot) ~= "number" or not d then return end
		if not d.path then P.notify(plr, "ยังไม่มีวิชา ไปเรียนกับพระอาจารย์คง (สายขาว) หรือหมอผีดำ (สายดำ) ก่อน")
		else P.notify(plr, G.pathNames[d.path] .. ": ท่านี้ยังรอออกแบบ") end
	end,
}
RS.Request.OnServerEvent:Connect(function(plr, kind, ...)
	local h = type(kind) == "string" and handlers[kind]
	if h and P.get(plr) then h(plr, ...) end
end)

local function onCharacter(plr, char)
	local hum = char:WaitForChild("Humanoid", 10)
	if not hum then return end
	hum.UseJumpPower = true
	P.applyLevel(plr, true)
	W.giveAll(plr)
	hum.Died:Connect(function() M.dismount(plr); C.release(plr) end)
	P.push(plr)
end
local function onPlayer(plr)
	P.join(plr)
	if not plr.Parent then return end
	plr.CharacterAdded:Connect(function(c) onCharacter(plr, c) end)
	if plr.Character then onCharacter(plr, plr.Character) end
end
Players.PlayerAdded:Connect(onPlayer)
for _, plr in ipairs(Players:GetPlayers()) do task.spawn(onPlayer, plr) end
Players.PlayerRemoving:Connect(function(plr) M.dismount(plr); P.leave(plr) end)

-- กลางวันกลางคืน
task.spawn(function()
	while true do
		local dt = task.wait(0.5)
		local day = Lighting.ClockTime >= 6 and Lighting.ClockTime < 18
		Lighting.ClockTime = (Lighting.ClockTime + dt * 12 / ((day and DAY_MINUTES or NIGHT_MINUTES) * 60)) % 24
		local night = G.isNight(Lighting.ClockTime)
		if night ~= E.night then
			E.setNight(night)
			RS.Event:FireAllClients("notify", night and "ตะวันตกดินแล้ว... ระวังผีนอกกำแพงเมือง" or "ฟ้าสางแล้ว ผีหายไปหมดแล้ว", night and "bad" or "good")
		end
	end
end)
