-- จุดเริ่มฝั่งเซิร์ฟเวอร์: รวมทุกระบบเข้าด้วยกัน
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local CS = game:GetService("CollectionService")
local Lighting = game:GetService("Lighting")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local W = require(script.Parent.Weapons)
local Q = require(script.Parent.Quests)
local A = require(script.Parent.Armor)
local E = require(script.Parent.Enemies)
local F = require(script.Parent.Fight)
local Sk = require(script.Parent.Skills)
local M = require(script.Parent.Mounts)
local V = require(script.Parent.Vehicles)
local C = require(script.Parent.Cannons)
local Shop = require(script.Parent.Shop)
local Y = require(script.Parent.Yantra)
local Rt = require(script.Parent.Ritual)
local Dress = require(script.Parent.Dress)
local St = require(script.Parent.Stable)
local Ar = require(script.Parent.Arts)
local Tr = require(script.Parent.Trials)
local Storm = require(script.Parent.Storm)
local Daily = require(script.Parent.Daily) -- ต้องมาก่อนระบบที่จำ Q.progress ไว้
local Party = require(script.Parent.Party)
local War = require(script.Parent.WarGate)
local Siege = require(script.Parent.Siege)
local Duel = require(script.Parent.Duel)
local Raid = require(script.Parent.Raid)
local Wild = require(script.Parent.WildHorse)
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
	local horses = G.stableNpc[id]
	local p = prompt(npc.PrimaryPart, horses and "ดูม้า" or "คุย", npc:GetAttribute("DisplayName"), 0, 12, function(plr) if horses then St.open(plr, id) else Q.talk(plr, id) end end)
	p.UIOffset = Vector2.new(130, 0) -- อยู่ข้างตัว ไม่บังคน
end
for _, ore in ipairs(CS:GetTagged("Ore")) do
	local kind, left = ore:GetAttribute("Ore"), G.items[ore:GetAttribute("Ore")].tier >= 6 and 1 or 3
	local pr
	local tier = G.items[kind].tier
	-- แร่ยิ่งหายาก ยิ่งขุดนาน ได้น้อย และเกิดใหม่ช้า
	pr = prompt(ore.PrimaryPart, "ขุด", G.items[kind].name, 0.9 + tier * 0.35, 13, function(plr)
		if left <= 0 or not P.get(plr) then return end
		left = left - 1
		local n = (tier <= 2 and rng:NextInteger(1, 2) or 1) * Y.oreLuck(plr)
		P.tally(plr, "ore", n)
		P.addItem(plr, kind, n)
		P.reward(plr, { xp = 2 + tier * 4 })
		Q.progress(plr, "gather", kind, n)
		P.notify(plr, "+" .. n .. " " .. G.items[kind].name, "good")
		RS.Event:FireClient(plr, "mined", ore.PrimaryPart.Position, G.items[kind].color)
		if left == 0 then
			pr.Enabled = false
			ore:SetAttribute("Empty", true) -- ตัวนำทางเควสจะข้ามแร่ที่หมด
			local glow = ore:FindFirstChildWhichIsA("PointLight", true)
			local function show(on) for _, v in ipairs(ore:GetChildren()) do if v.Name == "Vein" then v.Transparency = on and 0 or 1 end end; if glow then glow.Enabled = on end end
			show(false)
			task.delay(20 + tier * 18, function() left = tier >= 6 and 1 or 3; pr.Enabled = true; ore:SetAttribute("Empty", nil); show(true) end)
		end
	end)
end
for _, herb in ipairs(CS:GetTagged("Herb")) do
	local pr
	pr = prompt(herb.PrimaryPart, "เก็บ", G.items.herb.name, 0.4, 12, function(plr)
		if not pr.Enabled or not P.get(plr) then return end
		pr.Enabled = false
		herb:SetAttribute("Empty", true)
		P.addItem(plr, "herb", 1)
		P.reward(plr, { xp = 3 })
		Q.progress(plr, "gather", "herb", 1)
		P.notify(plr, "+1 " .. G.items.herb.name, "good")
		for _, v in ipairs(herb:GetChildren()) do v.Transparency = 1 end
		task.delay(45, function() pr.Enabled = true; herb:SetAttribute("Empty", nil); for _, v in ipairs(herb:GetChildren()) do v.Transparency = 0 end end)
	end)
end
local forges = CS:GetTagged("Forge")
A.dress = Dress.refresh
for _, f in ipairs(forges) do prompt(f, "ตีอาวุธ", "ทั่งตีเหล็ก", 0, 14, function(plr) RS.Event:FireClient(plr, "forge") end) end
M.start(prompt); V.start(prompt); C.start(prompt); Y.start(prompt); E.start(); local Ferry = require(script.Parent.Ferry); Ferry.start()
require(script.Parent.Rest).start(); require(script.Parent.Errands).start(prompt)

