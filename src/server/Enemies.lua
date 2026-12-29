-- ศัตรู: โจรกลางวัน ผีกลางคืน และการโจมตี
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Debris = game:GetService("Debris")
local G = require(RS.Shared.GameData)
local Map = require(RS.Shared.MapData)
local P = require(script.Parent.Profiles)
local Q = require(script.Parent.Quests)
-- E.hurtPlayer ถูกแทนด้วยตัวเต็มใน Fight.lua (คิดเกราะและการหลบ)
local E = { list = {}, night = false, hurtPlayer = function(_, hum, n) hum:TakeDamage(n) end, decoys = {} }
-- จุดต่อของยันต์ (ตัวเต็มอยู่ใน Yantra.lua): แรงที่เพิ่ม ของที่ดรอป และระยะที่ศัตรูมองเห็น
function E.boost(_, _, n) return n end
function E.loot(_, _, got) return got end
function E.veil() return 1 end
function E.share() end -- แบ่งผลงานให้คนในปาร์ตี้ ตัวเต็มอยู่ใน Party.lua
local CS = game:GetService("CollectionService")
local Bodies = game:GetService("ServerStorage"):FindFirstChild("Bosses")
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
-- เลือกแบบย่อยของกลุ่ม (want = ชื่อ art ที่ต้องการ หรือ "lead") แล้วรวมค่าเข้ากับค่าของกลุ่ม
local made = {}
local function form(kind, want)
	local all, base = G.forms[kind], G.enemies[kind]; if not all then return base end
	local pick, sum = nil, 0
	for _, f in ipairs(all) do if f.art == want or want == "lead" and f.lead then pick = f end; sum = sum + f.w end
	if not pick then local r = rng:NextNumber(0, sum); for _, f in ipairs(all) do if f.w > 0 then pick = f; r = r - f.w; if r <= 0 then break end end end end
	if made[pick] then return made[pick] end
	local d = table.clone(base); d.name, d.art, d.lead, d.guard, d.shoot, d.stone, d.scale = pick.name, pick.art, pick.lead, pick.guard, pick.shoot, pick.stone, pick.scale or base.scale
	for _, k in ipairs({ "hp", "damage", "money", "xp", "speed" }) do d[k] = base[k] * (pick[k] or 1); if k ~= "speed" then d[k] = math.floor(d[k] + 0.5) end end
	if pick.arm then d.arms = { pick.arm } end
	if pick.extra then d.drops = table.clone(base.drops); table.move(pick.extra, 1, #pick.extra, #d.drops + 1, d.drops) end
	made[pick] = d; return d
end
local GLOW = { krasue = Color3.fromRGB(255, 120, 80), pret = Color3.fromRGB(170, 190, 190), s_bolt = Color3.fromRGB(150, 220, 255), s_rain = Color3.fromRGB(90, 240, 210), s_lord = Color3.fromRGB(190, 215, 255), s_pob = Color3.fromRGB(255, 120, 100), s_hop = Color3.fromRGB(230, 220, 110), s_rama = Color3.fromRGB(110, 230, 220) }
local function rig(kind, s)
	local m = Instance.new("Model")
	m.Name = s.name
	local skin = s.skin or s.ghost and Color3.fromRGB(196, 206, 188) or Color3.fromRGB(190, 138, 98)
	local shirt, pants = s.shirt or skin, s.pants or skin
	if kind == "tani" then shirt, pants = Color3.fromRGB(70, 150, 70), Color3.fromRGB(50, 120, 60) end
	if kind == "takian" then shirt, pants = Color3.fromRGB(200, 60, 90), Color3.fromRGB(170, 40, 70) end
	if kind == "krahang" then pants = Color3.fromRGB(140, 46, 34) end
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
	motor("Neck", torso, head, CFrame.new(0, kind == "pret" and 6.4 or s.ghost and 2.2 or 1, 0) * up, CFrame.new(0, -0.5, 0) * up)
	motor("Right Shoulder", torso, ra, CFrame.new(1, 0.5, 0) * r90, CFrame.new(-0.5, 0.5, 0) * r90)
	motor("Left Shoulder", torso, la, CFrame.new(-1, 0.5, 0) * l90, CFrame.new(0.5, 0.5, 0) * l90)
	motor("Right Hip", torso, rl, CFrame.new(1, -1, 0) * r90, CFrame.new(0.5, 1, 0) * r90)
	motor("Left Hip", torso, ll, CFrame.new(-1, -1, 0) * l90, CFrame.new(-0.5, 1, 0) * l90)
	-- วางชิ้นส่วนให้ตรงข้อต่อก่อนเชื่อมของตกแต่ง
	la.CFrame, ra.CFrame, ll.CFrame, rl.CFrame = o * CFrame.new(-1.5, 0, 0), o * CFrame.new(1.5, 0, 0), o * CFrame.new(-0.5, -2, 0), o * CFrame.new(0.5, -2, 0)
	for _, x in ipairs({ -0.2, 0.2 }) do deco(m, head, Vector3.new(0.14, 0.24, 0.1), CFrame.new(x, 0.1, -0.6), s.ghost and Color3.fromRGB(255, 120, 80) or Color3.fromRGB(20, 16, 14), s.ghost and Enum.Material.Neon or nil) end
	local hum = Instance.new("Humanoid"); hum.RigType = Enum.HumanoidRigType.R6
	hum.MaxHealth, hum.Health, hum.WalkSpeed, hum.DisplayName = s.hp, s.hp, s.speed, s.name
	hum.NameDisplayDistance, hum.HealthDisplayDistance, hum.BreakJointsOnDeath = 70, 70, true
	Instance.new("Animator").Parent = hum
	if s.wrap then
		deco(m, head, Vector3.new(1.4, 0.35, 1.4), CFrame.new(0, 0.45, 0), s.wrap, Enum.Material.SmoothPlastic)
		deco(m, torso, Vector3.new(2.1, 0.4, 1.1), CFrame.new(0, -0.8, 0), s.wrap, Enum.Material.SmoothPlastic)
	end
	-- อาวุธจริงถูกวาดฝั่งผู้เล่น (Fighter.lua) เพื่อไม่ให้เซิร์ฟเวอร์หนัก
	if s.arms then m:SetAttribute("Weapon", s.arms[rng:NextInteger(1, #s.arms)]) end
	local function hide(...) for _, p in ipairs({ ... }) do p.Transparency = 1 end end
	if kind == "krasue" then
		hide(torso, la, ra, ll, rl); hum.HipHeight = 2.5
		-- หัวลอยกับไส้ห้อย
		deco(m, torso, Vector3.new(0.75, 0.75, 0.75), CFrame.new(0, 0.55, 0), Color3.fromRGB(200, 40, 36), nil, Enum.PartType.Ball)
		for i = 1, 7 do
			local a, len = i * 0.9, 1.3 + (i * 37 % 5) * 0.32
			deco(m, torso, Vector3.new(0.16, len, 0.16), CFrame.new(math.cos(a) * 0.42, 0.5 - len / 2, math.sin(a) * 0.32) * CFrame.Angles(math.sin(a) * 0.2, 0, -math.cos(a) * 0.2), i % 3 == 0 and Color3.fromRGB(255, 96, 40) or Color3.fromRGB(176, 34, 40), i % 3 == 0 and Enum.Material.Neon or nil)
			deco(m, torso, Vector3.new(0.34, 0.34, 0.34), CFrame.new(math.cos(a) * 0.55, 0.4 - len, math.sin(a) * 0.45), Color3.fromRGB(150, 26, 34), nil, Enum.PartType.Ball)
		end
		deco(m, head, Vector3.new(1.5, 2.6, 0.5), CFrame.new(0, -0.4, 0.55), Color3.fromRGB(20, 16, 18), Enum.Material.SmoothPlastic)
	elseif kind == "krahang" then
		hum.HipHeight = 5
		for _, x in ipairs({ -1, 1 }) do deco(m, torso, Vector3.new(3.4, 0.2, 2.6), CFrame.new(x * 3, 0.6, 0.2) * CFrame.Angles(0, 0, x * 0.25), Color3.fromRGB(196, 160, 96), Enum.Material.Wood) end
	elseif kind == "tani" or kind == "takian" then
		deco(m, head, Vector3.new(1.5, 3, 0.5), CFrame.new(0, -0.7, 0.6), Color3.fromRGB(20, 16, 18), Enum.Material.SmoothPlastic)
		deco(m, torso, Vector3.new(2.2, 2.4, 1.3), CFrame.new(0, -1.9, 0), pants, Enum.Material.SmoothPlastic)
	end
	if kind == "croc" then
		-- จระเข้: ใช้หุ่นเดิมที่มองไม่เห็นเป็นโครง แล้วติดตัวจระเข้ไว้กับลำตัว
		hide(torso, head, la, ra, ll, rl); for _, p in ipairs(m:GetChildren()) do if p.Name == "Deco" then p.Transparency = 1 end end
		local hid, belly, bone, back = Color3.fromRGB(78, 92, 52), Color3.fromRGB(176, 168, 116), Color3.fromRGB(240, 232, 206), Color3.fromRGB(54, 66, 38)
		local function q(size, x, y, z, c, r, mat) return deco(m, torso, size, CFrame.new(x, y - 2.1, z) * (r or CFrame.new()), c or hid, mat or Enum.Material.Slate) end
		q(Vector3.new(2.3, 1.1, 4.4), 0, 0.2, 0.4); q(Vector3.new(2, 0.4, 4.2), 0, -0.4, 0.4, belly); q(Vector3.new(1.7, 0.9, 1.5), 0, 0.25, -2.4); q(Vector3.new(1.25, 0.42, 2.4), 0, 0.42, -4.1, nil, CFrame.Angles(0.08, 0, 0)); q(Vector3.new(1.15, 0.3, 2.3), 0, -0.05, -4, belly, CFrame.Angles(-0.1, 0, 0))
		for i, s in ipairs({ 1.7, 1.25, 0.85, 0.5 }) do q(Vector3.new(s, s * 0.6, 1.7), 0, 0.15, 2.1 + i * 1.35) end
		for i = 0, 6 do for _, x in ipairs({ -0.45, 0.45 }) do q(Vector3.new(0.22, 0.36, 0.5), x * (1 - i * 0.09), 0.82 - i * 0.05, -1.2 + i * 1.05, back, CFrame.Angles(0.5, 0, 0)) end end
		for _, x in ipairs({ -1, 1 }) do
			for _, z in ipairs({ -1.2, 1.9 }) do q(Vector3.new(0.9, 0.5, 0.7), x * 1.45, -0.2, z); q(Vector3.new(0.6, 0.3, 1), x * 1.8, -0.62, z - 0.2, back) end
			q(Vector3.new(0.42, 0.42, 0.5), x * 0.5, 0.85, -2.7); q(Vector3.new(0.14, 0.24, 0.24), x * 0.72, 0.9, -2.75, Color3.fromRGB(255, 200, 40), nil, Enum.Material.Neon)
			for i = 0, 4 do q(Vector3.new(0.12, 0.3, 0.14), x * 0.58, 0.16, -3.2 - i * 0.42, bone, nil, Enum.Material.SmoothPlastic) end
		end
	end
	if kind == "pret" then
		-- เปรต: ผอมสูง แขนยาว มือใหญ่
		torso.Size = Vector3.new(1.2, 2, 0.7)
		for _, p in ipairs({ la, ra }) do p.Size = Vector3.new(0.42, 3.2, 0.42); deco(m, p, Vector3.new(0.9, 0.9, 0.3), CFrame.new(0, -1.9, 0), skin) end
		for _, p in ipairs({ ll, rl }) do p.Size = Vector3.new(0.46, 2, 0.46) end
		for i = 1, 4 do deco(m, torso, Vector3.new(1.24, 0.08, 0.74), CFrame.new(0, 0.9 - i * 0.34, 0), Color3.fromRGB(120, 112, 100)) end
		deco(m, head, Vector3.new(1.4, 1.9, 0.4), CFrame.new(0, -0.3, 0.6), Color3.fromRGB(176, 172, 160))
	end
	if kind == "naga" then
		local gold, teal = Color3.fromRGB(214, 166, 54), Color3.fromRGB(40, 120, 96)
		for _, x in ipairs({ -1.5, 1.5 }) do deco(m, x < 0 and la or ra, Vector3.new(1.3, 0.5, 1.3), CFrame.new(0, 0.85, 0), gold, Enum.Material.Metal) end
		deco(m, torso, Vector3.new(2.15, 1.5, 1.15), CFrame.new(0, 0.2, 0), teal, Enum.Material.Metal); deco(m, torso, Vector3.new(0.7, 0.7, 0.2), CFrame.new(0, 0.3, -0.6) * CFrame.Angles(0, 0, math.pi / 4), gold, Enum.Material.Metal)
		for i = 0, 2 do deco(m, head, Vector3.new(1 - i * 0.3, 0.4, 1 - i * 0.3), CFrame.new(0, 0.7 + i * 0.36, 0), gold, Enum.Material.Metal) end
	elseif kind == "boss_tiger" then
		local fur, dark, bone = Color3.fromRGB(214, 134, 44), Color3.fromRGB(28, 20, 18), Color3.fromRGB(238, 226, 198)
		for _, a in ipairs({ la, ra }) do deco(m, a, Vector3.new(1.5, 0.8, 1.5), CFrame.new(0, 0.9, 0), fur); for i = -1, 1 do deco(m, a, Vector3.new(1.52, 0.12, 1.52), CFrame.new(0, 0.9 + i * 0.25, 0), dark) end; deco(m, a, Vector3.new(1.12, 0.5, 1.12), CFrame.new(0, -0.6, 0), dark) end
		deco(m, torso, Vector3.new(2.1, 1.1, 1.12), CFrame.new(0, 0.5, 0), Color3.fromRGB(70, 44, 30)); deco(m, torso, Vector3.new(2.3, 2.9, 0.25), CFrame.new(0, -0.5, 0.72) * CFrame.Angles(0.12, 0, 0), fur); for i = 0, 5 do deco(m, torso, Vector3.new(2.32, 0.16, 0.27), CFrame.new(0, 0.7 - i * 0.45, 0.66 + i * 0.05) * CFrame.Angles(0.12, 0, i % 2 * 0.1 - 0.05), dark) end
		deco(m, head, Vector3.new(1.45, 0.75, 1.45), CFrame.new(0, 0.55, 0.05), fur); deco(m, head, Vector3.new(1, 0.4, 0.5), CFrame.new(0, 0.5, -0.8), fur); deco(m, head, Vector3.new(1.47, 0.14, 1.47), CFrame.new(0, 0.7, 0.05), dark)
		for _, x in ipairs({ -1, 1 }) do deco(m, head, Vector3.new(0.4, 0.45, 0.2), CFrame.new(x * 0.5, 1.05, 0), fur); deco(m, head, Vector3.new(0.12, 0.4, 0.12), CFrame.new(x * 0.3, 0.2, -0.95), bone) end
	elseif kind == "boss_general" then
		local red, gold, iron = Color3.fromRGB(150, 28, 26), Color3.fromRGB(224, 172, 60), Color3.fromRGB(92, 86, 86)
		deco(m, torso, Vector3.new(2.15, 1.7, 1.15), CFrame.new(0, 0.15, 0), iron, Enum.Material.Metal); for i = 0, 3 do deco(m, torso, Vector3.new(2.18, 0.1, 1.18), CFrame.new(0, 0.85 - i * 0.42, 0), gold, Enum.Material.Metal) end
		for _, a in ipairs({ la, ra }) do for i = 0, 2 do deco(m, a, Vector3.new(1.55 - i * 0.14, 0.3, 1.45 - i * 0.12), CFrame.new(0, 1 - i * 0.28, 0), i % 2 == 0 and gold or iron, Enum.Material.Metal) end; deco(m, a, Vector3.new(1.14, 0.7, 1.14), CFrame.new(0, -0.5, 0), gold, Enum.Material.Metal) end
		for i = 0, 3 do deco(m, head, Vector3.new(1.45 - i * 0.34, 0.34, 1.45 - i * 0.34), CFrame.new(0, 0.55 + i * 0.32, 0), i == 0 and red or gold, Enum.Material.Metal) end; deco(m, head, Vector3.new(0.12, 0.9, 0.12), CFrame.new(0, 2, 0), gold, Enum.Material.Metal)
		deco(m, torso, Vector3.new(2.5, 4, 0.16), CFrame.new(0, -0.9, 0.8) * CFrame.Angles(0.16, 0, 0), red); for _, x in ipairs({ -0.75, 0.75 }) do deco(m, torso, Vector3.new(0.9, 1.5, 0.3), CFrame.new(x, -1.5, -0.5), red) end
	elseif kind == "boss_spirit" then
		local v, glow, bone = Color3.fromRGB(74, 54, 124), Color3.fromRGB(150, 116, 255), Color3.fromRGB(214, 206, 190)
		deco(m, torso, Vector3.new(2.3, 2.6, 1.4), CFrame.new(0, -1.9, 0), v); deco(m, torso, Vector3.new(1.9, 1.4, 1.2), CFrame.new(0, -3.4, 0.1), v)
		for i = 0, 2 do deco(m, torso, Vector3.new(1.7, 0.14, 1.14), CFrame.new(0, 0.7 - i * 0.36, 0), bone) end; deco(m, torso, Vector3.new(0.6, 0.6, 0.2), CFrame.new(0, 0.3, -0.62), glow, Enum.Material.Neon, Enum.PartType.Ball)
		for i = 0, 4 do deco(m, head, Vector3.new(1.35 - i * 0.27, 0.36, 1.35 - i * 0.27), CFrame.new(0, 0.55 + i * 0.34, 0), Color3.fromRGB(196, 160, 74), Enum.Material.Metal) end; deco(m, head, Vector3.new(1.5, 3.2, 0.4), CFrame.new(0, -0.9, 0.6), Color3.fromRGB(230, 228, 240))
		for _, a in ipairs({ la, ra }) do deco(m, a, Vector3.new(1.4, 1.5, 1.4), CFrame.new(0, -0.3, 0), v) end; hide(ll, rl)
		local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Parent = glow, 22, 0.7, torso
	elseif kind == "boss_giant" then
		local gold, red, jade = Color3.fromRGB(240, 184, 58), Color3.fromRGB(170, 34, 38), Color3.fromRGB(30, 110, 84)
		deco(m, torso, Vector3.new(2.12, 1.2, 1.12), CFrame.new(0, 0.4, 0), jade, Enum.Material.Metal); deco(m, torso, Vector3.new(2.16, 0.24, 1.16), CFrame.new(0, 0.95, 0), gold, Enum.Material.Metal); deco(m, torso, Vector3.new(1.1, 1.1, 0.2), CFrame.new(0, 0.35, -0.58) * CFrame.Angles(0, 0, math.pi / 4), gold, Enum.Material.Metal); deco(m, torso, Vector3.new(0.4, 0.4, 0.3), CFrame.new(0, 0.35, -0.64), red, Enum.Material.Neon)
		deco(m, torso, Vector3.new(2.25, 0.4, 1.25), CFrame.new(0, -0.85, 0), gold, Enum.Material.Metal); for i = -1, 1 do deco(m, torso, Vector3.new(0.6, 1.7, 0.2), CFrame.new(i * 0.68, -1.7, -0.62), i == 0 and gold or red) end
		for _, a in ipairs({ la, ra }) do deco(m, a, Vector3.new(1.4, 0.55, 1.4), CFrame.new(0, 0.85, 0), gold, Enum.Material.Metal); deco(m, a, Vector3.new(0.5, 0.7, 0.5), CFrame.new(a == la and -0.6 or 0.6, 1.2, 0) * CFrame.Angles(0, 0, a == la and 0.5 or -0.5), gold, Enum.Material.Metal); deco(m, a, Vector3.new(1.12, 0.6, 1.12), CFrame.new(0, -0.55, 0), gold, Enum.Material.Metal) end
		for _, a in ipairs({ ll, rl }) do deco(m, a, Vector3.new(1.12, 0.4, 1.12), CFrame.new(0, -0.7, 0), gold, Enum.Material.Metal) end
		-- ชฎายักษ์ เขี้ยว และคิ้วเพลิง
		for i = 0, 5 do deco(m, head, Vector3.new(1.45 - i * 0.24, 0.34, 1.45 - i * 0.24), CFrame.new(0, 0.6 + i * 0.32, 0), i % 2 == 0 and gold or red, Enum.Material.Metal) end
		for _, x in ipairs({ -1, 1 }) do deco(m, head, Vector3.new(0.16, 0.5, 0.16), CFrame.new(x * 0.34, -0.2, -0.66) * CFrame.Angles(0, 0, x * 0.2), Color3.fromRGB(250, 244, 224)); deco(m, head, Vector3.new(0.5, 0.14, 0.16), CFrame.new(x * 0.3, 0.32, -0.66) * CFrame.Angles(0, 0, x * 0.45), gold, Enum.Material.Metal); deco(m, head, Vector3.new(0.22, 0.6, 0.4), CFrame.new(x * 0.72, 0.1, 0), gold, Enum.Material.Metal); deco(m, head, Vector3.new(0.24, 0.24, 0.12), CFrame.new(x * 0.25, 0.1, -0.64), Color3.fromRGB(255, 210, 60), Enum.Material.Neon) end
	end
	if s.ghost then
		local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness = GLOW[kind] or Color3.fromRGB(150, 190, 165), s.boss and 26 or 14, kind == "krasue" and 0.3 or s.boss and 1 or 0.55; l.Parent = torso
	end
	for _, p in ipairs(m:GetChildren()) do if p:IsA("BasePart") and p ~= root and p ~= head and p ~= torso then p.CanCollide = false end end
	hum.Parent = m
	m.PrimaryPart = root
	if s.scale then m:ScaleTo(s.scale) end
	return m, hum, root
end
-- โมเดลบอสที่ทำเอง: ServerStorage/Bosses/<id> (มาจากไฟล์ models/bosses/<id>.rbxmx) ต้องมี Humanoid และ HumanoidRootPart
local function body(kind, s)
	local own = Bodies and Bodies:FindFirstChild(kind)
	local hum, root = own and own:FindFirstChildOfClass("Humanoid"), own and own:FindFirstChild("HumanoidRootPart")
	if own and not (hum and root) then warn("โมเดลบอส " .. kind .. " ต้องมี Humanoid และ HumanoidRootPart จึงใช้ร่างชั่วคราวแทน") end
	if not (hum and root) then return rig(kind, s) end
	local m = own:Clone(); hum, root = m:FindFirstChildOfClass("Humanoid"), m:FindFirstChild("HumanoidRootPart")
	for _, x in ipairs(m:GetDescendants()) do
		if x:IsA("BasePart") then x.Anchored = false; if x ~= root and not x:FindFirstAncestorOfClass("Accessory") then x.CollisionGroup = root.CollisionGroup end elseif x:IsA("LuaSourceContainer") then x:Destroy() end -- ไม่รันสคริปต์ที่ติดมากับโมเดล
	end
	m.Name, m.PrimaryPart = s.name, root
	hum.MaxHealth, hum.Health, hum.WalkSpeed, hum.DisplayName, hum.BreakJointsOnDeath = s.hp, s.hp, s.speed, s.name, true
	m:SetAttribute("OwnModel", true)
	return m, hum, root
end
local SKIN = {}; for k in pairs(G.forms) do SKIN[k] = true end -- พวกที่ฝั่งผู้เล่นมีหุ่นใหม่ให้ (Foes.client.lua, Ghosts.client.lua)
local ANIM = { idle = "rbxassetid://180435571", walk = "rbxassetid://180426354", slash = "rbxassetid://129967390" }

function E.groundAt(x, z, fromY)
	local skip = { folder }; for _, p in ipairs(Players:GetPlayers()) do if p.Character then table.insert(skip, p.Character) end end -- ไม่นับหัวผู้เล่นเป็นพื้น
	ray.FilterDescendantsInstances = skip
	local hit = workspace:Raycast(Vector3.new(x, fromY or 120, z), Vector3.new(0, -260, 0), ray)
	return hit and hit.Position.Y or 0, hit ~= nil and hit.Instance == workspace.Terrain and hit.Material ~= Enum.Material.Water
end
-- ในถ้ำต้องเริ่มยิงเส้นหาพื้นจากใต้เพดาน
function E.roof(kind) return (kind == "cave" or kind == "naga" or kind == "boss_giant") and 14 or nil end
function E.boss(kind)
	if E.dead then return end
	for _, e in pairs(E.list) do if e.kind == kind then return end end
	if G.enemies[kind].night and not E.night then return end
	for _, b in ipairs(Map.bosses) do if b[1] == kind then return E.spawn(kind, b[2], b[3], 6, E.roof(kind)) end end
end
function E.spawn(kind, x, z, radius, fromY, camp, want)
	local data = form(kind, want)
	-- สุ่มจนได้พื้นดินโล่ง ไม่ไปเกิดบนหลังคาเต็นท์หรือยอดไม้
	local px, pz, floor, open
	for _ = 1, 12 do
		local a, r = rng:NextNumber(0, math.pi * 2), rng:NextNumber(0, radius)
		px, pz = x + math.cos(a) * r, z + math.sin(a) * r
		floor, open = E.groundAt(px, pz, fromY)
		if open then break end
	end
	local m, hum, root = body(data.body or kind, data)
	local stand = 3 * m:GetScale() + hum.HipHeight
	if m:GetAttribute("OwnModel") then -- หุ่น R6 ยืนด้วยความยาวขา ส่วนแบบอื่นยืนด้วย HipHeight
		local leg = hum.RigType == Enum.HumanoidRigType.R6 and m:FindFirstChild("Left Leg")
		stand = hum.HipHeight + root.Size.Y / 2 + (leg and leg:IsA("BasePart") and leg.Size.Y or 0)
	end
	m:SetAttribute("Stand", stand)
	local y = floor + stand + 0.5
	m:PivotTo(CFrame.new(px, y, pz))
	m:SetAttribute("Enemy", kind); m:SetAttribute("Form", data.art); m:SetAttribute("Lead", data.lead)
	if SKIN[kind] and not m:GetAttribute("OwnModel") then hum.BreakJointsOnDeath = false end
	if G.enemies[kind].boss then m:SetAttribute("Boss", true); hum.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff; m.ModelStreamingMode = Enum.ModelStreamingMode.Atomic end
	m.Parent = folder
	CS:AddTag(m, "EnemyBody")
	pcall(function() root:SetNetworkOwner(nil) end)
	local tracks, animator = {}, hum:FindFirstChildOfClass("Animator")
	local mine = m:FindFirstChild("Anims") -- แอนิเมชันของโมเดลบอสเอง ตั้งชื่อ idle walk swing slam charge spin rocks orbs call
	local ids = table.clone(m:GetAttribute("OwnModel") and hum.RigType == Enum.HumanoidRigType.R15 and { idle = "rbxassetid://507766666", walk = "rbxassetid://507777826" } or ANIM)
	for _, a in ipairs(mine and mine:GetChildren() or {}) do if a:IsA("Animation") then ids[a.Name] = a.AnimationId end end
	for n, id in pairs(ids) do
		local an = Instance.new("Animation"); an.AnimationId = id
		local ok, t = pcall(function() return animator:LoadAnimation(an) end)
		if ok then tracks[n] = t end
	end
	local e = { kind = kind, data = data, model = m, hum = hum, root = root, home = Vector3.new(px, y, pz), nextHit = 0, nextWander = 0, tracks = tracks, camp = camp, hurt = {}, stand = stand, busy = 0, poise = 0, size = data.size or m:GetExtentsSize().Y / 5, reach = kind == "pret" and 9 or 0, area = radius }
	E.list[m] = e
	if tracks.idle then tracks.idle:Play() end
	hum.Running:Connect(function(v)
		if not tracks.walk then return end
		if v > 1 then if not tracks.walk.IsPlaying then tracks.walk:Play() end else tracks.walk:Stop() end
	end)
	hum.Died:Connect(function()
		E.list[m] = nil
		hum.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		if SKIN[kind] and not m:GetAttribute("OwnModel") then -- เครื่องผู้เล่นวาดท่าล้มเอง เซิร์ฟเวอร์แค่วางร่างนอนไว้ ไม่ขวางทาง
			root.Anchored = true
			for _, p in ipairs(m:GetDescendants()) do if p:IsA("BasePart") then p.CanCollide, p.CanQuery, p.CanTouch = false, false, false end end
			task.delay(0.35, function() if m.Parent then root.CFrame = root.CFrame * CFrame.new(0, 0.6 - stand, 0) * CFrame.Angles(math.pi / 2, 0, 0) end end)
		else task.defer(function() -- ล้มลงจริง ไม่ยืนค้าง
			local v = -root.CFrame.LookVector * 9
			for _, p in ipairs(m:GetChildren()) do if p:IsA("BasePart") and p ~= root then p.CanCollide = true; p.AssemblyLinearVelocity = v + Vector3.new(rng:NextNumber(-4, 4), 8, rng:NextNumber(-4, 4)); p.AssemblyAngularVelocity = Vector3.new(rng:NextNumber(-6, 6), rng:NextNumber(-4, 4), rng:NextNumber(-6, 6)) end end
		end) end
		for plr in pairs(e.hurt) do
			if plr.Parent then
				local got = {}
				for _, l in ipairs(e.data.drops or {}) do if rng:NextNumber() < l[2] then got[l[1]] = (got[l[1]] or 0) + l[3] end end
				P.reward(plr, E.loot(plr, e, { money = e.data.money, xp = e.data.xp, item = got })); Q.progress(plr, "kill", kind)
			end
		end
		E.share(e, kind)
		if e.data.boss and not e.war then
			local names = {}; for plr in pairs(e.hurt) do if plr.Parent then table.insert(names, plr.DisplayName) end end
			if e.data.minor then for plr in pairs(e.hurt) do if plr.Parent then RS.Event:FireClient(plr, "bossdown", kind, table.concat(names, ", ")) end end
			else RS.Event:FireAllClients("bossdown", kind, table.concat(names, ", ")) end
			if e.data.back then task.delay(e.data.back, E.boss, kind) end
		end
		Debris:AddItem(m, 3)
		-- ผีกลางคืนเกิดใหม่ตลอดคืน แต่ย้ายที่ทุกครั้ง (เปรตยักษ์กับผีพายุล้มแล้วหายไปเลย)
		if e.data.ghost and not e.data.boss then task.delay(25, function() if E.night then E.haunt(kind) end end) end
		if camp then task.delay(data.lead and 90 or 25, function() E.spawn(camp.kind, camp.pos[1], camp.pos[2], camp.r, E.roof(camp.kind), camp, data.lead and "lead" or nil) end) end
	end)
	return e
end
-- opt: push ทิศที่กระเด็น, heavy ฟันหนัก, crit, silent
function E.damage(plr, e, n, opt)
	if e.hum.Health <= 0 then return end
	opt = opt or {}
	e.hurt[plr] = true; e.hitAt = os.clock()
	e.target = plr
	n = E.boost(plr, e, n, opt)
	-- โล่: กันฟันเบาจากด้านหน้าได้ครึ่งหนึ่ง (ฟันหนัก สกิลหนัก หรืออ้อมหลังจะโดนเต็ม)
	if e.data.guard and not opt.heavy and not opt.dot and os.clock() > e.busy - 0.4 then
		local r = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart"); local d = r and Vector3.new(r.Position.X - e.root.Position.X, 0, r.Position.Z - e.root.Position.Z)
		if d and d.Magnitude > 0.5 and d.Unit:Dot(e.root.CFrame.LookVector) > 0.35 then n = math.max(1, math.floor(n * 0.5 + 0.5)); RS.Event:FireClient(plr, "clang", e.root.Position + d.Unit * 2) end
	end
	if os.clock() < (e.curseTill or 0) then n = math.floor(n * e.curse + 0.5) end -- โดนแปะยันต์
	e.hum:TakeDamage(n)
	local now = os.clock()
	if e.data.boss then
		-- บอสเสียหลักเมื่อโดนหนักติดต่อกัน
		e.poise = e.poise + n
		if e.poise > e.hum.MaxHealth * 0.14 and now > (e.steady or 0) then e.poise = 0; e.steady = now + 16; E.stagger(e, 2.2) end
	elseif opt.push and e.hum.Health > 0 then
		e.root.AssemblyLinearVelocity = opt.push * (opt.heavy and 34 or 15) + Vector3.new(0, opt.heavy and 12 or 3, 0)
		-- ฟันเบาขัดจังหวะได้ถ้ายังไม่ง้างเต็มที่ ฟันหนักขัดได้เสมอ
		-- ฟันเบาทำให้ชะงักได้ครั้งหนึ่งแล้วต้องเว้น 1.3 วินาที ศัตรูจึงมีจังหวะตีกลับ
		if opt.heavy or now > (e.steady or 0) and (now > e.busy or e.windAt and now < e.windAt + 0.18) then e.steady = now + 1.3; E.stagger(e, opt.heavy and 0.75 or 0.34) end
	end
	RS.Event:FireClient(plr, "hit", e.root.Position + Vector3.new(0, 3 * e.size, 0), n, e.model, opt.crit, opt.heavy)
end
function E.stagger(e, t)
	e.act = (e.act or 0) + 1 -- ยกเลิกท่าที่กำลังง้าง
	e.busy = os.clock() + t; e.nextHit = math.max(e.nextHit, e.busy + 0.25)
	e.hum:MoveTo(e.root.Position)
	RS.Event:FireAllClients("eact", e.model, t > 1.5 and "stun" or "flinch", 0, t)
end
-- ผลพิเศษของอาวุธตำนาน
function E.effect(plr, e, kind, n, hum)
	if kind == "slow" then e.slowTill = os.clock() + 3
	elseif kind == "veil" then e.weakTill = os.clock() + 4
	elseif kind == "drain" then hum.Health = math.min(hum.MaxHealth, hum.Health + n * 0.07)
	elseif kind == "burn" then
		if e.burning then return end
		e.burning = true
		task.spawn(function() for _ = 1, 4 + (E.burnMore and E.burnMore(plr) or 0) do task.wait(0.6); if e.hum.Health <= 0 then return end; E.damage(plr, e, math.max(1, math.floor(n * 0.12)), { dot = true }) end; e.burning = nil end)
	elseif kind == "chain" then
		local left, from = 2, e.root.Position
		for _, o in pairs(E.list) do
			if left > 0 and o ~= e and not o.duel and o.hum.Health > 0 and (o.root.Position - from).Magnitude < 18 then left = left - 1; E.damage(plr, o, math.floor(n * 0.45)); RS.Event:FireAllClients("arc", from, o.root.Position) end
		end
	end
	RS.Event:FireAllClients("fx", kind, e.model)
end
-- ศัตรูในรัศมีและมุมด้านหน้า (arc = องศาทั้งหมด)
-- plr = คนที่ตี (คู่ดวลใน Duel.lua ถูกตีได้เฉพาะจากคู่ของตัวเอง)
function E.within(pos, look, reach, arc, plr)
	local out, lim = {}, math.cos(math.rad(math.min(arc, 360) / 2))
	for _, e in pairs(E.list) do
		local d = e.root.Position - pos; local flat = Vector3.new(d.X, 0, d.Z); local fat = math.max(0, e.size - 1) * 1.6 + e.reach * 0.3
		if e.hum.Health > 0 and (not e.duel or e.only == plr) and flat.Magnitude < reach + fat and math.abs(d.Y) < 16 + e.size * 2 and (flat.Magnitude < 3 + fat or arc >= 360 or flat.Unit:Dot(look) > lim) then table.insert(out, e) end
	end
	return out
end
function E.blast(plr, pos, radius, dmg)
	for _, e in pairs(E.list) do if (e.root.Position - pos).Magnitude < radius then E.damage(plr, e, dmg) end end
end
---------------- ผีสุ่มที่เกิด ----------------
-- Map.ghosts = จุดดินแห้งนอกเมืองที่ผีเกิดได้ { x, z, ไกลเมืองไหม } (คำนวณใน tools/world.py)
-- lean = เอนไปทางผู้เล่นเสมอ (ผีพายุมีเวลาแค่ลูกเดียว)   far = เอาเฉพาะที่ไกลเมือง   gap = ห่างผู้เล่นอย่างน้อยกี่สตัด
function E.wild(far, gap, lean)
	local who = {}; for _, plr in ipairs(Players:GetPlayers()) do local r = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart"); if r then table.insert(who, r.Position) end end
	-- ครึ่งหนึ่งสุ่มทั้งแผนที่ อีกครึ่งเอนไปทางผู้เล่นคนหนึ่ง จะได้ไม่เดินหาผีจนเช้า
	local by = not far and #who > 0 and (lean or rng:NextNumber() < 0.5) and who[rng:NextInteger(1, #who)]; local best, bd, any
	for _ = 1, lean and 12 or by and 40 or 14 do
		local g = Map.ghosts[rng:NextInteger(1, #Map.ghosts)]; local p = Vector3.new(g[1], 0, g[2]); local ok = not far or g[3] == 1
		if ok then any = any or g end
		for _, w in ipairs(who) do if (Vector3.new(w.X, 0, w.Z) - p).Magnitude < (gap or 90) then ok = false end end
		if ok then for _, e in pairs(E.list) do if (Vector3.new(e.home.X, 0, e.home.Z) - p).Magnitude < 60 then ok = false; break end end end
		if ok and not by then return g end
		if ok then local d = (by - p).Magnitude; if not bd or d < bd then best, bd = g, d end end
	end
	if best or any then return best or any end
	for _, g in ipairs(Map.ghosts) do if g[3] == 1 then return g end end
	return Map.ghosts[1]
end
function E.haunt(kind) local s = G.enemies[kind]; local g = E.wild(kind == "pret", s.boss and 140 or 90, s.storm); return E.spawn(kind, g[1], g[2], 5) end
local function clear(test) for m, e in pairs(E.list) do if test(e.data) then E.list[m] = nil; m:Destroy() end end end
function E.setNight(on)
	if on == E.night then return end
	E.night = on
	if not on then clear(function(d) return (d.ghost or d.night) and not d.storm end); return end
	for _, b in ipairs(Map.bosses) do if G.enemies[b[1]].night then E.boss(b[1]) end end
	task.spawn(function() for k, n in pairs(G.nightGhosts) do for _ = 1, n do if not E.night then return end; E.haunt(k); task.wait() end end end)
end
-- ผีพายุ: Storm.lua เป็นคนเรียก
function E.stormEnd() clear(function(d) return d.storm end) end
function E.storms() local t = {}; for _, e in pairs(E.list) do if e.data.storm and e.hum.Health > 0 then table.insert(t, e) end end; return t end
-- บอกเครื่องผู้เล่นว่าผีอยู่แถวไหน (เควสชี้ไปหาตัวที่ใกล้ที่สุด และจุดผีพายุบนแผนที่)
local function publish()
	local a, b = {}, {}
	for _, e in pairs(E.list) do
		if e.data.ghost and e.hum.Health > 0 and e.model.Parent then local p = e.root.Position; local q = math.floor(p.X / 8 + 0.5) * 8 .. "," .. math.floor(p.Z / 8 + 0.5) * 8; if e.data.storm then table.insert(b, e.kind .. "," .. q) elseif not e.data.boss then table.insert(a, q) end end
	end
	table.sort(a); table.sort(b); workspace:SetAttribute("Haunts", table.concat(a, ";")); workspace:SetAttribute("Omens", table.concat(b, ";"))
end
---------------- ท่าโจมตีของศัตรู ----------------
local function flat(v) return Vector3.new(v.X, 0, v.Z) end
local function face(e, pos)
	local d = flat(pos - e.root.Position)
	if d.Magnitude > 0.5 then e.root.CFrame = CFrame.lookAt(e.root.Position, e.root.Position + d) end
end
local REACH = { spear = 10, glaive = 10.5, long_hilt = 9 }
local function hurt(e, a, n, far)
	if a.hum.Health <= 0 or not a.plr.Parent then return end
	if os.clock() < (e.missTill or 0) and rng:NextNumber() < (e.data.boss and 0.5 or 0.9) then return end -- กาบังตา ตีพลาด
	n = math.floor(n * (os.clock() < (e.weakTill or 0) and 0.6 or 1) + 0.5)
	if a.decoy then a.hum.Health = a.hum.Health - n else E.hurtPlayer(a.plr, a.hum, n, e, far) end
end
-- เล่นท่า: แจ้งทุกคนก่อน (ผู้เล่นเห็นการง้าง) แล้วจึงคิดความเสียหายเมื่อถึงจังหวะ
local function act(e, name, wind, rest, fn, info)
	e.act = (e.act or 0) + 1
	local id = e.act
	e.windAt = os.clock(); e.busy = e.windAt + wind + rest
	e.hum:MoveTo(e.root.Position)
	RS.Event:FireAllClients("eact", e.model, name, wind, rest, info)
	local t = e.tracks[name]
	if t then t:Play(0.1) end
	task.delay(wind, function() if e.act == id and e.hum.Health > 0 and e.model.Parent then fn() end end)
end
E.act, E.face = act, face
local function near(alive, pos, r) local o = {}; for _, a in ipairs(alive()) do if flat(a.root.Position - Vector3.new() - pos).Magnitude < r and math.abs(a.root.Position.Y - a.lift - pos.Y) < 9 + r * 0.3 then table.insert(o, a) end end; return o end
local function strike(e, alive, reach, arc, n)
	local look, lim = e.root.CFrame.LookVector, math.cos(math.rad(arc / 2))
	for _, a in ipairs(near(alive, e.root.Position - Vector3.new(0, e.stand - 3, 0), reach)) do
		local d = flat(a.root.Position - e.root.Position)
		if d.Magnitude < 2.5 * e.size or d.Unit:Dot(look) > lim then hurt(e, a, n) end
	end
end
local MOVES = {}
function MOVES.swing(e, a, alive) local r = 6.5 * e.size + 2; act(e, "swing", e.data.boss and 0.62 or e.data.wind or 0.46, 0.5, function() strike(e, alive, r, 130, e.data.damage) end); return 1.5 end
function MOVES.slam(e, a, alive)
	local r = 9 + 5 * e.size
	act(e, "slam", 1.15, 0.8, function() for _, x in ipairs(near(alive, e.root.Position - Vector3.new(0, e.stand - 3, 0), r)) do hurt(e, x, e.data.damage * 1.5) end; RS.Event:FireAllClients("quake", e.root.Position - Vector3.new(0, e.stand, 0), r) end, { r = r })
	return 3
end
function MOVES.spin(e, a, alive)
	local r = 8 * e.size + 1
	act(e, "spin", 0.75, 0.9, function() for _ = 1, 2 do strike(e, alive, r, 360, e.data.damage); task.wait(0.35) end end, { r = r })
	return 2.6
end
function MOVES.charge(e, a, alive)
	local dir = flat(a.root.Position - e.root.Position); if dir.Magnitude < 1 then return end
	dir = dir.Unit; local far, wide = 46, 3.4 * e.size + 1
	act(e, "charge", 0.95, 1.1, function()
		local hit, t0 = {}, os.clock()
		while os.clock() - t0 < 0.6 and e.hum.Health > 0 and e.model.Parent do
			e.root.AssemblyLinearVelocity = dir * (far / 0.6) + Vector3.new(0, math.min(e.root.AssemblyLinearVelocity.Y, 2), 0)
			for _, x in ipairs(near(alive, e.root.Position - Vector3.new(0, e.stand - 3, 0), wide + 2)) do if not hit[x.plr] then hit[x.plr] = true; hurt(e, x, e.data.damage * 1.25) end end
			task.wait()
		end
		if e.model.Parent then e.root.AssemblyLinearVelocity = Vector3.new() end
	end, { dir = dir, far = far, wide = wide })
	return 3
end
function MOVES.blink(e, a)
	act(e, "blink", 0.55, 0.35, function()
		local b = a.root.Position - a.root.CFrame.LookVector * 7; local y = E.groundAt(b.X, b.Z, a.root.Position.Y + 14)
		e.root.CFrame = CFrame.lookAt(Vector3.new(b.X, y + e.stand, b.Z), Vector3.new(a.root.Position.X, y + e.stand, a.root.Position.Z)); e.nextHit = os.clock() + 0.35
	end)
	return 0.4
end
-- ลูกไฟอาคมหรือก้อนหิน: บอกวงที่จะตก แล้วค่อยลง
local function rain(name, n, r, power) return function(e, a, alive)
	act(e, name, 0.9, 1, function()
		for i = 1, n do
			if os.clock() < (e.jamTill or 0) then return end -- มหาอุด
			local x = alive()[1] and alive()[(i - 1) % #alive() + 1] or a; local p = x.root.Position + flat(x.root.AssemblyLinearVelocity) * 0.5 + Vector3.new(rng:NextNumber(-5, 5), 0, rng:NextNumber(-5, 5))
			if (p - e.root.Position).Magnitude > 90 then p = e.root.Position + (p - e.root.Position).Unit * 40 end
			local y = E.groundAt(p.X, p.Z, x.root.Position.Y + 8); local at = Vector3.new(p.X, y, p.Z)
			RS.Event:FireAllClients("fall", name, e.root.Position + Vector3.new(0, 3 * e.size, 0), at, r, 0.95)
			task.delay(0.95, function() if e.model.Parent then for _, v in ipairs(near(alive, at, r)) do hurt(e, v, e.data.damage * power, true) end end end)
			task.wait(0.28)
		end
	end)
	return 3.4
end end
MOVES.orbs, MOVES.rocks = rain("orbs", 5, 7, 0.8), rain("rocks", 6, 10, 0.9)
function MOVES.call(e)
	local n = 0; for _, x in pairs(E.list) do if x.boss == e then n = n + 1 end end
	if n >= 3 then return end
	act(e, "call", 0.9, 0.7, function()
		for _ = 1, 2 do local x = E.spawn(e.data.calls, e.root.Position.X, e.root.Position.Z, 14, E.roof(e.kind) or e.root.Position.Y + 20); x.boss = e; x.home = e.home end
	end)
	return 2
end
---------------- ท่าของเปรตยักษ์และผีพายุ ----------------
local V3 = Vector3.new
local function feet(e) return e.root.Position - V3(0, e.stand - 3, 0) end
local function push(e, x, n, v) -- ตีแล้วดึงหรือผลัก (ถ้าหลบหรือกันได้จะไม่โดน)
	local h = x.hum.Health; hurt(e, x, n, true)
	if x.hum.Health < h and not x.decoy and x.plr.Character and not x.plr.Character:GetAttribute("Mount") then RS.Event:FireClient(x.plr, "yank", v) end
end
-- สายฟ้าลงหนึ่งจุด บอกวงก่อน
local function zap(e, alive, p, r, t, power, once)
	local y = E.groundAt(p.X, p.Z, e.root.Position.Y + 14); local at = V3(p.X, y, p.Z)
	RS.Event:FireAllClients("fall", "zap", at, at, r, t)
	task.delay(t, function() if e.model.Parent and e.hum.Health > 0 then for _, x in ipairs(near(alive, at + V3(0, 3, 0), r)) do if not (once and once[x.plr]) then if once then once[x.plr] = true end; hurt(e, x, e.data.damage * power, true) end end end end)
end
function MOVES.zap(e, a, alive)
	act(e, "zap", 0.7, 1.7, function()
		for i = 1, 6 do
			if os.clock() < (e.jamTill or 0) or e.hum.Health <= 0 then return end
			local all = alive(); local x = all[1] and all[(i - 1) % #all + 1] or a; local p = x.root.Position + flat(x.root.AssemblyLinearVelocity) * (i % 2 == 0 and 0.7 or 0)
			if (p - e.root.Position).Magnitude < 90 then zap(e, alive, p, 6.5, 0.85, 0.85) end
			task.wait(0.3)
		end
	end)
	return 3
end
-- ฟ้าลงเป็นวงขยายออก: วิ่งเข้าหาตัวผีหรือลอดช่องระหว่างวง
function MOVES.thunder(e, a, alive)
	act(e, "thunder", 1, 1.8, function()
		local c = feet(e)
		for k, ring in ipairs({ { 9, 5 }, { 19, 9 }, { 30, 13 } }) do
			if e.hum.Health <= 0 then return end
			local once, turn = {}, rng:NextNumber(0, 6); for i = 1, ring[2] do local g = turn + i * 2 * math.pi / ring[2]; zap(e, alive, c + V3(math.cos(g) * ring[1], 0, math.sin(g) * ring[1]), 5, 0.7, 1.1, once) end
			task.wait(0.55)
		end
	end, { r = 6 })
	return 4
end
MOVES.pool = rain("pool", 5, 7.5, 0.8)
-- ผมพรายฉุดทุกคนรอบตัวเข้ามา แล้วตะปบต่อทันที
function MOVES.pull(e, a, alive)
	act(e, "pull", 1.05, 0.35, function()
		for _, x in ipairs(near(alive, feet(e), 28)) do local d = flat(e.root.Position - x.root.Position); if d.Magnitude > 3 then push(e, x, e.data.damage * 0.6, d.Unit * math.min(78, d.Magnitude * 3.2) + V3(0, 16, 0)) end end
		e.nextHit = os.clock() + 0.4
	end, { r = 28 })
	return 0.1
end
-- เสียงหวีดของเปรต: ผลักทุกคนกระเด็น
function MOVES.wail(e, a, alive)
	act(e, "wail", 1.35, 0.8, function()
		for _, x in ipairs(near(alive, feet(e), 34)) do local d = flat(x.root.Position - e.root.Position); push(e, x, e.data.damage * 0.8, (d.Magnitude > 0.5 and d.Unit or V3(1, 0, 0)) * 62 + V3(0, 26, 0)) end
		RS.Event:FireAllClients("quake", e.root.Position - V3(0, e.stand, 0), 34)
	end, { r = 34 })
	return 3.4
end
-- กระโดดลงใส่จุดที่ผู้เล่นยืน n ครั้งติดกัน   suck = ดูดเลือดเมื่อโดน
local function leap(e, a, alive, n, r, power, suck)
	local to = a.root.Position + flat(a.root.AssemblyLinearVelocity) * 0.25; local d = flat(to - e.root.Position); if d.Magnitude > 48 then to = e.root.Position + d.Unit * 48; d = flat(to - e.root.Position) end
	local y = E.groundAt(to.X, to.Z, e.root.Position.Y + 14); local at = V3(to.X, y, to.Z); face(e, to)
	act(e, "leap", n == 3 and 0.85 or 0.62, 0.95, function()
		local t0, T = os.clock(), 0.42; local v = flat(at - e.root.Position) / T
		while os.clock() - t0 < T and e.hum.Health > 0 and e.model.Parent do local u = (os.clock() - t0) / T; e.root.AssemblyLinearVelocity = v + V3(0, 90 * (1 - 2 * u), 0); task.wait() end
		if not e.model.Parent or e.hum.Health <= 0 then return end
		e.root.AssemblyLinearVelocity = V3(0, -20, 0)
		for _, x in ipairs(near(alive, at + V3(0, 3, 0), r)) do
			local h = x.hum.Health; hurt(e, x, e.data.damage * power)
			if suck and x.hum.Health < h then e.hum.Health = math.min(e.hum.MaxHealth, e.hum.Health + e.hum.MaxHealth * suck); RS.Event:FireAllClients("fx", "drain", e.model) end
		end
		RS.Event:FireAllClients("quake", at, r)
		local b = n > 1 and a.hum.Health > 0 and a.plr.Parent and a.root.Parent and flat(a.root.Position - e.root.Position).Magnitude < 60
		if b then task.wait(0.12); if e.hum.Health > 0 and e.model.Parent then leap(e, a, alive, n - 1, r, power, suck) end else e.nextHit = os.clock() + 1.6 end
	end, { r = r, at = at })
	return 2.4
end
function MOVES.leap(e, a, alive) return leap(e, a, alive, 1, 9, 1.2, 0.03) end
-- จ่าฝูงลิง: กระโดดทุบ และปาของจากถุง
function MOVES.pounce(e, a, alive) return leap(e, a, alive, 1, 8, 1.1) end
MOVES.loot = rain("loot", 4, 6, 0.75)
function MOVES.hop(e, a, alive) return leap(e, a, alive, 3, 9, 0.95) end
-- ฟันสามจังหวะ จังหวะสุดท้ายหนักและกว้าง
function MOVES.combo(e, a, alive)
	local function cut(i)
		if e.hum.Health <= 0 or not e.model.Parent then return end
		local r = 6.5 * e.size + (i == 3 and 4 or 1.5); local wind = i == 1 and 0.6 or i == 2 and 0.36 or 0.6
		if i > 1 and a.root.Parent then face(e, a.root.Position) end
		local d = a.root.Parent and flat(a.root.Position - e.root.Position) or V3()
		if i > 1 and d.Magnitude > r * 0.7 then e.root.AssemblyLinearVelocity = d.Unit * math.min(46, (d.Magnitude - r * 0.5) * 4) end
		act(e, "swing", wind, i == 3 and 0.9 or 0.3, function() strike(e, alive, r, i == 3 and 200 or 130, e.data.damage * (i == 3 and 1.3 or 0.8)); if i < 3 then cut(i + 1) else RS.Event:FireAllClients("quake", e.root.Position - V3(0, e.stand, 0), r); e.nextHit = os.clock() + 1.7 end end, i == 3 and { r = r } or nil)
	end
	cut(1); return 2.4
end
-- ขว้างขวานฟ้าไปเป็นเส้นตรงแล้ววกกลับ
function MOVES.axe(e, a, alive)
	local dir = flat(a.root.Position - e.root.Position); if dir.Magnitude < 1 then return end
	dir = dir.Unit; local far, wide, T = 64, 5.5, 1.3
	act(e, "axe", 1, T + 0.3, function()
		local from = feet(e); RS.Event:FireAllClients("axe", from, dir, far, T); local t0, hit = os.clock(), { {}, {} }
		while os.clock() - t0 < T and e.hum.Health > 0 and e.model.Parent do
			local u = (os.clock() - t0) / T; local way = u < 0.5 and 1 or 2; local p = from + dir * far * math.sin(math.pi * u)
			for _, x in ipairs(near(alive, p, wide)) do if not hit[way][x.plr] then hit[way][x.plr] = true; hurt(e, x, e.data.damage * 1.15, true) end end
			task.wait()
		end
	end, { dir = dir, far = far, wide = wide })
	return 3
end
local WHEN = { -- ระยะที่ใช้ท่าได้ { ใกล้สุด, ไกลสุด }
	zap = { 0, 70 }, thunder = { 0, 30 }, pool = { 0, 60 }, pull = { 0, 27 }, wail = { 0, 32 }, leap = { 4, 48 }, pounce = { 9, 44 }, loot = { 10, 60 }, hop = { 0, 50 }, axe = { 5, 62 },
}
local function choose(e, a, dist)
	local list = {}
	for _, n in ipairs(e.data.moves) do
		local ok = e.lastMove ~= n or n == "swing"
		if n == "swing" or n == "spin" then ok = ok and dist < 6.5 * e.size + 1 elseif n == "slam" then ok = ok and dist < 8 + 4 * e.size elseif n == "charge" then ok = ok and dist > 14 and dist < 60 elseif n == "blink" then ok = ok and dist > 16 elseif n == "call" then ok = ok and e.hum.Health < e.hum.MaxHealth * 0.65 elseif n == "combo" then ok = dist < 6.5 * e.size + 3 elseif WHEN[n] then ok = ok and dist > WHEN[n][1] and dist < WHEN[n][2] end
		if (n == "orbs" or n == "rocks" or n == "zap" or n == "thunder" or n == "pool") and os.clock() < (e.jamTill or 0) then ok = false end
		if ok then for _ = 1, n == "swing" and 2 or 1 do table.insert(list, n) end end
	end
	return list[1] and list[rng:NextInteger(1, #list)]
end

-- ธนู: เล็งตอนปล่อย ลูกศรบินไป ใครขยับหลบทันก็พ้น
local sight = RaycastParams.new(); sight.FilterType = Enum.RaycastFilterType.Exclude; sight.RespectCanCollide = true
local function clear(e, to)
	local skip = { folder }; for _, p in ipairs(Players:GetPlayers()) do if p.Character then table.insert(skip, p.Character) end end
	sight.FilterDescendantsInstances = skip; local from = e.root.Position + Vector3.new(0, 1, 0); return workspace:Raycast(from, to - from, sight), from
end
local function shoot(e, a, alive)
	act(e, "swing", 0.95, 0.6, function()
		local to = a.root.Position; local d = to - e.root.Position; if d.Magnitude > e.data.shoot + 25 then return end
		local hit, from = clear(e, to); if hit then to = hit.Position end
		local t = math.max(0.12, (to - from).Magnitude / 95); RS.Event:FireAllClients("arrow", from, to, t, e.data.stone)
		if not hit then task.delay(t, function() if e.model.Parent then for _, x in ipairs(alive()) do if (x.root.Position - to).Magnitude < 3.4 then hurt(e, x, e.data.damage, true); break end end end end) end
	end)
	e.nextHit = e.busy + rng:NextNumber(0.9, 1.8)
end
local led = {}
function E.start()
	for _, c in ipairs(Map.camps) do
		for _ = 1, c.n do E.spawn(c.kind, c.pos[1], c.pos[2], c.r, E.roof(c.kind), c) end
		for _, f in ipairs(G.forms[c.kind] or {}) do if f.lead and not led[c.kind] then led[c.kind] = true; E.spawn(c.kind, c.pos[1], c.pos[2], c.r * 0.4, E.roof(c.kind), c, "lead") end end
	end
	for _, b in ipairs(Map.bosses) do E.boss(b[1]) end
	local function alive()
		local t = {}
		for _, plr in ipairs(Players:GetPlayers()) do
			local c = plr.Character
			local r, h = c and c:FindFirstChild("HumanoidRootPart"), c and c:FindFirstChildOfClass("Humanoid")
			if r and h and h.Health > 0 and E.veil(plr) ~= math.huge then table.insert(t, { plr = plr, root = r, hum = h, lift = c:GetAttribute("Mount") and G.mounts[c:GetAttribute("Mount")].lift or 0, veil = E.veil(plr) }) end
		end
		for _, x in ipairs(E.decoys) do if x.hum.Health > 0 and x.plr.Parent then table.insert(t, x) end end
		return t
	end
	task.spawn(function() while true do publish(); task.wait(2) end end)
	task.spawn(function()
		while true do
			task.wait(0.12)
			local all, now, crowd = alive(), os.clock(), {}
			for _, e in pairs(E.list) do if now < e.busy and e.target and not e.data.boss then crowd[e.target] = (crowd[e.target] or 0) + 1 end end
			for m, e in pairs(E.list) do
				if e.duel then -- ผู้เล่นที่กำลังดวล ไม่ใช่ศัตรูที่เกมบังคับ
				elseif not m.Parent or e.root.Position.Y < -60 then
					E.list[m] = nil; m:Destroy()
					-- เกิดใหม่หลังวนรายการเสร็จ ไม่แก้ตารางระหว่างวน
					if e.camp then task.defer(E.spawn, e.camp.kind, e.camp.pos[1], e.camp.pos[2], e.camp.r, E.roof(e.camp.kind), e.camp, e.data.lead and "lead" or nil) elseif e.data.roam then task.defer(E.haunt, e.kind) elseif e.data.boss then task.defer(E.boss, e.kind) end
				elseif now >= e.busy and e.hum.Health > 0 then
					local s, boss = e.data, e.data.boss
					e.hum.WalkSpeed = s.speed * (s.frenzy and e.hum.Health < e.hum.MaxHealth * 0.45 and 1.3 or 1) * (now < (e.rootTill or 0) and 0 or now < (e.slowTill or 0) and 0.5 or now < (e.dragTill or 0) and 0.8 or 1)
					local best, bd = nil, boss and 75 or (e.target and 90 or 48)
					for _, a in ipairs(all) do
						local d = (a.root.Position - Vector3.new(0, a.lift + 3 - e.stand, 0) - e.root.Position).Magnitude * (e.target ~= a.plr and a.veil or 1)
						if d < bd then best, bd = a, d end
					end
					if best and best.veil ~= 1 then bd = (best.root.Position - Vector3.new(0, best.lift + 3 - e.stand, 0) - e.root.Position).Magnitude end
					-- ถูกท้ารบ: ตีคนท้าก่อน
					if now < (e.tauntTill or 0) then for _, a in ipairs(all) do if a.plr == e.taunt then local d = (a.root.Position - Vector3.new(0, a.lift + 3 - e.stand, 0) - e.root.Position).Magnitude; if d < 90 then best, bd = a, d end end end end
					-- ทัพที่กำลังบุก (Siege.lua) มุ่งไปหาด่าน สนใจเฉพาะคนที่ขวางทางหรือเพิ่งตีมัน
					if best and (e.flee or e.march and not boss and bd > 13 and now - (e.hitAt or -99) > 5) then best = nil end
					local away = (e.root.Position - e.home).Magnitude
					if away > (boss and 85 or 130) then
						e.target = nil; e.hum:MoveTo(e.home)
						if boss then e.hum.Health = math.min(e.hum.MaxHealth, e.hum.Health + e.hum.MaxHealth * 0.01) end -- หนีออกจากลาน บอสจะฟื้นเลือด
					elseif best and not boss and now < (e.fearTill or 0) then -- กลัว วิ่งหนี
						local d = flat(e.root.Position - best.root.Position); e.hum:MoveTo(e.root.Position + (d.Magnitude > 0.1 and d.Unit or Vector3.xAxis) * 18)
					elseif best then
						if e.data.boss then e.target = best.plr end
						local arm = G.foeArms[m:GetAttribute("Weapon") or ""]
						local reach = (REACH[m:GetAttribute("Weapon") or ""] or arm and arm.reach or 6) * (boss and e.size * 0.8 or 1) + e.reach
						local move = boss and now > e.nextHit and choose(e, best, bd)
						if move then
							face(e, best.root.Position)
							local wait = MOVES[move](e, best, alive)
							if wait then e.lastMove = move; e.nextHit = e.busy + wait * (e.hum.Health < e.hum.MaxHealth * 0.4 and 0.45 or 0.8) end
						elseif s.shoot and now > e.nextHit and bd < s.shoot and (crowd[best.plr] or 0) < 3 and not clear(e, best.root.Position) then
							crowd[best.plr] = (crowd[best.plr] or 0) + 1; e.target = best.plr; face(e, best.root.Position); shoot(e, best, alive)
						elseif s.shoot and bd < 13 then -- โดนประชิด ถอยออก
							local d = flat(e.root.Position - best.root.Position); e.hum:MoveTo(e.root.Position + (d.Magnitude > 0.1 and d.Unit or Vector3.xAxis) * 12)
						elseif s.shoot and bd < s.shoot * 0.8 and not clear(e, best.root.Position) then e.hum:MoveTo(e.root.Position); face(e, best.root.Position)
						elseif s.lead and bd < 11 and now > e.nextHit and now > (e.nextSlam or 0) and (crowd[best.plr] or 0) < 2 then -- หัวหน้าทุบพื้น มีวงเตือน
							crowd[best.plr] = (crowd[best.plr] or 0) + 1; e.target = best.plr; face(e, best.root.Position); e.nextSlam = now + rng:NextNumber(7, 11)
							act(e, "slam", 1.0, 0.7, function() local g = e.root.Position - Vector3.new(0, e.stand - 3, 0); for _, x in ipairs(near(alive, g, 11)) do hurt(e, x, s.damage * 1.4) end; RS.Event:FireAllClients("quake", e.root.Position - Vector3.new(0, e.stand, 0), 11) end, { r = 11 })
							e.nextHit = e.busy + rng:NextNumber(0.6, 1.2)
						elseif not boss and not s.shoot and bd < reach and now > e.nextHit and (crowd[best.plr] or 0) < 2 then
							crowd[best.plr] = (crowd[best.plr] or 0) + 1; e.target = best.plr
							face(e, best.root.Position)
							act(e, "swing", s.wind or 0.46, 0.45, function() strike(e, alive, reach + 1.5, 110, s.damage) end)
							e.nextHit = e.busy + rng:NextNumber(0.5, 1.3)
						elseif bd > reach * 0.8 then e.hum:MoveTo(best.root.Position)
						elseif not boss and now < e.nextHit then
							-- รอจังหวะ: เดินวนรอบผู้เล่น
							local d = flat(e.root.Position - best.root.Position); d = d.Magnitude > 0.1 and d.Unit or Vector3.xAxis
							e.side = e.side or (rng:NextNumber() < 0.5 and 1 or -1)
							e.hum:MoveTo(best.root.Position + (d + d:Cross(Vector3.yAxis) * 0.7 * e.side).Unit * (reach + 1.5))
						else e.hum:MoveTo(e.root.Position) end
					elseif e.march then e.target = nil; e.march(e, now)
					elseif now > e.nextWander then
						e.target = nil
						e.nextWander = now + rng:NextNumber(4, 9)
						e.hum:MoveTo(e.home + Vector3.new(rng:NextNumber(-14, 14), 0, rng:NextNumber(-14, 14)))
						if boss and e.hum.Health < e.hum.MaxHealth then e.hum.Health = math.min(e.hum.MaxHealth, e.hum.Health + e.hum.MaxHealth * 0.06) end
					end
				end
			end
		end
	end)
end
return E
