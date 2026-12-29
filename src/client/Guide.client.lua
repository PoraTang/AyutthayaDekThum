-- นำทางเควส: ลูกศรทองบนถนน ลำแสงที่จุดหมาย และป้ายบอกระยะบนจอ
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local Lighting = game:GetService("Lighting")
local Shared = RS:WaitForChild("Shared")
local G = require(Shared:WaitForChild("GameData"))
local Daily = require(Shared:WaitForChild("Daily"))
local Nav = require(Shared:WaitForChild("Nav"))
local QG = require(Shared:WaitForChild("QuestGuide"))
local U = require(script.Parent:WaitForChild("UI"))
local T = require(script.Parent:WaitForChild("Track"))
local me = Players.LocalPlayer
local GOLD, GREEN = Color3.fromRGB(255, 158, 40), Color3.fromRGB(110, 220, 80)
local STEP, COUNT = 11, 14

local folder = Instance.new("Folder"); folder.Name = "QuestGuide"; folder.Parent = workspace
local function part(size, shape)
	local p = Instance.new("Part")
	p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false, false
	p.Material, p.Color, p.Size, p.Transparency = Enum.Material.Neon, GOLD, size, 1
	if shape then p.Shape = shape end
	p.Parent = folder
	return p
end
local marks = {}
for i = 1, COUNT do marks[i] = { part(Vector3.new(0.5, 0.12, 2.4)), part(Vector3.new(0.5, 0.12, 2.4)) } end
local beam, ring = part(Vector3.new(220, 1.7, 1.7), Enum.PartType.Cylinder), part(Vector3.new(11, 0.05, 11))
-- วงแหวนบาง ๆ ที่พื้น (เส้นขอบล้วน ไม่ทึบทับเท้าคน)
local ringGui = U.new("SurfaceGui", { Name = "Ring", Face = Enum.NormalId.Top, SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud, PixelsPerStud = 40, LightInfluence = 0, Brightness = 1.6 }, ring)
local hoop = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(0.8, 0.8), BackgroundColor3 = GOLD, BackgroundTransparency = 0.9 }, ringGui)
U.new("UICorner", { CornerRadius = UDim.new(1, 0) }, hoop)
local hoopLine = U.new("UIStroke", { Thickness = 11, Color = GOLD }, hoop)
local glow = Instance.new("PointLight"); glow.Color, glow.Range, glow.Brightness, glow.Enabled = GOLD, 22, 1.4, false; glow.Parent = ring

-- ป้ายบนจอ เกาะขอบจอเมื่อจุดหมายอยู่นอกสายตา
local gui = U.new("ScreenGui", { Name = "Guide", ResetOnSpawn = false, DisplayOrder = 0 }, me:WaitForChild("PlayerGui"))
local tag = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(150, 58), BackgroundTransparency = 1, Visible = false }, gui)
local gem = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(0.5, 0, 0, 12), Size = UDim2.fromOffset(16, 16), Rotation = 45, BackgroundColor3 = GOLD }, tag)
U.new("UIStroke", { Color = U.bg, Thickness = 2 }, gem)
local tagText = U.label({ Position = UDim2.fromOffset(0, 26), Size = UDim2.new(1, 0, 0, 32), TextXAlignment = Enum.TextXAlignment.Center, TextYAlignment = Enum.TextYAlignment.Top, FontFace = U.font, TextSize = 14, TextStrokeTransparency = 0.2, Text = "" }, tag)

local params = RaycastParams.new(); params.FilterType = Enum.RaycastFilterType.Exclude
local function ground(x, z, y)
	local hit = workspace:Raycast(Vector3.new(x, y + 9, z), Vector3.new(0, -45, 0), params)
	return hit and hit.Position.Y or y
end
local function hide()
	for _, m in ipairs(marks) do m[1].Transparency, m[2].Transparency = 1, 1 end
	beam.Transparency, ringGui.Enabled, glow.Enabled, tag.Visible = 1, false, false, false
end
local function isEmpty(kind, index)
	local map = workspace:FindFirstChild("Map")
	local f = map and map:FindFirstChild(kind == "herb" and "Herbs" or "Ores")
	local m = f and f:FindFirstChild((kind == "herb" and "Herb_" or "Ore_") .. index)
	return m ~= nil and m:GetAttribute("Empty") == true
end
-- ใกล้ค่ายแล้ว ชี้ไปที่ศัตรูตัวที่ใกล้ที่สุดแทนกลางค่าย
local function nearestEnemy(want, from)
	local best, bd = nil, 170
	local f = workspace:FindFirstChild("Enemies")
	for _, m in ipairs(f and f:GetChildren() or {}) do
		local kind, r, h = m:GetAttribute("Enemy"), m:FindFirstChild("HumanoidRootPart"), m:FindFirstChildOfClass("Humanoid")
		if r and h and h.Health > 0 and (kind == want or want == "raid" and m:GetAttribute("Raid") or (want == "ghost" and G.enemies[kind] and G.enemies[kind].ghost and not G.enemies[kind].boss)) then
			local d = (r.Position - from).Magnitude
			if d < bd then best, bd = r.Position, d end
		end
	end
	return best
