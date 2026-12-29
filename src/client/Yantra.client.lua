-- ยันต์ฝั่งผู้เล่น: ปุ่ม 5-8 หน้ายันต์ และเอฟเฟกต์ร่าย 30 ลาย (กติกาอยู่ใน server/Yantra.lua ตัวเลขอยู่ใน shared/Yantra.lua)
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local UIS = game:GetService("UserInputService")
local Tween = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local Lighting = game:GetService("Lighting")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local L = require(RS.Shared:WaitForChild("Yantra"))
local QG = require(RS.Shared:WaitForChild("QuestGuide"))
local U = require(script.Parent:WaitForChild("UI"))
local Icons = require(script.Parent:WaitForChild("Icons"))
local Fx = require(script.Parent:WaitForChild("Fx"))
local Y = require(script.Parent:WaitForChild("YantFx"))
local Mo = require(script.Parent:WaitForChild("YantModels")) -- โมเดลจาก Blender ถ้าเครื่องสร้างไม่ได้จะใช้ร่างแบบเดิม
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me = Players.LocalPlayer
local V3, C, V2, OFF, WHITE = Vector3.new, Color3.fromRGB, Vector2.new, UDim2.fromOffset, Color3.new(1, 1, 1)
local CF, ANG, rad, pi = CFrame.new, CFrame.Angles, math.rad, math.pi
local touch, CENTER = U.touch, Enum.TextXAlignment.Center
local KEYS, CODES = { "5", "6", "7", "8" }, { "Five", "Six", "Seven", "Eight" }
local CLOTH = { white = { C(242, 230, 200), C(150, 26, 22) }, dark = { C(30, 22, 32), C(236, 74, 62) } } -- สีผ้า สีหมึก
local state

---------------- รูปลายยันต์ ----------------
-- ใช้รูปที่อัปโหลดแล้วก่อน ถ้ายังไม่มีให้วาดจากข้อมูลลาย ถ้าเครื่องวาดไม่ได้ใช้ไอคอนแทน
local made, art = Y.made, Y.art
local function pic(id, props, color, parent)
	local y = L.list[id]
	local l = U.new("ImageLabel", { BackgroundTransparency = 1, ImageColor3 = color, ScaleType = Enum.ScaleType.Fit }, nil)
	for k, v in pairs(props) do l[k] = v end
	if y.image ~= 0 then l.Image = "rbxassetid://" .. y.image
	else local a = art(id); if a then l.ImageContent = Content.fromObject(a) else local f = Icons.draw("yant", 28, color, l); f.AnchorPoint, f.Position = V2(0.5, 0.5), UDim2.fromScale(0.5, 0.5) end end
	l.Parent = parent
	return l
end

---------------- ปุ่ม 5-8 ----------------
local gui, root = U.gui("Yantra", 1)
local bar = U.new("Frame", { AnchorPoint = V2(touch and 1 or 0, 1), Position = touch and UDim2.new(1, -286, 1, -190) or UDim2.new(0.5, 51, 1, -18), Size = OFF(246, 76), BackgroundTransparency = 1, Visible = false }, root)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, 10), HorizontalAlignment = Enum.HorizontalAlignment.Right, VerticalAlignment = Enum.VerticalAlignment.Bottom, SortOrder = Enum.SortOrder.LayoutOrder }, bar)
local btn, sentAt = {}, 0
local cd = {} -- ลาย -> เวลาที่พร้อม
local function use(i)
	if not (gui.Enabled and me:GetAttribute("HudPlay")) or os.clock() - sentAt < 0.15 then return end
	local id = state and state.yant and state.yant.wear[KEYS[i]]
	if not id then sentAt = os.clock(); if state then me:SetAttribute("OpenYant", os.clock()) end; return end
	if os.clock() < (cd[id] or 0) then return end
	sentAt = os.clock()
	Request:FireServer("yant", KEYS[i], Fx.aim and Fx.aim() or nil)
end
local tip = U.float({ AnchorPoint = V2(0.5, 1), Position = UDim2.new(0, 123, 0, -36), Size = OFF(620, 22), TextXAlignment = CENTER, FontFace = U.font, TextSize = 15, TextWrapped = false, Text = "" }, bar)
for i, k in ipairs(KEYS) do
	local b = U.button({ Size = OFF(54, 54), Text = "", LayoutOrder = i, BackgroundColor3 = U.bg, BackgroundTransparency = 0.35 }, bar, function() use(i) end)
	b:FindFirstChildOfClass("UICorner").CornerRadius = UDim.new(0, i == 4 and 10 or 14)
	local edge = U.new("UIStroke", { Color = WHITE, Thickness = i == 4 and 2.6 or 1.8, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b)
	if not touch then U.float({ AnchorPoint = V2(1, 1), Position = UDim2.new(1, 2, 1, 3), Size = OFF(18, 18), TextXAlignment = CENTER, FontFace = U.font, TextSize = 15, ZIndex = 6, Text = k }, b) end
	local left = U.float({ Size = UDim2.fromScale(1, 1), TextXAlignment = CENTER, FontFace = U.font, TextSize = 22, ZIndex = 5, Text = "" }, b)
	btn[i] = { b = b, edge = edge, left = left }
	b.MouseEnter:Connect(function() local y = L.list[btn[i].id or ""]; if y and not touch then tip.Text = y.name .. ": " .. y.cast end end)
	b.MouseLeave:Connect(function() tip.Text = "" end)
end
local empty = U.float({ AnchorPoint = V2(touch and 1 or 0, 1), Position = touch and UDim2.new(1, -286, 1, -262) or UDim2.new(0.5, 309, 1, -34), Size = OFF(200, 22), TextXAlignment = touch and Enum.TextXAlignment.Right or Enum.TextXAlignment.Left, FontFace = U.font, TextSize = 15, TextWrapped = false, TextColor3 = U.gold, Visible = false, Text = touch and "แตะช่องว่างเพื่อสวมยันต์" or "กด L เพื่อสวมยันต์" }, root)
local function dress()
	local n = 0
	for i, x in ipairs(btn) do
		local id = state and state.yant and state.yant.wear[KEYS[i]]
		if id then n = n + 1 end
		if x.id ~= id or not x.drawn then
			x.id, x.drawn = id, true; if x.art then x.art:Destroy(); x.art = nil end
			local y = L.list[id or ""]
			if y then x.art = pic(id, { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(50, 50) }, CLOTH[y.path][2], x.b) end
			x.b.BackgroundColor3 = y and CLOTH[y.path][1] or U.bg; if y then task.delay(i * 0.3, function() Y.warm(id); Mo.warm(id) end) end
		end
	end
	if state and not me:GetAttribute("YantBar") then me:SetAttribute("YantBar", true) end
end
task.spawn(function()
	while true do
		task.wait(0.1)
		bar.Visible = me:GetAttribute("HudPlay") == true and me:GetAttribute("YantBar") == true
		empty.Visible = bar.Visible and not (btn[1].id or btn[2].id or btn[3].id or btn[4].id)
		for _, x in ipairs(btn) do
			local y = L.list[x.id or ""]; local t = y and (cd[x.id] or 0) - os.clock() or 0
			x.b.BackgroundTransparency = y and (t > 0 and 0.45 or 0.06) or 0.6
			x.edge.Color, x.edge.Transparency = y and y.color or WHITE, y and t <= 0 and 0 or 0.7
			if x.art then x.art.ImageTransparency = t > 0 and 0.6 or 0 end
			x.left.Text = y and (t > 0 and tostring(math.ceil(t)) or "") or "+"
		end
	end
end)
UIS.InputBegan:Connect(function(i, busy)
	if busy or UIS:GetFocusedTextBox() then return end
	for n, name in ipairs(CODES) do if i.KeyCode == Enum.KeyCode[name] then use(n) end end
end)

---------------- หน้ายันต์ ----------------
local wg, wroot = U.gui("Yantras", 6)
wg.IgnoreGuiInset, wg.Enabled = true, false
local back = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 0.45, Text = "", AutoButtonColor = false, Active = true }, wroot)
local box = U.panel({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(1128, 622), BackgroundTransparency = 0.05, Active = true }, back)
U.new("UIStroke", { Color = U.gold, Thickness = 1.5 }, box)
U.label({ Position = OFF(26, 12), Size = OFF(90, 38), FontFace = U.font, TextSize = 28, TextColor3 = U.gold, Text = "ยันต์" }, box)
local note = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -78, 0, 14), Size = OFF(560, 36), TextXAlignment = Enum.TextXAlignment.Right, TextSize = 16, TextWrapped = false, TextColor3 = U.dim, Text = "" }, box)
local tab, sel = "white", "w1"
local draw
local function close() wg.Enabled = false; me:SetAttribute("Upgrading", nil) end
U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 12), Size = OFF(46, 38), Text = "X" }, box, close)
local tabs = {}
for i, p in ipairs({ "white", "dark" }) do tabs[p] = U.button({ Position = OFF(120 + (i - 1) * 132, 12), Size = OFF(124, 38), Text = G.pathNames[p] }, box, function() tab = p; sel = L.order[p][1]; draw() end) end
local tiles = {}
for i = 1, 15 do
	local t = U.button({ Position = OFF(20 + (i - 1) % 5 * 134, 62 + math.floor((i - 1) / 5) * 183), Size = OFF(126, 174), Text = "", AutoButtonColor = false }, box, function() sel = L.order[tab][i]; draw() end)
	local ring = U.new("UIStroke", { Color = U.gold, Thickness = 2.5, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, t)
	local name = U.label({ Position = OFF(2, 122), Size = OFF(122, 26), TextXAlignment = CENTER, FontFace = U.font, TextSize = 16, TextWrapped = false }, t)
	local sub = U.label({ Position = OFF(2, 146), Size = OFF(122, 22), TextXAlignment = CENTER, TextSize = 13, TextWrapped = false }, t)
	local key = U.new("TextLabel", { Position = OFF(6, 6), Size = OFF(24, 24), BackgroundColor3 = U.gold, TextColor3 = U.ink, FontFace = U.font, TextSize = 17, ZIndex = 4, Visible = false }, t); U.round(key, 6)
	local bar, barB = U.slim({ Position = OFF(12, 167), Size = OFF(102, 4), Visible = false }, U.gold, t)
	tiles[i] = { b = t, ring = ring, name = name, sub = sub, key = key, art = {}, bar = bar, barB = barB }
end
local side = U.round(U.new("Frame", { Position = OFF(700, 62), Size = OFF(408, 540), BackgroundColor3 = U.bg2, BackgroundTransparency = 0.45 }, box), 12)
local dCloth = U.round(U.new("Frame", { Position = OFF(14, 14), Size = OFF(150, 150) }, side), 8)
local dArt
local dName = U.label({ Position = OFF(178, 12), Size = OFF(220, 34), FontFace = U.font, TextSize = 24, TextColor3 = U.gold, TextWrapped = false }, side)
local dPas = U.label({ Position = OFF(178, 46), Size = OFF(220, 118), TextSize = 16, RichText = true, TextYAlignment = Enum.TextYAlignment.Top }, side)
local dCast = U.label({ Position = OFF(16, 172), Size = OFF(376, 66), TextSize = 16, RichText = true, TextYAlignment = Enum.TextYAlignment.Top }, side)
local dHead = U.label({ Position = OFF(16, 240), Size = OFF(376, 24), FontFace = U.font, TextSize = 16, TextColor3 = U.gold, TextWrapped = false }, side)
local rowsF = {}
for i = 1, 7 do
	local f = U.new("Frame", { Position = OFF(16, 266 + (i - 1) * 27), Size = OFF(376, 25), BackgroundTransparency = 1 }, side)
	local a = U.label({ Size = UDim2.new(1, -96, 1, 0), TextSize = 15, TextWrapped = false }, f)
	local b = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(0, 92, 1, 0), TextXAlignment = Enum.TextXAlignment.Right, FontFace = U.font, TextSize = 15, TextWrapped = false }, f)
	rowsF[i] = { f = f, a = a, b = b }
