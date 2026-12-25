-- ศัตรู: โจรกลางวัน ผีกลางคืน และการโจมตี
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Debris = game:GetService("Debris")
local G = require(RS.Shared.GameData)
local Map = require(RS.Shared.MapData)
local P = require(script.Parent.Profiles)
local Q = require(script.Parent.Quests)
local E = { list = {}, night = false }
local folder = Instance.new("Folder"); folder.Name = "Enemies"; folder.Parent = workspace
local rng = Random.new()
local ray = RaycastParams.new(); ray.FilterType = Enum.RaycastFilterType.Exclude

local function part(m, name, size, color, cf, mat)
	local p = Instance.new("Part")
	p.Name, p.Size, p.Color, p.CFrame, p.Material = name, size, color, cf, mat or Enum.Material.SmoothPlastic
	p.TopSurface, p.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
	p.Parent = m
	return p
end
local function motor(name, a, b, c0, c1) local j = Instance.new("Motor6D"); j.Name, j.Part0, j.Part1, j.C0, j.C1, j.Parent = name, a, b, c0, c1, a end
local function deco(m, to, size, cf, color, mat, shape)
	local p = part(m, "Deco", size, color, to.CFrame * cf, mat)
	if shape then p.Shape = shape end
	p.CanCollide, p.CanQuery, p.CanTouch, p.Massless = false, false, false, true
	local w = Instance.new("WeldConstraint"); w.Part0, w.Part1, w.Parent = to, p, p
	return p
end
local function rig(kind)
	local s, m = G.enemies[kind], Instance.new("Model")
	m.Name = s.name
	local skin = s.ghost and Color3.fromRGB(196, 206, 188) or Color3.fromRGB(190, 138, 98)
	local shirt, pants = s.shirt or skin, s.pants or skin
	if kind == "tani" then shirt, pants = Color3.fromRGB(70, 150, 70), Color3.fromRGB(50, 120, 60) end
	if kind == "takian" then shirt, pants = Color3.fromRGB(200, 60, 90), Color3.fromRGB(170, 40, 70) end
	if kind == "pret" then skin = Color3.fromRGB(70, 66, 62); shirt, pants = skin, skin end
	local o = CFrame.new()
	local root = part(m, "HumanoidRootPart", Vector3.new(2, 2, 1), skin, o); root.Transparency = 1
	local torso = part(m, "Torso", Vector3.new(2, 2, 1), shirt, o)
	local head = part(m, "Head", Vector3.new(2, 1, 1), skin, o * CFrame.new(0, 1.5, 0))
	local mesh = Instance.new("SpecialMesh"); mesh.MeshType = Enum.MeshType.Head; mesh.Scale = Vector3.new(1.25, 1.25, 1.25); mesh.Parent = head
	local la, ra = part(m, "Left Arm", Vector3.new(1, 2, 1), skin, o), part(m, "Right Arm", Vector3.new(1, 2, 1), skin, o)
	local ll, rl = part(m, "Left Leg", Vector3.new(1, 2, 1), pants, o), part(m, "Right Leg", Vector3.new(1, 2, 1), pants, o)
	local r90, l90, up = CFrame.Angles(0, math.pi / 2, 0), CFrame.Angles(0, -math.pi / 2, 0), CFrame.new(0, 0, 0, -1, 0, 0, 0, 0, 1, 0, 1, 0)
	motor("RootJoint", root, torso, up, up)
	motor("Neck", torso, head, CFrame.new(0, 1, 0) * up, CFrame.new(0, -0.5, 0) * up)
	motor("Right Shoulder", torso, ra, CFrame.new(1, 0.5, 0) * r90, CFrame.new(-0.5, 0.5, 0) * r90)
	motor("Left Shoulder", torso, la, CFrame.new(-1, 0.5, 0) * l90, CFrame.new(0.5, 0.5, 0) * l90)
	motor("Right Hip", torso, rl, CFrame.new(1, -1, 0) * r90, CFrame.new(0.5, 1, 0) * r90)
	motor("Left Hip", torso, ll, CFrame.new(-1, -1, 0) * l90, CFrame.new(-0.5, 1, 0) * l90)
	-- วางชิ้นส่วนให้ตรงข้อต่อก่อนเชื่อมของตกแต่ง
	la.CFrame, ra.CFrame, ll.CFrame, rl.CFrame = o * CFrame.new(-1.5, 0, 0), o * CFrame.new(1.5, 0, 0), o * CFrame.new(-0.5, -2, 0), o * CFrame.new(0.5, -2, 0)
	for _, x in ipairs({ -0.2, 0.2 }) do deco(m, head, Vector3.new(0.14, 0.24, 0.1), CFrame.new(x, 0.1, -0.6), s.ghost and Color3.fromRGB(255, 60, 40) or Color3.fromRGB(20, 16, 14), s.ghost and Enum.Material.Neon or nil) end
	local hum = Instance.new("Humanoid"); hum.RigType = Enum.HumanoidRigType.R6
	hum.MaxHealth, hum.Health, hum.WalkSpeed, hum.DisplayName = s.hp, s.hp, s.speed, s.name
	hum.NameDisplayDistance, hum.HealthDisplayDistance, hum.BreakJointsOnDeath = 70, 70, true
	Instance.new("Animator").Parent = hum
	if s.wrap then
		deco(m, head, Vector3.new(1.4, 0.35, 1.4), CFrame.new(0, 0.45, 0), s.wrap, Enum.Material.Fabric)
		deco(m, torso, Vector3.new(2.1, 0.4, 1.1), CFrame.new(0, -0.8, 0), s.wrap, Enum.Material.Fabric)
	end
	if s.weapon then
		deco(m, ra, Vector3.new(0.25, 0.25, 1.1), CFrame.new(0, -1, -0.2), Color3.fromRGB(84, 54, 32), Enum.Material.Wood)
		deco(m, ra, Vector3.new(0.14, 0.5, 3.2), CFrame.new(0, -1, -2.2), Color3.fromRGB(200, 205, 210), Enum.Material.Metal)
	end
	local function hide(...) for _, p in ipairs({ ... }) do p.Transparency = 1 end end
	if kind == "krasue" then
		hide(torso, la, ra, ll, rl); hum.HipHeight = 2.5
		for i = 1, 4 do deco(m, torso, Vector3.new(0.35, 2.4 - i * 0.3, 0.35), CFrame.new((i - 2.5) * 0.35, -0.2, 0), Color3.fromRGB(255, 120, 70), Enum.Material.Neon) end
		deco(m, head, Vector3.new(1.5, 2.6, 0.5), CFrame.new(0, -0.4, 0.55), Color3.fromRGB(20, 16, 18), Enum.Material.Fabric)
	elseif kind == "krahang" then
		hum.HipHeight = 5; shirt = Color3.fromRGB(90, 70, 50)
		for _, x in ipairs({ -1, 1 }) do deco(m, torso, Vector3.new(3.4, 0.2, 2.6), CFrame.new(x * 3, 0.6, 0.2) * CFrame.Angles(0, 0, x * 0.25), Color3.fromRGB(196, 160, 96), Enum.Material.Wood) end
	elseif kind == "tani" or kind == "takian" then
		deco(m, head, Vector3.new(1.5, 3, 0.5), CFrame.new(0, -0.7, 0.6), Color3.fromRGB(20, 16, 18), Enum.Material.Fabric)
		deco(m, torso, Vector3.new(2.2, 2.4, 1.3), CFrame.new(0, -1.9, 0), pants, Enum.Material.Fabric)
	end
	if s.ghost then
		local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness = kind == "krasue" and Color3.fromRGB(255, 110, 60) or Color3.fromRGB(120, 255, 170), 16, 1.6; l.Parent = torso
	end
	for _, p in ipairs(m:GetChildren()) do if p:IsA("BasePart") and p ~= root and p ~= head and p ~= torso then p.CanCollide = false end end
	hum.Parent = m
	m.PrimaryPart = root
	if kind == "pret" then m:ScaleTo(2.8) end
	return m, hum, root
