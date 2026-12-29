-- การต่อสู้ฝั่งผู้เล่น: เซิร์ฟเวอร์เป็นคนตัดสินทั้งหมดว่าฟันโดนไหม แรงเท่าไร หลบทันไหม
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local G = require(RS.Shared.GameData)
local M = require(RS.Shared.Moves)
local P = require(script.Parent.Profiles)
local N = require(RS.Shared.Upgrade)
local A = require(RS.Shared.Arrow)
local E = require(script.Parent.Enemies)
local F = {}
local V3 = Vector3.new
local rng = Random.new()
local st = {} -- สถานะต่อผู้เล่น
local function get(plr) local s = st[plr]; if not s then s = { start = 0, lock = 0, idx = 0, stam = 100, stamAt = 0, safe = 0, ammo = {} }; st[plr] = s end; return s end
Players.PlayerRemoving:Connect(function(plr) st[plr] = nil end)

local function parts(plr)
	local char = plr.Character
	local root, hum = char and char:FindFirstChild("HumanoidRootPart"), char and char:FindFirstChildOfClass("Humanoid")
	if root and hum and hum.Health > 0 and not root.Anchored and not hum.SeatPart then return char, root, hum end
end
local function held(char)
	local tool = char:FindFirstChildOfClass("Tool")
	local id = tool and tool:GetAttribute("WeaponId")
	return id and G.weapons[id], id
end
-- ความอึด: ฟื้นเองเมื่อหยุดใช้ 0.6 วินาที
local REGEN = 24
local function stamina(plr, s)
	local now, max = os.clock(), G.STAMINA + P.stats(plr).stamina
	local idle = math.max(0, now - math.max(s.stamAt, (s.used or -9) + 0.6))
	s.stam = math.min(max, s.stam + idle * (plr:GetAttribute("StamRegen") or REGEN)); s.stamAt = now
	return s.stam
end
local function spend(plr, s, n) if stamina(plr, s) + 10 < n then return false end; s.stam = math.max(0, s.stam - n); s.used = os.clock(); return true end
local function tell(plr, ...) for _, o in ipairs(Players:GetPlayers()) do if o ~= plr then RS.Event:FireClient(o, ...) end end end

function F.power(plr, w, id) return w.damage * N.mult(id and P.plus(plr, id)) * (1 + (P.get(plr).level - 1) * 0.06) * (1 + P.stats(plr).power) end
local function land(plr, e, n, w, look, hum, heavy, crit)
	n = math.max(1, math.floor(n * rng:NextNumber(0.94, 1.06) * (crit and 1.6 or 1) + 0.5))
	local d = e.root.Position - hum.RootPart.Position; d = Vector3.new(d.X, 0, d.Z)
	E.damage(plr, e, n, { push = d.Magnitude > 0.5 and d.Unit or look, heavy = heavy, crit = crit })
	if w.effect then E.effect(plr, e, w.effect, n, hum) end
end
local function ping(plr) local ok, v = pcall(plr.GetNetworkPing, plr); return ok and math.min(v, 0.2) or 0 end

