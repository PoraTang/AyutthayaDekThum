-- รูปลักษณ์อาวุธที่ตีบวกแล้ว: สร้างชิ้นส่วนเสริมทับโมเดลอาวุธเดิม ใช้ได้กับอาวุธทุกแบบ (ใช้ทั้งในมือและในรูปย่อ)
local RS = game:GetService("ReplicatedStorage")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local N = require(RS:WaitForChild("Shared"):WaitForChild("Upgrade"))
local Glow = {}
local V3, CF, ANG = Vector3.new, CFrame.new, CFrame.Angles
local cache = {}
-- src = ชุดชิ้นส่วนของอาวุธ (Main หรือ Off)  คืนโฟลเดอร์ชิ้นส่วนในพิกัดเดียวกับ src หรือ nil ถ้ายังไม่ถึง +3
function Glow.of(src, lv)
	local rank, color = N.look(lv)
	if rank == 0 then return end
	cache[src] = cache[src] or {}
	if cache[src][rank] then return cache[src][rank], color end
	local out = Instance.new("Folder"); out.Name = "Glow"
	local base, tip = src:GetAttribute("Base") or -0.6, src:GetAttribute("Tip") or -3.5
	local w = src.Parent and G.weapons[src.Parent.Name]; if w and w.gun and not w.bow then base = -0.6 end -- ปืนให้ลายทั้งลำกล้อง
	local steel = {}
	for _, p in ipairs(src:GetDescendants()) do if p:IsA("BasePart") and not p.Name:find("String") and p.Transparency < 0.9 and p.Position.Z < base and p.Position.Z > tip - 0.6 then table.insert(steel, p) end end
	table.sort(steel, function(a, b) return a.Position.Z > b.Position.Z end)
	local function add(size, cf, c, neon, tr) local p = Instance.new("Part"); p.Size, p.CFrame, p.Color, p.Material, p.Transparency, p.CastShadow, p.TopSurface, p.BottomSurface = size, cf, c, neon and Enum.Material.Neon or Enum.Material.SmoothPlastic, tr or 0, false, 0, 0; p.Parent = out; return p end
	-- ความสูงกลางตัวอาวุธที่ระยะ z (อาวุธโค้งตาม)
	local function mid(z)
		local best, bd
		for _, p in ipairs(steel) do local d = math.abs(p.Position.Z - z); if not bd or d < bd then best, bd = p, d end end
		return best and best.Position.Y or 0, best
	end
	local gold = Color3.fromRGB(255, 201, 60)
	for i = 1, 5 do
		local z = base + (tip - base) * (0.06 + i * 0.145); local y, p = mid(z)
		if p then local r, u, l = p.CFrame.RightVector, p.CFrame.UpVector, p.CFrame.LookVector; add(V3(math.abs(r.X) * p.Size.X + math.abs(u.X) * p.Size.Y + math.abs(l.X) * p.Size.Z + 0.05, 0.13, 0.13), CF(p.Position.X, y, z) * ANG(math.pi / 4, 0, 0), gold) end
	end
	if rank >= 2 then
		for _, p in ipairs(steel) do
			local c = p:Clone(); c:ClearAllChildren()
			for _, m in ipairs(p:GetChildren()) do if m:IsA("DataModelMesh") then local k = m:Clone(); if k:IsA("SpecialMesh") then k.TextureId = ""; if k.MeshType == Enum.MeshType.FileMesh then k.Scale = k.Scale * 1.12 end end; k.Parent = c end end
			c.Size, c.Color, c.Material, c.Transparency, c.CastShadow = p.Size + V3(0.05, 0.07, 0.03), color, Enum.Material.Neon, 0.68, false
			c.Parent = out
		end
	end
	if rank >= 3 then
		for j, k in ipairs({ 0.16, 0.5 }) do
			local z, r = base + (tip - base) * k, j == 1 and 0.46 or 0.36
			local at = CF(0, mid(z), z) * ANG(j == 1 and 0.22 or -0.2, 0, 0)
			for i = 0, 11 do local a = i * math.pi / 6; add(V3(0.055, r * 0.55, 0.055), at * ANG(0, 0, a) * CF(r, 0, 0), color, true, 0.1) end
		end
	end
	if rank == 4 then
		local rng, last = Random.new(7), nil
		for i = 0, 8 do
			local z = base + (tip - base) * i / 8
			local at = V3(rng:NextNumber(-0.22, 0.22), mid(z) + (i % 2 == 0 and 0.3 or -0.26) + rng:NextNumber(-0.08, 0.08), z)
			if last then add(V3(0.05, 0.05, (at - last).Magnitude + 0.03), CFrame.lookAt((at + last) / 2, at), Color3.fromRGB(255, 250, 220), true) end
			last = at
		end
	end
	cache[src][rank] = out
	return out, color
end
return Glow