end
local ANIM = { idle = "rbxassetid://180435571", walk = "rbxassetid://180426354", slash = "rbxassetid://129967390" }

function E.groundAt(x, z, fromY)
	ray.FilterDescendantsInstances = { folder }
	local hit = workspace:Raycast(Vector3.new(x, fromY or 120, z), Vector3.new(0, -260, 0), ray)
	return hit and hit.Position.Y or 0
end
function E.spawn(kind, x, z, radius, fromY, camp)
	local a, r = rng:NextNumber(0, math.pi * 2), rng:NextNumber(0, radius)
	local px, pz = x + math.cos(a) * r, z + math.sin(a) * r
	local m, hum, root = rig(kind)
	local y = E.groundAt(px, pz, fromY) + 3 * m:GetScale() + hum.HipHeight + 0.5
	m:PivotTo(CFrame.new(px, y, pz))
	m:SetAttribute("Enemy", kind)
	m.Parent = folder
	pcall(function() root:SetNetworkOwner(nil) end)
	local tracks, animator = {}, hum:FindFirstChildOfClass("Animator")
	for n, id in pairs(ANIM) do
		local an = Instance.new("Animation"); an.AnimationId = id
		local ok, t = pcall(function() return animator:LoadAnimation(an) end)
		if ok then tracks[n] = t end
	end
	local e = { kind = kind, data = G.enemies[kind], model = m, hum = hum, root = root, home = Vector3.new(px, y, pz), nextHit = 0, nextWander = 0, tracks = tracks, camp = camp, hurt = {} }
	E.list[m] = e
	if tracks.idle then tracks.idle:Play() end
	hum.Running:Connect(function(v)
		if not tracks.walk then return end
		if v > 1 then if not tracks.walk.IsPlaying then tracks.walk:Play() end else tracks.walk:Stop() end
	end)
	hum.Died:Connect(function()
		E.list[m] = nil
		for plr in pairs(e.hurt) do
			if plr.Parent then P.reward(plr, { money = e.data.money, xp = e.data.xp }); Q.progress(plr, "kill", kind) end
		end
		Debris:AddItem(m, 3)
		if camp then task.delay(25, function() E.spawn(camp.kind, camp.pos[1], camp.pos[2], camp.r, camp.kind == "cave" and 30 or nil, camp) end) end
	end)
	return e
