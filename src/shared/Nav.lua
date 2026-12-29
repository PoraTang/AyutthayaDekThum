-- หาเส้นทางตามถนน สะพาน และอุโมงค์ (โครงถนนสร้างจาก tools/nav.py)
local Map = require(script.Parent.MapData)
local N = {}
local nodes, links = {}, {}
for i, n in ipairs(Map.nodes) do nodes[i] = Vector2.new(n[1], n[2]); links[i] = {} end
local edges = {}
for _, e in ipairs(Map.edges) do
	local a, b = e[1] + 1, e[2] + 1
	local d = (nodes[a] - nodes[b]).Magnitude
	table.insert(edges, { a, b })
	table.insert(links[a], { b, d }); table.insert(links[b], { a, d })
end

local function project(p, a, b)
	local ab = b - a
	local t = math.clamp((p - a):Dot(ab) / math.max(ab:Dot(ab), 1e-6), 0, 1)
	return a + ab * t
end
local function side(a, b, c) return (b.X - a.X) * (c.Y - a.Y) - (b.Y - a.Y) * (c.X - a.X) end
-- เดินตรงจาก a ไป b แล้วชนกำแพงเมืองหรือลงน้ำไหม
function N.blocked(a, b)
	for _, w in ipairs(Map.wall) do
		local c, d = Vector2.new(w[1], w[2]), Vector2.new(w[3], w[4])
		if side(a, b, c) * side(a, b, d) < 0 and side(c, d, a) * side(c, d, b) < 0 then return true end
	end
	local steps = math.max(1, math.ceil((b - a).Magnitude / 12))
	for i = 1, steps - 1 do
		local p = a:Lerp(b, i / steps)
		for _, r in ipairs(Map.water) do
			if p.X > r[1] and p.X < r[1] + r[3] and p.Y > r[2] and p.Y < r[2] + r[4] then return true end
		end
	end
	return false
end
-- จุดบนถนนที่ใกล้ที่สุดหลายจุด พร้อมค่าเดินไปถึง
local function entries(p)
	local all = {}
	for _, e in ipairs(edges) do
		local q = project(p, nodes[e[1]], nodes[e[2]])
		table.insert(all, { e = e, q = q, d = (q - p).Magnitude })
	end
	table.sort(all, function(x, y) return x.d < y.d end)
	local out = {}
	for i = 1, math.min(8, #all) do
		local c = all[i]
		c.cost = c.d * 1.3 + ((c.d > 16 and N.blocked(p, c.q)) and 2500 or 0)
		out[i] = c
	end
	return out
end
-- คืนรายการจุด Vector2 (แกน X, Z) จาก from ถึง to และระยะรวม
function N.route(from, to)
	local straight = (to - from).Magnitude
	if straight < 60 or (straight < 260 and not N.blocked(from, to)) then return { from, to }, straight end
	local dist, prev, first, open = {}, {}, {}, {}
	for _, s in ipairs(entries(from)) do
		for k = 1, 2 do
			local n = s.e[k]
			local d = s.cost + (nodes[n] - s.q).Magnitude
			if d < (dist[n] or math.huge) then dist[n], first[n], open[n] = d, s, true end
		end
	end
	while next(open) do
		local best
		for n in pairs(open) do if not best or dist[n] < dist[best] then best = n end end
		open[best] = nil
		for _, l in ipairs(links[best]) do
			local d = dist[best] + l[2]
			if d < (dist[l[1]] or math.huge) - 1e-6 then dist[l[1]], prev[l[1]], first[l[1]], open[l[1]] = d, best, nil, true end
		end
	end
	local best, bestD, bestE = nil, math.huge, nil
	for _, t in ipairs(entries(to)) do
		for k = 1, 2 do
			local n = t.e[k]
			local d = (dist[n] or math.huge) + (nodes[n] - t.q).Magnitude + t.cost
			if d < bestD then best, bestD, bestE = n, d, t end
		end
	end
	local pts, n = { to, bestE.q }, best
	while n do
		table.insert(pts, nodes[n])
		if first[n] then table.insert(pts, first[n].q); break end
		n = prev[n]
	end
	table.insert(pts, from)
	local out, total = {}, 0
	for i = #pts, 1, -1 do
		local p = pts[i]
		if #out == 0 or (p - out[#out]).Magnitude > 1 then
			-- ตัดจุดที่ทำให้เดินย้อน
			if #out >= 2 and (out[#out] - out[#out - 1]).Unit:Dot((p - out[#out]).Unit) < -0.99 then table.remove(out) end
			table.insert(out, p)
		end
	end
	for i = 2, #out do total = total + (out[i] - out[i - 1]).Magnitude end
	return out, total
end
return N
