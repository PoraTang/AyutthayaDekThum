-- ทำให้ชาวเมืองมีชีวิต: แทนหุ่นก้อนในแมพด้วยตัวละครแบบเดียวกับผู้เล่น (สร้างเฉพาะคนที่อยู่ใกล้ ฝั่งเครื่องผู้เล่นเท่านั้น)
-- หน้าตาและท่าอยู่ใน Folk.lua
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local CS = game:GetService("CollectionService")
local Run = game:GetService("RunService")
local UIS = game:GetService("UserInputService")
local Lighting = game:GetService("Lighting")
local Shared = RS:WaitForChild("Shared")
local G = require(Shared:WaitForChild("GameData"))
local Map = require(Shared:WaitForChild("MapData"))
local Folk = require(script.Parent:WaitForChild("Folk"))
local P = require(script.Parent:WaitForChild("Poses"))
local Bodies = require(script.Parent:WaitForChild("Bodies"))
local me, cam = Players.LocalPlayer, workspace.CurrentCamera
local V3, CF, ANG, rad = Vector3.new, CFrame.new, CFrame.Angles, math.rad
local touch = UIS.TouchEnabled and not UIS.MouseEnabled
local NEAR, FAR = touch and 120 or 180, touch and 160 or 235
local WALKERS = touch and 4 or 9
local folder = Bodies.folder

local build = Bodies.build

---------------- ขยับ ----------------
local talk = {} -- NpcId ที่กำลังคุยอยู่ -> เวลา
RS:WaitForChild("Event").OnClientEvent:Connect(function(kind, d) if kind == "dialog" and type(d) == "table" and d.npc then talk[d.npc] = os.clock() end end)
local sparks
local function spark(p)
	if not sparks then
		sparks = Instance.new("Attachment"); sparks.Parent = workspace.Terrain
		local e = Instance.new("ParticleEmitter"); e.Texture, e.Rate, e.Lifetime, e.Speed, e.SpreadAngle, e.Acceleration = "rbxasset://textures/particles/sparkles_main.dds", 0, NumberRange.new(0.2, 0.5), NumberRange.new(5, 11), Vector2.new(70, 70), V3(0, -34, 0)
		e.Size, e.Color, e.LightEmission, e.Parent = NumberSequence.new(0.28, 0), ColorSequence.new(Color3.fromRGB(255, 190, 90)), 1, sparks
	end
	sparks.WorldPosition = p; sparks.ParticleEmitter:Emit(9)
