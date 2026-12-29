-- ท่าของอาชีพ: เซิร์ฟเวอร์ตัดสินเวลารอ เป้าหมาย และความเสียหายทั้งหมด (ภาพอยู่ใน client/Skills.client.lua)
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Debris = game:GetService("Debris")
local G = require(RS.Shared.GameData)
local K = require(RS.Shared.Classes)
local P = require(script.Parent.Profiles)
local F = require(script.Parent.Fight)
local E = require(script.Parent.Enemies)
local Q = require(script.Parent.Quests)
local S = {}
local rng = Random.new()
local V3 = Vector3.new
local st = {}
local function get(plr) local s = st[plr]; if not s then s = { cd = {}, traps = {} }; st[plr] = s end; return s end
Players.PlayerRemoving:Connect(function(plr) local s = st[plr]; if s then for _, t in ipairs(s.traps) do t.gone = true; t.m:Destroy() end end; st[plr] = nil end)
local trapF = Instance.new("Folder"); trapF.Name = "Traps"; trapF.Parent = workspace
local walls = {} -- กำแพงกรุงศรีที่ยังอยู่
local function flat(v) return V3(v.X, 0, v.Z) end
local function show(plr, class, slot, data) RS.Event:FireAllClients("skill", plr, class, slot, data or {}) end
local function live(plr)
	local c = plr.Character; local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid")
	if r and h and h.Health > 0 then return c, r, h end
end
local function floor(at)
	local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude; rp.IgnoreWater = false
	local skip = { trapF, workspace:FindFirstChild("Enemies") }; for _, p in ipairs(Players:GetPlayers()) do if p.Character then table.insert(skip, p.Character) end end
	rp.FilterDescendantsInstances = skip
	local hit = workspace:Raycast(at + V3(0, 6, 0), V3(0, -80, 0), rp)
	return hit and hit.Position or at
end
-- ตีด้วยแรงของอาวุธที่ถือ
local function hit(c, e, power, opt)
	if e.hum.Health <= 0 or not c.plr.Parent then return end
	opt = opt or {}
	local n = c.base * power * rng:NextNumber(0.94, 1.06)
	if c.class == "mage" and e.data.ghost then n = n * K.GHOST end
	local d = flat(e.root.Position - c.pos)
	E.damage(c.plr, e, math.max(1, math.floor(n + 0.5)), { push = opt.push ~= false and (d.Magnitude > 0.5 and d.Unit or c.dir) or nil, heavy = opt.heavy })
	if opt.stun and e.hum.Health > 0 then if e.data.boss then e.slowTill = os.clock() + opt.stun else E.stagger(e, opt.stun) end end
end
local function lane(pos, dir, far, wide, plr)
	local out = {}
	for _, e in pairs(E.list) do
		local d = e.root.Position - pos; local t = flat(d):Dot(dir); local fat = math.max(0, e.size - 1) * 1.6
		if e.hum.Health > 0 and (not e.duel or e.only == plr) and t > -3 - fat and t < far + fat and (flat(d) - dir * t).Magnitude < wide + fat and math.abs(d.Y) < 16 then table.insert(out, e) end
	end
	return out
end
-- ศัตรูใกล้สุด n ตัว ให้ความสำคัญกับทิศที่เล็ง
local function nearest(c, r, n)
	local list = E.within(c.pos, c.dir, r, 360, c.plr)
	local function score(e) local d = flat(e.root.Position - c.pos); return d.Magnitude * (1.8 - (d.Magnitude > 1 and d.Unit:Dot(c.dir) or 1)) end
	table.sort(list, function(a, b) return score(a) < score(b) end)
	for i = #list, n + 1, -1 do list[i] = nil end
	return list
end
local CAST = { tank = {}, blade = {}, gunner = {}, mage = {} }
---------------- ขุนโล่ ----------------
CAST.tank[1] = function(c, k) c.s.shield = os.clock() + k.time; show(c.plr, "tank", 1, { t = k.time }) end
CAST.tank[2] = function(c, k)
	F.hold(c.plr, 0.5); show(c.plr, "tank", 2, { dir = c.dir })
	task.delay(0.16, function() for _, e in ipairs(lane(c.pos, c.dir, k.dist + 5, 5, c.plr)) do hit(c, e, k.power, { heavy = true, stun = k.stun }) end end)
