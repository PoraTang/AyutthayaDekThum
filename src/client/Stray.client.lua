-- ม้าที่โจรทิ้งไว้ (เควส first_horse) เห็นเฉพาะเจ้าของงาน: ยืนเล็มหญ้า หันมองคน วิ่งหนีเมื่อมีคนวิ่งเข้าใส่ ทิ้งรอยกีบไว้ให้ตาม
-- จุดที่ม้าอยู่ (HorseSpot) ความไว้ใจ (HorseTrust) และเหนื่อยไม่หนีแล้ว (HorseCalm) มาจาก WildHorse.lua
local RS, Run = game:GetService("ReplicatedStorage"), game:GetService("RunService")
local me = game:GetService("Players").LocalPlayer
local Shared = RS:WaitForChild("Shared")
local Rig, Map = require(Shared:WaitForChild("HorseRig")), require(Shared:WaitForChild("MapData"))
local Horse = require(script.Parent:WaitForChild("HorseAnim"))
local Request = RS:WaitForChild("Request")
local V3, CF = Vector3.new, CFrame.new
local NEAR, FAST, SEE = 40, 20, 420 -- ใกล้แค่ไหนจึงตกใจ, เร็วกว่านี้คือวิ่ง (เดิน 16), ไกลกว่านี้ไม่ต้องวาด
local TOP, FEED = 36, 3
local GATE = V3(Map.sita.out[1], 0, Map.sita.out[2])
local h -- ม้าตัวที่วาดอยู่
local prints, trail = {}, {}
local function flat(v) return V3(v.X, 0, v.Z) end
local ray = RaycastParams.new(); ray.FilterType, ray.IgnoreWater, ray.FilterDescendantsInstances = Enum.RaycastFilterType.Include, true, { workspace.Terrain }
local function ground(p) local r = workspace:Raycast(V3(p.X, 120, p.Z), V3(0, -240, 0), ray); return r and r.Position.Y, r and r.Normal end

---------------- รอยกีบ ----------------
local function wipe() for _, p in ipairs(prints) do p:Destroy() end; prints, trail = {}, {} end
-- goal = จุดที่ม้ากำลังวิ่งไป รอยจะโผล่ตามหลังม้า ไม่ใช่ข้างหน้า
local function mark(a, b, goal)
	local d = b - a; local n = math.floor(d.Magnitude / 5.5); if n < 2 then return end
	local u = d.Unit; local s = V3(-u.Z, 0, u.X)
	for i = 1, n - 1 do table.insert(trail, { p = a + u * i * 5.5 + s * (4 * math.sin(i / n * 6.28) + (i % 2 == 0 and 0.7 or -0.7)), u = u, goal = goal }) end
	while #trail > 90 do local t = table.remove(trail, 1); if t.part then t.part:Destroy(); local k = table.find(prints, t.part); if k then table.remove(prints, k) end end end
end
-- วางเฉพาะรอยที่พื้นตรงนั้นโหลดแล้ว
local function stamp(from)
	for _, t in ipairs(trail) do
		local ahead = t.goal and h and t.goal == h.to and (t.p - h.to).Magnitude < (h.p - h.to).Magnitude
		if not t.part and not ahead and (t.p - from).Magnitude < 140 then
			local y, n = ground(t.p)
			if y then
				local p = Instance.new("Part"); p.Shape, p.Size, p.Color, p.Material = Enum.PartType.Cylinder, V3(0.2, 1.2, 0.95), Color3.fromRGB(66, 46, 30), Enum.Material.Ground
				p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false, false
				local at = V3(t.p.X, y + 0.03, t.p.Z); p.CFrame = CFrame.lookAt(at, at + t.u:Cross(n):Cross(n) * -1, n) * CFrame.Angles(0, 0, math.pi / 2); p.Parent = workspace; t.part = p; table.insert(prints, p)
			end
		end
	end
end