end
local JOINTS = {}
for _, l in ipairs({ P.UPPER, P.LOWER }) do for _, n in ipairs(l) do table.insert(JOINTS, n) end end
local function angle(a) return (a + math.pi) % (2 * math.pi) - math.pi end
-- u = คน, dt, ที่ยืน, หันหน้า (เรเดียน), ความเร็วเดิน, ตำแหน่งผู้เล่น
local function animate(u, dt, pos, yaw, speed, eye, now)
	u.t = u.t + dt
	local spec = u.spec
	local flat = eye and V3(eye.X - pos.X, 0, eye.Z - pos.Z) or V3(0, 0, 999)
	local d = flat.Magnitude
	local talking = u.id and now - (talk[u.id] or -99) < 6 and d < 26
	local close = d < (spec.work and (talking and 26 or 8) or 15) and eye ~= nil
	-- ทักทายครั้งแรกที่เดินเข้ามา
	if d < 12 and not u.met then u.met = now; u.hi = now elseif d > 40 then u.met = nil end
	local hello = u.hi and now - u.hi < 2 and now - u.hi or nil
	-- หันตัว (คนนั่งหรือยืนยามหันแค่หัว)
	local want = close and not spec.still and speed < 0.1 and d > 1 and math.atan2(-flat.X, -flat.Z) or yaw
	if not u.yaw then u.yaw = want end
	local turn = angle(want - u.yaw); u.yaw = u.yaw + math.clamp(turn, -dt * 4, dt * 4)
	local cf = CF(pos.X, pos.Y - u.c.floor, pos.Z) * ANG(0, u.yaw, 0)
	if speed > 0 or math.abs(turn) > 0.002 or not u.placed or (u.at and (u.at - pos).Magnitude > 0.01) then u.root.CFrame = cf; u.placed, u.at = true, pos end
	local pose = Folk.poses[u.lantern and "staff" or spec.pose]
	local key = (spec.work and close and Folk.poses.stand or pose)(u.t, u.c, u.m)
	if spec.work and close and spec.rest then key = Folk.poses[spec.rest](u.t, u.c, u.m) elseif spec.work and close then key.right, key.r, key.b = nil, { 0.98, -0.86, -0.4 }, { 0, -40, 55 } end
	if u.lantern then key.r, key.b = { 0.86, -0.3, -0.72 }, { 0, 0, 0 } end
	if speed > 0.1 then u.step = u.step + dt * speed / (3.2 * u.c.leg / 1.72); key = Folk.walk(key, u.step, u.c)
	elseif math.abs(turn) > 0.25 then key = table.clone(key); local s = math.sin(u.t * 12); key.feet = { l = { -0.5, 0, 6, math.max(0, s) * 0.2 }, r = { 0.5, 0, -6, math.max(0, -s) * 0.2 } } end
	if hello and not key.hipAt then
		if spec.greet == "wai" then key = Folk.wai(key) else key.body = { key.body[1], key.body[2] + 20 * math.sin(math.min(1, hello / 1.4) * math.pi), 0 } end
	elseif talking and key.right and not spec.item then
		key.right = { 0.7, -0.5 + 0.09 * math.sin(u.t * 4.3), -0.72 + 0.08 * math.sin(u.t * 3.1) }
	end
	if key.hit then if not u.hit then u.hit = true; if d < 90 then spark((u.root.CFrame * CF(0.5, u.c.floor + 2.7, -2.6)).Position) end end else u.hit = nil end
	local out = P.solve(u.c, key, { grip = key.grip or 0.5, legs = true })
	-- หัวมองตามผู้เล่น
	local ly, lx = 0, 0
	if eye and d < 24 then ly = math.clamp(angle(math.atan2(-flat.X, -flat.Z) - u.yaw), -1.05, 1.05); if math.abs(angle(math.atan2(-flat.X, -flat.Z) - u.yaw)) > 1.9 then ly = 0 end; lx = math.clamp(math.atan2(eye.Y + 1.6 - (u.root.Position.Y + 1.6), math.max(d, 2)), -0.4, 0.5)
	else ly = math.sin(u.t * 0.37) * 0.28 end
	local k = 1 - math.exp(-dt * 5); u.lookY, u.lookX = u.lookY + (ly - u.lookY) * k, u.lookX + (lx - u.lookX) * k
	out.Neck = out.Neck * ANG(0, u.lookY, 0) * ANG(u.lookX, 0, 0)
	local q = 1 - math.exp(-dt * ((speed > 0.1 or spec.pose == "hammer") and 24 or 10))
	for _, n in ipairs(JOINTS) do
		local goal = out[n]
		if goal then local c = u.cur[n]; c = c and c:Lerp(goal, q) or goal; u.cur[n] = c; u.r.j[n].Transform = c end
	end
	for _, l in ipairs(u.loose) do
		if l.hand then l.b.CFrame = CF((l.hand.CFrame * (l.at or CFrame.identity)).Position) * u.root.CFrame.Rotation
		elseif not l.set then l.set = true; l.b.CFrame = CF(pos) * ANG(0, yaw, 0) end
	end
end

---------------- คนประจำที่ (ป้าย Folk ในแมพ) ----------------
local spots = {}
local function spot(model)
	if spots[model] then return end
	local s = { model = model, id = model:GetAttribute("NpcId"), spec = Folk.list[model:GetAttribute("Folk") or ""] }
	if s.spec then spots[model] = s end
end
local function hide(model, on) for _, p in ipairs(model:GetDescendants()) do if p:IsA("BasePart") then p.LocalTransparencyModifier = on and 1 or 0 end end end
CS:GetInstanceAddedSignal("Folk"):Connect(spot)
CS:GetInstanceRemovedSignal("Folk"):Connect(function(m) local s = spots[m]; spots[m] = nil; if s then s.gone = true; if s.u then s.u.m:Destroy(); s.u = nil end end end)
for _, m in ipairs(CS:GetTagged("Folk")) do spot(m) end

