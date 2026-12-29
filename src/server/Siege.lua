-- พม่าบุกกรุง: เตือนล่วงหน้า → ทัพเดินมาเป็นระลอก → นายกองหน้า   แพ้เมื่อด่านแตก   ตัวเลขอยู่ที่ shared/Siege.lua
local RS, Players, Run, CS = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("RunService"), game:GetService("CollectionService")
local X, G = require(RS.Shared.Siege), require(RS.Shared.GameData)
local E, P = require(script.Parent.Enemies), require(script.Parent.Profiles)
local V3, rng = Vector3.new, Random.new()
local Z = { foes = {}, points = {}, id = 0 }
local fixed, fixes = {}, {} -- ซ่อมครั้งล่าสุดเมื่อไร, ได้แต้มจากซ่อมกี่ครั้งแล้ว
local function flat(v) return V3(v.X, 0, v.Z) end
local function say(top, main, sub, tone) for _, p in ipairs(Players:GetPlayers()) do if not p:GetAttribute("WarGate") then RS.Event:FireClient(p, "war", "say", top, main, sub, tone) end end end
local function near()
	local t, lv = {}, 0
	for _, p in ipairs(Players:GetPlayers()) do
		local r, d = p.Character and p.Character:FindFirstChild("HumanoidRootPart"), P.get(p)
		if r and d and not p:GetAttribute("WarGate") and flat(r.Position - X.POST).Magnitude < X.NEAR then table.insert(t, p); lv = lv + d.level end
	end
	return t, #t > 0 and lv / #t or 5
