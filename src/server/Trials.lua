-- ด่านทดสอบของอาจารย์ 8 คน: เซิร์ฟเวอร์ตัดสินทุกด่าน (สูตรของไฟ ซุง จระเข้ เป้า อยู่ที่ Shared/TrialMath.lua)
local RS, CS, Players, Lighting, Debris = game:GetService("ReplicatedStorage"), game:GetService("CollectionService"), game:GetService("Players"), game:GetService("Lighting"), game:GetService("Debris")
local X, TM, G = require(RS.Shared.Arts), require(RS.Shared.TrialMath), require(RS.Shared.GameData)
local P, E, F, A, M, Q = require(script.Parent.Profiles), require(script.Parent.Enemies), require(script.Parent.Fight), require(script.Parent.Arts), require(script.Parent.Mounts), require(script.Parent.Quests)
local Map = require(RS.Shared.MapData)
local T = { on = {} }
local V3, CF, rng = Vector3.new, CFrame.new, Random.new()
local function now() return workspace:GetServerTimeNow() end
local function flat(v) return V3(v.X, 0, v.Z) end
local place, starts = {}, {} -- โมเดลสนาม และแท่นเริ่ม
local function tell(plr, kind, id, data) RS.Event:FireClient(plr, "trial", kind, id, data) end
local function parts(plr) local c = plr.Character; local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid"); if r and h and h.Health > 0 then return r, h, c end end
local function look(plr, dir) tell(plr, "look", nil, dir) end -- หันกล้องไปทางสนาม
local function put(plr, cf, turn) local r = parts(plr); if r then r.AssemblyLinearVelocity = Vector3.zero; plr.Character:PivotTo(cf); if turn ~= false then look(plr, cf.LookVector) end end end
local function find(id, name) return place[id]:FindFirstChild(name, true) end
-- เจ็บจากด่าน: ไม่ล้มจริง คืน true เมื่อเลือดไม่พอ
local function bite(plr, hum, k, from) local n = hum.MaxHealth * k; if hum.Health - n < 2 then return true end; hum:TakeDamage(n); RS.Event:FireClient(plr, "hurt", math.floor(n), from, false) end

local D = {} -- D[id] = { begin(s) , step(s, dt) -> "win" / "lose", เหตุผล , stop(s) }
---------------- 1 ครูหมัดเหล็ก: ต่อยบนเสา ----------------
D.fist = { far = 75 }
local function round(s)
	if s.foe then s.foe.model:Destroy(); E.list[s.foe.model] = nil; s.foe = nil end
	local poles = s.poles; put(s.plr, CFrame.lookAt(poles[s.spot].Position + V3(0, 4, 0), poles[s.den].Position + V3(0, 4, 0))); s.safe = os.clock() + 1.2
	local e = E.spawn("m_fist", poles[s.den].Position.X, poles[s.den].Position.Z, 0); e.root.Anchored = true
	local power = F.power(s.plr, G.fist); local w, id = F.held(s.plr.Character); if w then power = math.max(power, F.power(s.plr, w, id)) end
	e.hum.MaxHealth = math.floor(power * (7 + s.won * 1.5)); e.hum.Health = e.hum.MaxHealth; e.only = s.plr; e.shove = true; e.reach += 2.5; e.nextHit = os.clock() + 1.6; e.home = poles[s.den].Position
	s.foe, s.at, s.hop = e, s.den, os.clock() + 4; s.hp = select(2, parts(s.plr)).Health
	T.stand(s, poles[s.den])
	tell(s.plr, "info", s.id, { text = ("ยกที่ %d  ชนะแล้ว %d จาก 3"):format(s.won + s.lost + 1, s.won) })
end
function T.stand(s, pole) local e = s.foe; local at = pole.Position + V3(0, pole.Size.X / 2 + e.stand, 0); local r = parts(s.plr); local d = r and flat(r.Position - at) or V3(0, 0, 1); e.root.CFrame = CFrame.lookAt(at, at + (d.Magnitude > 0.5 and d or V3(0, 0, 1))) end
function D.fist.begin(s)
	s.poles = {}; for _, p in ipairs(place.fist:GetDescendants()) do if p.Name == "Pole" then table.insert(s.poles, p) end end
	local c = V3(603, 0, 186); table.sort(s.poles, function(a, b) return flat(a.Position - c).Magnitude < flat(b.Position - c).Magnitude end)
	s.den = 1; local best, bd = 2, nil; for i = 2, 7 do local z = s.poles[i].Position.Z; if not bd or z < bd then best, bd = i, z end end
	s.spot, s.won, s.lost = best, 0, 0; round(s)