---------------- คนเดินถนน ----------------
local walkers, links = {}, {}
local nodes = Map.nodes
for i in ipairs(nodes) do links[i] = {} end
local function town(n) return n[1] > -540 and n[1] < 540 and n[2] > -1010 and n[2] < 760 end
for _, e in ipairs(Map.edges) do local a, b = e[1] + 1, e[2] + 1; if town(nodes[a]) and town(nodes[b]) then table.insert(links[a], b); table.insert(links[b], a) end end
local rp = RaycastParams.new(); rp.RespectCanCollide = true
local function ground(x, y, z)
	local skip = { folder }; for _, p in ipairs(Players:GetPlayers()) do if p.Character then table.insert(skip, p.Character) end end
	rp.FilterDescendantsInstances = skip
	local h = workspace:Raycast(V3(x, y, z), V3(0, -40, 0), rp)
	return h and h.Material ~= Enum.Material.Water and h.Position.Y or nil
end
local function lane(a, b, t) -- เดินชิดขวาของถนน
	local p, q = Vector2.new(nodes[a][1], nodes[a][2]), Vector2.new(nodes[b][1], nodes[b][2]); local d = q - p
	if d.Magnitude < 1 then return p, d end
	d = d.Unit; return p:Lerp(q, t) + Vector2.new(-d.Y, d.X) * 4.2, d
