-- ต้นไม้ละเอียดเฉพาะต้นที่อยู่ใกล้กล้อง
-- ในแมพมีลำต้นกับพุ่มใหญ่ครบทุกต้นอยู่แล้ว (สร้างจาก tools/trees.py) ไฟล์นี้เติมใบ ดอก ผล กิ่งเล็ก แล้วเก็บออกเมื่อเดินห่าง เกมจะได้ไม่หนัก
local RS = game:GetService("ReplicatedStorage")
local UIS = game:GetService("UserInputService")
local Run = game:GetService("RunService")
local DATA = require(RS:WaitForChild("Shared"):WaitForChild("TreeData"))
local TEMPLATES = RS:WaitForChild("Assets"):WaitForChild("Trees")
local CS = game:GetService("CollectionService")
local cam = workspace.CurrentCamera
local C = Color3.fromRGB

-- ปรับได้: ระยะที่เริ่มเห็นรายละเอียด และจำนวนต้นมากที่สุดพร้อมกัน
local touch = UIS.TouchEnabled and not UIS.MouseEnabled
local RANGE = touch and 100 or 220
local MOST = touch and 9 or 20
local LEAST = touch and 3 or 8

local box = Instance.new("Folder"); box.Name = "TreeDetail"; box.Parent = workspace
local petals = Instance.new("Folder"); petals.Name = "Petals"; petals.Parent = workspace
local shapes, spare, up, count = {}, {}, {}, 0
local limit = MOST

local function shape(kind)
	local s = shapes[kind]
	if s then return s end
	s = { from = TEMPLATES:WaitForChild(kind), parts = {} }
	for i, p in ipairs(s.from:GetChildren()) do s.parts[i] = { p.CFrame, p.Size, p.Color, p.Name == "Leaf" } end
	shapes[kind] = s
	return s
end
local function show(i)
	local d = DATA[i]
	local kind, size, tint = d[1], d[6], d[7]
	local s, pool = shape(kind), spare[kind]
	local f = pool and table.remove(pool) or s.from:Clone()
	local root = CFrame.new(d[2], d[3], d[4]) * CFrame.Angles(0, math.rad(d[5]), 0)
	for k, p in ipairs(f:GetChildren()) do
		local t = s.parts[k]
		p.Size = t[2] * size
		p.CFrame = root * (t[1].Rotation + t[1].Position * size)
		if t[4] then local c = t[3]; p.Color = Color3.new(math.min(c.R * tint, 1), math.min(c.G * tint, 1), math.min(c.B * tint, 1)) end
	end
	f.Parent = box
	up[i] = f; count += 1
end
local function hide(i)
	local f, kind = up[i], DATA[i][1]
	up[i] = nil; count -= 1
	f.Parent = nil
	local pool = spare[kind] or {}; spare[kind] = pool
	if #pool < 3 then table.insert(pool, f) else f:Destroy() end
end

---------------- ลมและกลีบร่วง ----------------
-- ต้นที่ใกล้กล้องที่สุดไม่กี่ต้นเท่านั้นที่ไหว (ทั้งพุ่มในแมพและใบที่เติมเข้ามา) ลำต้นอยู่นิ่ง
local SWAY = touch and 2 or 6       -- จำนวนต้นที่ไหวพร้อมกัน
local SWAY_RANGE = touch and 60 or 110
local FALL = { golden = { C(255, 209, 46), 7 }, flame = { C(240, 86, 30), 6 }, sakura = { C(247, 192, 212), 9 }, frangipani = { C(255, 246, 228), 4 }, bodhi = { C(150, 176, 78), 4 }, mango = { C(132, 150, 60), 2 }, banyan = { C(122, 150, 62), 3 } }
local WIND = Vector3.new(0.86, 0, 0.5)
local blow, models = {}, {}
local function noted(m) local id = m:GetAttribute("Id"); if id then models[id] = m end end
CS:GetInstanceAddedSignal("Tree"):Connect(noted)
for _, m in ipairs(CS:GetTagged("Tree")) do noted(m) end
local function start(i)
	local d, m = DATA[i], models[i]
	if not (m and m.Parent and up[i]) then return end
	local b = { parts = {}, base = {}, amp = {}, ph = {}, petals = {} }
	local function take(p)
		if p.Name == "Leaf" and p.Position.Y > d[3] + 1.5 then
			local n, q = #b.parts + 1, p.Position
			b.parts[n], b.base[n], b.amp[n], b.ph[n] = p, p.CFrame, math.clamp((q.Y - d[3]) / 16, 0.15, 1.4) * 0.34, q.X * 0.13 + q.Z * 0.11 + q.Y * 0.05
		end
	end
	for _, p in ipairs(m:GetChildren()) do take(p) end
	for _, p in ipairs(up[i]:GetChildren()) do take(p) end
	local f = FALL[d[1]:sub(1, -2)]
	if f and #b.parts > 0 then
		for k = 1, touch and math.ceil(f[2] / 2) or f[2] do
			local p = Instance.new("Part")
			p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false, false
			p.Size, p.Color, p.Material, p.Name = Vector3.new(0.5, 0.06, 0.32), f[1], Enum.Material.SmoothPlastic, "Petal"
			local mesh = Instance.new("SpecialMesh"); mesh.MeshType = Enum.MeshType.Sphere; mesh.Parent = p
			p.Parent = petals
			b.petals[k] = { p = p, t = k / f[2] * 7 }
		end
	end
	blow[i] = b