end
local act2 = U.button({ Position = OFF(16, 458), Size = OFF(376, 30), Text = "", TextSize = 15, Visible = false }, side, function() Request:FireServer("yantRun"); close() end)
local act = U.button({ Position = OFF(16, 494), Size = OFF(376, 40), Text = "", TextSize = 17 }, side, function()
	if not (state and state.yant) then return end
	if state.yant.own[sel] then Request:FireServer("yantWear", sel) else Request:FireServer("yantTake", sel) end
end)
local act3 = U.button({ Position = OFF(16, 458), Size = OFF(376, 30), Text = "", TextSize = 15, Visible = false }, side, function() Request:FireServer("yantTake", sel) end) -- ลงซ้ำให้คมขึ้น (มินิเกม)
local function wornKey(id) for _, k in ipairs(KEYS) do if state.yant.wear[k] == id then return k end end end
function draw()
	if not (wg.Enabled and state and state.yant) then return end
	local night = G.isNight(Lighting.ClockTime)
	note.Text = state.free and "โหมดทดสอบใน Studio สวมได้ทุกลาย" or state.path and "คุณเป็นศิษย์" .. G.pathNames[state.path] or "ทำเควสศิษย์กับพระอาจารย์คง หรือหมอผีดำ ก่อน"
	for p, b in pairs(tabs) do b.BackgroundColor3 = p == tab and U.gold or U.bg2; b.TextColor3 = p == tab and U.ink or U.text end
	local cloth = CLOTH[tab]
	for i, x in ipairs(tiles) do
		local id = L.order[tab][i]; local y, own = L.list[id], state.yant.own[id]
		for q, a in pairs(x.art) do a.Visible = q == id end
		if not x.art[id] then x.art[id] = pic(id, { Position = OFF(5, 4), Size = OFF(116, 116) }, cloth[2], x.b) end
		x.art[id].ImageTransparency = own and 0 or 0.55
		x.b.BackgroundColor3 = cloth[1]; x.b.BackgroundTransparency = own and 0 or 0.35
		local ink = tab == "white" and C(66, 34, 20) or C(240, 226, 246)
		x.name.Text, x.name.TextColor3 = y.name, own and ink or tab == "white" and C(40, 24, 16) or C(200, 190, 206)
		local _, ok = L.check(G, id, state, state.yant.own, night)
		local mine = state.path == y.path
		x.barB.Visible = own ~= nil; x.bar.Size = UDim2.fromScale(L.score(own) / 100, 1); x.bar.BackgroundColor3 = tab == "white" and C(196, 120, 20) or C(196, 120, 255)
		x.sub.Text = own and "ความขลัง " .. L.score(own) or mine and ok and "ลงยันต์ได้แล้ว" or (y.big and "ลายใหญ่ " or "") .. "Lv" .. y.level
		x.sub.TextColor3 = not own and mine and ok and (tab == "white" and C(20, 120, 40) or U.green) or x.name.TextColor3
		x.ring.Transparency = id == sel and 0 or 1
		local k = wornKey(id); x.key.Visible, x.key.Text = k ~= nil, k or ""
	end
	local y = L.list[sel]; local own = state.yant.own[sel]
	dCloth.BackgroundColor3 = CLOTH[y.path][1]; if dArt then dArt:Destroy() end; dArt = pic(sel, { Position = OFF(4, 4), Size = OFF(142, 142) }, CLOTH[y.path][2], dCloth)
	dName.Text = y.name
	dPas.Text = '<font color="#B0EC8C">ติดตัว</font>\n' .. y.pas .. '\n<font color="#B0BCC2">' .. (y.big and "ลายใหญ่ สวมช่อง 8" or "สวมช่อง 5 6 7") .. "</font>"
	dCast.Text = '<font color="#FFCF5A">ร่าย</font>  <font color="#B0BCC2">รอ ' .. y.cd .. " วิ</font>\n" .. y.cast
	local rows, ok = L.check(G, sel, state, state.yant.own, night)
	local mult, grade = L.grade(own); local worth = own and "ความขลัง " .. L.score(own) .. " (" .. L.GRADES[grade][3] .. " พลัง " .. math.floor(mult * 100 + 0.5) .. "%)"
	dHead.Text = own and not state.free and "ลงยันต์นี้แล้ว  " .. worth or "เงื่อนไข  (" .. L.teacherName[y.path] .. ")"
	for i, x in ipairs(rowsF) do
		local r = rows[i]; x.f.Visible = r ~= nil and not (own and not state.free)
		if r then x.a.Text = (r.ok and "✓  " or "•  ") .. r.text; x.b.Text = r.have .. "/" .. r.need; local col = r.ok and U.green or U.text; x.a.TextColor3, x.b.TextColor3 = col, col end
	end
	local k = wornKey(sel); local mine = state.path == y.path
	local text, hot = "ยังไม่ครบเงื่อนไข", false
	if own then text, hot = k and "ถอดออกจากช่อง " .. k or "สวมยันต์นี้", not k; if not (state.free or mine) then text, hot = "ใช้ได้ตอนเป็นศิษย์" .. G.pathNames[y.path], false end
	elseif not mine then text = "ต้องเป็นศิษย์" .. G.pathNames[y.path] .. "ก่อน" elseif ok then text, hot = "ลงยันต์กับ" .. L.teacherName[y.path], true end
	act.Text, act.BackgroundColor3, act.TextColor3 = text, hot and U.gold or U.bg2, hot and U.ink or U.text
	act3.Visible = own ~= nil and (state.free or mine) or false; act3.Text = state.free and "ลองพิธีลงยันต์ลายนี้  " .. worth or "ลงซ้ำให้คมขึ้น ที่" .. L.teacherName[y.path] .. (L.fee(sel) > 0 and "  ค่าครู " .. L.fee(sel) or "")
	local both = act3.Visible and sel == "w8" and state.free; act3.Size = OFF(both and 184 or 376, 30); act3.TextSize = both and 12 or 15; act2.Size = OFF(both and 184 or 376, 30); act2.Position = OFF(both and 208 or 16, 458); act2.TextSize = both and 12 or 15
	act2.Visible = sel == "w8" and (state.free or mine and not own); act2.Text = "เริ่มวิ่งส่งสาร (รับที่พระอาจารย์คง)"
end
local function open()
	if wg.Enabled then close() elseif not me:GetAttribute("Upgrading") and me:GetAttribute("HudPlay") then
		if state and state.path and L.list[sel].path ~= state.path and not state.free then tab = state.path; sel = L.order[tab][1] end
		wg.Enabled = true; me:SetAttribute("Upgrading", "yant"); draw()
	end
end
me:GetAttributeChangedSignal("OpenYant"):Connect(open)

---------------- เครื่องมือเอฟเฟกต์ ----------------
while not Fx.kit do task.wait() end
local part, burst, ring, sound, FLAT = Fx.part, Fx.burst, Y.wave, Fx.sound, Fx.FLAT
local kit = Fx.kit; local rootOf, fade, during, ground, slash, boom, beam, pose, spinStep, tag = kit.rootOf, kit.fade, kit.during, kit.ground, kit.slash, kit.boom, kit.beam, kit.pose, kit.spinStep, kit.tag
local BALL, CYL, FF, SMOOTH, METAL = Enum.PartType.Ball, Enum.PartType.Cylinder, Enum.Material.ForceField, Enum.Material.SmoothPlastic, Enum.Material.Metal
local AWAY = CF(0, -500, 0)
-- ชุดชิ้นส่วนที่ขยับพร้อมกัน: { ขนาด, ตำแหน่ง, สี, ความใส, รูปทรง, วัสดุ, ทรงรี }
local function build(list, k)
	local set, all = {}, {}; k = k or 1
	for _, x in ipairs(list) do
		local p = part(x[1] * k, AWAY, x[3], x[4] or 0, x[6], x[5]); if x[7] then Instance.new("SpecialMesh", p).MeshType = Enum.MeshType.Sphere end
		table.insert(all, p); table.insert(set, { p, CF(x[2].Position * k) * x[2].Rotation })
	end
	return { all = all, set = set, at = function(cf) for _, x in ipairs(set) do x[1].CFrame = cf * x[2] end end }
end
local seal, pillar, embers, smoke, trail, swirl = Y.seal, Y.pillar, Y.embers, Y.smoke, Y.trail, Y.swirl
local function spirit(at, size, id, color, t, rise) Y.spirit(at, size, id, color, t, rise, gui) end
local function orb(at, size, color, t, rays) Y.orb(at, size, color, t, gui, rays) end
-- เปลี่ยนกล่องเป็นทรงรี ให้ร่างสัตว์โค้งมน (เว้นชิ้นเล็กและชิ้นที่มีรูปทรงแล้ว)
local function soft(l) for _, x in ipairs(l) do if not x[5] and math.max(x[1].X, x[1].Y, x[1].Z) > 0.6 then x[1], x[7] = x[1] * 1.22, true end end; return l end
local function around(n, fn) for i = 0, n - 1 do fn(i * 2 * pi / n, i) end end
local function polar(a, r, y) return V3(math.cos(a) * r, y or 0, math.sin(a) * r) end
local function near(p) return (workspace.CurrentCamera.CFrame.Position - p).Magnitude < 90 end
local function shake(at, k, z) if near(at) then Fx.kick(k, z) end end
local function rain(at, r, t, rate, make) local nxt = 0; during(t, {}, function(age) if age > nxt then nxt = age + rate; make(at + polar(math.random() * 6.28, math.sqrt(math.random()) * r)) end end) end
local function follow(obj, r, t, fn, out) during(t, obj.all, function(age, dt) if not r.Parent then return false end; obj.at(fn(age, dt)) end, out or 0.3) end
-- ปีกขนนก: m = ข้าง (1 ขวา -1 ซ้าย)
local function wingParts(color, hi)
	local out = {}
	for _, m in ipairs({ 1, -1 }) do for i = 0, 9 do
		local a = rad(82 - i * 11)
		for lay = 1, 3 do local len = (3.4 + i * 0.72) * ({ 1, 0.64, 0.36 })[lay]; table.insert(out, { V3(0.95 - lay * 0.1, len, 0.12), CF(m * (0.6 + i * 0.5), 1.1 + i * 0.2, 0.4 + lay * 0.07) * ANG(0, 0, -m * a) * CF(0, len / 2, 0), color:Lerp(hi, (lay - 1) / 2), lay == 1 and 0.55 or 0.45 }) end
	end end
	return out
