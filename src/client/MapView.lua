-- วาดแผนที่จากข้อมูลแมพ (ใช้ทั้งมินิแมพและแผนที่ใหญ่)
local RS = game:GetService("ReplicatedStorage")
local Map = require(RS:WaitForChild("Shared"):WaitForChild("MapData"))
local U = require(script.Parent:WaitForChild("UI"))
local V = {}
V.bx, V.bz, V.bw, V.bh = Map.bounds[1], Map.bounds[2], Map.bounds[3], Map.bounds[4]
local COL = { palace = Color3.fromRGB(240, 214, 140), temple = Color3.fromRGB(222, 150, 96), plaza = Color3.fromRGB(206, 172, 116) }
function V.build(parent, k)
	local f = U.new("Frame", { BackgroundColor3 = Color3.fromRGB(150, 164, 98), Size = UDim2.fromOffset(V.bw * k, V.bh * k) }, parent)
	local function rect(x, z, w, h, c, zi) U.new("Frame", { Position = UDim2.fromOffset((x - V.bx) * k, (z - V.bz) * k), Size = UDim2.fromOffset(w * k + 0.6, h * k + 0.6), BackgroundColor3 = c, ZIndex = zi }, f) end
	local function line(x0, z0, x1, z1, w, c, zi)
		local dx, dz = x1 - x0, z1 - z0
		U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(((x0 + x1) / 2 - V.bx) * k, ((z0 + z1) / 2 - V.bz) * k), Size = UDim2.fromOffset(math.sqrt(dx * dx + dz * dz) * k + 1, math.max(1, w * k)), Rotation = math.deg(math.atan2(dz, dx)), BackgroundColor3 = c, ZIndex = zi }, f)
	end
	for _, r in ipairs(Map.water) do rect(r[1], r[2], r[3], r[4], Color3.fromRGB(94, 158, 178), 2) end
	for _, r in ipairs(Map.rects) do rect(r[2], r[3], r[4], r[5], COL[r[1]], 3) end
	for _, l in ipairs(Map.lines) do line(l[1], l[2], l[3], l[4], l[5], Color3.fromRGB(196, 140, 96), 4) end
	for i = 1, #Map.wall do local l = Map.wall[i]; line(l[1], l[2], l[3], l[4], 14, Color3.fromRGB(146, 66, 40), 5) end
	return f
end
-- เส้นทางนำทางบนแผนที่: ใช้เฟรมเดิมซ้ำ ไม่สร้างใหม่ทุกครั้ง
function V.path(parent, k, zi)
	local pool = {}
	return function(route, color)
		local n = route and #route - 1 or 0
		for i = 1, math.max(n, #pool) do
			local f = pool[i]
			if i > n then f.Visible = false
			else
				if not f then f = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), ZIndex = zi }, parent); U.round(f, 2); pool[i] = f end
				local a, b = route[i], route[i + 1]
				local d = b - a
				f.Position = UDim2.fromOffset(((a.X + b.X) / 2 - V.bx) * k, ((a.Y + b.Y) / 2 - V.bz) * k)
				f.Size, f.Rotation, f.BackgroundColor3, f.Visible = UDim2.fromOffset(d.Magnitude * k + 2, 3), math.deg(math.atan2(d.Y, d.X)), color, true
			end
		end
	end
end
function V.pos(x, z, k) return (x - V.bx) * k, (z - V.bz) * k end
V.data = Map
return V