end
local function stop(i)
	local b = blow[i]
	if not b then return end
	blow[i] = nil
	for k, p in ipairs(b.parts) do p.CFrame = b.base[k] end -- คืนที่เดิม
	for _, q in ipairs(b.petals) do q.p:Destroy() end
end
local outP, outC, clock = {}, {}, 0
Run.PreRender:Connect(function(dt)
	clock += math.min(dt, 0.1)
	table.clear(outP); table.clear(outC)
	local gust = 0.45 + 0.55 * math.clamp(math.noise(clock * 0.16, 3.7) + 0.5, 0, 1) -- ลมมาเป็นระลอก
	local n = 0
	for i, b in pairs(blow) do
		local base, amp, ph = b.base, b.amp, b.ph
		for k, p in ipairs(b.parts) do
			local a = clock * 1.5 - ph[k]
			local s = (0.45 + math.sin(a) + 0.35 * math.sin(a * 2.3 + ph[k] * 5)) * amp[k] * gust
			n += 1; outP[n], outC[n] = p, base[k] + Vector3.new(WIND.X * s, math.cos(a * 1.4) * amp[k] * 0.18, WIND.Z * s)
		end
		for _, q in ipairs(b.petals) do
			q.t += dt / 7
			if q.t >= 1 or not q.from then -- เริ่มใบใหม่จากพุ่มใบสุ่ม
				q.t = q.from and 0 or q.t % 1
				q.from = base[math.random(#base)].Position; q.turn = math.random() * 6; q.down = q.from.Y - DATA[i][3] - 0.1
			end
			local u = math.min(q.t * 1.25, 1) -- ช่วงท้ายนอนบนพื้น
			local a = u * 9 + q.turn
			n += 1; outP[n] = q.p
			outC[n] = CFrame.new(q.from + WIND * (u * 5 * gust + math.sin(a) * 0.9 * (1 - u)) - Vector3.new(0, q.down * u, 0)) * CFrame.Angles(math.sin(a) * 1.1 * (1 - u), q.turn + u * 5, math.cos(a * 1.3) * (1 - u))
		end
	end
	if n > 0 then workspace:BulkMoveTo(outP, outC, Enum.BulkMoveMode.FireCFrameChanged) end
end)

-- เครื่องช้าลงให้ลดจำนวนต้นละเอียดเอง ลื่นดีแล้วค่อยเพิ่มกลับ
local focused, slow = true, 1 / 60
UIS.WindowFocused:Connect(function() focused = true end)
UIS.WindowFocusReleased:Connect(function() focused = false end)
Run.RenderStepped:Connect(function(dt) slow += (math.min(dt, 0.2) - slow) * 0.03 end)
task.spawn(function()
	while task.wait(2) do
		if focused then
			if slow > 1 / 34 then limit = math.max(LEAST, limit - 4) elseif slow < 1 / 50 then limit = math.min(MOST, limit + 1) end
		end
		box:SetAttribute("Limit", limit)
	end
end)

while true do
	local at = cam.CFrame.Position
	local near = {}
	for i, d in ipairs(DATA) do
		local x, y, z = d[2] - at.X, d[3] - at.Y, d[4] - at.Z
		local q = x * x + z * z + y * y * 0.5
		if q < RANGE * RANGE then
			table.insert(near, { i, up[i] and q * 0.8 or q }) -- ต้นที่ขึ้นอยู่แล้วได้เปรียบนิดหน่อย จะได้ไม่กะพริบ
		end
	end
	table.sort(near, function(a, b) return a[2] < b[2] end)
	local want = {}
	for k = 1, math.min(limit, #near) do want[near[k][1]] = true end
	local windy, room = {}, limit < MOST * 0.6 and 1 or SWAY -- เครื่องช้าให้ไหวแค่ต้นเดียว
	for k = 1, math.min(room, #near) do if near[k][2] < SWAY_RANGE * SWAY_RANGE then windy[near[k][1]] = true end end
	for i in pairs(blow) do if not (windy[i] and want[i]) then stop(i) end end
	for i in pairs(up) do if not want[i] then hide(i) end end
	for k = 1, math.min(limit, #near) do -- ทีละต้นต่อเฟรม ไม่ให้สะดุด
		local i = near[k][1]
		if not up[i] then show(i); Run.Heartbeat:Wait() end
	end
	for i in pairs(windy) do if up[i] and not blow[i] then start(i) end end
	box:SetAttribute("Trees", count)
	task.wait(0.4)
end
