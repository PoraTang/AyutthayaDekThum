-- รูปย่อ 3 มิติในช่องของหน้าจอ: อาวุธใช้โมเดลจริง ส่วนแร่ ของ และชุด ประกอบจากก้อนง่าย ๆ ตามสีใน GameData
local RS = game:GetService("ReplicatedStorage")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local Glow = require(script.Parent:WaitForChild("Glow"))
local T = {}
local V3, CF, ANG, rad = Vector3.new, CFrame.new, CFrame.Angles, math.rad
local function view(parent, light)
	local v = Instance.new("ViewportFrame")
	v.Name, v.BackgroundTransparency, v.AnchorPoint, v.Position, v.Size = "Thumb", 1, Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, 0.5), UDim2.fromScale(0.88, 0.88)
	v.Ambient, v.LightColor, v.LightDirection = Color3.fromRGB(150, 152, 160), Color3.fromRGB(255, 250, 240), light or V3(-1, -1.6, -0.7)
	local c = Instance.new("Camera"); c.FieldOfView = 20; c.Parent = v; v.CurrentCamera = c
	v.Parent = parent
	return v, c
end
local TAN = math.tan(rad(10))
function T.weapon(id, parent, lv)
	local set = RS:WaitForChild("Assets"):WaitForChild("Weapons"):FindFirstChild(id)
	local v, cam = view(parent, V3(-1, -0.8, 0.5))
	if not (set and set:FindFirstChild("Main")) then return v end
	local lo, hi = Vector3.one * 1e3, Vector3.one * -1e3
	local function add(src, turn)
		for _, p in ipairs(src:GetDescendants()) do
			if p:IsA("BasePart") and p.Transparency < 1 then
				local c = p:Clone()
				if turn then c.CFrame = turn * p.CFrame else lo, hi = lo:Min(p.Position - Vector3.one * 0.1), hi:Max(p.Position + Vector3.one * 0.1) end
				for _, x in ipairs(c:GetChildren()) do if not x:IsA("DataModelMesh") then x:Destroy() end end
				c.Anchored = true; c.Parent = v
			end
		end
	end
	add(set.Main)
	local mid = (lo + hi) / 2
	local g = Glow.of(set.Main, lv); if g then add(g, CF()) end
	local off = set:FindFirstChild("Off")
	if off then local turn = CF(mid) * ANG(rad(88), 0, 0) * CF(-mid); add(off, turn); local o = Glow.of(off, lv); if o then add(o, turn) end end
	local len = math.max(hi.Z - lo.Z, hi.Y - lo.Y)
	-- มองจากด้านข้าง เอียงให้ปลายชี้ขึ้นขวา
	cam.CFrame = CFrame.lookAt(mid + V3(len * (off and 0.43 or 0.39) / TAN, 0, 0), mid) * ANG(0, 0, rad(-45))
	if (G.weapons[id] or {}).style == "crossbow" then cam.CFrame = CFrame.lookAt(V3(0, 1.95 / TAN, -0.15), V3(0, 0, -0.15), V3(-1, 0, 0)) * ANG(0, 0, rad(-45)) end -- หน้าไม้มองจากด้านบน จึงเห็นคันกางออก
	return v
end

-- ม้าทั้งตัว หันหัวไปทางขวา
function T.horse(kind, parent)
	local v, cam = view(parent, V3(-0.7, -1.2, 0.9)); v.Size = UDim2.fromScale(1, 1)
	local src = RS:WaitForChild("Assets"):FindFirstChild(kind .. "Mount"); if not src then return v end
	local lo, hi = Vector3.one * 1e3, Vector3.one * -1e3
	for _, p in ipairs(src:GetDescendants()) do
		if p:IsA("BasePart") and p.Transparency < 1 then
			local c = p:Clone(); for _, x in ipairs(c:GetChildren()) do if not x:IsA("DataModelMesh") then x:Destroy() end end
			c.Anchored = true; c.Parent = v; lo, hi = lo:Min(p.Position), hi:Max(p.Position)
		end
	end
	local mid = (lo + hi) / 2
	cam.CFrame = CFrame.lookAt(mid + V3(0.76, 0.22, -0.62).Unit * (hi.Y - lo.Y + 1.6) * 0.56 / TAN, mid)
	return v
end