F.held = held
function F.hold(plr, t) local s = get(plr); s.act = nil; s.idx = 0; s.lock = math.max(s.lock, os.clock() + t) end -- ออกท่าอยู่ ฟันปกติไม่ได้
function F.guardTime(plr, t) local s = get(plr); s.safe = math.max(s.safe, os.clock() + t + ping(plr)) end -- ช่วงที่ไม่โดนตี
function F.block(_, _, n) return n end -- ตัวเต็มอยู่ใน Skills.lua
function F.soak(_, n) return n end -- ลดความเสียหายจากยันต์ อยู่ใน Yantra.lua
function F.last() end -- เรียกก่อนล้ม คืน true ถ้ามีหุ่นรับแทน
-- ฟัน: idx = ท่าที่เท่าไรในคอมโบ, heavy = ฟันหนัก, dir = ทิศที่หัน
function F.swing(plr, idx, heavy, dir)
	local char, root, hum = parts(plr)
	local w, id = nil, nil
	if char then w, id = held(char); if not w and not char:FindFirstChildOfClass("Tool") and not char:GetAttribute("Mount") and not char:GetAttribute("Cannon") then w = G.fist end end -- ไม่ถืออะไร = มวยไทย
	if not w or w.gun or plr:GetAttribute("Dressing") then return end
	local s, now, steps = get(plr), os.clock(), M.of(w).steps
	if now < s.lock - 0.06 or now < (s.stun or 0) then return end
	if heavy then
		if not spend(plr, s, M.heavy.cost) then return end
		idx = #steps
	else
		-- ต่อคอมโบได้เฉพาะลำดับถัดไป และต้องต่อทันเวลา
		local nxt = s.idx % #steps + 1
		if type(idx) ~= "number" or idx ~= nxt or now > s.start + 1.6 then idx = 1 end
	end
	local step, speed = steps[idx], (w.speed or 1) * (char:GetAttribute("Haste") or 1)
	local wind = heavy and M.heavy.wind or 0
	s.idx, s.start, s.lock, s.id = heavy and 0 or idx, now, now + wind + step.next / speed, id
	if typeof(dir) ~= "Vector3" or dir.Magnitude < 0.5 or dir.Magnitude ~= dir.Magnitude then dir = root.CFrame.LookVector end
	dir = Vector3.new(dir.X, 0, dir.Z); dir = dir.Magnitude > 0.1 and dir.Unit or root.CFrame.LookVector
	tell(plr, "swing", plr, id or "fist", idx, heavy == true)
	local mark = {}; s.act = mark
	task.delay(math.max(0, wind + step.hit / speed - 2 * ping(plr)), function()
		if s.act ~= mark or hum.Health <= 0 or not root.Parent then return end
		local reach = w.range * step.reach + (char:GetAttribute("Mount") and 4 or 0) + 1
		local crit = rng:NextNumber() < 0.08
		for _, e in ipairs(E.within(root.Position, dir, reach, step.arc + 20, plr)) do
			land(plr, e, F.power(plr, w, id) * step.power * (heavy and M.heavy.power or 1), w, dir, hum, heavy or step.slam, crit)
		end
	end)
	return true
end
-- ใช้ในการทดสอบ และเผื่อผู้เล่นที่หน้าจอต่อสู้ยังไม่พร้อม
function E.attack(plr) local s = get(plr); if F.swing(plr, s.idx % 9 + 1) then return true end; F.draw(plr); s.drawAt = os.clock() - 9; return F.shoot(plr) end

---------------- ลูกธนู ----------------
local flying = {}
-- เริ่มง้าง: เซิร์ฟเวอร์จับเวลาเอง ปล่อยก่อนเวลาจะไม่ได้แรงเต็ม
function F.draw(plr)
	local char = parts(plr); if not char then return end
	local w, id = held(char); local s, now = get(plr), os.clock()
	if not (w and w.bow) or w.bow.cross or plr:GetAttribute("Dressing") or now < s.lock - 0.15 or now < (s.stun or 0) then return end
	s.drawAt, s.drawId = now, id; tell(plr, "draw", plr)
	return true