end
local making = false
local function newWalker(at)
	local pick = {}
	for a, l in ipairs(links) do for _, b in ipairs(l) do
		for t = 0.1, 0.9, 0.2 do local p = lane(a, b, t); local d = (p - Vector2.new(at.X, at.Z)).Magnitude; if d > 45 and d < NEAR * 0.85 then table.insert(pick, { a, b, t, p }) end end
	end end
	if #pick == 0 then return end
	local c = pick[math.random(#pick)]
	local y = ground(c[4].X, at.Y + 25, c[4].Y); if not y then return end
	for _, w in ipairs(walkers) do if (V3(c[4].X, y, c[4].Y) - w.pos).Magnitude < 14 then return end end
	local used = {}; for _, w in ipairs(walkers) do used[w.u.spec] = true end
	local spec; for _ = 1, 12 do spec = Folk.walkers[math.random(#Folk.walkers)]; if not used[spec] then break end end
	local night = G.isNight(Lighting.ClockTime)
	local u = build(spec, night); if not u then return end
	table.insert(walkers, { u = u, a = c[1], b = c[2], t = c[3], pos = V3(c[4].X, y, c[4].Y), speed = spec.speed or 5 + math.random() * 1.4, v = 0, wait = 0, ray = 0 })
end
local function walk(w, dt, eye, now)
	local len = (Vector2.new(nodes[w.a][1], nodes[w.a][2]) - Vector2.new(nodes[w.b][1], nodes[w.b][2])).Magnitude
	local p, d = lane(w.a, w.b, w.t)
	local to = eye and Vector2.new(eye.X - w.pos.X, eye.Z - w.pos.Z) or Vector2.new(999, 0)
	local stop = w.wait > now or to.Magnitude < 7 and to:Dot(d) > -1
	w.v = w.v + ((stop and 0 or w.speed) - w.v) * math.min(1, dt * 5); if w.v < 0.15 then w.v = 0 end
	w.t = w.t + w.v * dt / math.max(len, 1)
	if w.t >= 1 then
		local l, back = links[w.b], w.a
		local n = l[math.random(#l)]; if n == back and #l > 1 then for _, x in ipairs(l) do if x ~= back then n = x; if math.random() < 0.5 then break end end end end
		w.a, w.b, w.t = w.b, n, 0; if math.random() < 0.25 then w.wait = now + 2 + math.random() * 5 end
	end
	p, d = lane(w.a, w.b, w.t)
	-- ค่อย ๆ เบนเข้าเลนใหม่ตอนเลี้ยว
	local goal = V3(p.X, w.pos.Y, p.Y); local go = goal - w.pos; local far = go.Magnitude
	if far > 0.01 then w.pos = w.pos + go * math.min(1, (w.v * 1.5 * dt) / far) end
	w.ray = w.ray - dt
	if w.ray <= 0 then w.ray = 0.12; w.y = ground(w.pos.X, w.pos.Y + 5, w.pos.Z); if not w.y then w.lost = (w.lost or 0) + 1 else w.lost = 0 end end
	if w.y then w.pos = V3(w.pos.X, w.pos.Y + (w.y - w.pos.Y) * math.min(1, dt * 10), w.pos.Z) end
	local dir = far > 0.6 and go or V3(d.X, 0, d.Y)
	if w.v > 0 or not w.yaw then w.yaw = math.atan2(-dir.X, -dir.Z) end
	animate(w.u, dt, w.pos, w.yaw, w.v, eye, now)
end

---------------- วนทำงาน ----------------
local function eyeOf() local c = me.Character; local r = c and c:FindFirstChild("HumanoidRootPart"); return r and r.Position end
task.spawn(function()
	while true do
		task.wait(0.15)
		local c = cam.CFrame.Position
		-- สร้างคนที่ใกล้ที่สุดทีละคน ไม่ให้เกมสะดุด
		local best, bd = nil, NEAR
		for m, s in pairs(spots) do
			local t = m.PrimaryPart
			if t then
				local d = (t.Position - c).Magnitude
				if s.u and d > FAR then s.u.m:Destroy(); s.u = nil; hide(m, false) elseif not s.u and d < bd then best, bd = s, d end
			end
		end
		if best then
			local ok, u = pcall(build, best.spec)
			if ok and u then
				local t = best.model.PrimaryPart
				if best.gone or not t then u.m:Destroy() else u.id = best.id; best.home = t.CFrame * CF(0, -3, 0); best.u = u; hide(best.model, true) end
			else if not ok then warn("สร้างชาวเมืองไม่สำเร็จ: " .. tostring(u)) end; task.wait(2) end
		else
			local want = me:GetAttribute("Dressing") and 0 or G.isNight(Lighting.ClockTime) and math.floor(WALKERS / 2) or WALKERS
			for i = #walkers, 1, -1 do local w = walkers[i]; if (w.pos - c).Magnitude > FAR or (w.lost or 0) > 8 or i > want and (w.pos - c).Magnitude > 60 then w.u.m:Destroy(); table.remove(walkers, i) end end
			local e = eyeOf()
			if #walkers < want and e then local ok, err = pcall(newWalker, e); if not ok then warn("สร้างคนเดินถนนไม่สำเร็จ: " .. tostring(err)); task.wait(3) end end
		end
	end
end)
local bad = {}
local function safe(key, f, ...) local ok, err = pcall(f, ...); if not ok and not bad[key] then bad[key] = true; warn("ชาวเมือง: " .. tostring(err)) end end
Run.PreSimulation:Connect(function(dt)
	dt = math.min(dt, 0.05)
	local now, eye, c = os.clock(), eyeOf(), cam.CFrame
	-- ไกลหรืออยู่นอกจอ ขยับห่างขึ้นเพื่อประหยัดเครื่อง
	local function due(u, pos)
		u.late = u.late + dt
		local v = pos - c.Position; local d = v.Magnitude
		local need = (d > 25 and v.Unit:Dot(c.LookVector) < 0.35) and 0.4 or d > 110 and 0.1 or d > 60 and 0.045 or 0
		if u.late < need then return end
		local l = u.late; u.late = 0; return l
	end
	for m, s in pairs(spots) do
		if s.u then local l = due(s.u, s.home.Position); if l then local _, y = s.home:ToOrientation(); safe(m, animate, s.u, l, s.home.Position, y, 0, eye, now) end end
	end
	for _, w in ipairs(walkers) do local l = due(w.u, w.pos); if l then safe(w.u.spec, walk, w, math.min(l, 0.4), eye, now) end end
end)