local function block(v, size, cf, color, o)
	local p = Instance.new("Part"); p.Anchored, p.Size, p.CFrame, p.Color, p.Material = true, size, cf, color, Enum.Material.SmoothPlastic
	for k, x in pairs(o or {}) do p[k] = x end
	p.Parent = v
	return p
end
local BALL, CYL = { Shape = Enum.PartType.Ball }, { Shape = Enum.PartType.Cylinder }
local ROCK = Color3.fromRGB(86, 88, 96)
local function ore(v, c)
	block(v, V3(1.7, 1.2, 1.5), ANG(0.2, 0.5, 0.15), c:Lerp(ROCK, 0.25)); block(v, V3(1.1, 1.1, 1.1), CF(0.75, -0.1, 0.45) * ANG(0.6, 0.2, 0.5), c)
	block(v, V3(0.9, 0.9, 0.9), CF(-0.7, 0.35, 0.35) * ANG(0.3, 0.9, 0.7), c:Lerp(Color3.new(1, 1, 1), 0.22)); block(v, V3(0.6, 0.6, 0.6), CF(0.2, 0.75, 0.2) * ANG(0.8, 0.3, 0.2), c:Lerp(Color3.new(1, 1, 1), 0.35))
end
local function gem(v, c)
	-- ลูกบาศก์ตั้งบนมุม เห็นเป็นอัญมณีหกเหลี่ยมสามเฉด
	block(v, V3(1.55, 1.55, 1.55), CF(-0.15, 0.15, 0) * ANG(rad(-35.26), 0, 0) * ANG(0, 0, rad(45)), c)
	block(v, V3(0.62, 0.62, 0.62), CF(1.15, -0.95, 0.9) * ANG(rad(-35.26), 0, 0) * ANG(0, 0, rad(45)), c:Lerp(Color3.new(1, 1, 1), 0.3))
end
local function crystal(v, c)
	for _, s in ipairs({ { 0, 2.3, 0, 0 }, { 0.62, 1.5, 0.2, -0.35 }, { -0.62, 1.3, 0.25, 0.4 } }) do
		local cf = CF(s[1], s[2] / 2 - 1.1, s[3]) * ANG(0, 0, s[4])
		block(v, V3(0.6, s[2], 0.6), cf * ANG(0, 0.78, 0), c:Lerp(Color3.new(1, 1, 1), s[1] == 0 and 0.15 or 0)); block(v, V3(0.42, 0.42, 0.42), cf * CF(0, s[2] / 2, 0) * ANG(0, 0.78, 0) * ANG(0.78, 0, 0.6), c:Lerp(Color3.new(1, 1, 1), 0.4))
	end
end
local function pot(v, c)
	block(v, V3(1.9, 1.9, 1.9), CF(0, -0.25, 0), c, BALL); block(v, V3(0.55, 0.9, 0.9), CF(0, 0.75, 0) * ANG(0, 0, rad(90)), c:Lerp(Color3.new(), 0.15), CYL); block(v, V3(0.2, 1.15, 1.15), CF(0, 1.05, 0) * ANG(0, 0, rad(90)), Color3.fromRGB(226, 196, 130), CYL)
