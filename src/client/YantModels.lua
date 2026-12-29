-- โมเดลในเอฟเฟกต์ยันต์: อ่านเมชที่ปั้นจาก Blender (YantMesh1-4.lua) สร้างในเครื่องผู้เล่น แล้วประกอบเป็นตัวที่ขยับข้อได้
local Assets = game:GetService("AssetService")
local Debris = game:GetService("Debris")
local Tween = game:GetService("TweenService")
local Fx = require(script.Parent:WaitForChild("Fx"))
local V3, CF, ANG = Vector3.new, CFrame.new, CFrame.Angles
local AWAY = CF(0, -500, 0)
local M = { failed = false }
local FILE = { tiger_body = 1, tiger_leg = 2, tiger_hind = 2, buff_body = 3, buff_leg = 4, buff_hind = 4, naga_head = 5, naga_seg = 6, naga_collar = 6, naga_tail = 6, cent_head = 6, cent_seg = 6, cent_leg = 6, cent_tail = 6, croc_up = 7, croc_low = 8, croc_body = 8, croc_leg = 8, croc_tail = 9, crow_body = 9, crow_wing = 9, sali_body = 9, sali_wing = 9, wing_garuda = 10, wing_hong = 10, club = 10, prai = 11, petal = 11, post = 11 }
-- ลาย -> เมชที่ใช้ ("name-" = กลับซ้ายขวา)
local USE = { w3 = { "petal" }, w4 = { "post" }, w7 = { "wing_hong", "wing_hong-" }, w10 = { "wing_garuda", "wing_garuda-" }, w13 = { "sali_body", "sali_wing", "sali_wing-" }, d1 = { "prai" }, d3 = { "crow_body", "crow_wing", "crow_wing-" }, d6 = { "tiger_body", "tiger_leg", "tiger_hind" }, d7 = { "naga_head", "naga_seg", "naga_collar", "naga_tail" }, d8 = { "cent_head", "cent_seg", "cent_leg", "cent_leg-", "cent_tail" }, d10 = { "buff_body", "buff_leg", "buff_hind" }, d11 = { "croc_up", "croc_low", "croc_body", "croc_leg", "croc_leg-", "croc_tail" }, d13 = { "tiger_body", "tiger_leg", "tiger_hind" }, d15 = { "club" } }

---------------- สร้างเมช ----------------
local made, busy = {}, {}; local making = false
local slice = 0
local function breathe() if os.clock() - slice > 0.003 then task.wait(); slice = os.clock() end end -- ทำทีละนิด ไม่ให้ภาพกระตุก
-- เครื่องหนึ่งมีเมชแบบแก้ได้พร้อมกันแค่ราว 8 ชิ้น (โควตาเดียวกับภาพลายยันต์) จึงแปลงเป็นเมชคงที่แล้วทิ้งต้นฉบับทันที
M.kinds = { static = 0, fixed = 0 }
local function freeze(em)
	local ok, res, c = pcall(Assets.CreateDataModelContentAsync, Assets, Content.fromObject(em))
	if ok and typeof(c) == "Content" and c.SourceType ~= Enum.ContentSourceType.None then em:Destroy(); M.kinds.static += 1; return c end
	M.why = tostring(res) .. " " .. tostring(c); local f = Assets:CreateEditableMeshAsync(Content.fromObject(em), { FixedSize = true }); em:Destroy(); M.kinds.fixed += 1; return Content.fromObject(f)