end
function E.damage(plr, e, n)
	if e.hum.Health <= 0 then return end
	e.hurt[plr] = true
	e.target = plr
	e.hum:TakeDamage(n)
	RS.Event:FireClient(plr, "hit", e.root.Position + Vector3.new(0, 3, 0), n)
end
-- โจมตีด้วยอาวุธในมือ
local last = {}
function E.attack(plr)
	local char = plr.Character
	local tool, root, hum = char and char:FindFirstChildOfClass("Tool"), char and char:FindFirstChild("HumanoidRootPart"), char and char:FindFirstChildOfClass("Humanoid")
	local w = tool and G.weapons[tool:GetAttribute("WeaponId") or ""]
	if not (w and root and hum and hum.Health > 0) then return end
	local now = os.clock()
	if now - (last[plr] or 0) < w.cooldown * 0.9 then return end
	last[plr] = now
	local dmg = math.floor(w.damage * (1 + (P.get(plr).level - 1) * 0.06) + 0.5)
	local reach = w.range + (char:GetAttribute("Mount") and 4 or 0)
	for m, e in pairs(E.list) do
		local d = e.root.Position - root.Position
		local flat = Vector3.new(d.X, 0, d.Z)
		if flat.Magnitude < reach + (e.kind == "pret" and 3 or 0) and math.abs(d.Y) < 18 and (flat.Magnitude < 3 or flat.Unit:Dot(root.CFrame.LookVector) > 0.1) then
			E.damage(plr, e, dmg)
		end
	end
end
function E.blast(plr, pos, radius, dmg)
	for _, e in pairs(E.list) do if (e.root.Position - pos).Magnitude < radius then E.damage(plr, e, dmg) end end
end
Players.PlayerRemoving:Connect(function(plr) last[plr] = nil end)

local function clearGhosts()
	for m, e in pairs(E.list) do if e.data.ghost then E.list[m] = nil; m:Destroy() end end
end
function E.setNight(on)
	if on == E.night then return end
	E.night = on
	if on then for _, g in ipairs(Map.ghosts) do E.spawn(g[1], g[2], g[3], 18) end else clearGhosts() end
end
function E.start()
	for _, c in ipairs(Map.camps) do
		for _ = 1, c.n do E.spawn(c.kind, c.pos[1], c.pos[2], c.r, c.kind == "cave" and 30 or nil, c) end
	end
	task.spawn(function()
		while true do
			task.wait(0.25)
			local alive = {}
			for _, plr in ipairs(Players:GetPlayers()) do
				local c = plr.Character
				local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid")
				if r and h and h.Health > 0 then table.insert(alive, { plr = plr, root = r, hum = h, lift = c:GetAttribute("Mount") and G.mounts[c:GetAttribute("Mount")].lift or 0 }) end
			end
			local now = os.clock()
			for m, e in pairs(E.list) do
				if not m.Parent or e.root.Position.Y < -60 then
					E.list[m] = nil; m:Destroy()
					if e.camp then E.spawn(e.camp.kind, e.camp.pos[1], e.camp.pos[2], e.camp.r, e.camp.kind == "cave" and 30 or nil, e.camp) end
				else
					local best, bd = nil, (e.target and 90 or 48)
					for _, a in ipairs(alive) do
						local d = (a.root.Position - Vector3.new(0, a.lift, 0) - e.root.Position).Magnitude
						if d < bd then best, bd = a, d end
					end
					local away = (e.root.Position - e.home).Magnitude
					if away > 130 then e.target = nil; best = nil; e.hum:MoveTo(e.home)
					elseif best then
						local size = m:GetScale()
						if bd > 5 * size then e.hum:MoveTo(best.root.Position) else e.hum:MoveTo(e.root.Position) end
						if bd < 6.5 * size and now > e.nextHit then
							e.nextHit = now + 1.4
							if e.tracks.slash then e.tracks.slash:Play() end
							best.hum:TakeDamage(e.data.damage)
						end
					elseif now > e.nextWander then
						e.target = nil
						e.nextWander = now + rng:NextNumber(4, 9)
						e.hum:MoveTo(e.home + Vector3.new(rng:NextNumber(-14, 14), 0, rng:NextNumber(-14, 14)))
					end
				end
			end
		end
	end)
end
return E