end
function D.fist.step(s)
	local r = parts(s.plr); local e = s.foe; local t = os.clock()
	if e.hum.Health <= 0 then
		s.won += 1; s.foe = nil; if s.won >= 3 then return "win" end
		tell(s.plr, "good", s.id, { text = "ชนะยกนี้" }); s.pause = t + 1.6
	elseif r.Position.Y < 0.5 and t > s.safe then
		s.lost += 1; if s.lost >= 3 then return "lose", "แพ้ 3 ยกแล้ว พักแล้วค่อยมาลองใหม่" end
		tell(s.plr, "bad", s.id, { text = "ตกน้ำ แพ้ยกนี้" }); s.pause = t + 1.2; e.model:Destroy(); E.list[e.model] = nil; s.foe = nil
	elseif t > s.hop and t > e.busy then -- ครูกระโดดไปเสาใกล้ผู้เล่น
		local mine, best, bd = nil, nil, nil
		for i, p in ipairs(s.poles) do local d = flat(p.Position - r.Position).Magnitude; if d < 4 then mine = i end end
		for i, p in ipairs(s.poles) do local d = flat(p.Position - r.Position).Magnitude; if i ~= mine and i ~= s.at and d < 12 and flat(p.Position - V3(603, 0, 186)).Magnitude < 20 then d += rng:NextNumber(0, 5); if not bd or d < bd then best, bd = i, d end end end
		s.hop = t + rng:NextNumber(3, 4.6)
		if best then s.at = best; e.busy = t + 0.45; e.nextHit = math.max(e.nextHit, t + 0.9); T.stand(s, s.poles[best]); RS.Event:FireAllClients("quake", s.poles[best].Position, 4) end
	end
end
---------------- 2 ครูเสือผา: ไต่ผาหลบซุง ----------------
D.tiger = { far = 90 }
function D.tiger.begin(s) s.steps, s.c = {}, V3(800, 0, -1990); s.till = now() + X.list.tiger.time; tell(s.plr, "info", s.id, { till = s.till, text = "ขึ้นให้ถึงยอดผา ซุงมาให้ชิดผา" }) end
function D.tiger.step(s)
	local r = parts(s.plr); local p = r.Position - s.c
	if now() > s.till then return "lose", "หมดเวลาแล้ว" end
	if p.Z > 17 then s.steps[math.floor(p.Y / 6)] = true end
	local n = 0; for _ in pairs(s.steps) do n += 1 end
	if p.Y > 50 and n >= 6 and flat(p - V3(11, 0, 2)).Magnitude < 9 then return "win" end
end
---------------- 3 ฤๅษีตาไฟ: ฝ่าช่องไฟ ----------------
D.fire = { far = 60 }
function D.fire.begin(s) s.hits, s.far, s.safe = 0, 0, 0; s.vents = {}; for i = 0, 4 do for j = 0, 3 do s.vents[i * 4 + j] = find("fire", ("Vent_%d_%d"):format(i, j)).Position end end; s.goal = find("fire", "Goal").Position; tell(s.plr, "info", s.id, { text = "โดนไฟ 0 จาก 2" }) end
function D.fire.step(s)
	local r, h = parts(s.plr); local t = now()
	for i = 0, 4 do for j = 0, 3 do
		local v = s.vents[i * 4 + j]; local d = flat(r.Position - v).Magnitude
		if d < 4.2 then s.far = math.max(s.far, i) end
		if d < 3.1 and r.Position.Y - v.Y < 9 and TM.fireOn(i, j, t) and os.clock() > s.safe then
			s.safe = os.clock() + 1.3; s.hits += 1; if s.hits > X.list.fire.hits then return "lose", "โดนไฟเกิน 2 ครั้ง" end
			if bite(s.plr, h, 0.08, v) then return "lose", "เลือดไม่พอ พักก่อนแล้วมาใหม่" end; tell(s.plr, "bad", s.id, { text = ("โดนไฟ %d จาก 2"):format(s.hits) })
		end
	end end
	if (r.Position - s.goal).Magnitude < 7 then if s.far >= 3 then return "win" end; return "lose", "ต้องเดินผ่านช่องไฟ ห้ามอ้อม" end