end
-- ภาพผิว 64 สี -> เนื้อหาคงที่ ใช้ร่วมกันทั้งด้านซ้ายและขวา
local skins = {}
local function skin(name)
	if skins[name] then return skins[name] end
	local I = require(script.Parent:WaitForChild("YantSkin0")); local x = I[name]; local n, a, z, K = x[1], x[2], x[2] + x[3], I.size; local bits = {}
	for i = a // K, (z - 1) // K do local s = require(script.Parent:WaitForChild("YantSkin" .. i + 1)); table.insert(bits, s:sub(math.max(a - i * K, 0) + 1, math.min(z - i * K, K))) end
	local E = game:GetService("EncodingService"); breathe(); local b = E:Base64Decode(buffer.fromstring(table.concat(bits))); breathe(); b = E:DecompressBuffer(b, Enum.CompressionAlgorithm.Zstd); breathe()
	local pal = {}; for i = 0, 63 do local h = tonumber(x[4]:sub(i * 6 + 1, i * 6 + 6), 16); pal[i] = 0xff000000 + (h % 256) * 65536 + (h // 256 % 256) * 256 + h // 65536 end
	local out, r8, w32 = buffer.create(n * n * 4), buffer.readu8, buffer.writeu32
	for i = 0, n * n - 1 do w32(out, i * 4, pal[r8(b, i)]); if i % 8192 == 0 then breathe() end end
	local im = Assets:CreateEditableImage({ Size = Vector2.new(n, n) }); im:WritePixelsBuffer(Vector2.zero, Vector2.new(n, n), out); breathe()
	local ok, res, c = pcall(Assets.CreateDataModelContentAsync, Assets, Content.fromObject(im))
	if ok and typeof(c) == "Content" and c.SourceType ~= Enum.ContentSourceType.None then im:Destroy(); M.kinds.skin = (M.kinds.skin or 0) + 1 else M.why = "skin " .. tostring(res); c = Content.fromObject(im) end
	skins[name] = c; return c
end
local function one(d, flip, glow, name)
	local nv, nf, lo, hi = d[1], d[2], d[3], d[4]; local E = game:GetService("EncodingService")
	local b = E:DecompressBuffer(E:Base64Decode(buffer.fromstring(d[5])), Enum.CompressionAlgorithm.Zstd)
	local r16, r8 = buffer.readu16, buffer.readu8; local em = Assets:CreateEditableMesh(); local vs, cs, pal = table.create(nv), table.create(nv), {}
	local sx, sy, sz, s = (hi[1] - lo[1]) / 65535, (hi[2] - lo[2]) / 65535, (hi[3] - lo[3]) / 65535, flip and -1 or 1
	local c0 = nv * 6; local nu = d[6]; local mid = V3(s * (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2, (lo[3] + hi[3]) / 2) -- จุดยอดอยู่รอบศูนย์กลางชิ้นเสมอ
	for i = 0, nv - 1 do
		vs[i + 1] = em:AddVertex(V3(s * (lo[1] + r16(b, i * 2) * sx), lo[2] + r16(b, (nv + i) * 2) * sy, lo[3] + r16(b, (2 * nv + i) * 2) * sz) - mid)
		if not nu then local r, g, l = r8(b, c0 + i), r8(b, c0 + nv + i), r8(b, c0 + 2 * nv + i); local k = r * 65536 + g * 256 + l
		if not pal[k] then pal[k] = em:AddColor(Color3.fromRGB(r, g, l), 1) end; cs[i + 1] = pal[k] end
		if i % 64 == 0 then breathe() end
	end
	local f0 = nu and nv * 6 + nu * 4 or nv * 9; local us = {}
	if nu then for i = 0, nu - 1 do us[i + 1] = em:AddUV(Vector2.new(r16(b, c0 + i * 2) / 65535, r16(b, c0 + (nu + i) * 2) / 65535)); if i % 64 == 0 then breathe() end end end
	for i = 0, nf - 1 do
		local a, e, c = r16(b, f0 + i * 2) + 1, r16(b, f0 + (nf + i) * 2) + 1, r16(b, f0 + (2 * nf + i) * 2) + 1; if flip then e, c = c, e end
		local t = em:AddTriangle(vs[a], vs[e], vs[c])
		if nu then local g = f0 + nf * 6; local x, y, z = r16(b, g + i * 2) + 1, r16(b, g + (nf + i) * 2) + 1, r16(b, g + (2 * nf + i) * 2) + 1; if flip then y, z = z, y end; em:SetFaceUVs(t, { us[x], us[y], us[z] })
		else em:SetFaceColors(t, { cs[a], cs[e], cs[c] }) end
		if i % 64 == 0 then breathe() end
	end
	local p = Assets:CreateMeshPartAsync(freeze(em), { CollisionFidelity = Enum.CollisionFidelity.Box, RenderFidelity = Enum.RenderFidelity.Precise })
	p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false, not glow
	p.Color, p.Material = Color3.new(1, 1, 1), glow and Enum.Material.Neon or Enum.Material.SmoothPlastic; p.CFrame = AWAY; if nu then p.TextureContent = skin(name) end
	return { part = p, size = p.Size, mid = mid }
end
local function get(key)
	while busy[key] do task.wait() end
	if made[key] or M.failed then return made[key] end
	busy[key] = true; while making do task.wait() end; making = true; slice = os.clock(); local name = key:gsub("%-$", ""); local flip = name ~= key
	local ok, r = pcall(function() local out = {}; for i, d in ipairs(require(script.Parent:WaitForChild("YantMesh" .. FILE[name]))[name]) do out[i] = one(d, flip, i == 2, name) end; return out end)
	if ok then made[key] = r else M.failed = true; warn("สร้างโมเดลยันต์ไม่ได้ ใช้ร่างแบบเดิมแทน: " .. tostring(r)) end
	busy[key] = nil; making = false; return made[key]
end
-- ผิวเพิ่งถูกส่งเข้าการ์ดจอตอนวาดครั้งแรก (ช่วงนั้นตัวเป็นสีเทา) จึงวางชิ้นจิ๋วเกือบใสไว้หน้ากล้องสักครู่ให้โหลดเสร็จก่อนร่าย
local Run = game:GetService("RunService")
local function park(keys)
	local l, box = {}, Instance.new("Folder"); box.Name = "YantWarm"
	for _, k in ipairs(keys) do for _, m in ipairs(made[k] or {}) do local p = m.part:Clone(); p.Size = m.size * (0.5 / math.max(m.size.X, m.size.Y, m.size.Z)); p.Transparency, p.CastShadow, p.Parent = 0.97, false, box; table.insert(l, p) end end
	if #l == 0 then box:Destroy(); return end
	box.Parent = workspace.CurrentCamera; local t = 0; local c; c = Run.RenderStepped:Connect(function(dt) t = t + dt; if t > 2.5 then c:Disconnect(); box:Destroy(); return end
		local cf = workspace.CurrentCamera.CFrame; for i, p in ipairs(l) do p.CFrame = cf * CF((i - (#l + 1) / 2) * 0.55, 0, -9) end end)
end
function M.warm(id) for _, k in ipairs(USE[id] or {}) do get(k) end; park(USE[id] or {}) end
function M.ready(id) if M.failed then return false end; for _, k in ipairs(USE[id]) do if not get(k) then return false end end; return true end
function M.all() for id in pairs(USE) do M.warm(id); task.wait() end end

---------------- ประกอบร่าง ----------------
-- defs = { { เมช, ข้อต่อ CFrame, ขนาด (เลขหรือ Vector3), ชื่อข้อ }, ... }   o.at(cf, pose) โดย pose(ชื่อข้อ, ลำดับ) คืน CFrame ที่หมุนข้อนั้น
function M.rig(defs, o)
	o = o or {}; local holder = Instance.new("Model"); local all, set = {}, {}
	for i, x in ipairs(defs) do
		local k = typeof(x[3]) == "Vector3" and x[3] or V3(1, 1, 1) * (x[3] or 1)
		for _, m in ipairs(made[x[1]]) do local p = m.part:Clone(); p.Size = m.size * k; p.Transparency = 1; p.CFrame = AWAY; p.Parent = holder; table.insert(all, p); table.insert(set, { p, x[2], CF(m.mid * k), x[4], i, m.size * k, m.mid * k }) end
	end
	if o.edge then local h = Instance.new("Highlight"); h.FillTransparency, h.OutlineColor, h.OutlineTransparency, h.DepthMode, h.Adornee = 1, o.edge, 0.15, Enum.HighlightDepthMode.Occluded, holder; h.Parent = holder end
	holder.Parent = Fx.folder; Debris:AddItem(holder, o.life or 12)
	for _, p in ipairs(all) do Tween:Create(p, TweenInfo.new(o.rise or 0.18), { Transparency = o.tr or 0 }):Play() end
	return { all = all, set = set, holder = holder, at = function(cf, pose, u)
		for _, x in ipairs(set) do local j = pose and pose(x[4], x[5]); local h = j and x[2] * j or x[2]
			if u then x[1].Size = x[6] * u; x[1].CFrame = cf * CF(h.Position * u) * h.Rotation * CF(x[7] * u) else x[1].CFrame = cf * h * x[3] end end
	end, each = function(fn) for _, x in ipairs(set) do local h = fn(x[5], x[4]); x[1].CFrame = h and h * x[2] * x[3] or AWAY end end }
end
local HIPS = { { 1, -1 }, { -1, -1 }, { 1, 1 }, { -1, 1 } }
local function beast(body, leg, hind, x, y, zf, zb, k, o)
	local l = { { body, CF(), k, "body" } }; for i, h in ipairs(HIPS) do l[i + 1] = { h[2] < 0 and leg or hind, CF(V3(h[1] * x, y, h[2] < 0 and zf or zb) * k), k, "leg" .. i } end; return M.rig(l, o)
end
function M.tiger(k, o) return beast("tiger_body", "tiger_leg", "tiger_hind", 0.62, 2.65, -1.45, 1.95, k, o) end
function M.buffalo(k, o) return beast("buff_body", "buff_leg", "buff_hind", 1.15, 4.2, -2.1, 3, k, o) end
-- ท่าวิ่งควบ: w = จังหวะ  a = กว้างของก้าว
function M.gallop(w, a) return function(j, i) if j == "body" then return ANG(math.sin(w) * a * 0.12, 0, 0) end; return ANG(math.sin(w + (i > 3 and 2.5 or 0) + (i % 2) * 0.7) * a, 0, 0) end end
-- จระเข้เต็มตัว  ข้อ: up low body tail leg1-4
function M.croc(k, o)
	local at = function(x, y, z) return CF(x * k, y * k, z * k) end
	return M.rig({ { "croc_up", at(0, 0.4, -1), k, "up" }, { "croc_low", at(0, -0.2, -1), k, "low" }, { "croc_body", CF(), k, "body" }, { "croc_tail", at(0, 0.1, 7.6), k, "tail" }, { "croc_leg", at(1.5, -0.3, 0.9), k, "leg1" }, { "croc_leg-", at(-1.5, -0.3, 0.9), k, "leg2" }, { "croc_leg", at(1.5, -0.3, 6.2), k, "leg3" }, { "croc_leg-", at(-1.5, -0.3, 6.2), k, "leg4" } }, o)
end
function M.flap(f) return function(j) if j == "R" then return ANG(0, 0, f) elseif j == "L" then return ANG(0, 0, -f) end end end
function M.bird(kind, k, o) return M.rig({ { kind .. "_body", CF(), k }, { kind .. "_wing", CF(V3(0.2, 0.15, 0) * k), k, "R" }, { kind .. "_wing-", CF(V3(-0.2, 0.15, 0) * k), k, "L" } }, o) end
return M