end
CAST.tank[3] = function(c, k)
	local m = {}
	for _, e in ipairs(E.within(c.pos, c.dir, k.r, 360, c.plr)) do e.taunt, e.tauntTill, e.target = c.plr, os.clock() + k.time, c.plr; table.insert(m, e.model) end
	show(c.plr, "tank", 3, { r = k.r, list = m, t = k.time })
end
CAST.tank[4] = function(c, k) local w = { pos = c.pos, r = k.r, till = os.clock() + k.time }; table.insert(walls, w); show(c.plr, "tank", 4, { pos = floor(c.pos), dir = c.dir, t = k.time, r = k.r }) end
---------------- จอมดาบ ----------------
CAST.blade[1] = function(c, k)
	F.hold(c.plr, 0.45); F.guardTime(c.plr, 0.3); show(c.plr, "blade", 1, { dir = c.dir, dist = k.dist })
	task.delay(0.14, function() for _, e in ipairs(lane(c.pos, c.dir, k.dist + 4, 5, c.plr)) do hit(c, e, k.power, { heavy = true }) end end)
end
CAST.blade[2] = function(c, k)
	F.hold(c.plr, 0.7); show(c.plr, "blade", 2, { r = k.r })
	for i = 1, 2 do task.delay(0.12 + i * 0.16, function() local _, r = live(c.plr); if r then for _, e in ipairs(E.within(r.Position, c.dir, k.r, 360, c.plr)) do hit(c, e, k.power, { heavy = i == 2 }) end end end) end
end
CAST.blade[3] = function(c, k) F.hold(c.plr, 0.4); c.s.parry, c.s.parryBy = os.clock() + k.time, c; show(c.plr, "blade", 3, { t = k.time }) end
CAST.blade[4] = function(c, k)
	F.hold(c.plr, k.time); show(c.plr, "blade", 4, { t = k.time, r = k.r })
	task.spawn(function()
		local t0, i = os.clock(), 0
		while os.clock() - t0 < k.time do
			task.wait(0.4)
			local _, r = live(c.plr); if not r then return end
			i = i + 1; c.pos = r.Position
			for _, e in ipairs(E.within(r.Position, c.dir, k.r, 360, c.plr)) do
				local d = flat(r.Position - e.root.Position)
				hit(c, e, k.power, { push = false })
				if not e.data.boss and e.hum.Health > 0 and d.Magnitude > 5 then e.root.AssemblyLinearVelocity = d.Unit * math.min(46, d.Magnitude * 3.2) + V3(0, 6, 0) end
			end
		end
	end)
end
---------------- พรานปืน ----------------
CAST.gunner[1] = function(c, k)
	F.hold(c.plr, 0.5)
	local from = c.pos + V3(0, 1.2, 0); local dir = c.at - from; dir = dir.Magnitude > 1 and dir.Unit or c.dir
	local far = c.w.gun.range
	local rp = RaycastParams.new(); rp.FilterDescendantsInstances = { c.char, workspace:FindFirstChild("Enemies"), trapF }; rp.IgnoreWater = true
	local wall = workspace:Raycast(from, dir * far, rp); if wall then far = (wall.Position - from).Magnitude + 1.5 end
	for _, e in pairs(E.list) do
		local d = e.root.Position - from; local t = d:Dot(dir); local off = d - dir * t
		if e.hum.Health > 0 and (not e.duel or e.only == c.plr) and t > 0 and t < far and V3(off.X, off.Y * 0.62, off.Z).Magnitude < 2.6 * math.max(1, e.size) then hit(c, e, k.power, { heavy = true }) end
	end
	show(c.plr, "gunner", 1, { to = from + dir * far, dir = dir })