end
local SHAPE = {
	ruby = gem, emerald = gem, topaz = gem, quartz = crystal, namphi = crystal, leklai = crystal, star = crystal, tonic = pot, lacquer = pot,
	wood = function(v, c) for i, s in ipairs({ { -0.5, -0.45 }, { 0.5, -0.45 }, { 0, 0.4 } }) do block(v, V3(2.6, 0.95, 0.95), CF(0, s[2], s[1]), c:Lerp(Color3.new(1, 1, 1), i * 0.05), CYL); block(v, V3(2.64, 0.66, 0.66), CF(0, s[2], s[1]), Color3.fromRGB(222, 180, 126), CYL) end end,
	leather = function(v, c) block(v, V3(2.2, 0.28, 1.7), ANG(0, 0.3, 0), c); block(v, V3(2, 0.28, 1.5), CF(0.1, 0.3, 0) * ANG(0, 0.1, 0), c:Lerp(Color3.new(1, 1, 1), 0.12)); block(v, V3(0.6, 0.7, 1.72), CF(-0.9, 0.35, 0) * ANG(0, 0.3, 0), c:Lerp(Color3.new(), 0.12)) end,
	cord = function(v, c) for i = 0, 2 do block(v, V3(0.42, 2.1 - i * 0.25, 2.1 - i * 0.25), CF(0, i * 0.4 - 0.4, 0) * ANG(0, 0, rad(90)), c:Lerp(Color3.new(1, 1, 1), i * 0.12), CYL) end; block(v, V3(0.46, 0.8, 0.8), CF(0, 0.45, 0) * ANG(0, 0, rad(90)), c:Lerp(Color3.new(), 0.45), CYL) end,
	powder = function(v) block(v, V3(2, 1.7, 1.7), ANG(0, 0, rad(90)), Color3.fromRGB(132, 88, 54), CYL); for _, y in ipairs({ -0.6, 0.6 }) do block(v, V3(0.22, 1.8, 1.8), CF(0, y, 0) * ANG(0, 0, rad(90)), Color3.fromRGB(70, 72, 78), CYL) end; block(v, V3(0.1, 1.3, 1.3), CF(0, 1, 0) * ANG(0, 0, rad(90)), Color3.fromRGB(44, 42, 42), CYL) end,
	herb = function(v, c) for i = -2, 2 do block(v, V3(0.42, 1.7, 0.16), ANG(0, i * 0.5, 0) * ANG(0, 0, -i * 0.42) * CF(0, 0.55, 0), c:Lerp(Color3.new(1, 1, 1), 0.08 * math.abs(i))) end; block(v, V3(0.3, 0.6, 0.3), CF(0, -0.5, 0), Color3.fromRGB(214, 176, 110)) end,
	meal = function(v, c) block(v, V3(2, 2, 2), CF(0, 0, 0), c, BALL); block(v, V3(1.25, 2.12, 2.12), CF(0, -0.55, 0) * ANG(0, 0, rad(90)), Color3.fromRGB(86, 146, 74), CYL); block(v, V3(0.16, 2.3, 2.3), CF(0, 0, 0) * ANG(0, 0, rad(90)), Color3.fromRGB(196, 160, 96), CYL) end,
	turtle = function(v, c) block(v, V3(2.3, 1.7, 2), CF(0, 0, 0), c, BALL); block(v, V3(2.5, 0.35, 2.1), CF(0, -0.25, 0), c:Lerp(Color3.new(), 0.3)); block(v, V3(0.8, 0.7, 0.7), CF(1.5, 0.05, 0), c:Lerp(Color3.new(1, 1, 1), 0.25), BALL); for _, x in ipairs({ -0.8, 0.8 }) do for _, z in ipairs({ -0.9, 0.9 }) do block(v, V3(0.6, 0.35, 0.7), CF(x, -0.6, z), c:Lerp(Color3.new(1, 1, 1), 0.2)) end end end,
	soul = function(v, c) block(v, V3(1.7, 1.7, 1.7), CF(0, -0.2, 0), c, BALL); block(v, V3(0.8, 0.8, 0.8), CF(0.5, 0.85, 0), c:Lerp(Color3.new(1, 1, 1), 0.4), BALL); block(v, V3(0.45, 0.45, 0.45), CF(0.2, 1.4, 0), Color3.new(1, 1, 1), BALL) end,
	t_tiger = function(v, c) for i = 0, 5 do block(v, Vector3.one * (0.95 - i * 0.14), CF(0.55 - i * 0.05 - (i * i) * 0.045, 1 - i * 0.45, 0) * ANG(0, 0, i * 0.12), c:Lerp(Color3.new(1, 1, 1), i * 0.06)) end end,
	t_general = function(v, c) block(v, V3(0.35, 2.1, 2.1), ANG(0, 0, rad(90)) * ANG(0, 0, 0), Color3.fromRGB(236, 186, 74), CYL); block(v, V3(0.42, 1.5, 1.5), ANG(0, 0, rad(90)), c, CYL); block(v, V3(0.7, 0.6, 0.7), ANG(0, 0.78, 0), Color3.fromRGB(255, 214, 110)) end,
	t_spirit = function(v, c) block(v, V3(1.7, 1.7, 1.7), CF(), c, BALL); for i = 0, 5 do block(v, Vector3.one * 0.36, ANG(0.4, i * 1.047, 0) * CF(0, 0, 1.2), c:Lerp(Color3.new(1, 1, 1), 0.5), BALL) end end,
	t_giant = function(v, c) block(v, V3(1.5, 1.5, 1.1), CF(0, -0.15, 0) * ANG(0, 0, rad(45)), c); block(v, V3(1.45, 1.45, 1.45), CF(-0.55, 0.5, 0), c, BALL); block(v, V3(1.45, 1.45, 1.45), CF(0.55, 0.5, 0), c, BALL) end,
}
-- อาวุธตั้งบนทั่งตีเหล็ก ใช้ในหน้าตีบวก
function T.forge(id, parent, lv)
	local set = RS:WaitForChild("Assets"):WaitForChild("Weapons"):FindFirstChild(id)
	local v, cam = view(parent, V3(-1, -0.9, -0.5)); v.Size = UDim2.fromScale(1, 1)
	if not (set and set:FindFirstChild("Main")) then return v end
	local lo, hi, got = Vector3.one * 1e3, Vector3.one * -1e3, {}
	local function add(src, turn, count)
		for _, p in ipairs(src:GetDescendants()) do
			if p:IsA("BasePart") and p.Transparency < 1 then
				local c = p:Clone(); for _, x in ipairs(c:GetChildren()) do if not x:IsA("DataModelMesh") then x:Destroy() end end
				c.Anchored, c.CFrame = true, turn * p.CFrame; c.Parent = v; table.insert(got, c)
				if count then lo, hi = lo:Min(c.Position), hi:Max(c.Position) end
			end
		end
	end
	for n, name in ipairs({ "Main", "Off" }) do
		local src = set:FindFirstChild(name)
		if src then local turn = CF(0, 0, n == 1 and 0 or -0.5) * ANG(rad(n == 1 and -12 or 12), 0, 0) * ANG(rad(90), 0, 0) * ANG(0, 0, (G.weapons[id] or {}).style == "crossbow" and rad(90) or 0); add(src, turn, true); local g = Glow.of(src, lv); if g then add(g, turn) end end
	end
	local len = hi.Y - lo.Y; local k = len / 4.4; local mid = (lo.Z + hi.Z) / 2
	local y = lo.Y - 0.35 * k
	local iron, wood = Color3.fromRGB(58, 62, 74), Color3.fromRGB(92, 52, 32)
	block(v, V3(1.1, 0.5, 2.3) * k, CF(0, y - 0.25 * k, mid), iron); block(v, V3(0.7, 0.4, 1.1) * k, CF(0, y - 0.7 * k, mid), iron:Lerp(Color3.new(), 0.2)); block(v, V3(1.3, 0.8, 1.6) * k, CF(0, y - 1.3 * k, mid), wood)
	local top, low = hi.Y + 0.3 * k, y - 1.8 * k
	cam.CFrame = CFrame.lookAt(V3((top - low) * 0.51 / TAN, (top + low) / 2 + len * 0.55, mid + len * 0.9), V3(0, (top + low) / 2, mid))
	return v