---------------- ตัวม้า ----------------
local function hearts(n) return string.rep("♥", n) .. string.rep("♡", FEED - n) end
local function drop() if h then h.m:Destroy(); h.core:Destroy(); h = nil end end
local function build(spot)
	local src = RS:WaitForChild("Assets"):WaitForChild("HorseMount", 20); if not src then return end
	local m = src:Clone(); local body = m.PrimaryPart; m.Name = "StrayHorse"
	local core = Instance.new("Part"); core.Name, core.Size, core.Transparency, core.Anchored, core.CanCollide, core.CanTouch, core.CanQuery, core.CastShadow = "StrayCore", V3(0.2, 0.2, 0.2), 1, true, false, false, false, false
	for _, p in ipairs(m:GetDescendants()) do
		if p:IsA("BasePart") then
			p.CanCollide, p.CanTouch, p.CanQuery, p.Massless, p.Anchored = false, false, false, true, false
			if p ~= body and not Rig.join(m, body, p) then local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = body, p, body.CFrame:ToObjectSpace(p.CFrame), body end
		end
	end
	local rest = CF(body.Position); local j = Instance.new("Motor6D"); j.Name, j.Part0, j.Part1, j.Parent = "MountRoot", core, body, body
	local pr = Instance.new("ProximityPrompt"); pr.ActionText, pr.ObjectText, pr.HoldDuration, pr.MaxActivationDistance, pr.RequiresLineOfSight, pr.Enabled = "ป้อนหญ้า", "ม้าที่โจรทิ้งไว้", 1, 13, false, false; pr.Parent = core
	local tag = Instance.new("BillboardGui"); tag.Size, tag.StudsOffsetWorldSpace, tag.MaxDistance, tag.AlwaysOnTop = UDim2.fromOffset(150, 34), V3(0, 6.5, 0), 90, true
	local t = Instance.new("TextLabel"); t.Size, t.BackgroundTransparency, t.TextColor3, t.TextStrokeTransparency, t.TextSize, t.Text = UDim2.fromScale(1, 1), 1, Color3.fromRGB(255, 122, 122), 0.3, 26, hearts(0); t.Parent = tag; tag.Parent = core
	local dust = Instance.new("ParticleEmitter"); dust.Rate, dust.Lifetime, dust.Speed, dust.SpreadAngle, dust.Color = 0, NumberRange.new(0.5, 0.9), NumberRange.new(3, 6), Vector2.new(180, 60), ColorSequence.new(Color3.fromRGB(196, 170, 120))
	dust.Size, dust.Transparency = NumberSequence.new(1, 3), NumberSequence.new(0.5, 1); dust.Parent = core
	h = { m = m, body = body, core = core, rest = rest, prompt = pr, label = t, dust = dust, p = flat(spot), to = flat(spot), dir = math.random() * 6.28, v = 0, y = 0 }
	pr.Triggered:Connect(function() Request:FireServer("stray", "feed") end)
	core.Parent = workspace; m.Parent = workspace
end
local function turn(a, b, k) local d = (b - a + math.pi) % (2 * math.pi) - math.pi; return a + d * math.min(1, k) end

local function moved()
	local s = me:GetAttribute("HorseSpot")
	if not s then drop(); wipe(); return end
	if not h then wipe(); build(s); mark(GATE, flat(s)) else local to = flat(s); mark(h.to, to, to); h.to = to end
end
me:GetAttributeChangedSignal("HorseSpot"):Connect(moved)
me:GetAttributeChangedSignal("HorseTrust"):Connect(function() if h then h.label.Text = hearts(math.clamp(me:GetAttribute("HorseTrust") or 0, 0, FEED)); h.nod = 1 end end)
moved()

local rush, tick, sent = 0, 0, 0
Run.Heartbeat:Connect(function(dt)
	if not h then return end
	local c = me.Character; local r = c and c:FindFirstChild("HumanoidRootPart"); if not r then return end
	local from = flat(r.Position); tick = tick + dt; if tick > 0.4 then tick = 0; stamp(from) end
	local gap = (from - h.p).Magnitude
	-- เดินไปจุดใหม่: เร่งแล้วค่อยผ่อนก่อนถึง
	local way = h.to - h.p; local left = way.Magnitude
	h.v = left > 0.5 and math.min(TOP, h.v + 40 * dt, 4 + left * 1.6) or 0
	if left > 0.5 then h.p = h.p + way.Unit * math.min(left, h.v * dt); h.dir = turn(h.dir, math.atan2(-way.X, -way.Z), dt * 7)
	elseif gap < 46 then local d = from - h.p; h.dir = turn(h.dir, math.atan2(-d.X, -d.Z) + 0.6, dt * 1.6) end -- เหลียวมองคนที่เดินเข้ามา
	h.dust.Rate = h.v > 14 and 26 or 0
	local still = left < 0.5; h.prompt.Enabled = still and not c:GetAttribute("Mount")
	local y = gap < SEE and ground(h.p); if not y then h.core.CFrame = CF(h.p.X, 900, h.p.Z); return end
	h.y = h.seen and h.y + (y - h.y) * math.min(1, dt * 12) or y; h.seen = true
	h.nod = math.max(0, (h.nod or 0) - dt); local eat = still and gap > 46 and 0.02 or 0
	h.core.CFrame = CF(h.p.X, h.y, h.p.Z) * CFrame.Angles(0, h.dir, 0) * CFrame.Angles(-eat - 0.06 * math.sin(h.nod * 12.6), 0, 0) * h.rest
	Horse.film(h.m, h.body, h.v, dt)
	-- วิ่ง กลิ้ง หรือขี่สัตว์เข้ามาใกล้ = ตกใจ
	local loud = still and not me:GetAttribute("HorseCalm") and gap < NEAR and (c:GetAttribute("Mount") or flat(r.AssemblyLinearVelocity).Magnitude > FAST)
	rush = loud and rush + dt or 0
	if rush > 0.3 and os.clock() - sent > 1.2 then sent = os.clock(); rush = 0; Request:FireServer("stray", "scare") end
end)