end
local function trapModel(at)
	local m = Instance.new("Model"); m.Name = "Trap"
	local function p(size, cf, color, mat, shape) local x = Instance.new("Part"); x.Anchored, x.CanCollide, x.CanTouch, x.CanQuery, x.CastShadow, x.Size, x.CFrame, x.Color, x.Material, x.Shape = true, false, false, false, false, size, CFrame.new(at) * cf, color, mat or Enum.Material.Metal, shape or Enum.PartType.Block; x.Parent = m end
	local iron = Color3.fromRGB(92, 96, 106)
	p(V3(0.24, 3.4, 3.4), CFrame.new(0, 0.12, 0) * CFrame.Angles(0, 0, math.pi / 2), iron, nil, Enum.PartType.Cylinder); p(V3(0.3, 1.1, 1.1), CFrame.new(0, 0.2, 0) * CFrame.Angles(0, 0, math.pi / 2), Color3.fromRGB(255, 200, 70), Enum.Material.Neon, Enum.PartType.Cylinder)
	for i = 0, 7 do p(V3(0.22, 0.9, 0.3), CFrame.Angles(0, i * math.pi / 4, 0) * CFrame.new(0, 0.55, 1.55) * CFrame.Angles(-0.25, 0, 0), Color3.fromRGB(176, 182, 192)) end
	m.Parent = trapF; return m
end
CAST.gunner[2] = function(c, k)
	local at = floor(c.pos + c.dir * 5); local t = { m = trapModel(at), at = at }
	table.insert(c.s.traps, t)
	while #c.s.traps > k.max do local o = table.remove(c.s.traps, 1); o.gone = true; o.m:Destroy() end
	show(c.plr, "gunner", 2, { at = at })
	task.spawn(function()
		local t0 = os.clock()
		while not t.gone and os.clock() - t0 < k.life do
			task.wait(0.1)
			for _, e in pairs(E.list) do
				if not t.gone and e.hum.Health > 0 and (not e.duel or e.only == c.plr) and flat(e.root.Position - at).Magnitude < 3 + e.size and math.abs(e.root.Position.Y - at.Y) < 9 * e.size then
					t.gone = true; c.pos = at
					if e.data.boss then e.slowTill = os.clock() + k.stun else e.rootTill = os.clock() + k.stun; if not e.duel then e.hum:MoveTo(e.root.Position) end end
					hit(c, e, k.power, { push = false }); show(c.plr, "gunner", 2, { snap = at, foe = e.model, t = k.stun })
				end
			end
		end
		local i = table.find(c.s.traps, t); if i then table.remove(c.s.traps, i) end
		t.gone = true; Debris:AddItem(t.m, 0.8)
	end)
end
CAST.gunner[3] = function(c, k)
	F.hold(c.plr, 0.6); F.guardTime(c.plr, 0.4)
	local best; for _, e in ipairs(lane(c.pos, c.dir, c.w.gun.range, 5, c.plr)) do local d = (e.root.Position - c.pos).Magnitude; if not best or d < best[2] then best = { e, d } end end
	show(c.plr, "gunner", 3, { dir = c.dir, to = best and best[1].root.Position or c.pos + c.dir * 60 })
	if best then task.delay(0.28, function() hit(c, best[1], k.power, { heavy = true }) end) end
end
CAST.gunner[4] = function(c, k)
	local d = flat(c.at - c.pos); if d.Magnitude > k.far then d = d.Unit * k.far end
	local mid = floor(V3(c.pos.X + d.X, math.clamp(c.at.Y, c.pos.Y - 40, c.pos.Y + 40), c.pos.Z + d.Z))
	local list = {}
	for i = 1, k.shells do local a, r = rng:NextNumber(0, math.pi * 2), i == 1 and 0 or math.sqrt(rng:NextNumber()) * k.r * 0.85; list[i] = { mid + V3(math.cos(a) * r, 0, math.sin(a) * r), 0.7 + i * 0.26 } end
	show(c.plr, "gunner", 4, { at = mid, r = k.r, list = list })
	for _, s in ipairs(list) do task.delay(s[2], function() c.pos = s[1]; for _, e in ipairs(E.within(s[1], c.dir, 8, 360, c.plr)) do hit(c, e, k.power, { heavy = true }) end end) end
end
-- ชุบคนที่เพิ่งล้มไม่เกิน 30 วินาทีในระยะ
local function raise(o, by, at, far)
	local s = get(o)
	if not s.down or os.clock() - s.down[2] >= 30 or live(o) or flat(s.down[1] - at).Magnitude >= far then return end
	local back = s.down[1]; s.down = nil
	task.spawn(function()
		o:LoadCharacter(); local ch = o.Character; if not ch then return end
		ch:WaitForChild("HumanoidRootPart", 5); task.wait(0.15); ch:PivotTo(CFrame.new(floor(back) + V3(0, 3.5, 0)))
		P.notify(o, by.DisplayName .. " ใช้มหาอาคมพาคุณกลับมาสู้ต่อ", "good")
	end)
	return true