local Intro = require(script.Parent.Intro); Q.film = Intro.again
local handlers = {
	ready = function(plr) P.push(plr) end,
	attack = function(plr) E.attack(plr) end,
	swing = function(plr, idx, heavy, dir) F.swing(plr, idx, heavy == true, dir) end,
	shoot = function(plr, at, q, n) F.shoot(plr, at, q, n) end,
	draw = function(plr) F.draw(plr) end,
	dodge = function(plr, dir, way) F.dodge(plr, dir, way) end,
	armor = function(plr, id) A.wear(plr, id) end,
	dialog = function(plr, npc, opt) Q.choose(plr, npc, opt) end,
	craft = function(plr, id)
		local root = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart")
		if not root or type(id) ~= "string" then return end
		for _, f in ipairs(forges) do if (f.Position - root.Position).Magnitude < 30 then W.craft(plr, id); return end end
		P.notify(plr, "ต้องอยู่ใกล้เตาตีเหล็ก", "bad")
	end,
	upgrade = function(plr, id, aim)
		local root = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart")
		if not root or type(id) ~= "string" then return end
		for _, f in ipairs(forges) do if (f.Position - root.Position).Magnitude < 30 then W.upgrade(plr, id, aim); return end end
		P.notify(plr, "ต้องอยู่ใกล้ทั่งตีเหล็ก", "bad")
	end,
	buy = function(plr, id) Shop.buy(plr, id) end,
	sell = function(plr, id) Shop.sell(plr, id) end,
	use = function(plr, id) if plr:GetAttribute("Duel") then P.notify(plr, "ระหว่างดวลใช้ยาไม่ได้", "bad") else Shop.use(plr, id) end end,
	look = function(plr, t) if Dress.choose(plr, t) then Intro.begin(plr) end end,
	introReady = function(plr) Intro.ready(plr) end,
	introDone = function(plr) Intro.done(plr) end, -- ฉากเปิดเรื่องจบหรือกดข้าม
	horse = function(plr) if plr:GetAttribute("Duel") then P.notify(plr, "ระหว่างดวลเรียกม้าไม่ได้", "bad") elseif plr:GetAttribute("WarGate") then P.notify(plr, "ในศึกนี้เรียกม้าไม่ได้", "bad") elseif M.riding[plr] then M.dismount(plr) else local id = St.current(plr); if id then M.mount(plr, id) else P.notify(plr, "ยังไม่มีม้า ได้จาก" .. G.horseById.Horse.note, "bad") end end end,
	stray = function(plr, what) Wild.ask(plr, what) end, -- ม้าที่โจรทิ้งไว้: ตกใจ หรือป้อนหญ้า
	horseBuy = function(plr, id) St.buy(plr, id) end,
	horsePick = function(plr, id) St.pick(plr, id) end,
	horseTry = function(plr, id) St.try(plr, id) end,
	dismount = function(plr) M.dismount(plr) end,
	fire = function(plr, yaw, pitch) C.fire(plr, yaw, pitch) end,
	leaveCannon = function(plr) C.release(plr) end,
	skill = function(plr, slot, at) Sk.cast(plr, slot, at) end,
	class = function(plr, id) Sk.pick(plr, id) end,
	yant = function(plr, key, at) Y.cast(plr, key, at) end,
	yantTake = function(plr, id) Rt.start(plr, id) end, -- ผ่านเงื่อนไขแล้วเริ่มพิธีและมินิเกม
	ritualDone = function(plr, score) Rt.finish(plr, score) end,
	ritualQuit = function(plr) Rt.stop(plr) end,
	run = function(plr, on) Y.sprint(plr, on == true) end,
	yantWear = function(plr, id) Y.wear(plr, id) end,
	yantRun = function(plr) Y.run(plr) end,
	artWear = function(plr, slot, id) Ar.wear(plr, slot, id) end,
	trialShot = function(plr, i, from, dir) Tr.shoot(plr, i, from, dir) end,
	trialQuit = function(plr) Tr.quit(plr) end,
	warStart = function(plr, id, mode) War.start(plr, id, mode) end,
	warAnswer = function(plr, uid, yes) War.answer(plr, uid, yes) end,
	warClass = function(plr, id) if War.choose(plr, id) then P.notify(plr, "เข้าศึกเป็น" .. require(RS.Shared.Classes).list[id].name, "good") end end,
	warBoon = function(plr, i) War.boon(plr, i) end,
	warQuit = function(plr) War.quit(plr) end,
	partyInvite = function(plr, uid) Party.invite(plr, uid) end,
	partyAnswer = function(plr, uid, yes) Party.answer(plr, uid, yes) end,
	partyLeave = function(plr) Party.leave(plr) end,
	partyKick = function(plr, uid) Party.kick(plr, uid) end,
	duelAsk = function(plr, uid) Duel.ask(plr, uid) end,
	duelAnswer = function(plr, uid, yes) Duel.answer(plr, uid, yes) end,
	ferry = function(plr) Ferry.press(plr) end, -- แพข้ามฟาก
}
RS.Request.OnServerEvent:Connect(function(plr, kind, ...)
	local h = type(kind) == "string" and handlers[kind]
	if h and P.get(plr) then h(plr, ...) end
end)

Tr.begin(prompt) -- อาจารย์ 8 คน
War.open(prompt); Siege.open()
local function onCharacter(plr, char)
	local hum = char:WaitForChild("Humanoid", 10)
	if not hum then return end
	hum.UseJumpPower = true
	P.applyLevel(plr, true)
	W.giveAll(plr)
	Sk.hook(plr, char, hum)
	Y.hook(plr, char, hum)
	hum.Died:Connect(function() M.dismount(plr); C.release(plr) end)
	P.push(plr)
	Raid.place(plr, char)
	Intro.reset(plr); Dress.character(plr, char); Intro.begin(plr)
	War.character(plr)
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
Party.start(); Daily.start(); Raid.start(); Wild.start()
Storm.run()
Siege.run()