end
---------------- 4 แม่เฒ่าเงา: ห้ามหันหลัง ----------------
D.shade = { far = 130 }
function D.shade.begin(s) s.way = {}; local i = 1; while find("shade", "Way_" .. i) do s.way[i] = find("shade", "Way_" .. i).Position; i += 1 end; s.at, s.back, s.calm = 1, 0, os.clock() + 1.5; put(s.plr, CFrame.lookAt(s.way[1] + V3(0, 3.2, 0), V3(s.way[2].X, s.way[1].Y + 3.2, s.way[2].Z))); tell(s.plr, "info", s.id, { node = 1, n = #s.way, text = "เดินตามโคม อย่าหันหลัง" }) end
function D.shade.step(s, dt)
	local r = parts(s.plr); local p = r.Position
	if not G.isNight(Lighting.ClockTime) and not s.free then return "lose", "ฟ้าสางแล้ว มาใหม่คืนหน้า" end
	local a, b = s.way[s.at], s.way[s.at + 1]
	if flat(p - b).Magnitude < 5 then s.at += 1; s.back = 0; if s.at >= #s.way then return "win" end; tell(s.plr, "info", s.id, { node = s.at, n = #s.way, text = ("โคมที่ %d จาก %d"):format(s.at, #s.way) }); return end
	local ab = flat(b - a); local t = math.clamp(flat(p - a):Dot(ab) / ab:Dot(ab), 0, 1); local off = flat(p - a - ab * t).Magnitude
	if off > 13 then return "lose", "ออกนอกทางโคม" end
	if os.clock() > s.calm then
		local to = flat(b - p); local look = flat(r.CFrame.LookVector)
		if to.Magnitude > 3 and look.Magnitude > 0.1 and look.Unit:Dot(to.Unit) < -0.35 then s.back += dt; if s.back > 0.25 then return "lose", "หันไปเห็นผีเข้าแล้ว" end else s.back = 0 end
	end
end
---------------- 5 พ่อเฒ่าหิน: จำแผ่นหิน ----------------
D.stone = { far = 60 }
local function lane() -- ทางสุ่มจากแถวหน้าไปแถวหลัง
	local way, i = {}, rng:NextInteger(1, 4); local j = 0; table.insert(way, { i, j }); local side = 0
	while j < 4 do
		if side < 2 and rng:NextNumber() < 0.55 then
			local d = way[#way - 1] and way[#way - 1][2] == j and (i - way[#way - 1][1]) or (rng:NextNumber() < 0.5 and 1 or -1)
			if i + d >= 0 and i + d <= 5 then i += d; side += 1 else j += 1; side = 0 end
		else j += 1; side = 0 end
		table.insert(way, { i, j })
	end
	return way
end
local function showLane(s) s.way, s.at, s.fell = lane(), 0, nil; s.ok = {}; for _, q in ipairs(s.way) do s.ok[q[1] .. "_" .. q[2]] = true end; s.open = os.clock() + 1 + #s.way * 0.45 + 0.8; put(s.plr, s.from); tell(s.plr, "path", s.id, { way = s.way, text = "จำลายที่สว่างไว้" }) end
function D.stone.begin(s) s.tries = 0; local p = starts.stone:GetPivot().Position; s.c = find("stone", "Tile_0_0").Position; s.from = CFrame.lookAt(V3(1072, p.Y + 2, -655 + 18), V3(1072, p.Y + 2, -655)); showLane(s) end
function D.stone.step(s)
	local r = parts(s.plr); local p = r.Position; local t = os.clock()
	if s.fell then if t > s.fell then showLane(s) end; return end
	local i, j = math.floor((p.X - s.c.X) / 6.24 + 0.5), math.floor((s.c.Z - p.Z) / 5.8 + 0.5)
	local on = i >= 0 and i <= 5 and j >= 0 and j <= 4 and p.Y > s.c.Y
	if t < s.open then if on then put(s.plr, s.from) end; return end
	if not s.told then s.told = true; tell(s.plr, "info", s.id, { text = "เดินตามลายที่จำไว้" }) end
	if on and not s.ok[i .. "_" .. j] and flat(p - s.c - V3(i * 6.24, 0, -j * 5.8)).Magnitude < 2.7 or p.Y < s.c.Y - 1 then
		s.tries += 1; s.told = nil; if s.tries >= 3 then return "lose", "เหยียบผิด 3 ครั้งแล้ว" end
		s.fell = t + 1.5; tell(s.plr, "drop", s.id, { i = i, j = j, text = ("แผ่นนี้ผิด เหลืออีก %d ครั้ง"):format(3 - s.tries) }); return
	end
	if on and s.ok[i .. "_" .. j] then for k, q in ipairs(s.way) do if q[1] == i and q[2] == j and k > s.at and k <= s.at + 2 then s.at = k; tell(s.plr, "step", s.id, { i = i, j = j }) end end end
	if p.Z < s.c.Z - 4.5 * 5.8 and p.Y > s.c.Y then if s.at >= #s.way - 1 then return "win" end; put(s.plr, s.from); P.notify(s.plr, "ต้องเดินผ่านแผ่นหินตามลาย", "bad") end
end
---------------- 6 พรานเหยี่ยว: ยิงเป้าบนสะพาน ----------------
D.hawk = { far = 45 }
local function nextTarget(s) s.i += 1; if s.i > X.list.hawk.shots then return s.hit >= X.list.hawk.need and "win" or "lose", ("ยิงโดน %d จาก 10 เป้า"):format(s.hit) end; s.t0 = now() + 0.4; s.shot = false; tell(s.plr, "target", s.id, { i = s.i, seed = s.seed, t0 = s.t0, c = s.c, hit = s.hit, text = ("เป้าที่ %d  โดนแล้ว %d"):format(s.i, s.hit) }) end
function D.hawk.begin(s) s.c = find("hawk", "Mark").Position + V3(0, 3, 0); s.i, s.hit, s.seed = 0, 0, rng:NextInteger(1, 900); put(s.plr, CFrame.lookAt(s.c + V3(0, 1, 0), s.c + V3(20, 1, 0))); s.ready = now() + 2.2 end
function D.hawk.step(s)
	local r = parts(s.plr)
	if flat(r.Position - s.c).Magnitude > 27 or r.Position.Y < s.c.Y - 8 then return "lose", "ออกจากสะพานแล้ว" end
	if s.i == 0 then if now() > s.ready then return nextTarget(s) end; return end
	if s.miss or now() > s.t0 + TM.TARGET_LIFE then s.miss = nil; return nextTarget(s) end
end
function T.shoot(plr, i, from, dir)
	local s = T.on[plr]; if not (s and s.id == "hawk" and i == s.i and not s.shot and now() > s.t0) or typeof(from) ~= "Vector3" or typeof(dir) ~= "Vector3" or from ~= from or dir ~= dir or dir.Magnitude < 0.1 then return end
	local r = parts(plr); if not r or (from - r.Position).Magnitude > 60 then return end
	s.shot, dir = true, dir.Unit; local best = 99
	for k = -3, 4 do local p = TM.target(s.seed, i, now() - k * 0.05, s.c); local t = (p - from):Dot(dir); if t > 0 then best = math.min(best, (from + dir * t - p).Magnitude) end end -- เผื่อเวลาส่งข้อมูล
	local ok = best < TM.TARGET_R + 0.6; if ok then s.hit += 1 end
	tell(plr, "shot", "hawk", { i = i, ok = ok }); task.delay(0.7, function() if T.on[plr] == s and s.i == i then s.miss = true end end)
end
---------------- 7 แม่ย่านาค: ดำเก็บมุก ----------------
D.naga = { far = 110 }
function D.naga.begin(s)
	local q = Map.pool; s.c, s.rx, s.rz = V3(q[1], 0, q[2]), q[3], q[4]; s.pearls, s.got, s.safe = {}, 0, 0
	local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { workspace.Terrain }; rp.IgnoreWater = true
	local a0 = rng:NextNumber(0, 6.28)
	for i = 1, 3 do
		local at; for k = 0, 11 do local a = a0 + i * 2.09 + k * 0.17; local p = s.c + V3(math.cos(a) * s.rx * 0.66, 0, math.sin(a) * s.rz * 0.66); local hit = workspace:Raycast(p + V3(0, -1, 0), V3(0, -24, 0), rp); if hit and hit.Position.Y < -7 then at = hit.Position; break end; at = at or p - V3(0, 9, 0) end
		s.pearls[i] = at + V3(0, 1.4, 0)
	end
	s.till = now() + X.list.naga.time; tell(s.plr, "pearls", s.id, { list = s.pearls, c = s.c, rx = s.rx, rz = s.rz, till = s.till, text = "มุก 0 จาก 3" })
end
function D.naga.step(s)
	local r, h = parts(s.plr); if now() > s.till then return "lose", "หมดลมหายใจ" end
	for i, p in pairs(s.pearls) do if (r.Position - p).Magnitude < 6.5 then s.pearls[i] = nil; s.got += 1; if s.got >= 3 then return "win" end; tell(s.plr, "pearl", s.id, { i = i, text = ("มุก %d จาก 3"):format(s.got) }) end end
	for k = 1, TM.CROCS do
		local p = TM.croc(k, now(), s.c, s.rx, s.rz)
		if (r.Position - p).Magnitude < 5.5 and os.clock() > s.safe then
			s.safe = os.clock() + 2; if bite(s.plr, h, 0.2, p) then return "lose", "จระเข้งับจนหมดแรง" end
			local d = flat(r.Position - p); tell(s.plr, "shove", s.id, { v = (d.Magnitude > 0.1 and d.Unit or V3(1, 0, 0)) * 42 + V3(0, 10, 0), text = "โดนจระเข้งับ" })
		end
	end
end
---------------- 8 ขุนอัสนี: อยู่ใต้ฟ้าผ่า ----------------
D.bolt = { far = 90 }
function D.bolt.begin(s) local a = find("bolt", "Arena"); s.c = a.Position + V3(0, a.Size.X / 2, 0); s.t0 = now() + 2; s.till = s.t0 + X.list.bolt.time; s.nxt, s.list = s.t0, {}; put(s.plr, CFrame.lookAt(s.c + V3(0, 3.5, 8), s.c + V3(0, 3.5, -10))); tell(s.plr, "info", s.id, { till = s.till, text = "หลบวงสีแดงให้รอด" }) end
function D.bolt.step(s)
	local r, h = parts(s.plr); local t = now(); local p = r.Position
	if t >= s.till then return "win" end
	if flat(p - s.c).Magnitude > 35 then return "lose", "ออกนอกลาน" end
	if t > s.nxt then
		local k = (t - s.t0) / X.list.bolt.time; s.nxt = t + 2.1 - k * 0.8; local list = {}
		for i = 1, 2 + math.floor(k * 3.4) do
			local a, d = rng:NextNumber(0, 6.283), i == 1 and rng:NextNumber(0, 2) or rng:NextNumber(5, 22); local q = flat(p - s.c) + V3(math.cos(a) * d, 0, math.sin(a) * d); if q.Magnitude > 30 then q = q.Unit * 30 end
			table.insert(list, s.c + q)
		end
		local when = t + 1.55 - k * 0.3; tell(s.plr, "strike", s.id, { list = list, at = when, r = 5.6 }); table.insert(s.list, { list = list, at = when })
	end
	for n = #s.list, 1, -1 do
		local w = s.list[n]
		if t >= w.at then
			table.remove(s.list, n); local hit = false
			for _, q in ipairs(w.list) do if flat(p - q).Magnitude < 5 then hit = q end end
			if hit and bite(s.plr, h, 0.25, hit) then return "lose", "โดนฟ้าผ่าจนยืนไม่ไหว" end
		end
	end
end

---------------- เริ่ม จบ ----------------
function T.stop(plr, win, why)
	local s = T.on[plr]; if not s then return end
	T.on[plr] = nil; plr:SetAttribute("Trial", nil)
	if s.foe then E.list[s.foe.model] = nil; s.foe.model:Destroy() end
	local a = X.list[s.id]; tell(plr, win and "win" or "lose", s.id, { text = win and "ผ่านด่าน" or why or "ยังไม่ผ่าน" })
	if not plr.Parent then return end
	if win then if not A.learn(plr, s.id) then P.notify(plr, "ผ่านด่าน" .. a.trial .. "อีกครั้ง เก่งมาก", "good") end
	elseif parts(plr) then local p = starts[s.id]:GetPivot(); task.delay(0.6, function() if not T.on[plr] and parts(plr) and s.id ~= "naga" then put(plr, CF(p.Position + s.off), false) end end) end
end
function T.start(plr, id)
	local a, r, h = X.list[id], parts(plr); local d = P.get(plr)
	if not (a and D[id] and r and d) or T.on[plr] or plr:GetAttribute("Dressing") or not starts[id] then return end
	if (r.Position - starts[id]:GetPivot().Position).Magnitude > 18 then return end
	local free = P.free(plr)
	if d.level < a.level and not free then P.notify(plr, a.teacher .. "รับศิษย์เลเวล " .. a.level .. " ขึ้นไป", "bad"); return end
	if a.night and not free and not G.isNight(Lighting.ClockTime) then P.notify(plr, "แม่เฒ่าเงามาเฉพาะตอนกลางคืน", "bad"); return end
	if M.riding[plr] then M.dismount(plr) end
	if h.SeatPart then h.Sit = false end
	local at = starts[id]:GetPivot().Position; local s = { plr = plr, id = id, free = free, off = flat(r.Position - at) * 0.8 + V3(0, 0.5, 0) }
	if s.off.Magnitude < 3 then s.off = V3(4, 0.5, 0) end
	h.Health = h.MaxHealth; T.on[plr] = s; plr:SetAttribute("Trial", id); tell(plr, "start", id)
	local c = id == "tiger" and V3(800, 0, -1990) or id == "fire" and find(id, "Goal").Position or id == "naga" and V3(Map.pool[1], 0, Map.pool[2]); if c then look(plr, flat(c - r.Position).Unit) end
	task.spawn(function()
		local ok, e = pcall(D[id].begin, s)
		if not ok then warn("rror trial " .. id .. " " .. tostring(e)); T.stop(plr, false, "ด่านมีปัญหา ลองใหม่อีกครั้ง"); return end
		local last = os.clock()
		while T.on[plr] == s do
			local dt = task.wait(0.08); if T.on[plr] ~= s then return end
			local root = parts(plr); if not root then T.stop(plr, false, "ล้มแล้ว ลองใหม่ได้"); return end
			if flat(root.Position - at).Magnitude > D[id].far then T.stop(plr, false, "ออกไกลจากด่านเกินไป"); return end
			if s.pause then if os.clock() > s.pause then s.pause = nil; round(s) end
			else
				local good, res, why = pcall(D[id].step, s, dt)
				if not good then warn("rror trial " .. id .. " " .. tostring(res)); T.stop(plr, false, "ด่านมีปัญหา ลองใหม่อีกครั้ง"); return end
				if res then T.stop(plr, res == "win", why); return end
			end
		end
	end)
	return true
end
function T.quit(plr) T.stop(plr, false, "เลิกแล้ว กลับมาลองใหม่ได้เสมอ") end

-- หมัดของครูดันผู้เล่นตกเสา และครูสู้กับศิษย์คนนั้นคนเดียว
local hurt = E.hurtPlayer
function E.hurtPlayer(plr, hum, n, e, far)
	if e and e.only and e.only ~= plr then return end
	local s = T.on[plr]
	if s and s.id == "fist" and e and e.shove then
		local h0 = hum.Health; if hum.Health - n < 6 then hum.Health = math.min(hum.MaxHealth, n + 8); h0 = hum.Health end
		hurt(plr, hum, n, e, far)
		if hum.Health < h0 then local r = parts(plr); if r then local d = flat(r.Position - e.root.Position); tell(plr, "shove", "fist", { v = (d.Magnitude > 0.1 and d.Unit or V3(0, 0, 1)) * 30 + V3(0, 14, 0) }) end end
		return
	end
	return hurt(plr, hum, n, e, far)
end
local damage = E.damage
function E.damage(plr, e, n, opt) if e.only and e.only ~= plr then return end; return damage(plr, e, n, opt) end

function T.begin(prompt)
	for _, m in ipairs(CS:GetTagged("Trial")) do place[m:GetAttribute("Trial")] = m end
	for _, m in ipairs(CS:GetTagged("TrialStart")) do
		local id = m:GetAttribute("Trial"); starts[id] = m; local a = X.list[id]
		prompt(m.PrimaryPart, "เริ่มด่าน", a.trial, 0.3, 11, function(plr) T.start(plr, id) end)
		G.idle[a.npc] = ("ข้าคือ%s ใครผ่านด่าน %s ของข้าได้ ข้าจะสอนท่า %s ให้\n\n%s\n%s\n(เลเวล %d ขึ้นไป เริ่มที่แท่นแสง ลองกี่ครั้งก็ได้)"):format(a.teacher, a.trial, a.name, a.rule, "ท่านี้: " .. a.about, a.level)
	end
	Players.PlayerRemoving:Connect(function(plr) T.stop(plr, false) end)
end
return T