end
local function wings(r, t, k, color, hi, y)
	local id = k > 2 and "w10" or "w7"; local name = k > 2 and "wing_garuda" or "wing_hong"
	if Mo.ready(id) then
		local q = k * (k > 2 and 0.46 or 0.72); local gap = k > 2 and 1.25 or 0.45; local o = Mo.rig({ { name .. "-", CF(gap * q, 0, 0) * ANG(0, pi, 0), q, "R" }, { name, CF(-gap * q, 0, 0) * ANG(0, pi, 0), q, "L" } }, { edge = hi, life = t + 1 })
		during(t, o.all, function(age)
			if not r.Parent then return false end
			local up, f = 1 - (1 - math.min(1, age / 0.35)) ^ 3, math.sin(age * 6)
			o.at(r.CFrame * CF(0, y or 0.4, 0.75), function(j) local m = j == "R" and 1 or -1; return ANG(0, m * (0.2 + f * 0.3 + (1 - up) * 1.1), m * ((k > 2 and -0.72 or -0.15) + f * 0.2 - (1 - up) * 0.9)) end, 0.25 + 0.75 * up)
		end, 0.3); return
	end
	local all, list = {}, wingParts(color, hi, k)
	for _, x in ipairs(list) do local p = part(x[1] * k, AWAY, x[3], x[4]); Instance.new("SpecialMesh", p).MeshType = Enum.MeshType.Sphere; table.insert(all, p) end
	during(t, all, function(age)
		if not r.Parent then return false end
		local up, flap = math.min(1, age / 0.3), math.sin(age * 5) * 0.28
		for i, x in ipairs(list) do local m = i <= 30 and 1 or -1; all[i].CFrame = r.CFrame * CF(0, y or 0, 0.3) * ANG(0, m * (0.25 + flap * 0.6) + m * (1 - up) * 1.2, m * flap) * CF(x[2].Position * k) * x[2].Rotation end
	end, 0.3)
end
-- ตัวเราลอยขึ้นยืนกลางอากาศ up ช่วงตัว นาน t วินาที ตราบที่ยังอยู่ในวง r รอบ at  (ยกความสูงสะโพก จึงยังเดินและโจมตีได้)
local hovering, hipAt = 0, {}
local function hover(up, t, at, r)
	local char = me.Character; local h, root_ = char and char:FindFirstChildOfClass("Humanoid"), rootOf(char)
	if not h or not root_ or h.SeatPart or char:GetAttribute("Mount") then return end
	hovering = hovering + 1; local my = hovering; hipAt[h] = hipAt[h] or h.HipHeight; local base, t0, u = hipAt[h], os.clock(), h.HipHeight - (hipAt[h] or h.HipHeight); local conn
	conn = Run.PreSimulation:Connect(function(dt)
		if my ~= hovering then conn:Disconnect(); return end
		if not h.Parent or h.Health <= 0 or char:GetAttribute("Mount") then hipAt[h] = nil; conn:Disconnect(); return end -- ขี่สัตว์แล้ว ระบบขี่ตั้งความสูงเอง
		local age = os.clock() - t0; local off = root_.Position - at; local on = age < t and V3(off.X, 0, off.Z).Magnitude < r
		local want = on and up + math.sin(age * 2.6) * 0.22 or 0; u = u + (want - u) * (1 - math.exp(-dt * (on and 5.5 or 4)))
		if not on and u < 0.04 then h.HipHeight = base; hipAt[h] = nil; conn:Disconnect(); return end
		h.HipHeight = base + u
	end)
end
-- ร่างที่บินผ่านหน้ากล้องจางลง ไม่ให้บังจอ
local function clearView(o, pos) local k = 1 - math.clamp(((workspace.CurrentCamera.CFrame.Position - pos).Magnitude - 6) / 5, 0, 1); for _, p in ipairs(o.all) do p.LocalTransparencyModifier = k end end
local function crawl(d, list, k, t, fn) -- ร่างที่พุ่งเป็นแนว
	local o = build(list, k); local cf = CFrame.lookAt(d.from, d.from + d.dir)
	during(t, o.all, function(age) local u = math.min(1, age / t); o.at(cf * CF(0, 0, -d.far * u)); if fn then fn(u, (cf * CF(0, 0, -d.far * u)).Position) end end, 0.35)
end
-- ลำตัวเป็นข้อเลื้อยตามกัน
local function worm(d, n, gap, t, make, sway, y)
	local segs, all = {}, {}
	for i = 1, n do local o = build(make(i, n)); segs[i] = o; for _, p in ipairs(o.all) do table.insert(all, p) end end
	local cf = CFrame.lookAt(d.from, d.from + d.dir); local len = n * gap
	local function spot(s) return cf * CF(math.sin(s * 0.35) * sway, y + math.sin(s * 0.5) * 0.4, -s) end
	during(t, all, function(age)
		local head = (d.far + len * 0.6) * math.min(1, age / t)
		for i, o in ipairs(segs) do local s = head - i * gap; if s > 0 and s < d.far + len then local a, b = spot(s), spot(s + 0.6); o.at(CFrame.lookAt(a.Position, b.Position)) else o.at(AWAY) end end
	end, 0.4)
end
-- งูและตะขาบจากโมเดล: หัว ปล้อง หาง เลื้อยตามรอยเดียวกัน ปล้องชิดกันตามขนาดที่เรียวลง
local function snake(d, kind, n, gap, k, t, sway, y, edge, taper, spread)
	local defs, off, s = {}, {}, 0; local size = function(i) return k * (1 - ((i - 1) / n) ^ 2 * taper) end
	for i = 1, n do
		local q = size(i); off[i] = s; s = s + gap * (q + size(math.min(n, i + 1))) / 2
		table.insert(defs, { kind .. (i == 1 and "_head" or i == n and "_tail" or "_seg"), CF(), q, i })
		if spread and i > 1 and i < n then table.insert(defs, { "cent_leg", CF(0.95 * q, 0, 0), q, i, 1 }); table.insert(defs, { "cent_leg-", CF(-0.95 * q, 0, 0), q, i, -1 }) end
	end
	local neck = kind == "naga" and 4 or 0; if neck > 0 then table.insert(defs, { "naga_collar", CF(), size(4), 4 }) end -- นาคชูคอ มีปลอกทองคล้อง
	local o = Mo.rig(defs, { edge = edge, life = t + 1.2 }); local cf = CFrame.lookAt(d.from, d.from + d.dir)
	local function spot(p, b) return cf * V3(math.sin(p * 0.35) * sway, y + math.sin(p * 0.5) * 0.5 + neck * k * math.max(0, 1 - b / (8 * k)) ^ 1.5, -p) end
	during(t, o.all, function(age)
		local head = (d.far + s * 0.75) * math.min(1, age / t) + 1
		o.each(function(j, i) local p = head - off[i]; if p < -1 or p > d.far + s then return nil end
			local b = head - p; local c = i == 1 and neck > 0 and CFrame.lookAt(spot(p, b), spot(p, b) + d.dir) * ANG(-0.12 + math.sin(age * 7) * 0.1, 0, 0) or CFrame.lookAt(spot(p, b), spot(p + 0.6, math.max(0, b - 0.6))); local x = defs[j]; if x[5] then c = c * CF(x[2].Position) * ANG(0, math.sin(age * 22 + i * 1.1 + x[5]) * spread, 0) * CF(-x[2].Position) end; return c end)
	end, 0.4)
end
local function tigerParts(col, tr)
	local dark, bone = C(40, 18, 10), C(255, 246, 220); local l = { { V3(1.9, 1.8, 4.4), CF(0, 2.6, 0), col, tr }, { V3(1.8, 1.6, 1.7), CF(0, 3.4, -2.8), col, tr }, { V3(1.1, 0.8, 0.7), CF(0, 3.1, -3.8), bone, tr }, { V3(0.4, 0.4, 3), CF(0, 3.6, 3.4) * ANG(0.5, 0, 0), col, tr } }
	for _, x in ipairs({ -1, 1 }) do
		for _, z in ipairs({ -1.5, 1.6 }) do table.insert(l, { V3(0.6, 2, 0.7), CF(x * 0.7, 1, z) * ANG(z < 0 and -0.5 or 0.5, 0, 0), col, tr }) end
		table.insert(l, { V3(0.5, 0.5, 0.3), CF(x * 0.65, 4.4, -2.6), col, tr }); table.insert(l, { V3(0.26, 0.2, 0.1), CF(x * 0.45, 3.7, -3.68), C(255, 255, 160), 0 }); table.insert(l, { V3(0.16, 0.5, 0.16), CF(x * 0.35, 2.6, -4.05), WHITE, 0 })
	end
	for i = -2, 2 do table.insert(l, { V3(1.72, 1.5 - math.abs(i) * 0.22, 0.22), CF(0, 2.95, i * 0.8), dark, 0.15, nil, SMOOTH }) end
	return soft(l)
end

---------------- เอฟเฟกต์ 30 ลาย  (plr, char, r, d, mine, color) ----------------
local SHOW = {}
local nines = setmetatable({}, { __mode = "k" })
function SHOW.w1(plr, char, r, d, _, col)
	if d.left then
		local s = nines[plr]; local p = s and table.remove(s); if p then burst(p.Position, 12, col, { speed = 24, size = 0.9 }); fade(p, 0.25, { Size = p.Size * 1.8 }); sound("draw", p.Position, 1.6) end; return
	end
	if nines[plr] then for _, p in ipairs(nines[plr]) do p:Destroy() end end
	local s = {}; nines[plr] = s; for i = 1, d.n do local p = part(V3(1.7, 2.6, 0.08), AWAY, i % 3 == 0 and C(120, 24, 16) or C(64, 16, 12), 0.1, SMOOTH); s[i] = p; for _, face in ipairs({ Enum.NormalId.Front, Enum.NormalId.Back }) do local g = U.new("SurfaceGui", { Face = face, SizingMode = Enum.SurfaceGuiSizingMode.FixedSize, CanvasSize = V2(100, 153), LightInfluence = 0, Brightness = 2 }, p); pic("w1", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(1.35, 1.35) }, C(255, 206, 100), g) end end
	pose(char, 3); seal(ground(r), 8, "w1", col, 1.6); ring(ground(r), 9, col, 0.5); embers(ground(r), 5, col, 1.6, 30); sound("draw", r, 0.8)
	during(d.t, table.clone(s), function(age)
		if not r.Parent or nines[plr] ~= s or #s == 0 then return false end
		for i, p in ipairs(s) do local lay = (i - 1) % 3; p.CFrame = CF(r.Position + V3(0, (lay - 1) * 1.5, 0)) * ANG(0, i * 2 * pi / 9 + age * (lay == 1 and -1.4 or 1.4), 0) * CF(0, 0, -4.4 * math.min(1, age * 4)) end
	end, 0.3)
end
function SHOW.w2(_, char, r, d, _, col)
	pose(char, 9); seal(d.at, d.r, "w2", col, 2.5); sound("draw", d.at, 0.7); local look = d.dir or r.CFrame.LookVector; local a0 = math.atan2(look.Z, look.X) -- เสาต้นแรกอยู่ข้างหน้า ไม่มีต้นไหนอยู่หลังตัวตรงกล้อง
	around(5, function(a, i) a = a + a0; local c, p = ({ C(255, 90, 70), C(255, 200, 60), C(120, 235, 130), C(100, 190, 255), C(230, 130, 255) })[i + 1], d.at + polar(a, d.r * 0.72); task.delay(i * 0.09, function() pillar(p, 3.4, c, 2.3 - i * 0.09, 36); ring(p, 4.5, c, 0.5); burst(p + V3(0, 1, 0), 12, c, { speed = 20, g = 10 }); embers(p, 2, c, 2, 16) end) end)
	task.delay(0.55, function() ring(d.at, d.r, WHITE, 0.6) end)
