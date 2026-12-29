-- ไอคอนลายเส้นของเมนูและสกิล วาดด้วย Path2D จึงไม่ต้องอัปโหลดรูป  เพิ่มไอคอนใหม่ได้โดยเขียนเส้นในตาราง 24 x 24 (M เริ่ม, L ตรง, C โค้ง, Z ปิดรูป)
local I = {}
local CIRCLE = "M12 3.5 C16.7 3.5 20.5 7.3 20.5 12 C20.5 16.7 16.7 20.5 12 20.5 C7.3 20.5 3.5 16.7 3.5 12 C3.5 7.3 7.3 3.5 12 3.5 Z"
I.shapes = {
	bag = "M5.5 8 L18.5 8 L19.8 20.5 L4.2 20.5 Z M8.5 8 L8.5 6.5 C8.5 2.2 15.5 2.2 15.5 6.5 L15.5 8",
	map = "M3 6 L9 3.5 L15 6 L21 3.5 L21 18 L15 20.5 L9 18 L3 20.5 Z M9 3.5 L9 18 M15 6 L15 20.5",
	armor = "M12 2.8 L20 5.5 L20 11.5 C20 16.5 16.5 19.8 12 21.5 C7.5 19.8 4 16.5 4 11.5 L4 5.5 Z M12 7.5 L12 16.5 M8 11 L16 11",
	shirt = "M8.5 3.5 L2.8 6.8 L5 11.5 L7 10.6 L7 20.5 L17 20.5 L17 10.6 L19 11.5 L21.2 6.8 L15.5 3.5 C14.5 6.4 9.5 6.4 8.5 3.5 Z",
	horse = "M6.5 20.5 C6 16 8 13.5 11.5 11.4 L6.4 13.2 L4 10.8 L10 5.4 L10.5 2.5 L13 4.4 C17.8 5.4 20 9.2 20 14.5 L20 20.5 Z M11.3 8 L11.9 8",
	quest = "M5.5 3.5 L18.5 3.5 L18.5 20.5 L5.5 20.5 Z M9 8.3 L15 8.3 M9 12 L15 12 M9 15.7 L12.5 15.7",
	coin = CIRCLE .. " M12 8.5 L12 15.5",
	flame = "M12.3 2.8 C13 6.8 18.5 8.5 18.5 14 C18.5 18 15.6 20.8 12 20.8 C8.4 20.8 5.5 18 5.5 14.4 C5.5 11 8 9.5 8.6 6.6 C10 7.5 10.8 8.8 10.8 10.4 C12.4 8.4 13 5.6 12.3 2.8 Z",
	lotus = "M12 4.5 C15.6 8 15.6 14.5 12 19.5 C8.4 14.5 8.4 8 12 4.5 Z M8.9 10.4 C7.5 9.2 5.800 8.7 4.2 8.7 C4.2 14.5 7 18.6 12 19.5 C17 18.6 19.8 14.5 19.8 8.7 C18.2 8.7 16.5 9.2 15.1 10.4",
	star = "M12 3 L14.7 9 L21 9.7 L16.300 14 L17.6 20.3 L12 17.1 L6.4 20.3 L7.7 14 L3 9.7 L9.3 9 Z",
	eye = "M2.5 12 C6 5 18 5 21.5 12 C18 19 6 19 2.5 12 Z M12 9 C16 9 16 15 12 15 C8 15 8 9 12 9 Z",
	class = "M12 3.5 C15 3.5 16.5 6 15.8 8.6 C15.200 11 13.5 12 12 12 C10.5 12 8.8 11 8.2 8.6 C7.5 6 9 3.5 12 3.5 Z M4 20.5 C4 16 7.5 14.2 12 14.2 C16.5 14.2 20 16 20 20.5 Z M12 14.2 L12 20.5",
	shield = "M5 3.5 L19 3.5 L19 20.5 L5 20.5 Z M12 8 L16 12 L12 16 L8 12 Z",
	bash = "M3.5 4.5 L11 4.5 L11 19.5 L3.5 19.5 Z M14 12 L21 12 M14 7.5 L19 4.5 M14 16.5 L19 19.5",
	taunt = "M12 3.5 L12 14 M12 18.5 L12 20 M6.5 5 C2.5 9 2.5 15 6.5 19 M17.5 5 C21.5 9 21.5 15 17.5 19",
	wall = "M3 20.5 L3 7 L6.5 7 L6.5 10 L10 10 L10 7 L14 7 L14 10 L17.5 10 L17.5 7 L21 7 L21 20.5 Z M3 15 L21 15 M12 15 L12 20.5",
	dash = "M9 15 L20.5 3.5 M20.5 3.5 L13.5 4.5 M20.5 3.5 L19.5 10.5 M3.5 13 L9 7.5 M5 20.5 L10 15.5 M11.5 20.5 L16.5 15.5",
	spin = "M20 12 C20 16.5 16.5 20 12 20 C7.5 20 4 16.5 4 12 C4 7.5 7.5 4 12 4 C14.5 4 16.800 5.2 18.2 7 M18.8 2.8 L18.4 7.3 L13.9 7 M12 9 L12 15 M9 12 L15 12",
	counter = "M4 4 L20 20 M20 4 L4 20 M4 15 L9 20 M15 20 L20 15",
	storm = "M4 6 C9 3 16 3 20 6 M6 11 C10 8.5 15 8.5 18 11 M8.5 15.5 C11 14 13.5 14 15.5 15.5 M11 20 L13 20",
	pierce = "M2.5 12 L21 12 M21 12 L16.5 8 M21 12 L16.5 16 M7 7 L7 17 M11.5 7 L11.5 17",
	trap = "M3 16 C5 21 19 21 21 16 M3 16 L5 9.5 L7.5 14.5 L10 8.5 L12 14 L14 8.5 L16.5 14.5 L19 9.5 L21 16",
	retreat = "M9.5 5 L4 10 L9.5 15 M4 10 L14.5 10 C19 10 20.5 13 20.5 15.5 C20.5 18 18.5 20 15.5 20 L12 20",
	rain = "M6 3 L6 9 M12 2.5 L12 8 M18 3 L18 9 M12 12 L14 15.5 L18.5 14.5 L16.5 18 L19 21 L5 21 L7.5 18 L5.5 14.5 L10 15.5 Z",
	orb = CIRCLE .. " M8 11.5 C8 9.5 9.5 8 11.5 8",
	talisman = "M7 3 L17 3 L17 21 L7 21 Z M12 6 L12 10 M9.5 8 L14.5 8 M9.5 12 L14.5 15 M14.5 12 L9.5 15 M12 17 L12 19",
	yant = "M12 2.5 L14.5 7 L9.5 7 Z M6 7 L18 7 L21 21 L3 21 Z M12 10.5 L15.5 14 L12 17.5 L8.5 14 Z",
	claw = "M6 3 C5 9 6 15 9 21 M12 3 C11 9 12 15 15 21 M18 3 C17 9 18 14 20.5 19",
	wing = "M3 6 C8 6 11 9 12 13 C13 9 16 6 21 6 C20 11 17 14 13.5 15 L12 20 L10.5 15 C7 14 4 11 3 6 Z",
	wave = "M2.5 17 C6 17 6 9 11 7 C16 5 19.5 9 18.5 12.5 C17.8 15 14.5 14.8 14.3 12.5 M2.5 20.5 C7 20.5 9 18.5 12 18.5 C15 18.5 17 20.5 21.5 20.5",
	bolt = "M13.5 2.5 L5.5 13.5 L11 13.5 L9.5 21.5 L18.5 9.5 L12.5 9.5 Z",
	art = "M12 2.5 L14 8 L20 8.5 L15.5 12.2 L17 18 L12 14.8 L7 18 L8.5 12.2 L4 8.5 L10 8 Z M8 21.5 L16 21.5",
	party = "M8.500 4.5 C13 4.5 13 11.5 8.500 11.5 C4 11.5 4 4.5 8.500 4.5 Z M2 20 C2 15.5 5 13.8 8.500 13.8 C12 13.8 15 15.5 15 20 Z M15.5 5 C19.8 5 19.8 11.2 15.5 11.2 M17.5 13.8 C20 14.4 22 16.2 22 20 L18 20",
	x = "M5.5 5.5 L18.5 18.5 M18.5 5.5 L5.500 18.5",
}
local function parse(s)
	local paths, cur, k, nums = {}, nil, nil, {}
	local px, py = 0, 0
	local function node(x, y) local n = { x = x, y = y, lx = 0, ly = 0, rx = 0, ry = 0 }; table.insert(cur, n); px, py = x, y; return n end
	local function flush()
		if k == "M" then cur = { closed = false }; table.insert(paths, cur); node(nums[1], nums[2])
		elseif k == "L" then node(nums[1], nums[2])
		elseif k == "C" then
			local a = cur[#cur]; a.rx, a.ry = nums[1] - px, nums[2] - py
			local b = node(nums[5], nums[6]); b.lx, b.ly = nums[3] - nums[5], nums[4] - nums[6]
		end
		nums = {}
	end
	for t in s:gmatch("%S+") do
		local c, r = t:match("^(%a)(.*)$")
		if c then
			if k then flush() end
			k = c
			if c == "Z" then
				-- จุดปิดทับจุดเริ่ม: รวมเป็นจุดเดียว
				local a, z = cur[1], cur[#cur]
				local same = math.abs(a.x - z.x) + math.abs(a.y - z.y) < 0.01
				-- รูปที่เหลือแค่สองจุด Roblox ไม่วาดเส้นปิดให้ จึงคงจุดปิดไว้
				if same and #cur > 3 then a.lx, a.ly = z.lx, z.ly; table.remove(cur) end
				cur.closed = not (same and #cur <= 3); k = nil
			end
			t = r
		end
		if t ~= "" then table.insert(nums, tonumber(t)) end
	end
	if k then flush() end
	return paths
end
local cache = {}
-- คืน Frame ของไอคอน และฟังก์ชันเปลี่ยนสี(สี, ความหรี่ 0-1)  Roblox ไม่ให้สคริปต์ปรับความใสของเส้น จึงผสมสีเข้มแทน
function I.draw(name, size, color, parent, thick)
	local f = Instance.new("Frame"); f.Name, f.BackgroundTransparency, f.Size, f.BorderSizePixel = "Icon", 1, UDim2.fromOffset(size, size), 0
	cache[name] = cache[name] or parse(I.shapes[name])
	local all = {}
	for _, p in ipairs(cache[name]) do
		local pts, u = {}, UDim2.fromScale
		for _, n in ipairs(p) do table.insert(pts, Path2DControlPoint.new(u(n.x / 24, n.y / 24), u(n.lx / 24, n.ly / 24), u(n.rx / 24, n.ry / 24))) end
		local d = Instance.new("Path2D"); d.Color3, d.Thickness, d.Closed = color or Color3.new(1, 1, 1), thick or math.max(1.6, size / 13), p.closed
		d.Parent = f; d:SetControlPoints(pts); table.insert(all, d)
	end
	f.Parent = parent
	return f, function(c, dim) c = c:Lerp(Color3.fromRGB(28, 38, 44), dim or 0); for _, d in ipairs(all) do d.Color3 = c end end
end
return I