end
function T.item(id, parent)
	local v, cam = view(parent)
	local s = G.items[id];
	(SHAPE[id] or ore)(v, s.color)
	cam.CFrame = CFrame.lookAt(V3(3.4, 4.2, 8.4), V3(0, 0.05, 0))
	return v
end
function T.armor(id, parent)
	local v, cam = view(parent); local a = G.armors[id]
	local c, dark, trim = a.color, a.color:Lerp(Color3.new(), 0.4), a.color:Lerp(Color3.fromRGB(255, 226, 150), 0.55)
	block(v, V3(2, 2, 1), CF(), c); block(v, V3(0.9, 1.1, 0.12), CF(0, 0.2, 0.55), trim); block(v, V3(2.06, 0.3, 1.06), CF(0, -0.75, 0), dark); block(v, V3(1.9, 0.6, 1.02), CF(0, -1.25, 0), dark:Lerp(c, 0.3))
	for _, s in ipairs({ -1, 1 }) do block(v, V3(0.95, 0.5, 1.25), CF(s * 1.35, 0.85, 0) * ANG(0, 0, -s * 0.3), trim); block(v, V3(0.7, 0.4, 1.12), CF(s * 1.45, 0.45, 0) * ANG(0, 0, -s * 0.2), c) end
	block(v, V3(1.1, 0.7, 1.1), CF(0, 1.75, 0), c); block(v, V3(1.3, 0.2, 1.3), CF(0, 1.45, 0), trim); block(v, V3(0.6, 0.45, 0.6), CF(0, 2.25, 0), trim); block(v, V3(0.25, 0.6, 0.25), CF(0, 2.7, 0), trim)
	cam.CFrame = CFrame.lookAt(V3(4, 3.4, 13.4), V3(0, 0.6, 0))
	return v
end
return T