end
function SHOW.w3(_, char, _, d, mine, col)
	pose(char, 3); if mine then hover(5.4, d.t - 0.35, d.at, d.r * 0.75) end; seal(d.at, d.r * 0.9, "w3", C(255, 224, 236), d.t); sound("draw", d.at, 0.8); local list = {}
	for lay, v in ipairs({ { 14, d.r * 0.7, d.r * 0.5, 14 }, { 10, d.r * 0.44, d.r * 0.42, 36 }, { 7, d.r * 0.2, d.r * 0.28, 60 } }) do around(v[1], function(a) for s = 1, 2 do table.insert(list, { V3(v[3] * 0.42 / s, 0.14 + s * 0.05, v[3] * (s == 1 and 1.15 or 0.8)), ANG(0, a + lay * 0.2, 0) * CF(0, 0.4 + lay * 0.3, -v[2]) * ANG(rad(v[4]), 0, 0), s == 2 and C(255, 226, 236) or lay == 3 and C(255, 190, 214) or col, 0.45 - lay * 0.08, nil, nil, true }) end end) end
	if Mo.ready("w3") then
		embers(d.at, d.r * 0.9, C(255, 214, 170), d.t, 50); task.delay(0.55, function() ring(d.at, d.r, C(255, 200, 224), 0.6) end)
		local l = {}; for lay, v in ipairs({ { 14, 0.42, 0.62, 10 }, { 11, 0.22, 0.5, 30 }, { 8, 0.09, 0.3, 50 } }) do around(v[1], function(a) table.insert(l, { "petal", ANG(0, a + lay * 0.22, 0) * CF(0, 0.35 + lay * 0.25, -v[2] * d.r) * ANG(rad(v[4]), 0, 0), V3(d.r * v[3] * 0.62, d.r * v[3], d.r * v[3]) }) end) end
		local o = Mo.rig(l, { edge = C(255, 170, 205), life = d.t + 1.5, tr = 0.08 }); during(d.t, o.all, function(age) o.at(CF(d.at) * ANG(0, age * 0.25, 0), nil, math.max(0.05, 1 - (1 - math.min(1, age / 0.7)) ^ 3)) end, 0.5); return
	end
	local o = build(list); during(d.t, o.all, function(age) local u = 1 - (1 - math.min(1, age / 0.6)) ^ 3; for i, x in ipairs(o.set) do x[1].Size = list[i][1] * math.max(0.04, u); x[1].CFrame = CF(d.at) * ANG(0, age * 0.3, 0) * CF(x[2].Position * u) * x[2].Rotation end end, 0.5)
	embers(d.at, d.r, C(255, 214, 170), d.t, 60); pillar(d.at, 5, C(255, 190, 214), d.t, 16, 4); task.delay(0.55, function() ring(d.at, d.r, C(255, 200, 224), 0.6) end)
end
function SHOW.w4(_, char, _, d, _, col)
	pose(char, 9); seal(d.at, d.r, "w4", col, d.t); sound("slam", d.at, 1.2); local list, poles = {}, {}; local w = 2 * d.r * math.tan(pi / 8); local new = Mo.ready("w4")
	around(8, function(a) local b = ANG(0, a, 0) * CF(0, 0, -d.r); for _, y in ipairs({ 1, 3.4, 5.8 }) do table.insert(list, { V3(w, 0.18, 0.18), b * CF(0, y, 0), C(255, 176, 50), 0.35 }) end; table.insert(list, { V3(w, 6, 0.1), b * CF(0, 3.2, 0), col, 0.86 }); local e = ANG(0, a + pi / 8, 0) * CF(0, 0, -d.r / math.cos(pi / 8)); if new then table.insert(poles, { "post", e, 1 }); return end; table.insert(list, { V3(0.7, 8, 0.7), e * CF(0, 4, 0), C(255, 244, 200), 0.1 }); table.insert(list, { V3(1.2, 1.2, 1.2), e * CF(0, 8.6, 0) * ANG(0.78, 0, 0.6), col, 0 }) end)
	swirl(d.at, d.r, col, 0.8, 7, 4); embers(d.at, d.r, col, d.t, 30); task.delay(0.35, function() ring(d.at, d.r * 1.1, col, 0.5) end); local o = build(list); local ps = new and Mo.rig(poles, { edge = C(255, 200, 90), life = d.t + 1 }); if ps then during(d.t, ps.all, function(age) if age < 0.5 then ps.at(CF(d.at + V3(0, -10 * (1 - math.min(1, age / 0.35)) ^ 2, 0))) end end, 0.4) end; during(d.t, o.all, function(age) if age < 0.5 then o.at(CF(d.at + V3(0, -9 * (1 - math.min(1, age / 0.35)) ^ 2, 0))) end end, 0.4)
end
function SHOW.w5(_, char, _, d, _, col)
	pose(char, 9); seal(d.at, d.r, "w5", col, 2.2); sound("draw", d.at, 0.5); local top = d.at + V3(0, 34, 0)
	orb(top, 44, C(255, 170, 50), 1.9, true); spirit(top, 20, "w5", C(255, 150, 40), 2.1, 0); Y.gather(d.at, d.r * 0.7, col, 0.6)
	task.delay(0.8, function()
		pillar(d.at, d.r * 1.25, C(255, 176, 60), 0.9, 36, 6); Y.flash(d.at, col, 60, 0.8); embers(d.at, d.r, C(255, 150, 50), 1, 90); task.delay(0.16, function() ring(d.at, d.r * 0.7, WHITE, 0.6) end)
		ring(d.at, d.r, col, 0.6); sound("slam", d.at, 0.6); shake(d.at, 1.1, 6); around(12, function(a, i) burst(d.at + polar(a, d.r * (0.4 + i % 3 * 0.22), 1), 7, C(255, 130, 40), { tex = "fire_main", speed = 16, size = 3, size2 = 0.5, life = 0.9, g = 16 }) end)
	end)
