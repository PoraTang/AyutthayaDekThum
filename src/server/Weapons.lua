-- สร้างอาวุธจากข้อมูล และแจกให้ผู้เล่น
local RS = game:GetService("ReplicatedStorage")
local G = require(RS.Shared.GameData)
local P = require(script.Parent.Profiles)
local W = {}
local function piece(tool, handle, size, offset, color, mat)
	local p = Instance.new("Part")
	p.Size, p.Color, p.Material = size, color, mat or Enum.Material.Metal
	p.CanCollide, p.CanTouch, p.CanQuery, p.Massless = false, false, false, true
	p.CFrame = handle.CFrame * offset
	local w = Instance.new("WeldConstraint"); w.Part0, w.Part1, w.Parent = handle, p, p
	p.Parent = tool
	return p
end
function W.make(id)
	local s = G.weapons[id]
	local tool = Instance.new("Tool")
	tool.Name, tool.CanBeDropped, tool.ToolTip = s.name, false, "แรง " .. s.damage
	tool:SetAttribute("WeaponId", id)
	local wood, gold = Color3.fromRGB(84, 54, 32), Color3.fromRGB(224, 169, 46)
	local h = Instance.new("Part"); h.Name = "Handle"; h.CanCollide = false; h.Massless = true; h.Color, h.Material = wood, Enum.Material.Wood
	local function blade(cf, len, wide)
		piece(tool, h, Vector3.new(0.14, len * 0.7, wide), cf * CFrame.new(0, len * 0.35, 0), s.color)
		piece(tool, h, Vector3.new(0.12, len * 0.36, wide * 0.8), cf * CFrame.new(0, len * 0.84, 0.12) * CFrame.Angles(math.rad(10), 0, 0), s.color)
		piece(tool, h, Vector3.new(0.5, 0.22, wide * 1.5), cf, gold)
	end
	if s.style == "pole" then
		h.Size = Vector3.new(0.28, s.blade, 0.28)
		blade(CFrame.new(0, s.blade / 2, 0), 2.6, id == "glaive" and 0.8 or 0.45)
		tool.Grip = CFrame.new(0, -s.blade * 0.12, 0)
	else
		h.Size = Vector3.new(0.3, 1.3, 0.3)
		blade(CFrame.new(0, 0.7, 0), s.blade, 0.55)
		if s.style == "twin" then blade(CFrame.new(-0.9, 0.5, 0.1) * CFrame.Angles(0, 0, math.rad(24)), s.blade, 0.5) end
	end
	h.Parent = tool
	return tool
end
function P.giveWeapon(plr, id)
	local d = P.get(plr)
	d.weapons[id] = true
	local bag = plr:FindFirstChildOfClass("Backpack")
	if not bag then return end
	for _, c in ipairs({ bag, plr.Character }) do
		for _, t in ipairs(c and c:GetChildren() or {}) do if t:GetAttribute("WeaponId") == id then return end end
	end
	W.make(id).Parent = bag
end
function W.giveAll(plr)
	local d = P.get(plr)
	if not d then return end
	if d.weapons.machete then P.giveWeapon(plr, "machete") end
	for _, id in ipairs(G.weaponOrder) do if d.weapons[id] then P.giveWeapon(plr, id) end end
end
function W.craft(plr, id)
	local s, d = G.weapons[id], P.get(plr)
	if not (s and s.cost and d) then return end
	if d.weapons[id] then P.notify(plr, "มี" .. s.name .. "อยู่แล้ว"); return end
	for item, n in pairs(s.cost) do
		if (d.items[item] or 0) < n then P.notify(plr, "แร่ไม่พอ: ต้องใช้" .. G.items[item].name .. " " .. n, "bad"); return end
	end
	for item, n in pairs(s.cost) do P.addItem(plr, item, -n) end
	P.giveWeapon(plr, id)
	P.notify(plr, "ตี" .. s.name .. "สำเร็จ!", "good")
	P.push(plr)
	return true
end
return W