end
-- ปล่อยลูกธนูออกไปจริง: บินโค้งทีละช่วง ศัตรูที่ขยับพ้นทางจึงหลบได้
local function loose(plr, w, id, at, q, n, root, hum)
	local from = A.from(root); local range = A.range(w, q)
	if typeof(at) ~= "Vector3" or at ~= at then at = from + root.CFrame.LookVector * range end
	local d = at - from; if d.Magnitude > range then at = from + d.Unit * range end
	n = type(n) == "number" and n == n and n or 0
	local vel = A.launch(from, at, A.speed(w, q))
	local skip = { workspace:FindFirstChild("Enemies") }; for _, o in ipairs(Players:GetPlayers()) do if o.Character then table.insert(skip, o.Character) end end
	local rp = RaycastParams.new(); rp.FilterDescendantsInstances = skip; rp.IgnoreWater = true; rp.RespectCanCollide = true
	table.insert(flying, { plr = plr, w = w, n = n, from = from, vel = vel, t = 0, p = from, hum = hum, rp = rp, far = range * 1.3, dmg = F.power(plr, w, id) * A.power(q), heavy = q > 0.95 and w.damage >= 50 })
	RS.Event:FireAllClients("arrowFly", plr, id, n, from, vel, q)
end
local function fly(a, dt)
	a.t = a.t + dt
	local p0, p1 = a.p, A.at(a.from, a.vel, a.t); local v = p1 - p0; local len = v.Magnitude; if len < 1e-3 then return end
	local dir = v / len; a.p = p1
	local wall = workspace:Raycast(p0, v, a.rp); local far, best, skull = wall and wall.Distance or len, nil, false
	for _, e in pairs(E.list) do
		if e.hum.Health > 0 and (not e.duel or e.only == a.plr) then
			local o = e.root.Position - p0; local t = math.clamp(o:Dot(dir), 0, far); local off = o - dir * t
			if V3(off.X, off.Y * 0.62, off.Z).Magnitude < 1.9 * math.max(1, e.size) and (not best or t < best[2]) then best = { e, t } end
		end
	end
	if best then
		local e, hit = best[1], p0 + dir * best[2]
		local h = e.model:FindFirstChild("Head"); if h then local o = h.Position - hit; skull = (o - dir * o:Dot(dir)).Magnitude < math.max(0.95, h.Size.Y * 0.8) end
		RS.Event:FireAllClients("arrowHit", a.plr, a.n, hit, e.model, skull)
		if a.plr.Parent and a.hum.Parent and a.hum.RootPart then land(a.plr, e, a.dmg * (skull and M.aim.head or 1), a.w, V3(dir.X, 0, dir.Z), a.hum, a.heavy, rng:NextNumber() < 0.1) end
		return true
	elseif wall then RS.Event:FireAllClients("arrowHit", a.plr, a.n, wall.Position); return true end
	return a.t > 6 or (V3(p1.X, 0, p1.Z) - V3(a.from.X, 0, a.from.Z)).Magnitude > a.far
end
game:GetService("RunService").Heartbeat:Connect(function(dt)
	for i = #flying, 1, -1 do local ok, done = pcall(fly, flying[i], math.min(dt, 0.1)); if not ok or done then table.remove(flying, i) end end
end)