end
function SHOW.w6(_, char, _, d, _, col)
	pose(char, 3); seal(d.at, d.r * 0.8, "w6", col, 3); spirit(d.at + V3(0, 9, 0), 9, "w6", col, 2.4); sound("draw", d.at, 1.3); pillar(d.at, 7, col, 2.4, 24, 5); embers(d.at, d.r, col, d.t, 40)
	rain(d.at, d.r, d.t, 0.07, function(p) local silver = math.random() < 0.35; local q = part(V3(0.18, 1.1, 1.1), CF(p + V3(0, 26, 0)) * ANG(math.random() * 3, math.random() * 3, 0), silver and C(226, 234, 244) or C(255, 204, 60), 0, nil, CYL); Tween:Create(q, TweenInfo.new(1, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { CFrame = CF(p + V3(0, 0.3, 0)) * ANG(math.random() * 9, math.random() * 9, 0) }):Play(); task.delay(1, function() fade(q, 0.4) end); Debris:AddItem(q, 1.6) end)
end
function SHOW.w7(_, _, r, d, _, col) wings(r, d.t, 1.1, col, C(255, 246, 210)); ring(ground(r), 8, col, 0.5); burst(r.Position, 22, C(255, 240, 190), { speed = 24, size = 1, g = 4 }); sound("roll", r, 0.8); swirl(r, 6, col, 0.9, 10, 4); embers(ground(r), 5, col, 0.8, 40) end
function SHOW.w8(_, char, r, d, mine, col)
	pose(char, 5); spirit(r.Position + V3(0, 5, 0), 9, "w8", C(255, 236, 190), 0.9, 6); sound("roll", r, 0.7); burst(ground(r), 14, C(200, 180, 150), { tex = "smoke_main", speed = 16, size = 1.4, size2 = 3, glow = 0, tr = 0.4, life = 0.7, g = 0 })
	if mine then
		local t0 = os.clock(); local conn; r.AssemblyLinearVelocity = V3(0, workspace.Gravity * d.t / 2, 0) + d.dir * d.dist / d.t
		conn = Run.PreSimulation:Connect(function() if os.clock() - t0 > d.t or not r.Parent then conn:Disconnect(); if r.Parent then r.AssemblyLinearVelocity = V3(0, r.AssemblyLinearVelocity.Y, 0) end; return end; local v = d.dir * d.dist / d.t; r.AssemblyLinearVelocity = V3(v.X, r.AssemblyLinearVelocity.Y, v.Z) end); Fx.hold(d.t)
	end
	for i = -1, 1 do local p = part(V3(0.1, 0.1, 0.1), r.CFrame, col, 1); trail(p, i == 0 and 2.4 or 0.8, col, 0.45); during(d.t, {}, function() if not r.Parent then return false end; p.CFrame = r.CFrame * CF(i * 1.3, i == 0 and 0 or 0.8, 0) end); Debris:AddItem(p, d.t + 0.6) end
	task.delay(d.t, function() if not r.Parent then return end; local at = ground(r); pose(char, 9); boom(at, d.r, C(255, 236, 190)); pillar(at, 5, C(255, 226, 160), 0.35, 20, 4); embers(at, d.r * 0.7, col, 0.6, 50); Y.flash(at, col, 40, 0.5); seal(at, d.r, "w8", C(255, 236, 200), 0.9); shake(at, 0.9, 5); around(10, function(a) local p = part(V3(1.4, 2.6, 1.4), CF(at + polar(a, d.r * 0.55, -0.4)) * ANG(math.random(), a, 0.5), C(150, 128, 100), 0, Enum.Material.Slate); task.delay(0.6, function() fade(p, 0.4) end); Debris:AddItem(p, 1.1) end) end)
end
function SHOW.w9(_, char, r, d, _, col)
	pose(char, 2); seal(ground(r), 7, "w9", col, 1.5); sound("draw", r, 1.5); swirl(r, 5, col, 1, 9, 4); embers(ground(r), 4, col, d.t, 14); local list = { { V3(8.4, 8.4, 8.4), CF(), col, 0.3, BALL, FF } }
	around(6, function(a) table.insert(list, { V3(0.9, 0.9, 0.9), ANG(0, a, 0) * CF(0, 0, -4.4) * ANG(0.78, 0, 0.6), C(230, 248, 255), 0.05 }); table.insert(list, { V3(0.5, 0.5, 0.5), ANG(0, a + 0.5, 0) * CF(0, 2.2, -3.6) * ANG(0.78, 0, 0.6), col, 0.05 }) end)
	follow(build(list), r, d.t, function(age) return CF(r.Position) * ANG(0, age * 1.6, 0) end)
	local h = U.new("Highlight", { FillColor = C(190, 236, 255), FillTransparency = 0.35, OutlineColor = WHITE, DepthMode = Enum.HighlightDepthMode.Occluded, Adornee = char }, gui); Debris:AddItem(h, d.t)
end
function SHOW.w10(_, char, r, d, _, col)
	pose(char, 9); seal(d.at, d.r, "w10", col, 2); sound("draw", r, 0.5); spirit(d.at + V3(0, 12, 0), 26, "w10", C(255, 200, 110), 2.1, 3); embers(d.at, d.r, C(255, 170, 70), 1.8, 70); wings(r, 1.9, 3.4, col, C(255, 214, 120), 3)
	task.delay(0.7, function() sound("slam", d.at, 0.7); shake(d.at, 1.2, 6); Y.flash(d.at, col, 60, 0.7); for i = 1, 4 do task.delay(i * 0.09, function() ring(d.at + V3(0, i * 0.8, 0), d.r * (0.4 + i * 0.16), i % 2 == 0 and WHITE or col, 0.55) end) end; around(22, function(a) local p = part(V3(0.24, 0.24, 7), CFrame.lookAt(d.at + polar(a, 4, 1 + math.random() * 5), d.at + polar(a + 0.4, 9, 3)), C(255, 236, 200), 0.3); fade(p, 0.6, { CFrame = p.CFrame * CF(0, 0, -d.r) }) end) end)
end
function SHOW.w11(_, char, r, d, _, col)
	pose(char, 4); seal(d.at, d.r * 0.7, "w11", col, 1.4); spirit(r.Position + V3(0, 7, 0), 15, "w11", col, 1.4, 1); sound("slam", r, 0.5)
	task.delay(0.22, function() shake(d.at, 0.9, 4); Y.flash(r.Position, col, 50, 0.6); embers(d.at, d.r * 0.8, col, 0.8, 70); for i = 1, 4 do task.delay(i * 0.1, function() if r.Parent then ring(d.at + V3(0, i * 0.6, 0), d.r * (0.4 + i * 0.16), col, 0.5) end end) end; burst(r.Position + V3(0, 3, 0), 34, col, { speed = 52, size = 1.4 }) end)
	for _, m in ipairs(d.list) do tag(m, d.t, "กลัว", C(255, 214, 120), 22) end
end
function SHOW.w12(_, char, _, d, _, col)
	pose(char, 9); seal(d.at, d.r, "w12", col, d.t); sound("slam", d.at, 0.7); local list = {}
	for lay = 0, 3 do local a0 = rad(12 + lay * 23); local n = ({ 14, 12, 8, 4 })[lay + 1]; local rr, y = math.cos(a0) * d.r, math.sin(a0) * d.r * 0.72; local w = 2 * rr * math.tan(pi / n) * 0.93; around(n, function(a) local b = ANG(0, a + lay * 0.2, 0) * CF(0, y, -rr) * ANG(-a0 * 0.9, 0, 0); table.insert(list, { V3(w, 4.6, 0.3), b, lay % 2 == 0 and col or C(80, 200, 130), 0.84 }); table.insert(list, { V3(w * 0.55, 2.4, 0.42), b, C(150, 240, 180), 0.8 }) end) end
	ring(d.at, d.r, col, 0.6); embers(d.at, d.r, C(150, 255, 180), d.t, 26); swirl(d.at, d.r, col, 0.8, 8, 4); local o = build(list); during(d.t, o.all, function(age) local u = math.min(1, age / 0.35); if age < 0.5 then for i, x in ipairs(o.set) do x[1].CFrame = CF(d.at) * CF(x[2].Position * u) * x[2].Rotation end end end, 0.4)
end
function SHOW.w13(_, char, r, d, _, col)
	pose(char, 3); seal(d.at, d.r * 0.8, "w13", col, 2.4); sound("draw", r, 1.9); embers(d.at, d.r * 0.8, col, d.t, 34); spirit(d.at + V3(0, 9, 0), 9, "w13", col, 2.6)
	if Mo.ready("w13") then for q = 1, 2 do
		local o = Mo.bird("sali", 1.9, { edge = q == 1 and C(255, 206, 80) or C(120, 220, 255), life = d.t + 1 }); trail(o.all[1], 1, q == 1 and C(255, 206, 80) or C(120, 220, 255), 0.6)
		during(d.t, o.all, function(age) if not r.Parent then return false end; o.at(CF(d.at + V3(0, 6.5 + math.sin(age * 4 + q) * 0.8, 0)) * ANG(0, -age * 2.2 + q * pi, 0) * CF(math.max(5, d.r * 0.4), 0, 0) * ANG(0.05, pi, 0.35), Mo.flap(0.15 + math.sin(age * 17 + q) * 0.65)); clearView(o, o.all[1].Position) end, 0.3)
	end else for q = 1, 2 do local c = q == 1 and C(255, 206, 80) or C(120, 220, 255); local o = build(soft({ { V3(0.9, 0.9, 1.8), CF(), c, 0 }, { V3(0.7, 0.7, 0.7), CF(0, 0.5, -1), c, 0 }, { V3(0.2, 0.2, 0.5), CF(0, 0.45, -1.5), C(255, 120, 40), 0 }, { V3(1.9, 0.12, 1.1), CF(1.2, 0.3, 0) * ANG(0, 0, 0.4), WHITE, 0.1 }, { V3(1.9, 0.12, 1.1), CF(-1.2, 0.3, 0) * ANG(0, 0, -0.4), WHITE, 0.1 }, { V3(0.5, 0.12, 1.6), CF(0, 0.1, 1.5), c, 0.1 } })); trail(o.all[1], 0.9, c, 0.7); follow(o, r, d.t, function(age) return CF(d.at + V3(0, 6 + math.sin(age * 4 + q) * 0.8, 0)) * ANG(0, -age * 2.4 + q * pi, 0) * CF(d.r * 0.45, 0, 0) end) end end
	for _, m in ipairs(d.list) do tag(m, d.t, "♪", col, 40) end
end
function SHOW.w14(_, char, r, d, _, col)
	pose(char, 9); seal(ground(r), 10, "w14", col, 1.6); ring(ground(r), d.r, col, 0.6); sound("draw", r, 0.9); swirl(r, 6, C(255, 214, 110), 1, 13, 4); embers(ground(r), 6, C(255, 214, 110), d.t, 16); local list = { { V3(0.24, 7, 0.24), CF(0, 9, 0), C(255, 214, 110), 0.05 }, { V3(0.8, 0.8, 0.8), CF(0, 13.4, 0) * ANG(0.78, 0, 0.6), WHITE, 0 } }
	for i = 0, 4 do local w = 9.5 - i * 1.75; table.insert(list, { V3(0.5, w, w), CF(0, 7.4 + i * 1.3, 0) * FLAT, i % 2 == 0 and C(250, 236, 200) or C(196, 40, 30), 0.12, CYL, SMOOTH }); table.insert(list, { V3(0.2, w + 0.5, w + 0.5), CF(0, 7.1 + i * 1.3, 0) * FLAT, C(255, 196, 70), 0.1, CYL }) end
	around(12, function(a) table.insert(list, { V3(0.12, 1.6, 0.12), CF(polar(a, 4.7, 6.3)), C(255, 230, 150), 0.1 }) end)
	follow(build(list), r, d.t, function(age) return CF(r.Position + V3(0, 6 * math.max(0, 1 - age * 3), 0)) * ANG(0, age * 0.8, 0) end)
	local nxt = 0; during(d.t, {}, function(age) if not r.Parent then return false end; if age > nxt then nxt = age + 1; ring(ground(r), d.r, col, 0.9) end end)
end
function SHOW.w15(_, char, _, d, _, col)
	pose(char, 9); seal(d.at, d.r, "w15", col, 2.6); sound("draw", d.at, 0.5); local w = d.r * 0.42
	for i = 0, 15 do local x, z = (i % 4 - 1.5) * w, (math.floor(i / 4) - 1.5) * w; task.delay(i * 0.045, function() local at, c = d.at + V3(x, 0.3, z), i % 3 == 0 and C(255, 244, 210) or col; local p = part(V3(w * 0.86, 0.12, w * 0.86), CF(at), c, 0.82); pillar(at, w * 0.5, c, 1.7, 18, 3); task.delay(1.7, function() fade(p, 0.5) end) end) end; embers(d.at, d.r, col, 2.2, 50)
	task.delay(0.8, function() sound("slam", d.at, 0.8); shake(d.at, 0.8, 5); Y.flash(d.at, col, 60, 0.7); burst(d.at + V3(0, 3, 0), 50, C(255, 236, 170), { speed = 50, size = 1.6, life = 1, g = 8 }); ring(d.at, d.r, WHITE, 0.7) end)
end
function SHOW.d1(_, char, r, d, _, col)
	pose(char, 1); spirit(r.Position + V3(0, 6, 0), 9, "d1", col, 1.2); sound("draw", r, 0.6); swirl(r, 5, col, 0.8, 8, 3); smoke(ground(r), 5, C(20, 50, 34), 0.8); local a = r.Position + V3(0, 3, 0)
	for i, x in ipairs(d.list) do
		local o = Mo.ready("d1") and Mo.rig({ { "prai", CF(), 1 } }, { edge = col, life = 4, tr = 0.05 }) or build({ { V3(1.7, 1.9, 1.7), CF(), col, 0.25, BALL }, { V3(0.34, 0.5, 0.2), CF(-0.35, 0.1, -0.8), C(10, 30, 20), 0 }, { V3(0.34, 0.5, 0.2), CF(0.35, 0.1, -0.8), C(10, 30, 20), 0 }, { V3(1.1, 1.1, 1.6), CF(0, -0.2, 1.1), col, 0.5, BALL }, { V3(0.7, 0.7, 1.4), CF(0, -0.3, 2.1), col, 0.65, BALL } }); trail(o.all[1], 1.7, col, 0.5)
		local off, last, was = r.CFrame.RightVector * (i - 3) * 7 + V3(0, 5 + i % 2 * 3, 0), a + d.dir * 40, a
		during(x[2], o.all, function(age) local t = x[1] and rootOf(x[1]); if t then last = t.Position end; local u = math.min(1, age / x[2]); local p = a:Lerp(last, u) + off * math.sin(pi * u); o.at(CFrame.lookAt(p, p + (p - was) + V3(0, 0, 0.001))); was = p end, 0.1)
		task.delay(x[2], function() burst(last, 14, col, { speed = 24, size = 1.1 }); ring(last - V3(0, 2.6, 0), 4, col, 0.35); if x[1] then sound("hit", last, 1.2) end end)
	end
end
function SHOW.d2(_, char, r, d, _, col)
	if d.save then spirit(r.Position + V3(0, 4, 0), 10, "d2", col, 1.6, 5); burst(r.Position, 40, col, { speed = 40, size = 1.2 }); ring(ground(r), 9, col, 0.5); sound("slam", r, 1.3); return end
	pose(char, 3); seal(d.at, 9, "d2", col, 1.6); sound("draw", d.at, 0.7); swirl(d.at, 6, col, 0.9, 7, 3); embers(d.at, 6, col, 1.5, 26); burst(d.at + V3(0, 1, 0), 26, C(214, 190, 130), { tex = "smoke_main", speed = 22, size = 1.4, size2 = 3.4, glow = 0, tr = 0.35, life = 0.9, g = 0 })
end
local function flock(r, at, n, rad_, t, col)
	if Mo.ready("d3") then
		for i = 1, 16 do
			local o = Mo.bird("crow", 1.15 + i % 3 * 0.2, { life = t + 1 }); local a0, rr, h, w = i * 2.4, rad_ * (0.3 + i % 7 / 9), 2 + i % 5 * 1.7, 1.9 + i % 3 * 0.5
			during(t, o.all, function(age) o.at(CF(at + V3(0, h + math.sin(age * 3 + i), 0)) * ANG(0, -(a0 + age * w), 0) * CF(rr * math.min(1, age * 2.5), 0, 0) * ANG(0, pi, 0.3), Mo.flap(0.1 + math.sin(age * 15 + i) * 0.7)); clearView(o, o.all[1].Position) end, 0.3)
		end; return
	end
	local all, birds = {}, {}
	for i = 1, n do local o = build({ { V3(0.5, 0.45, 1.3), CF(), C(20, 14, 26), 0, nil, SMOOTH }, { V3(1.5, 0.1, 0.7), CF(), C(34, 24, 48), 0, nil, SMOOTH }, { V3(1.5, 0.1, 0.7), CF(), C(34, 24, 48), 0, nil, SMOOTH }, { V3(0.2, 0.12, 0.12), CF(0, 0.12, -0.6), col, 0 } }); birds[i] = { o, i * 2.4, rad_ * (0.25 + i % 7 / 9), 1.5 + i % 5 * 1.6, 2.4 + i % 3 }; for _, p in ipairs(o.all) do table.insert(all, p) end end
	during(t, all, function(age) for i, b in ipairs(birds) do local cf = CF(at + V3(0, b[4] + math.sin(age * 3 + i), 0)) * ANG(0, -(b[2] + age * b[5]), 0) * CF(b[3] * math.min(1, age * 2.5), 0, 0); local f = math.sin(age * 16 + i) * 0.7; local s = b[1].set; s[1][1].CFrame = cf; s[2][1].CFrame = cf * ANG(0, 0, f) * CF(0.85, 0, 0); s[3][1].CFrame = cf * ANG(0, 0, -f) * CF(-0.85, 0, 0); s[4][1].CFrame = cf * CF(0, 0.12, -0.66) end end, 0.3)
end
function SHOW.d3(_, char, r, d, _, col) pose(char, 3); seal(d.at, d.r * 0.8, "d3", col, 2.4); spirit(d.at + V3(0, 9, 0), 13, "d3", col, 1.6); sound("swing", r, 0.6); smoke(d.at, d.r * 0.8, C(26, 14, 34), d.t, 36); swirl(d.at, d.r * 0.8, C(170, 90, 255), 1.1, 14, 4); flock(r, d.at, 30, d.r, d.t, C(255, 60, 60)); for _, m in ipairs(d.list) do tag(m, d.t, "มองไม่เห็น", C(200, 170, 255), 18) end end
function SHOW.d4(_, char, _, d, _, col)
	pose(char, 9); seal(d.at, d.r, "d4", col, 2); sound("slam", d.at, 1.4); shake(d.at, 0.5); ring(d.at, d.r, col, 0.5); embers(d.at, d.r, C(255, 110, 60), 1.8, 50)
	for _, m in ipairs(d.list) do
		local t = rootOf(m)
		if t then
			local k = math.max(1, m:GetExtentsSize().Y / 6); local list = {}
			around(4, function(a, i) local from, to = polar(a + 0.4, 5 * k, -3 * k), V3(0, (i % 2) * 1.2 * k, 0); for j = 0, 7 do local cf = CFrame.lookAt(from:Lerp(to, j / 7), to) * ANG(0, 0, j % 2 * pi / 2); table.insert(list, { V3(0.62, 0.2, 1), cf, j % 3 == 0 and col or C(84, 78, 84), 0, nil, j % 3 == 0 and Enum.Material.Neon or METAL }) end end)
			for y = -1, 1 do table.insert(list, { V3(0.3, 3.4 * k, 3.4 * k), CF(0, y * 1.1 * k, 0) * FLAT, col, 0.55, CYL }) end
			local o = build(list); during(d.t, o.all, function(age) if not t.Parent then return false end; o.at(CF(t.Position - V3(0, 4 * math.max(0, 1 - age * 5), 0))) end, 0.3); ring(t.Position - V3(0, 2.8 * k, 0), 5 * k, col, 0.5); burst(t.Position - V3(0, 2.6 * k, 0), 12, col, { speed = 20 })
		end
	end
end
function SHOW.d5(_, char, r, d, _, col)
	pose(char, 9); seal(d.at, d.r, "d5", col, 2.2); sound("draw", d.at, 0.35); spirit(d.at + V3(0, 15, 0), 24, "d5", C(224, 130, 255), 2.2, 1)
	Y.gather(d.at, d.r, col, 0.8); smoke(d.at, d.r * 0.8, C(30, 8, 46), 1.8, 40); orb(d.at + V3(0, 27, 0), 30, C(255, 190, 110), 1.9, true); local dome = part(V3(2, 2, 2), CF(d.at), C(14, 4, 26), 0.25, SMOOTH, BALL); Tween:Create(dome, TweenInfo.new(0.5), { Size = V3(1, 1, 1) * d.r * 2.1, Transparency = 0.55 }):Play()
	local moon, eat = part(V3(9, 9, 9), CF(d.at + V3(0, 27, 0)), C(255, 236, 190), 0, nil, BALL), part(V3(9.6, 9.6, 9.6), CF(d.at + V3(12, 27, 0)), C(8, 2, 14), 0, SMOOTH, BALL); Tween:Create(eat, TweenInfo.new(0.75), { Position = d.at + V3(1.2, 27, 0) }):Play(); during(2, { dome, moon, eat }, function() end, 0.5)
	task.delay(0.8, function() sound("slam", d.at, 0.5); shake(d.at, 1.1, 6); ring(d.at, d.r, col, 0.6); pillar(d.at, 8, col, 0.9, 30, 5); Y.flash(d.at, col, 60, 0.7); for i = 1, 26 do local p = part(V3(0.8, 0.8, 0.8), CF(d.at + polar(i * 0.7, d.r * (0.4 + i % 4 * 0.18), 2)), C(255, 40, 80), 0.1, nil, BALL); trail(p, 0.7, C(255, 60, 100), 0.3); task.delay(i * 0.02, function() if r.Parent then Tween:Create(p, TweenInfo.new(0.6, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Position = r.Position }):Play() end end); Debris:AddItem(p, 0.65 + i * 0.02) end end)
end
function SHOW.d6(_, char, r, d, _, col)
	pose(char, 5); seal(ground(r), 8, "d6", col, 1.6); spirit(r.Position + V3(0, 6, 0), 12, "d6", col, 1.4); sound("slam", r, 1.5); ring(ground(r), 9, col, 0.5); swirl(r, 6, col, 0.9, 9, 4); embers(ground(r), 4, col, d.t, 14); Y.flash(r.Position, col, 40, 0.5); burst(r.Position, 30, col, { speed = 34, size = 1.3 })
	if Mo.ready("d6") then
		local o = Mo.tiger(1.1, { edge = C(255, 190, 70), life = d.t + 1 }); local pos, w = r.CFrame * CF(3.4, -2.95, 6), 0
		during(d.t, o.all, function(age, dt)
			if not r.Parent then return false end
			local want = r.CFrame * CF(3.4, -2.95, 4.2); local v = math.min(1, (want.Position - pos.Position).Magnitude / 3) + (age < 0.5 and 0.7 or 0)
			pos = pos:Lerp(want, math.min(1, dt * 7)); w = w + dt * (3 + 12 * math.min(1, v)); o.at(pos * CF(0, math.abs(math.sin(w)) * 0.5 * math.min(1, v), 0), Mo.gallop(w, 0.08 + 0.6 * math.min(1, v)))
		end, 0.3)
	else follow(build(tigerParts(col, 0.55), 1.15), r, d.t, function(age) local run = r.AssemblyLinearVelocity.Magnitude > 3 and math.sin(age * 14) * 0.12 or 0; return r.CFrame * CF(0, -3.1 + math.abs(run) * 3, 0.6) * ANG(run, 0, 0) end) end
	local h = U.new("Highlight", { FillColor = col, FillTransparency = 0.7, OutlineColor = C(255, 200, 110), DepthMode = Enum.HighlightDepthMode.Occluded, Adornee = char }, gui); Debris:AddItem(h, d.t)
end
function SHOW.d7(_, char, r, d, _, col)
	pose(char, 1); seal(d.from, 8, "d7", col, 1.8); sound("swing", r, 0.5); swirl(r, 5, col, 0.7, 7, 3)
	if Mo.ready("d7") then snake(d, "naga", 15, 1.72, 1.25, 1.5, 2.6, 2.3, C(255, 214, 90), 0.6) else worm(d, 20, 1.5, 1.3, function(i, n) local w = i == 1 and 3 or 2.6 * (1 - (i / n) ^ 2 * 0.7); if i > 1 then return soft { { V3(w, w, 1.9), CF(), i % 2 == 0 and C(40, 140, 60) or C(70, 190, 80), 0.05, nil, SMOOTH }, { V3(0.3, 0.9, 1), CF(0, w / 2 + 0.3, 0) * ANG(0.5, 0, 0), C(255, 200, 70), 0 }, { V3(w * 0.7, 0.3, 1.9), CF(0, -w / 2, 0), C(220, 236, 150), 0, nil, SMOOTH } } end
		local l = { { V3(3, 2, 3.6), CF(0, 0.5, 0), C(50, 160, 70), 0, nil, SMOOTH }, { V3(2.4, 0.6, 2.6), CF(0, -0.9, -0.6) * ANG(-0.35, 0, 0), C(200, 60, 60), 0, nil, SMOOTH } }
		for _, x in ipairs({ -1, 1 }) do table.insert(l, { V3(0.5, 0.5, 0.3), CF(x * 0.9, 1.1, -1.7), C(255, 240, 80), 0 }); table.insert(l, { V3(0.24, 1.1, 0.24), CF(x * 0.8, -0.6, -1.6), WHITE, 0 }); table.insert(l, { V3(0.4, 2.6, 0.8), CF(x * 0.6, 2.4, 0.4) * ANG(0.5, 0, -x * 0.35), C(255, 200, 70), 0 }) end
		table.insert(l, { V3(0.5, 3.4, 1), CF(0, 2.8, 0.5) * ANG(0.5, 0, 0), C(255, 160, 50), 0 }); return soft(l) end, 2.6, 2) end
	for i = 1, 12 do task.delay(0.35 + i * 0.05, function() burst(d.from + d.dir * d.far * i / 12 + V3(math.random() * 6 - 3, 1, math.random() * 6 - 3), 8, col, { tex = "smoke_main", speed = 10, size = 2.4, size2 = 5, glow = 0.7, tr = 0.35, life = 1.6, g = 2 }) end) end
end
function SHOW.d8(_, char, r, d, _, col)
	pose(char, 1); seal(d.from, 7, "d8", col, 1.4); sound("swing", r, 0.8); swirl(r, 5, col, 0.6, 6, 3)
	if Mo.ready("d8") then snake(d, "cent", 15, 1.12, 1.35, 1.2, 3, 1.15, C(255, 150, 50), 0.35, 0.42) else worm(d, 18, 1.15, 1, function(i) local l = { { V3(2.3, 1, 1.1), CF(), i % 2 == 0 and C(200, 60, 24) or C(255, 120, 40), 0, nil, i % 2 == 0 and SMOOTH or nil } }; for _, x in ipairs({ -1, 1 }) do table.insert(l, { V3(1.6, 0.18, 0.24), CF(x * 1.8, -0.3, 0) * ANG(0, x * 0.4 * (i % 2 == 0 and 1 or -1), x * -0.4), C(255, 190, 60), 0 }); if i == 1 then table.insert(l, { V3(0.2, 0.2, 1.9), CF(x * 0.7, 0.4, -1.4) * ANG(0.2, x * -0.4, 0), C(255, 220, 90), 0 }); table.insert(l, { V3(0.4, 0.4, 0.2), CF(x * 0.6, 0.4, -0.6), C(255, 255, 160), 0 }) end end; return soft(l) end, 3.2, 0.9) end
	for i = 1, 14 do task.delay(0.12 + i * 0.05, function() burst(d.from + d.dir * d.far * i / 14 + V3(0, 0.8, 0), 9, C(255, 120, 40), { tex = "fire_main", speed = 14, size = 2.6, size2 = 0.5, life = 0.9, g = 14 }) end) end
end
function SHOW.d9(_, char, r, d, _, col)
	pose(char, 2); seal(ground(r), 7, "d9", col, 1.6); sound("hurt", r, 0.7); swirl(r, 4.5, C(255, 60, 40), 0.9, 8, 4); embers(ground(r), 4, col, d.t, 16); ring(ground(r), 7, col, 0.4); burst(r.Position, 26, C(200, 20, 30), { speed = 26, size = 1 })
	local h = U.new("Highlight", { FillColor = C(120, 14, 20), FillTransparency = 0.35, OutlineColor = C(255, 90, 70), DepthMode = Enum.HighlightDepthMode.Occluded, Adornee = char }, gui); Debris:AddItem(h, d.t)
	local list = {}; around(8, function(a, i) table.insert(list, { V3(0.3, 3.2, 0.8), ANG(0, a, 0) * CF(0, 0, -3.3) * ANG(0, 0, i % 2 == 0 and 0.6 or -0.6), i % 2 == 0 and col or C(255, 200, 120), 0.2 }) end); follow(build(list), r, d.t, function(age) return CF(r.Position) * ANG(0, age * 2.2, 0) end)
end
function SHOW.d10(_, char, r, d, _, col)
	pose(char, 9); seal(d.from, 12, "d10", col, 1.6); spirit(r.Position + V3(0, 10, 0), 16, "d10", col, 1.2); sound("draw", r, 0.4)
	local body, dark, l = C(150, 30, 16), C(50, 14, 12), {}
	for _, x in ipairs({ { V3(4, 4, 8), CF(0, 5, 0), body }, { V3(4.4, 3, 3), CF(0, 6.6, -2), dark }, { V3(2.8, 2.8, 3), CF(0, 5.2, -5.4), body }, { V3(2, 1.3, 1.4), CF(0, 4.4, -7), dark }, { V3(0.5, 0.5, 5), CF(0, 5, 6) * ANG(-0.6, 0, 0), dark } }) do table.insert(l, { x[1], x[2], x[3], 0, nil, SMOOTH }) end
	for _, x in ipairs({ -1, 1 }) do
		for i = 0, 4 do table.insert(l, { V3(1.5, 0.85 - i * 0.14, 0.85 - i * 0.14), CF(x * (1.7 + i * 1.1), 6.9 + i * i * 0.26, -5.2) * ANG(0, 0, x * (0.1 + i * 0.24)), i > 2 and C(255, 220, 120) or C(70, 50, 40), 0, nil, i > 2 and Enum.Material.Neon or SMOOTH }) end
		for _, z in ipairs({ -2.6, 2.8 }) do table.insert(l, { V3(1.2, 3.6, 1.2), CF(x * 1.3, 1.8, z) * ANG(z < 0 and -0.5 or 0.5, 0, 0), dark, 0, nil, SMOOTH }) end
		table.insert(l, { V3(0.5, 0.4, 0.2), CF(x * 0.9, 5.8, -6.95), C(255, 236, 90), 0 })
	end
	for i = 0, 5 do table.insert(l, { V3(0.8, 2.6 - i * 0.2, 1.4), CF(0, 8 - i * 0.3, -3 + i * 1.4) * ANG(0.7, 0, 0), i % 2 == 0 and C(255, 130, 40) or C(255, 210, 80), 0.1 }) end
	soft(l); Y.gather(d.from, 10, col, 0.35); embers(d.from, 9, C(255, 120, 40), 1.2, 50)
	task.delay(0.4, function()
		local nxt = 0; sound("slam", d.from, 0.6); local go = Mo.ready("d10") and function(_, _, _, t, fn) local o = Mo.buffalo(1.2, { edge = C(255, 110, 40), life = 3, rise = 0.06 }); local cf = CFrame.lookAt(d.from, d.from + d.dir); during(t, o.all, function(age) local u = math.min(1, age / t); local at = cf * CF(0, math.abs(math.sin(age * 11)) * 0.8, -d.far * age / t); o.at(at * ANG(-0.06, 0, 0), Mo.gallop(age * 22, 0.7)); fn(u, (cf * CF(0, 0, -d.far * u)).Position) end, 0.45) end or crawl; go(d, l, 1.25, 0.65, function(u, p) if u > nxt then nxt = u + 0.06; burst(p + V3(0, 1.5, 0), 12, C(255, 120, 40), { tex = "fire_main", speed = 24, size = 3.6, size2 = 0.6, life = 1, g = 12 }); ring(p, 8, col, 0.4); shake(p, 0.3) end end)
		task.wait(0.65); local at = d.from + d.dir * d.far; boom(at, 13, col); pillar(at, 6, C(255, 130, 40), 0.35, 22, 4); Y.flash(at, col, 50, 0.5)
	end)
end
function SHOW.d11(_, char, r, d, _, col)
	pose(char, 1); seal(d.at, 7, "d11", col, 1.3); sound("draw", d.at, 0.5); burst(d.at + V3(0, 0.6, 0), 22, C(110, 90, 64), { tex = "smoke_main", speed = 20, size = 1.6, size2 = 3.4, glow = 0, tr = 0.3, life = 0.8, g = 0 })
	local hid, look = C(84, 116, 56), CFrame.lookAt(d.at, d.at + (d.at - ground(r)) * V3(1, 0, 1) + V3(0, 0, 0.01))
	local function jaw(up) local l = { { V3(4, 1.3, 8), CF(0, 0, -4), hid, 0, nil, Enum.Material.Slate }, { V3(3.2, 0.4, 7.4), CF(0, up and -0.7 or 0.7, -4), C(220, 90, 90), 0, nil, SMOOTH } }; for _, x in ipairs({ -1, 1 }) do for i = 0, 6 do table.insert(l, { V3(0.35, 1.1, 0.35), CF(x * 1.6, up and -1 or 1, -1.2 - i), WHITE, 0, nil, SMOOTH }) end; if up then table.insert(l, { V3(1, 1, 1.2), CF(x * 1.2, 1, -0.8), hid, 0, nil, Enum.Material.Slate }); table.insert(l, { V3(0.3, 0.6, 0.6), CF(x * 1.65, 1.1, -0.9), C(255, 220, 60), 0 }) end end; return build(soft(l)) end
	if Mo.ready("d11") then
		local o = Mo.croc(0.85, { edge = C(190, 230, 110), life = 3 }); local side = look * ANG(0, pi / 2, 0)
		during(1.35, o.all, function(age) local rise = 1 - (1 - math.min(1, age / 0.28)) ^ 2; local g = age < 0.42 and 0.25 + 0.55 * math.min(1, age / 0.3) or math.max(0.02, 0.8 - (age - 0.42) * 11); local sh = age > 0.5 and age < 1 and math.sin(age * 45) * 0.1 or 0
			o.at(side * CF(0, -7 + rise * 8.6 - math.max(0, age - 1) * 24, 4.6) * ANG(0.3, sh, sh), function(j) if j == "up" then return ANG(g * 0.75, 0, 0) elseif j == "low" then return ANG(-g * 0.4, 0, 0) elseif j == "tail" then return ANG(0.12, math.sin(age * 14) * 0.45, 0) elseif j ~= "body" then return ANG(math.sin(age * 16 + (j == "leg1" and 0 or 2)) * 0.35, 0, 0) end end) end, 0.15)
	else
	local a, b = jaw(true), jaw(false); local all = table.clone(a.all); for _, p in ipairs(b.all) do table.insert(all, p) end
	during(1.1, all, function(age) local rise = math.min(1, age / 0.25); local gape = age < 0.4 and 0.75 or math.max(0.08, 0.75 - (age - 0.4) * 12); local base = look * CF(0, -6 + rise * 5 - math.max(0, age - 0.75) * 16, 5) * ANG(0.55, 0, 0); a.at(base * CF(0, 1, 0) * ANG(gape, 0, 0)); b.at(base * CF(0, -0.6, 0) * ANG(-gape * 0.5, 0, 0)) end, 0.2)
	end
	task.delay(0.45, function() sound("slam", d.at, 1.2); burst(d.at + V3(0, 3, 0), 20, C(255, 80, 60), { speed = 30, size = 1 }); ring(d.at, 8, col, 0.4); embers(d.at, 6, col, 0.6, 50); shake(d.at, 0.6) end)
end
function SHOW.d12(_, char, _, d, _, col)
	pose(char, 3); seal(d.at, d.r * 0.5, "d12", col, d.t); sound("swing", d.at, 1.8); ring(d.at, d.r, WHITE, 0.5); embers(d.at, d.r, col, d.t, 20); local all = {}
	around(12, function(a) table.insert(all, part(V3(0.18, 0.12, d.r), CFrame.lookAt(d.at + polar(a, d.r / 2, 0.5), d.at + polar(a, d.r, 0.5)), col, 0.15)) end)
	for k = 1, 5 do local rr = d.r * k / 5; around(12, function(a) local p, q = d.at + polar(a, rr, 0.5), d.at + polar(a + pi / 6, rr, 0.5); table.insert(all, part(V3(0.14, 0.1, (p - q).Magnitude), CFrame.lookAt(p:Lerp(q, 0.5), q), WHITE, 0.25)) end) end
	for _, m in ipairs(d.list) do local t = rootOf(m); if t then for i = 1, 5 do local p = part(V3(0.2, 3, 3), CF(t.Position + V3(0, i * 0.9 - 2.8, 0)) * ANG(math.random() * 0.4, 0, 0) * FLAT, WHITE, 0.35, SMOOTH, CYL); table.insert(all, p) end end end
	during(d.t, all, function() end, 0.4)
end
function SHOW.d13(_, char, r, d, _, col)
	pose(char, 1); spirit(r.Position + V3(0, 7, 0), 12, "d13", col, 1.1); sound("swing", r, 0.6); ring(ground(r), 7, col, 0.4); swirl(r, 5, col, 0.6, 7, 3); if not d.foe then return end
	local last = d.foe and rootOf(d.foe) and d.foe.HumanoidRootPart.Position or r.Position + d.dir * 14; local T = 0.45 + d.n * 0.22
	for q = 1, 2 do
		local new = Mo.ready("d13"); local o = new and Mo.tiger(1.15, { edge = q == 1 and C(255, 200, 80) or C(255, 110, 60), life = T + 1 }) or build(tigerParts(q == 1 and col or C(255, 110, 60), 0.25), 1.05); trail(o.all[1], 1.6, col, 0.35); local from = ground(r) + r.CFrame.RightVector * (q == 1 and 5 or -5)
		during(T, o.all, function(age)
			local t = rootOf(d.foe); if t then last = t.Position end
			local foot = last - V3(0, 2.9, 0); local p
			if age < 0.35 then p = from:Lerp(foot + polar(q * pi, 6), age / 0.35) else local k = (age - 0.35) / 0.44 + q * 0.5; local a = math.floor(k) * 2.2 + q * pi; local u = k % 1; p = (foot + polar(a, 8)):Lerp(foot - polar(a, 8), u) + V3(0, math.sin(pi * u) * 2.6, 0) end
			local u = age < 0.35 and age * 3 or (age - 0.35) / 0.44 + q * 0.5; o.at(CFrame.lookAt(p, V3(last.X, p.Y, last.Z) + V3(0.01, 0, 0)), new and Mo.gallop(u * 6.3, 0.75))
		end, 0.3)
	end
	for i = 1, d.n do task.delay(0.35 + i * 0.22, function() slash(CF(last) * ANG(math.random(), math.random() * 6, 0.6), 3.4, 0, 150, i % 2 == 0 and col or WHITE, 0.9, 0.28); burst(last, 8, col, { speed = 22, size = 0.8 }); ring(last - V3(0, 2.6, 0), 5, col, 0.3); sound("hit", last, 1.1) end) end
end
function SHOW.d14(_, char, _, d, _, col)
	pose(char, 9); seal(d.at, d.r, "d14", col, 2.6); spirit(d.at + V3(0, 9, 0), 13, "d14", col, 1.8); sound("slam", d.at, 0.9); swirl(d.at, d.r, col, 1, 12, 4); embers(d.at, d.r, col, 2.2, 44); around(8, function(a) pillar(d.at + polar(a, d.r * 0.92), 1.7, col, 2.2, 13, 3) end); for i = 1, 3 do task.delay(i * 0.12, function() ring(d.at + V3(0, i, 0), d.r * i / 3, col, 0.5) end) end
	for _, m in ipairs(d.list) do tag(m, d.t, "ด้าน!", C(220, 170, 255), 24) end
end
function SHOW.d15(_, char, r, d, _, col)
	pose(char, 9); seal(d.at, d.r, "d15", col, 2.2); spirit(d.at + d.dir * 18 + V3(0, 17, 0), 30, "d15", C(160, 255, 180), 2.1, 1); sound("draw", d.at, 0.35); Y.gather(d.at, d.r * 0.8, col, 0.8); smoke(d.at, d.r * 0.7, C(16, 44, 28), 1.6, 34)
	local l = { { V3(17, 1.6, 1.6), CF(0, 8.5, 0) * FLAT, C(220, 160, 50), 0, CYL, METAL }, { V3(9, 4, 4), CF(0, 18, 0) * FLAT, C(40, 130, 80), 0, CYL, METAL } }
	for i = 0, 2 do table.insert(l, { V3(1, 4.8, 4.8), CF(0, 14.6 + i * 3.4, 0) * FLAT, C(255, 200, 70), 0, CYL }) end; table.insert(l, { V3(3, 3, 3), CF(0, 23, 0), col, 0, BALL })
	local o = Mo.ready("d15") and Mo.rig({ { "club", CF(), 0.95 } }, { edge = C(120, 255, 170), life = 3 }) or build(l); local hold = CFrame.lookAt(d.at - d.dir * 3 + d.dir:Cross(V3(0, 1, 0)) * 10 + V3(0, 3, 0), d.at + d.dir * 12 + V3(0, 3, 0)); during(1.9, o.all, function(age) local u = math.clamp((age - 0.55) / 0.4, 0, 1); o.at(hold * ANG(0.5 - u * u * 1.95, 0, 0)) end, 0.4)
	task.delay(0.95, function() local at = d.at + d.dir * 5; boom(at, d.r, col); shake(d.at, 1.4, 8); pillar(at, 9, col, 0.8, 34, 5); Y.flash(at, col, 60, 0.8); embers(d.at, d.r, col, 1, 80); for i = 1, 4 do task.delay(i * 0.08, function() ring(d.at + V3(0, i * 0.5, 0), d.r * (0.4 + i * 0.16), i % 2 == 0 and C(255, 214, 90) or col, 0.6) end) end; around(9, function(a) Fx.bolt(d.at + V3(0, 14, 0), d.at + polar(a, d.r * 0.8), C(190, 255, 200), 0.3) end) end)
end

---------------- ผลติดตัวที่หน้าจอต้องทำเอง ----------------
local marks = {} -- พรายกระซิบ: เห็นศัตรูทะลุกำแพง
task.spawn(function()
	while true do
		task.wait(0.4)
		local on, r = me:GetAttribute("GhostEye"), rootOf(me.Character); local folder, n, seen = workspace:FindFirstChild("Enemies"), 0, {}
		if on and r and folder then for _, m in ipairs(folder:GetChildren()) do
			local q, h = m:FindFirstChild("HumanoidRootPart"), m:FindFirstChildOfClass("Humanoid"); local kind = G.enemies[m:GetAttribute("Enemy") or ""]
			if n < 20 and kind and q and h and h.Health > 0 and (q.Position - r.Position).Magnitude < 110 then
				n = n + 1; seen[m] = true
				if not marks[m] then marks[m] = U.new("Highlight", { FillColor = kind.ghost and C(120, 255, 170) or C(255, 120, 90), FillTransparency = 0.75, OutlineColor = kind.ghost and C(170, 255, 200) or C(255, 170, 130), OutlineTransparency = 0.25, DepthMode = Enum.HighlightDepthMode.AlwaysOnTop, Adornee = m }, gui) end
			end
		end end
		for m, h in pairs(marks) do if not seen[m] then h:Destroy(); marks[m] = nil end end
	end
end)
local wetAt, wetSet = nil, nil -- จระเข้: ว่ายน้ำไวขึ้น
local gliding = 0
Run.PreSimulation:Connect(function()
	local r = rootOf(me.Character); local h = r and me.Character:FindFirstChildOfClass("Humanoid"); if not h then return end
	local wet = me:GetAttribute("Swim") == true and h:GetState() == Enum.HumanoidStateType.Swimming and not me.Character:GetAttribute("Mount")
	if wet and h.WalkSpeed ~= wetSet then wetAt = h.WalkSpeed; h.WalkSpeed = wetAt * 1.35; wetSet = h.WalkSpeed
	elseif not wet and wetSet then if h.WalkSpeed == wetSet then h.WalkSpeed = wetAt end; wetAt, wetSet = nil, nil end
	if os.clock() < gliding then
		local v = r.AssemblyLinearVelocity; local m = h.MoveDirection
		if v.Y < -7 then r.AssemblyLinearVelocity = V3(m.X * 34, -7, m.Z * 34) elseif h.FloorMaterial == Enum.Material.Air then r.AssemblyLinearVelocity = V3(m.X * 34, v.Y, m.Z * 34) end
	end
end)

---------------- วิ่งส่งสาร ----------------
local run
local runL = U.float({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0, 84), Size = OFF(560, 60), RichText = true, TextXAlignment = CENTER, FontFace = U.font, TextSize = 26, Text = "", Visible = false }, root)
local function endRun() if run then run.light:Destroy(); run = nil end; runL.Visible = false end
local function startRun(t, goal)
	endRun(); run = { till = os.clock() + t, goal = goal, light = part(V3(160, 5, 5), CF(goal + V3(0, 80, 0)) * FLAT, C(255, 214, 90), 0.55, nil, CYL) }; runL.Visible = true
	local job = run
	task.spawn(function() while run == job do local r = rootOf(me.Character); local left = math.max(0, math.ceil(job.till - os.clock())); if r then runL.Text = "ส่งสารถึงป้อมเพชร  " .. left .. ' วิ\n<font size="17">ทิศ' .. QG.direction(r.Position, goal) .. "  " .. QG.meters((goal - r.Position).Magnitude) .. " ม.  วิ่งไปที่ลำแสงทอง</font>"; runL.TextColor3 = left < 15 and U.red or U.gold end; task.wait(0.2) end end)