end
local function score(plr, n) Z.points[plr] = (Z.points[plr] or 0) + n; plr:SetAttribute("SiegePts", Z.points[plr]) end
local function left() local n = 0; for _, e in ipairs(Z.foes) do if e.hum.Health > 0 and e.model.Parent and not e.flee then n = n + 1 end end; return n end
-- บอกทุกเครื่อง (คนเพิ่งเข้ามาก็เห็น): ช่วง;ระลอก;ทั้งหมด;เลือดด่าน;เต็ม;ศัตรูเหลือ;เวลาที่ช่วงนี้จบ
local function tell() workspace:SetAttribute("Siege", Z.stage and table.concat({ Z.stage, Z.wave or 0, #X.WAVES, math.ceil(Z.hp or 0), Z.max or 0, left(), math.floor(Z.till or 0) }, ";") or nil) end
local function flames(name, on) for _, m in ipairs(CS:GetTagged("SiegePost")) do for _, x in ipairs(m:GetDescendants()) do if x:IsA("Fire") and x.Parent.Name == name then x.Enabled = on; x.Parent.Transparency = (on and name == "Flame") and 0 or 1 end end end end

---------------- ทัพ ----------------
local function strike(e)
	if not Z.stage or Z.stage == "won" or Z.stage == "lost" or e.flee or e.hum.Health <= 0 then return end
	Z.hp = math.max(0, Z.hp - (e.data.boss and X.HIT.boss or e.data.lead and X.HIT.lead or X.HIT.foe)); Z.hitAt = os.clock()
	RS.Event:FireAllClients("siege", "hit", e.root.Position + e.root.CFrame.LookVector * 4)
end
-- Enemies เรียกเมื่อศัตรูไม่ได้สู้กับใครอยู่: เดินไปหาด่านแล้วตีด่าน
local function march(e, now)
	e.home = e.root.Position
	if e.flee then e.hum.WalkSpeed = 24; e.hum:MoveTo(e.flee); return end
	if flat(e.spot - e.root.Position).Magnitude > 4 + e.size then e.hum:MoveTo(e.spot); return end
	e.there = true
	if now > e.nextHit then
		E.face(e, X.POST); E.act(e, "swing", 0.6, 0.5, function() strike(e) end); e.nextHit = e.busy + rng:NextNumber(0.7, 1.5)
	end
end
local function spot() return X.POST + X.FRONT * rng:NextNumber(8, 11) + X.SIDE * rng:NextNumber(-13, 13) end
local function foe(kind, want, lane, hp, power)
	local at = X.LANES[lane]; local e = E.spawn(kind, at.X, at.Z, 16, nil, nil, want)
	e.data = table.clone(e.data); e.data.damage = e.data.damage * power; local n = math.floor(e.hum.MaxHealth * hp); e.hum.MaxHealth, e.hum.Health = n, n
	e.siege, e.war, e.march, e.spot, e.seen, e.stuck = true, "siege", march, spot(), e.root.Position, 0
	table.insert(Z.foes, e); return e
end
local share = E.share
function E.share(e, kind) share(e, kind); if e.siege then for plr in pairs(e.hurt) do if plr.Parent then score(plr, e.data.boss and 5 or e.data.lead and 2 or 1) end end end end
-- ติดต้นไม้หรือรั้ว: กระโดด เปลี่ยนที่หมาย แล้วค่อยย้ายเข้าใกล้ด่าน
local function unstick()
	for i = #Z.foes, 1, -1 do
		local e = Z.foes[i]
		if e.hum.Health <= 0 or not e.model.Parent then table.remove(Z.foes, i)
		elseif not e.flee then
			local gone = flat(e.root.Position - e.seen).Magnitude; e.seen = e.root.Position
			if gone < 3 and os.clock() > e.busy + 1 and flat(e.spot - e.root.Position).Magnitude > 6 + e.size and os.clock() - (e.hitAt or -99) > 6 then
				e.stuck = e.stuck + 1; e.hum.Jump = true; e.spot = spot()
				if e.stuck >= 4 then e.stuck = 0; local p = X.POST + X.FRONT * 46 + X.SIDE * rng:NextNumber(-20, 20); e.root.CFrame = CFrame.new(p.X, E.groundAt(p.X, p.Z) + e.stand + 0.5, p.Z) end
			else e.stuck = 0 end
		end
	end
end
local function retreat()
	for _, e in ipairs(Z.foes) do if e.hum.Health > 0 then e.flee = X.LANES[rng:NextInteger(1, 3)]; e.act = (e.act or 0) + 1; e.busy = 0 end end
	local gone = Z.foes; Z.foes = {}
	task.delay(9, function() for _, e in ipairs(gone) do if E.list[e.model] then E.list[e.model] = nil; e.model:Destroy() end end end)
end

---------------- ลำดับศึก ----------------
local function finish(won)
	Z.stage, Z.till = won and "won" or "lost", workspace:GetServerTimeNow() + 14; tell(); retreat(); flames("Flame", won); flames("Burn", not won)
	local best, bn; for plr, n in pairs(Z.points) do if plr.Parent and (not bn or n > bn) then best, bn = plr, n end end
	local top = best and "ช่วยรบมากที่สุด: " .. best.DisplayName .. " " .. bn .. " แต้ม" or "ไม่มีใครไปช่วยรบ"
	say(won and "ชนะศึก" or "ด่านแตกแล้ว", won and "รักษากรุงไว้ได้" or "พม่าเผาด่านหน้ากรุง", top, won and "good" or "bad")
	for plr, n in pairs(Z.points) do local d = P.get(plr); if plr.Parent and d and n > 0 then if won then P.tally(plr, "siege") end; P.reward(plr, X.reward(d.level, n, won)); P.push(plr) end end
end
-- o: warn = วินาทีเตือน (ใช้ตอนทดสอบ)
function Z.start(o)
	if Z.stage then return end
	o = o or {}; Z.id = Z.id + 1; local id = Z.id; local function live() return Z.id == id end
	for p in pairs(Z.points) do p:SetAttribute("SiegePts", nil) end
	Z.points, Z.foes, fixed, fixes, Z.wave, Z.hp, Z.max = {}, {}, {}, {}, 0, X.HP, X.HP
	local warn = o.warn or X.WARN; Z.stage, Z.till = "warn", workspace:GetServerTimeNow() + warn; tell(); flames("Burn", false); flames("Flame", true)
	say("กลองศึกดังแล้ว", "พม่าบุกกรุง", "ไปช่วยกันที่ด่านหน้ากรุง ฝั่งตะวันตกของเมือง", "bad"); RS.Event:FireAllClients("siege", "drum")
	while live() and workspace:GetServerTimeNow() < Z.till do task.wait(0.25) end
	local crowd, boss = 1, nil
	for w, wave in ipairs(X.WAVES) do
		if not live() then return end
		local who, lv = near(); local n = math.max(1, #who); if n > crowd or w == 1 then local more = X.HP_MORE * (w == 1 and n - 1 or n - crowd); Z.max, Z.hp = Z.max + more, Z.hp + more; crowd = math.max(crowd, n) end
		local hp, power = X.tough(lv); Z.wave, Z.stage, Z.till = w, wave.boss and "boss" or "fight", workspace:GetServerTimeNow() + (wave.boss and X.LAST or X.LONG); local t0 = os.clock()
		if wave.boss then say("ระลอกสุดท้าย", G.enemies.sg_lead.name, "ล้มนายกองได้ ทัพพม่าจะถอย", "bad") else say("ระลอกที่ " .. w, "ทัพพม่ามาแล้ว", "กันไว้อย่าให้ถึงด่าน", "bad") end; RS.Event:FireAllClients("siege", "drum")
		if wave.boss then boss = foe("sg_lead", nil, 2, hp * (0.6 + 0.4 * n), power) end
		for i = 1, wave.lead and math.ceil(n / 3) or 0 do foe("burma", "lead", i % 3 + 1, hp, power) end
		local todo, k = X.many(wave.n, n), 0; tell()
		local tick = 0
		while live() do
			task.wait(0.25); tick = tick + 1
			if todo > 0 and #Z.foes < X.CAP and tick % 2 == 0 then todo = todo - 1; k = k + 1; foe("burma", k % 2 == 0 and "e2" or "e1", (k + w) % 3 + 1, hp, power) end
			if tick % 8 == 0 then unstick() end
			local alive = left(); tell(); flames("Burn", Z.hp < Z.max * 0.45)
			if Z.hp <= 0 then finish(false); task.wait(14); if live() then Z.stop() end; return end
			if wave.boss then if boss.hum.Health <= 0 or not boss.model.Parent or os.clock() - t0 > X.LAST then break end
			elseif todo == 0 and (alive == 0 or os.clock() - t0 > X.LONG) then break end
		end
		if live() and not wave.boss then
			Z.stage, Z.till = "rest", workspace:GetServerTimeNow() + X.REST; tell()
			while live() and workspace:GetServerTimeNow() < Z.till do task.wait(0.25); tell(); if Z.hp <= 0 then finish(false); task.wait(14); if live() then Z.stop() end; return end end
		end
	end
	if not live() then return end
	finish(true); task.wait(14); if live() then Z.stop() end
end
function Z.stop()
	Z.id = Z.id + 1; retreat(); Z.stage = nil; flames("Flame", false); flames("Burn", false); tell()
	for p in pairs(Z.points) do p:SetAttribute("SiegePts", nil) end; Z.points = {}
end
function Z.fix(plr)
	local s = Z.stage; if not (s == "fight" or s == "boss" or s == "rest") or os.clock() < (fixed[plr] or 0) then return end
	if Z.hp >= Z.max then P.notify(plr, "ด่านยังแข็งแรงอยู่", "good"); return end
	fixed[plr] = os.clock() + X.FIX_WAIT; Z.hp = math.min(Z.max, Z.hp + X.FIX); fixes[plr] = (fixes[plr] or 0) + 1; if fixes[plr] <= X.FIX_POINTS then score(plr, 1) end
	tell(); P.notify(plr, "ซ่อมด่านแล้ว", "good"); return true
end
function Z.open()
	flames("Flame", false); flames("Burn", false)
	for _, m in ipairs(CS:GetTagged("SiegePost")) do
		local a = m:FindFirstChild("Repair", true); local p = Instance.new("ProximityPrompt"); p.ActionText, p.ObjectText, p.HoldDuration, p.MaxActivationDistance, p.RequiresLineOfSight, p.Enabled = "กดค้างเพื่อซ่อม", "ด่านหน้ากรุง", X.FIX_HOLD, 13, false, false; p.Parent = a
		p.Triggered:Connect(Z.fix); workspace:GetAttributeChangedSignal("Siege"):Connect(function() p.Enabled = (Z.stage == "fight" or Z.stage == "boss" or Z.stage == "rest") and Z.hp < Z.max end)
	end
	Players.PlayerRemoving:Connect(function(p) Z.points[p], fixed[p], fixes[p] = nil, nil, nil end)
end
function Z.run()
	task.spawn(function()
		local first = Run:IsStudio() and X.FIRST_STUDIO or X.FIRST; task.wait(rng:NextNumber(first[1], first[2]) * 60)
		while true do
			while workspace:GetAttribute("Storm") or #Players:GetPlayers() == 0 do task.wait(10) end -- ไม่ให้ชนกับพายุ
			local ok, err = pcall(Z.start); if not ok then warn("พม่าบุกกรุง: " .. tostring(err)); pcall(Z.stop) end
			task.wait(rng:NextNumber(X.GAP[1], X.GAP[2]) * 60)
		end
	end)
end
return Z