end
local function findTarget(from)
	local s = T.state
	if not (T.id and s) then return end
	if T.id == "find" then
		local best, bd
		for id, mark in pairs(s.markers) do
			local n = QG.npc[id]
			local d = n and (n.pos - from).Magnitude
			if mark == "!" and d and (not bd or d < bd) then best, bd = id, d end
		end
		if not best then return end
		local n = QG.npc[best]
		return { pos = n.pos, text = "รับเควสจาก" .. n.name, place = QG.place(n.pos), npc = best }
	end
	local q, have = Daily.find(T.id, s)
	if have == nil then return end
	local t = QG.target(q, have, s.items, from, G.isNight(Lighting.ClockTime), isEmpty)
	if t.enemy then t.pos = nearestEnemy(t.enemy, from) or t.pos end
	t.ready = not q.daily and QG.isReady(q, have, s.items)
	return t
end

local function rootPart() local c = me.Character; return c and c:FindFirstChild("HumanoidRootPart") end
local function refresh()
	local r = rootPart()
	local t = r and not me:GetAttribute("WarGate") and findTarget(r.Position)
	T.target = t
	if not t then T.route = nil; return end
	local a, b = r.Position, t.pos
	T.route, T.distance = Nav.route(Vector2.new(a.X, a.Z), Vector2.new(b.X, b.Z))
end
T.changed:Connect(refresh)
task.spawn(function()
	while true do
		local ex = { folder, workspace:FindFirstChild("Enemies") }
		for _, p in ipairs(Players:GetPlayers()) do if p.Character then table.insert(ex, p.Character) end end
		params.FilterDescendantsInstances = ex
		refresh()
		task.wait(0.7)
	end
end)

-- จุดบนเส้นทางที่ห่างจากต้นทาง d พร้อมทิศ
local function along(route, d)
	for i = 2, #route do
		local seg = route[i] - route[i - 1]
		local l = seg.Magnitude
		if l > 0.01 then
			if d <= l then return route[i - 1] + seg * (d / l), seg / l end
			d = d - l
		end
	end
end
local beamY, beamKey = 0, nil
Run.RenderStepped:Connect(function()
	local r, t, route = rootPart(), T.target, T.route
	if not (r and t and route) then hide(); return end
	local now = os.clock()
	local color = t.ready and GREEN or GOLD
	local pos = r.Position
	local gap = Vector3.new(t.pos.X - pos.X, 0, t.pos.Z - pos.Z).Magnitude
	-- ลูกศรวิ่งไปข้างหน้าตามถนน
	local y = pos.Y - 3
	local mounted = me.Character:GetAttribute("Mount")
	if mounted then y = y - G.mounts[mounted].lift end
	y = ground(pos.X, pos.Z, y)
	local phase = (now * 9) % STEP
	for i, m in ipairs(marks) do
		local d = 5 + (i - 1) * STEP + phase
		local p, dir = along(route, d)
		if p and gap > 14 then
			y = ground(p.X, p.Y, y)
			local cf = CFrame.lookAt(Vector3.new(p.X, y + 0.25, p.Y), Vector3.new(p.X + dir.X, y + 0.25, p.Y + dir.Y))
			m[1].CFrame = cf * CFrame.new(-0.75, 0, 0) * CFrame.Angles(0, math.rad(-42), 0)
			m[2].CFrame = cf * CFrame.new(0.75, 0, 0) * CFrame.Angles(0, math.rad(42), 0)
			local far = d / (COUNT * STEP)
			local alpha = math.clamp(0.1 + far * 0.85, 0, 1)
			if d < 12 then alpha = math.max(alpha, 1 - (d - 5) / 7) end
			m[1].Transparency, m[2].Transparency, m[1].Color, m[2].Color = alpha, alpha, color, color
		else m[1].Transparency, m[2].Transparency = 1, 1 end
	end
	-- ลำแสงและวงแหวนที่จุดหมาย
	local key = math.floor(t.pos.X) .. "," .. math.floor(t.pos.Z)
	if t.npc then beamY = t.pos.Y elseif gap < 500 then beamY = ground(t.pos.X, t.pos.Z, t.pos.Y + 2) elseif key ~= beamKey then beamY = t.pos.Y end
	beamKey = key
	local pulse = 0.5 + 0.5 * math.sin(now * 3)
	beam.CFrame = CFrame.new(t.pos.X, beamY + 110, t.pos.Z) * CFrame.Angles(0, 0, math.pi / 2)
	-- จางหายเมื่อเข้าใกล้ จะได้ไม่บังหน้าจอ
	beam.Color, beam.Transparency = color, math.max(0.78 + pulse * 0.1, 1 - math.clamp((gap - 20) / 30, 0, 1))
	ring.CFrame = CFrame.new(t.pos.X, beamY + 0.15, t.pos.Z)
	local wide = 0.64 + pulse * 0.2
	ringGui.Enabled, hoop.Size, hoop.BackgroundColor3, hoopLine.Color, hoopLine.Transparency = gap > 8, UDim2.fromScale(wide, wide), color, color, 0.15 + pulse * 0.35
	glow.Color, glow.Enabled = color, true
	-- ป้ายบอกระยะ
	local cam = workspace.CurrentCamera
	local view = cam.ViewportSize
	local sp = cam:WorldToScreenPoint(Vector3.new(t.pos.X, beamY + 9, t.pos.Z))
	local x, sy = sp.X, sp.Y
	if sp.Z < 0 then x, sy = view.X - x, view.Y end
	tag.Position = UDim2.fromOffset(math.clamp(x, 90, math.max(90, view.X - 90)), math.clamp(sy, 96, math.max(96, view.Y - 190)))
	gem.BackgroundColor3 = color
	tagText.TextColor3 = color
	tagText.Text = t.place .. "\n" .. QG.meters(math.max(T.distance, gap)) .. " ม."
	tag.Visible = cam.CameraType ~= Enum.CameraType.Scriptable and gap > 14
end)