end

---------------- เหตุการณ์จากเซิร์ฟเวอร์ ----------------
local function got(id)
	local y = L.list[id]; local f = U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.42), Size = OFF(260, 260), BackgroundColor3 = CLOTH[y.path][1] }, root); U.round(f, 14); U.new("UIStroke", { Color = U.gold, Thickness = 3 }, f)
	pic(id, { Position = OFF(10, 10), Size = OFF(240, 240) }, CLOTH[y.path][2], f)
	U.float({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 1, 8), Size = OFF(600, 40), TextXAlignment = CENTER, FontFace = U.font, TextSize = 30, TextColor3 = U.gold, Text = "ได้ยันต์" .. y.name }, f); Debris:AddItem(f, 3)
	local r = rootOf(me.Character); if r then seal(ground(r), 9, id, y.color, 2.6); burst(r.Position, 40, y.color, { speed = 36, size = 1.3 }); sound("draw", r, 0.6) end
end
local TICK = { poison = { C(110, 240, 90), "smoke_main", 1.6 }, burnt = { C(255, 120, 40), "fire_main", 2 } }
Event.OnClientEvent:Connect(function(kind, a, b, c)
	if kind == "state" then state = a; dress(); draw()
	elseif kind == "yantcool" then local id = state and state.yant and state.yant.wear[a]; if id then cd[id] = os.clock() + b end
	elseif kind == "yantopen" then if not wg.Enabled then task.wait(0.1); open() end
	elseif kind == "ritual" then if wg.Enabled then close() end -- เริ่มพิธี (Ritual.client.lua)
	elseif kind == "yantgot" then if wg.Enabled then close() end; got(a)
	elseif kind == "yantrun" then if a then startRun(a, b) else endRun() end
	elseif kind == "yantglide" then local r = rootOf(me.Character); if r and not r.Anchored and not me.Character:GetAttribute("Mount") then me.Character:FindFirstChildOfClass("Humanoid"):ChangeState(Enum.HumanoidStateType.Freefall); r.AssemblyLinearVelocity = V3(0, 88, 0); gliding = os.clock() + a end
	elseif kind == "yantfx" then
		if a == "straw" then burst(b, 26, C(214, 180, 100), { speed = 22, size = 0.9, glow = 0.3 }) elseif a == "turtle" then
			local dir = c.Magnitude > 0.1 and c.Unit or V3(1, 0, 0); local shell = C(96, 124, 60); local l = { { V3(1.9, 0.9, 2.3), CF(), shell, 0, nil, SMOOTH, true }, { V3(0.6, 0.5, 0.7), CF(0, 0.05, -1.3), C(150, 170, 100), 0, nil, SMOOTH } }; for _, x in ipairs({ -1, 1 }) do for _, z in ipairs({ -0.7, 0.7 }) do table.insert(l, { V3(0.9, 0.16, 0.5), CF(x * 0.95, -0.1, z), C(150, 170, 100), 0, nil, SMOOTH }) end end
			local o = build(l); local cf = CFrame.lookAt(b, b + dir); ring(b, 4, C(190, 230, 255), 0.6); during(5, o.all, function(age) o.at(cf * CF(0, 0.1 + math.sin(age * 3) * 0.1, -age * 2.4)) end, 0.8)
		elseif TICK[a] then local q = TICK[a]; local t0 = os.clock(); task.spawn(function() while os.clock() - t0 < c do local r = rootOf(b); if not r then return end; burst(r.Position + V3(0, -1, 0), 5, q[1], { tex = q[2], speed = 8, size = q[3], size2 = 0.4, life = 0.8, g = 8, glow = 0.8 }); task.wait(0.3) end end) end
	elseif kind == "yant" then
		local char = a.Character; local r = rootOf(char); if not r or (r.Position - workspace.CurrentCamera.CFrame.Position).Magnitude > 240 then return end
		if a == me and b ~= "w7" and b ~= "w1" and b ~= "w9" and b ~= "d6" and b ~= "d9" and not c.save then Fx.hold(0.4) end
		SHOW[b](a, char, r, c, a == me, L.list[b].color)
	end
end)
Request:FireServer("ready")
task.delay(12, Mo.all) -- เตรียมโมเดลที่เหลือไว้สำหรับท่าของคนอื่น