-- ยิงปืน: at = จุดที่เล็ง   ธนู: q = ง้างแค่ไหน (0-1), n = เลขลูกธนูของหน้าจอคนยิง
function F.shoot(plr, at, q, n)
	local char, root, hum = parts(plr)
	if not char then return end
	local w, id = held(char)
	if not (w and w.gun) or plr:GetAttribute("Dressing") then return end
	local s, now, g = get(plr), os.clock(), w.gun
	if w.bow and not w.bow.cross then
		if s.drawId ~= id or now < s.lock - 0.12 or now < (s.stun or 0) then return end
		local most = math.clamp((now - s.drawAt + ping(plr) + 0.08) / w.bow.draw, 0, 1)
		q = math.clamp(type(q) == "number" and q == q and q or 1, A.MIN, math.max(A.MIN, most))
		s.drawId, s.lock = nil, now + A.LATE
		loose(plr, w, id, at, q, n, root, hum)
		return true
	end
	local a = s.ammo[id]; if not a then a = { n = g.shots, ready = 0 }; s.ammo[id] = a end
	local steps = M.of(w).steps
	if now < s.lock - 0.06 or now < a.ready - 0.08 or now < (s.stun or 0) then return end
	if a.n <= 0 then a.n = g.shots end
	a.n = a.n - 1
	local i = (g.shots - a.n - 1) % #steps + 1
	s.lock = now + steps[i].next
	if a.n == 0 then a.ready = s.lock + g.reload end
	if w.bow then loose(plr, w, id, at, 1, n, root, hum); return true end
	local from = root.Position + Vector3.new(0, 1.2, 0)
	if typeof(at) ~= "Vector3" or at ~= at then at = from + root.CFrame.LookVector * g.range end
	local dir = at - from; dir = dir.Magnitude > 1 and dir.Unit or root.CFrame.LookVector
	local rp = RaycastParams.new(); rp.FilterDescendantsInstances = { char, workspace:FindFirstChild("Enemies") }; rp.IgnoreWater = true
	local wall = workspace:Raycast(from, dir * g.range, rp)
	local far, best, skull = wall and (wall.Position - from).Magnitude + 1.5 or g.range, nil, false
	for _, e in pairs(E.list) do
		if e.hum.Health > 0 and (not e.duel or e.only == plr) then
			local d = e.root.Position - from; local t = d:Dot(dir)
			if t > 0 and t < far then
				local off = d - dir * t; local r = 2.1 * math.max(1, e.size)
				if Vector3.new(off.X, off.Y * 0.62, off.Z).Magnitude < r then
					far, best = t, e
					local h = e.model:FindFirstChild("Head"); local v = h and h.Position - from
					skull = v ~= nil and (v - dir * v:Dot(dir)).Magnitude < math.max(0.95, h.Size.Y * 0.8)
				end
			end
		end
	end
	RS.Event:FireAllClients("gun", plr, id, i, from + dir * far, best ~= nil, skull)
	if best then land(plr, best, F.power(plr, w, id) * steps[i].power * (skull and M.aim.head or 1) * (far > g.range * 0.7 and 0.75 or 1), w, dir, hum, w.gun.shots == 1, rng:NextNumber() < 0.1) end
	return true
end

-- หลบ: ช่วงสั้น ๆ ที่ไม่โดนตี
function F.dodge(plr, dir, way)
	local char = parts(plr)
	if not char or char:GetAttribute("Mount") then return end
	local s, now = get(plr), os.clock()
	if now < (s.dodge or 0) - 0.05 or not spend(plr, s, M.dodge.cost) then return end
	s.dodge = now + M.dodge.wait; s.safe = now + M.dodge.safe + ping(plr); s.act = nil; s.drawId = nil; s.idx = 0; s.lock = now + M.dodge.dur * 0.8
	tell(plr, "roll", plr, typeof(dir) == "Vector3" and dir or nil, M.dodge.far[way] and way or "front")
	return true
end

-- ผู้เล่นโดนตี
-- far = โดนของขว้างหรือกระสุน
function E.hurtPlayer(plr, hum, n, e, far)
	local s = get(plr)
	if plr:GetAttribute("Dressing") or plr:GetAttribute("Intro") or hum:FindFirstAncestorOfClass("Model"):FindFirstChildOfClass("ForceField") then return end
	if os.clock() < s.safe then
		s.stam = s.stam + 12 -- หลบพอดี ได้แรงคืน
		RS.Event:FireClient(plr, "dodged"); return
	end
	local rest = F.block(plr, hum, n, e, far)
	if rest < n then RS.Event:FireClient(plr, "blocked", rest <= 0) end
	if rest <= 0 then return end
	rest = F.soak(plr, rest, e, far)
	if rest <= 0 then RS.Event:FireClient(plr, "blocked", true); return end
	n = math.max(1, math.floor(rest * (1 - P.stats(plr).guard) + 0.5))
	if n >= hum.Health and F.last(plr, hum) then return end
	hum:TakeDamage(n)
	RS.Event:FireClient(plr, "hurt", n, e and e.root.Position, e and e.data.boss and n > 20)
end
return F