end
S.tools = { live = live, floor = floor, hit = hit, lane = lane, nearest = nearest, flat = flat, raise = raise } -- ให้ยันต์ใช้ร่วมกัน
---------------- หมออาคม ----------------
CAST.mage[1] = function(c, k)
	F.hold(c.plr, 0.4)
	local foes, list = nearest(c, k.r, k.n), {}
	for i = 1, k.n do
		local e = foes[(i - 1) % math.max(1, #foes) + 1]; local t = 0.45 + i * 0.13
		list[i] = { e and e.model or false, t }
		if e then task.delay(t, function() hit(c, e, k.power, { heavy = i == k.n }) end) end
	end
	show(c.plr, "mage", 1, { list = list, dir = c.dir })
end
CAST.mage[2] = function(c, k)
	local at = floor(c.pos); show(c.plr, "mage", 2, { at = at, r = k.r, t = k.time })
	task.spawn(function()
		for _ = 1, k.time * 2 do
			task.wait(0.5)
			for _, o in ipairs(Players:GetPlayers()) do local _, r, h = live(o); if r and flat(r.Position - at).Magnitude < k.r and math.abs(r.Position.Y - at.Y) < 14 then h.Health = math.min(h.MaxHealth, h.Health + h.MaxHealth * k.heal * P.healMult(c.plr)) end end
		end
	end)
end
CAST.mage[3] = function(c, k)
	local m = {}
	for _, e in ipairs(nearest(c, k.r, k.n)) do e.slowTill, e.curseTill, e.curse = os.clock() + k.time, os.clock() + k.time, k.more; e.hurt[c.plr] = true; e.target = e.target or c.plr; table.insert(m, e.model) end
	show(c.plr, "mage", 3, { list = m, t = k.time })
end
CAST.mage[4] = function(c, k)
	F.hold(c.plr, 0.9)
	local path = P.get(c.plr).path or "white"; local at = floor(c.pos)
	show(c.plr, "mage", 4, { at = at, r = k.r, path = path })
	task.delay(0.6, function()
		if path == "dark" then for _, e in ipairs(E.within(c.pos, c.dir, k.r, 360, c.plr)) do hit(c, e, k.power, { heavy = true, stun = 1 }) end; return end
		for _, o in ipairs(Players:GetPlayers()) do
			local _, r, h = live(o)
			if r and flat(r.Position - at).Magnitude < k.r then h.Health = math.min(h.MaxHealth, h.Health + h.MaxHealth * k.heal * P.healMult(c.plr))
			else raise(o, c.plr, at, k.r * 1.6) end
		end
	end)
end

-- จดจุดที่ล้ม ให้หมออาคมสายขาวชุบได้
function S.hook(plr, char, hum) hum.Died:Connect(function() local r = char:FindFirstChild("HumanoidRootPart"); local s = get(plr); s.shield, s.parry = nil, nil; if r then s.down = { r.Position, os.clock() } end end) end
-- เรียกก่อนผู้เล่นเสียเลือดทุกครั้ง คืนความเสียหายที่เหลือ
function F.block(plr, hum, n, e)
	local s, now, c = get(plr), os.clock(), plr.Character
	local r = c and c:FindFirstChild("HumanoidRootPart"); if not r then return n end
	for i = #walls, 1, -1 do local w = walls[i]; if now > w.till then table.remove(walls, i) elseif flat(r.Position - w.pos).Magnitude < w.r and math.abs(r.Position.Y - w.pos.Y) < 16 then return 0 end end
	if now < (s.parry or 0) and e and e.hum and e.hum.Health > 0 then
		s.parry = nil; local k = K.list.blade.skills[3]; s.parryBy.pos = r.Position
		hit(s.parryBy, e, k.power, { heavy = true, stun = k.stun }); show(plr, "blade", 3, { hit = e.root.Position }); return 0
	end
	if now < (s.shield or 0) and e and e.root then
		local k, d = K.list.tank.skills[1], flat(e.root.Position - r.Position)
		if d.Magnitude < 2 or d.Unit:Dot(flat(r.CFrame.LookVector).Unit) > math.cos(math.rad(k.arc / 2)) then return n * (1 - k.guard) end
	end
	return n
end
-- ใช้ท่า: at = จุดที่เล็ง
function S.cast(plr, slot, at)
	local char, root, hum = live(plr)
	local d = P.get(plr); local class = P.class(plr); local list = class and K.list[class]
	if type(slot) ~= "number" or not (d and char) then return end
	local k = list and list.skills[slot]
	local function no(text) RS.Event:FireClient(plr, "cool", slot, 0); if text then P.notify(plr, text, "bad") end end
	if not list then return no("ยังไม่มีอาชีพ เปิดหน้า อาชีพ (ปุ่ม K) เพื่อดูว่าต้องไปฝึกกับใคร") end
	if not k then return end
	if plr:GetAttribute("Dressing") or root.Anchored or hum.SeatPart then return no() end
	if char:GetAttribute("Mount") then return no("ลงจากหลังสัตว์ก่อน จึงใช้ท่าได้") end
	if not P.free(plr) and d.level < K.unlock[slot] then return no(k.name .. " ใช้ได้เมื่อเลเวล " .. K.unlock[slot]) end
	local w, id = F.held(char)
	if not (id and list.arms[id]) then return no("ท่าของ" .. list.name .. "ต้องถือ" .. list.use) end
	local s, now = get(plr), os.clock(); local key = class .. slot
	if now < (s.cd[key] or 0) - 0.15 then RS.Event:FireClient(plr, "cool", slot, s.cd[key] - now); return end
	local wait = k.cd * S.quick(plr); s.cd[key] = now + wait
	if typeof(at) ~= "Vector3" or at ~= at or at.Magnitude > 1e5 then at = root.Position + root.CFrame.LookVector * 20 end
	local dir = flat(at - root.Position); dir = dir.Magnitude > 0.5 and dir.Unit or flat(root.CFrame.LookVector).Unit
	CAST[class][slot]({ plr = plr, char = char, class = class, s = s, pos = root.Position, dir = dir, at = at, w = w, base = F.power(plr, w, id) * (class == "mage" and P.spell(plr) or 1) }, k)
	RS.Event:FireClient(plr, "cool", slot, wait)
	return true
end
function S.quick() return 1 end -- พรมือไวในประตูศึก ตัวเต็มอยู่ใน WarGate.lua
function S.reset(plr) get(plr).cd = {} end -- ใช้ตอนทดสอบ

---------------- เรียนอาชีพ ----------------
local function set(plr, class)
	P.setClass(plr, class)
	local list = K.list[class]
	if list.gift then if P.free(plr) then P.handWeapon(plr, list.gift) else P.giveWeapon(plr, list.gift) end end
	RS.Event:FireClient(plr, "class", class); P.push(plr)
	return true
end
function S.learn(plr, npc)
	local d, class = P.get(plr), K.teach[npc]; if not (d and class) then return end
	local list = K.list[class]
	if P.class(plr) == class then P.notify(plr, "คุณเป็น" .. list.name .. "อยู่แล้ว"); return end
	if P.free(plr) then return set(plr, class) end
	if d.level < K.LEVEL then P.notify(plr, "ต้องเลเวล " .. K.LEVEL .. " ขึ้นไป จึงเรียนอาชีพได้", "bad"); return end
	local path = K.teachPath[npc]
	if path and d.path ~= path then P.notify(plr, "ต้องเป็นศิษย์" .. G.pathNames[path] .. "ก่อน", "bad"); return end
	if d.class then
		if d.money < K.CHANGE then P.notify(plr, "เปลี่ยนอาชีพใช้ " .. K.CHANGE .. " " .. G.MONEY, "bad"); return end
		d.money = d.money - K.CHANGE
	end
	return set(plr, class)
end
Q.learn = S.learn
-- เลือกจากหน้าต่างได้เฉพาะโหมดทดสอบใน Studio
function S.pick(plr, class) if type(class) == "string" and K.list[class] and P.free(plr) then return set(plr, class) end end
return S
