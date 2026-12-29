-- หน้าจอหลักแบบ "เรียบใส": ชื่อกับไอคอนเมนูด้านบน หลอดเลือดและช่องอาวุธด้านล่าง หน้าต่างเลื่อนออกจากขวา
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local CS = game:GetService("CollectionService")
local UIS = game:GetService("UserInputService")
local GS = game:GetService("GuiService")
local Lighting = game:GetService("Lighting")
local StarterGui = game:GetService("StarterGui")
local Tween = game:GetService("TweenService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local U = require(script.Parent:WaitForChild("UI"))
local V = require(script.Parent:WaitForChild("MapView"))
local T = require(script.Parent:WaitForChild("Track"))
local Icons = require(script.Parent:WaitForChild("Icons"))
local Thumbs = require(script.Parent:WaitForChild("Thumbs"))
local QG = require(RS.Shared:WaitForChild("QuestGuide"))
local D = require(RS.Shared:WaitForChild("Daily"))
local N = require(RS.Shared:WaitForChild("Upgrade"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me = Players.LocalPlayer
local gui, root, scaler = U.gui("HUD", 1)
gui.IgnoreGuiInset = true
local V2, OFF, WHITE = Vector2.new, UDim2.fromOffset, Color3.new(1, 1, 1)
-- ใช้หลอดเลือด ช่องอาวุธ และแผนที่ของเราแทนของ Roblox (รายชื่อผู้เล่นยังดูได้ในเมนู Esc)
local function core()
	for _, t in ipairs({ "Health", "Backpack", "PlayerList" }) do pcall(function() StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType[t], false) end) end
end
core()
local touch = UIS.TouchEnabled and not UIS.MouseEnabled
local state
local toggleWin, openMap

-- เงาบางบนล่าง ให้ตัวหนังสืออ่านออกบนฟ้าสว่าง
local function shade(props, a, b) local f = U.new("Frame", props, root); f.BackgroundColor3 = Color3.new(); U.new("UIGradient", { Rotation = 90, Transparency = NumberSequence.new(a, b) }, f); return f end
shade({ Size = UDim2.new(1, 0, 0, 120), ZIndex = 0 }, 0.5, 1)
local lowShade = shade({ AnchorPoint = V2(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 190), ZIndex = 0 }, 1, 0.45)
-- play = ทุกอย่างที่เห็นตอนเล่น (ซ่อนเมื่อเปิดหน้าต่าง คุยกับ NPC หรือยิงปืนใหญ่)
local play = U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1 }, root)

---------------- บนซ้าย: ชื่อ เลเวล เงิน ----------------
local head = U.new("Frame", { AnchorPoint = V2(0, 0.5), Size = OFF(420, 34), BackgroundTransparency = 1 }, root)
local headRow = U.new("Frame", { Size = UDim2.new(1, 0, 0, 26), BackgroundTransparency = 1 }, head)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, 12), VerticalAlignment = Enum.VerticalAlignment.Center, SortOrder = Enum.SortOrder.LayoutOrder }, headRow)
local function word(o, props) props.AutomaticSize, props.Size, props.TextWrapped, props.LayoutOrder = Enum.AutomaticSize.X, OFF(0, 26), false, o; return U.float(props, headRow) end
local nameL = word(1, { FontFace = U.font, TextSize = 18, Text = me.DisplayName })
local levelL = word(2, { TextSize = 16, Text = "" })
Icons.draw("coin", 18, U.gold, headRow).LayoutOrder = 3
local moneyL = word(4, { FontFace = U.font, TextSize = 16, Text = "" })
local pathL = word(5, { TextSize = 15, TextColor3 = U.gold, Text = "" })
local xpFill = U.slim({ Position = OFF(0, 29), Size = OFF(210, 3) }, U.gold, head)

---------------- บนขวา: แผนที่ย่อ เวลา ไอคอนเมนู ----------------
local MS, K = touch and 150 or 164, 0.16
local miniBox = U.new("Frame", { AnchorPoint = V2(1, 0), Position = UDim2.new(1, -18, 0, 14), Size = OFF(MS, MS), BackgroundTransparency = 1 }, play)
local mini = U.round(U.new("CanvasGroup", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.fromRGB(150, 164, 98) }, miniBox), 14)
local rim = U.round(U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, ZIndex = 5 }, miniBox), 14); U.new("UIStroke", { Color = WHITE, Thickness = 2, Transparency = 0.15 }, rim)
local mapF = V.build(mini, K)
local arrow = U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(20, 20), BackgroundTransparency = 1, ZIndex = 20 }, mini)
U.new("TextLabel", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, Text = "▲", TextSize = 20, TextColor3 = Color3.fromRGB(255, 70, 50), TextStrokeTransparency = 0, FontFace = U.font, ZIndex = 20 }, arrow)
-- นาฬิกาทางตะวัน: กลางวันดวงอาทิตย์ กลางคืนดวงจันทร์ เดินซ้ายไปขวาตามโค้งฟ้า
local setClock
do
	local MOON, CX, CY, R, SEG = Color3.fromRGB(214, 226, 255), 40, 38, 25, 22
	local box = U.round(U.new("Frame", { Name = "Clock", AnchorPoint = V2(1, 0), Position = UDim2.new(1, -18, 0, MS + 21), Size = OFF(MS, 50), BackgroundColor3 = U.bg, BackgroundTransparency = 0.12 }, play), 12)
	U.new("UIStroke", { Color = WHITE, Thickness = 1.5, Transparency = 0.3 }, box)
	local function at(k) local a = math.pi * (1 - k); return CX + R * 1.08 * math.cos(a), CY - R * math.sin(a) end
	local arc = {}
	for i = 1, SEG do
		local x0, y0 = at((i - 1) / SEG); local x1, y1 = at(i / SEG)
		arc[i] = U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = OFF((x0 + x1) / 2, (y0 + y1) / 2), Size = OFF(math.sqrt((x1 - x0) ^ 2 + (y1 - y0) ^ 2) + 0.8, 2), Rotation = math.deg(math.atan2(y1 - y0, x1 - x0)), BackgroundColor3 = WHITE }, box)
	end
	U.new("Frame", { Position = OFF(CX - 31, CY), Size = OFF(62, 1), BackgroundColor3 = WHITE, BackgroundTransparency = 0.5 }, box)
	local function disc(size, color, parent, x, y) return U.round(U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.new(0.5, x or 0, 0.5, y or 0), Size = OFF(size, size), BackgroundColor3 = color, ZIndex = 3 }, parent), size) end
	local orb = U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Size = OFF(22, 22), BackgroundTransparency = 1, ZIndex = 3 }, box)
	local sun = U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, ZIndex = 3 }, orb)
	for i = 0, 3 do U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(18, 1.6), Rotation = i * 45, BackgroundColor3 = U.gold, ZIndex = 3 }, sun) end
	disc(13, U.bg, sun); disc(11, U.gold, sun)
	-- เสี้ยวจันทร์: วงสว่างถูกวงสีพื้นกล่องบังไปส่วนหนึ่ง
	local moon = U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(14, 14), BackgroundTransparency = 1, ClipsDescendants = true, ZIndex = 3 }, orb)
	disc(14, MOON, moon); disc(12, U.bg, moon, 4, -3)
	local X = touch and 76 or 80
	local function text(y, h, size) local l = U.label({ Position = OFF(X, y), Size = OFF(MS - X - 4, h), TextWrapped = false, FontFace = U.font, Text = "" }, box); l.TextSize = size; return l end
	local digits, words = text(5, 22, 20), text(27, 16, touch and 13 or 12)
	-- เวลาแบบไทย
	local function thai(h)
		return h == 0 and "เที่ยงคืน" or h < 6 and "ตี " .. h or h < 12 and h .. " โมงเช้า" or h == 12 and "เที่ยงวัน" or h == 13 and "บ่ายโมง" or h < 16 and "บ่าย " .. h - 12 .. " โมง" or h < 19 and h - 12 .. " โมงเย็น" or h - 18 .. " ทุ่ม"
	end
	local shown
	function setClock(t)
		local m = math.floor(t * 60) % 1440
		if m == shown then return end
		shown = m
		local night = G.isNight(t)
		local k = night and ((t - 18.5) % 24) / 11 or (t - 5.5) / 13
		local color, h = night and MOON or U.gold, m // 60
		for i, s in ipairs(arc) do local past = (i - 0.5) / SEG < k; s.BackgroundColor3, s.BackgroundTransparency = past and color or WHITE, past and 0 or 0.72 end
		orb.Position = OFF(at(k)); sun.Visible, moon.Visible = not night, night
		digits.Text, words.Text, words.TextColor3 = string.format("%02d:%02d", h, m % 60), thai(h), color
	end
	setClock(Lighting.ClockTime)
end
local dots = {}
local function dot(parent, x, z, k, color, size, text)
	local px, py = V.pos(x, z, k)
	local d = U.round(U.new("TextLabel", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(px, py), Size = UDim2.fromOffset(size, size), BackgroundColor3 = color, Text = text or "", TextSize = size, FontFace = U.font, TextColor3 = U.bg, ZIndex = 10 }, parent), size)
	return d
end
for _, n in ipairs(V.data.npcs) do dots[n[1]] = dot(mapF, n[4], n[6], K, U.gold, 13) end
local miniPath = V.path(mapF, K, 8)
local function targetDot(parent, size)
	local f = U.round(U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(size, size), BackgroundColor3 = Color3.fromRGB(255, 90, 60), Visible = false, ZIndex = 18 }, parent), size)
	U.new("UIStroke", { Color = Color3.new(1, 1, 1), Thickness = 2 }, f)
	return f
end
local miniTarget = targetDot(mini, 11)

-- ข้อความแจ้งเตือน
local toasts = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 132), Size = UDim2.fromOffset(460, 200), BackgroundTransparency = 1 }, root)
do local home = toasts.Position; me:GetAttributeChangedSignal("TopPad"):Connect(function() toasts.Position = home + UDim2.fromOffset(0, me:GetAttribute("TopPad") or 0) end) end -- แถบพม่าบุกกรุงดันข้อความลง
me:GetAttributeChangedSignal("Trial"):Connect(function() toasts.Position = UDim2.new(0.5, 0, 0, me:GetAttribute("Trial") and 274 or 132) end) -- หลบป้ายด่านของอาจารย์
U.new("UIListLayout", { Padding = UDim.new(0, 5), HorizontalAlignment = Enum.HorizontalAlignment.Center, SortOrder = Enum.SortOrder.LayoutOrder }, toasts)
local tn = 0
local function toast(text, tone)
	tn = tn + 1
	local f = U.label({ AutomaticSize = Enum.AutomaticSize.XY, BackgroundTransparency = 0.15, BackgroundColor3 = U.bg, Text = text, TextSize = 17, FontFace = U.font, LayoutOrder = tn, TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = tone == "good" and Color3.fromRGB(190, 230, 140) or tone == "bad" and Color3.fromRGB(255, 160, 130) or U.text }, toasts)
	U.round(f, 8); U.new("UIPadding", { PaddingLeft = UDim.new(0, 14), PaddingRight = UDim.new(0, 14), PaddingTop = UDim.new(0, 5), PaddingBottom = UDim.new(0, 5) }, f)
	U.new("UISizeConstraint", { MaxSize = Vector2.new(450, 90) }, f)
	local n = 0
	for _, c in ipairs(toasts:GetChildren()) do if c:IsA("TextLabel") then n = n + 1 end end
	if n > 3 then for _, c in ipairs(toasts:GetChildren()) do if c:IsA("TextLabel") then c:Destroy(); break end end end
	task.delay(3.4, function() if f.Parent then Tween:Create(f, TweenInfo.new(0.4), { TextTransparency = 1, BackgroundTransparency = 1 }):Play(); task.wait(0.4); f:Destroy() end end)
end

-- ป้ายใหญ่กลางจอ: รับเควส เควสครบ สำเร็จ เลเวลอัป
local banner = U.new("CanvasGroup", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.36), Size = UDim2.fromOffset(620, 118), BackgroundColor3 = U.bg, GroupTransparency = 1, Visible = false, ZIndex = 9 }, root)
U.new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.25, 0.15), NumberSequenceKeypoint.new(0.75, 0.15), NumberSequenceKeypoint.new(1, 1) }) }, banner)
for _, y in ipairs({ 0, 1 }) do
	local l = U.new("Frame", { AnchorPoint = Vector2.new(0.5, y), Position = UDim2.fromScale(0.5, y), Size = UDim2.new(1, 0, 0, 2), BackgroundColor3 = U.gold }, banner)
	U.new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.5, 0), NumberSequenceKeypoint.new(1, 1) }) }, l)
end
local function bannerLine(y, h, size, color) return U.label({ Position = UDim2.fromOffset(20, y), Size = UDim2.new(1, -40, 0, h), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = size, TextColor3 = color, TextStrokeTransparency = 0.5, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = "" }, banner) end
local bTop, bMain, bSub = bannerLine(9, 22, 16, U.dim), bannerLine(30, 42, 32, U.gold), bannerLine(78, 26, 17, U.text)
local queue, showing = {}, false
local function announce(top, main, sub, color)
	table.insert(queue, { top, main, sub, color })
	if showing then return end
	showing = true
	task.spawn(function()
		while #queue > 0 do
			local b = table.remove(queue, 1)
			bTop.Text, bMain.Text, bSub.Text, bMain.TextColor3 = b[1], b[2], b[3], b[4] or U.gold
			banner.Visible, banner.GroupTransparency, banner.Size = true, 1, UDim2.fromOffset(480, 118)
			Tween:Create(banner, TweenInfo.new(0.35, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { GroupTransparency = 0, Size = UDim2.fromOffset(620, 118) }):Play()
			task.wait(#queue > 0 and 1.8 or 3)
			Tween:Create(banner, TweenInfo.new(0.35), { GroupTransparency = 1 }):Play()
			task.wait(0.36)
			banner.Visible = false
		end
		showing = false
	end)
end
local function targetOf(q)
	local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart")
	local from = r and r.Position or Vector3.new()
	return QG.target(q, state and state.active[q.id], state and state.items or {}, from, G.isNight(Lighting.ClockTime)), from
end
-- เช่น "ถ้ำลพบุรี ทางทิศเหนือ ราว 560 ม."
local function whereText(q)
	local t, from = targetOf(q)
	return t.place .. "  ทางทิศ" .. QG.direction(from, t.pos) .. "  ราว " .. QG.meters((t.pos - from).Magnitude) .. " ม.", t
end

-- แผนที่ใหญ่
local big = U.panel({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(452, 610), Visible = false, ZIndex = 5, BackgroundTransparency = 0 }, root)
local BK = 0.118
local bigArrow, bigPath, bigTarget, bigMap
function openMap()
	big.Visible = not big.Visible
	if big.Visible and not bigArrow then
		local f = V.build(big, BK); f.Position = UDim2.fromOffset(14, 18); bigMap = f
		for _, l in ipairs(V.data.labels) do
			local x, y = V.pos(l[2], l[3], BK)
			U.label({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(x, y), Size = UDim2.fromOffset(120, 16), Text = l[1], TextSize = 13, FontFace = U.font, TextXAlignment = Enum.TextXAlignment.Center, TextStrokeTransparency = 0.15, TextStrokeColor3 = U.bg, ZIndex = 12 }, f)
		end
		bigPath, bigTarget = V.path(f, BK, 9), targetDot(f, 13)
		bigArrow = U.new("TextLabel", { AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(20, 20), BackgroundTransparency = 1, Text = "▲", TextSize = 20, TextColor3 = Color3.fromRGB(255, 60, 40), TextStrokeTransparency = 0, FontFace = U.font, ZIndex = 14 }, f)
	end
end
U.button({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -6, 0, 6), Size = UDim2.fromOffset(36, 32), Text = "X", ZIndex = 20 }, big, openMap)
local tap = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, Text = "", ZIndex = 25 }, miniBox)
tap.Activated:Connect(function() openMap() end)

local CELL = touch and 66 or 48
local menu = U.new("Frame", { AnchorPoint = V2(1, 0), Position = UDim2.new(1, -18 - MS - 12, 0, 12), Size = OFF(CELL * 10, 50), BackgroundTransparency = 1 }, play)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Right, SortOrder = Enum.SortOrder.LayoutOrder }, menu)
-- ชี้เมาส์ที่ไอคอนแล้วชื่อขึ้นข้างใต้
local tip = U.float({ AnchorPoint = V2(0.5, 0), Size = OFF(120, 20), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 14, TextColor3 = U.gold, Text = "" }, play)
local function micon(o, icon, key, name, fn)
	local b = U.button({ Size = OFF(CELL, 50), Text = "", BackgroundTransparency = 1, LayoutOrder = o }, menu, fn)
	local s = touch and 32 or 26
	local f, paint = Icons.draw(icon, s, WHITE, b); f.AnchorPoint, f.Position = V2(0.5, 0), UDim2.new(0.5, 0, 0, 2)
	U.float({ AnchorPoint = V2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -2), Size = OFF(CELL, 16), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = touch and 13 or 12, TextWrapped = false, Text = touch and name or key }, b)
	b.MouseEnter:Connect(function() if touch then return end; paint(U.gold); tip.Text = name; tip.Position = OFF((b.AbsolutePosition.X + b.AbsoluteSize.X / 2) / scaler.Scale, 64) end)
	b.MouseLeave:Connect(function() paint(WHITE); if tip.Text == name then tip.Text = "" end end)
	return b
end
-- จุดผีพายุบนแผนที่ทั้งสองแบบ (Omens จากเซิร์ฟเวอร์)
do
	local spots = {}
	local function redraw()
		for _, f in ipairs(spots) do f:Destroy() end; table.clear(spots)
		for kind, x, z in (workspace:GetAttribute("Omens") or ""):gmatch("([%w_]+),(%-?%d+),(%-?%d+)") do
			for _, w in ipairs({ { mapF, K, 10 }, big.Visible and bigMap and { bigMap, BK, 15 } or nil }) do
				local px, py = V.pos(tonumber(x), tonumber(z), w[2])
				local f = U.round(U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(px, py), Size = UDim2.fromOffset(w[3], w[3]), Rotation = 45, BackgroundColor3 = Color3.fromRGB(96, 190, 255), ZIndex = 17 }, w[1]), 2)
				U.new("UIStroke", { Color = Color3.fromRGB(16, 20, 40), Thickness = 2 }, f); table.insert(spots, f)
				if w[3] == 15 then local l = U.label({ AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.fromOffset(px, py - 9), Size = UDim2.fromOffset(120, 16), Text = G.enemies[kind].name, TextSize = 13, FontFace = U.font, TextXAlignment = Enum.TextXAlignment.Center, TextStrokeTransparency = 0.1, TextColor3 = Color3.fromRGB(176, 224, 255), ZIndex = 18 }, w[1]); table.insert(spots, l) end
			end
		end
	end
	workspace:GetAttributeChangedSignal("Omens"):Connect(redraw); big:GetPropertyChangedSignal("Visible"):Connect(function() task.defer(redraw) end); redraw()
end
-- ด่านหน้ากรุงบนแผนที่ ตอนพม่าบุก (Siege จากเซิร์ฟเวอร์)
do
	local at, list = require(RS.Shared:WaitForChild("Siege")).POST, {}
	local function redraw()
		for _, f in ipairs(list) do f:Destroy() end; table.clear(list); if not workspace:GetAttribute("Siege") then return end
		for _, w in ipairs({ { mapF, K, 18 }, big.Visible and bigMap and { bigMap, BK, 24 } or nil }) do
			local px, py = V.pos(at.X, at.Z, w[2]); local f = U.round(U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = OFF(px, py), Size = OFF(w[3], w[3]), BackgroundColor3 = Color3.fromRGB(196, 38, 30), ZIndex = 18 }, w[1]), 12)
			U.new("UIStroke", { Color = U.gold, Thickness = 2 }, f); U.label({ Size = UDim2.fromScale(1, 1), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = w[3] - 6, TextWrapped = false, Text = "!", ZIndex = 19 }, f); table.insert(list, f)
			if w[3] == 24 then table.insert(list, U.label({ AnchorPoint = V2(0.5, 1), Position = OFF(px, py - 14), Size = OFF(120, 16), Text = "พม่าบุกกรุง", TextSize = 13, FontFace = U.font, TextXAlignment = Enum.TextXAlignment.Center, TextStrokeTransparency = 0.1, TextColor3 = Color3.fromRGB(255, 170, 140), ZIndex = 19 }, w[1])) end
		end
	end
	local was = false; workspace:GetAttributeChangedSignal("Siege"):Connect(function() local on = workspace:GetAttribute("Siege") ~= nil; if on ~= was then was = on; redraw() end end)
	big:GetPropertyChangedSignal("Visible"):Connect(function() task.defer(redraw) end); redraw()
end
-- จุดเพื่อนในปาร์ตี้ (Mates จาก Party.client.lua)
do
	local pool = {}
	local function redraw()
		local n = 0
		for x, z in (me:GetAttribute("Mates") or ""):gmatch("(%-?%d+),(%-?%d+)") do
			for _, w in ipairs({ { mapF, K, 9 }, big.Visible and bigMap and { bigMap, BK, 11 } or nil }) do
				n = n + 1; local f = pool[n]; if not f then f = U.round(U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), BackgroundColor3 = Color3.fromRGB(120, 224, 140), ZIndex = 19 }), 9); U.new("UIStroke", { Color = Color3.new(1, 1, 1), Thickness = 1.5 }, f); pool[n] = f end
				local px, py = V.pos(tonumber(x), tonumber(z), w[2]); f.Parent, f.Size, f.Position, f.Visible = w[1], OFF(w[3], w[3]), OFF(px, py), true
			end
		end
		for i = n + 1, #pool do pool[i].Visible = false end
	end
	me:GetAttributeChangedSignal("Mates"):Connect(redraw); big:GetPropertyChangedSignal("Visible"):Connect(function() task.defer(redraw) end)
end
local dressing = function() me:SetAttribute("OpenDress", os.clock()) end
micon(1, "bag", "B", "กระเป๋า", function() toggleWin("bag") end)
micon(2, "map", "M", "แผนที่", function() openMap() end)
micon(3, "armor", "N", "ชุดพิเศษ", function() toggleWin("armor") end)
micon(4, "shirt", "G", "แต่งตัว", dressing)
micon(5, "horse", "H", "ม้า", function() Request:FireServer("horse") end)
micon(7, "class", "K", "อาชีพ", function() me:SetAttribute("OpenClass", os.clock()) end)
micon(8, "yant", "L", "ยันต์", function() me:SetAttribute("OpenYant", os.clock()) end)
micon(9, "art", "U", "วิชา", function() me:SetAttribute("OpenArts", os.clock()) end)
micon(10, "party", "P", "ปาร์ตี้", function() me:SetAttribute("OpenParty", os.clock()) end)
micon(6, "quest", "J", "เควส", function() toggleWin("quest") end)

---------------- ขวา: เควสที่กำลังทำ ----------------
local TOP = MS + 80
local track = U.new("ScrollingFrame", { AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, TOP), Size = OFF(300, touch and 190 or 340), BackgroundTransparency = 1, ScrollBarThickness = 2, ScrollBarImageColor3 = WHITE, CanvasSize = UDim2.new(), AutomaticCanvasSize = Enum.AutomaticSize.Y }, play)
U.new("UIPadding", { PaddingRight = UDim.new(0, 6), PaddingTop = UDim.new(0, 2) }, track)
U.new("UIListLayout", { Padding = UDim.new(0, 6), HorizontalAlignment = Enum.HorizontalAlignment.Right, SortOrder = Enum.SortOrder.Name }, track)
local npcName = {}
for _, n in ipairs(V.data.npcs) do npcName[n[1]] = n[2] end
local function questLine(q)
	if q.kind == "talk" then return "ไปหา" .. npcName[q.target] end
	if q.kind == "collect" then
		local t, all = {}, true
		for id, n in pairs(q.items) do local have = state.items[id] or 0; if have < n then all = false end; table.insert(t, G.items[id].name .. " " .. math.min(have, n) .. "/" .. n) end
		return all and "ครบแล้ว กลับไปหา" .. npcName[q.npc] or table.concat(t, ", ")
	end
	if q.kind == "multi" then
		if QG.isReady(q, state.active[q.id], state.items) then return "ครบแล้ว กลับไปหา" .. npcName[q.npc] end
		local done, first = 0, nil
		for i, t in ipairs(q.tasks) do local h = G.taskHave(q, i, state.active[q.id], state.items); if h >= t.count then done = done + 1 elseif not first then first = (t.kind == "item" and "หา" .. G.items[t.id].name or "ปราบ" .. (t.target == "ghost" and "ผี" or G.enemies[t.target].name)) .. " " .. h .. "/" .. t.count end end
		return "[" .. done .. "/" .. #q.tasks .. "] " .. first
	end
	local have = state.active[q.id]
	if have >= q.count then return "ครบแล้ว " .. (q.deliver and "ไปหา" or "กลับไปหา") .. npcName[q.deliver or q.npc] end
	if q.kind == "raid" then -- SitaRaid จาก Raid.lua: ชุดที่;ชุดทั้งหมด;เหลือ หรือ boss
		local s = workspace:GetAttribute("SitaRaid"); if not s then return "ป้องกันบ้านสีทา" elseif s == "boss" then return "ล้มโจรเขาควาย" end
		local w, all, n = s:match("(%d+);(%d+);(%d+)"); return "ปราบลูกน้องโจร ชุดที่ " .. w .. "/" .. all .. "  เหลือ " .. n .. " คน"
	end
	if q.kind == "lead" then return me:GetAttribute("LeadSpot") and "ตามหาช้างในป่า" or "ขี่ช้างกลับคอก" end
	if q.kind == "tame" then local n = me:GetAttribute("HorseTrust") or 0; return n > 0 and "ม้าเริ่มไว้ใจ ป้อนหญ้า " .. n .. "/3" or "เดินเข้าหาม้าช้า ๆ แล้วป้อนหญ้า" end
	if q.kind == "haul" then return me:GetAttribute("Loaded") and "ขับเกวียนไปตลาดกลางเมือง" or "ขึ้นเกวียนที่ท่าสำเภา" end
	local what = q.kind == "kill" and "ปราบ" .. (q.target == "ghost" and "ผี" or G.enemies[q.target].name) or q.kind == "cannon" and "ยิงแพเป้า" or "ขี่" .. (G.mounts[q.target] and G.mounts[q.target].name or ({ Elephant = "ช้าง", Buffalo = "ควาย" })[q.target] or "ม้า")
	return what .. " " .. have .. "/" .. q.count
end
-- ความคืบหน้า 0-1 (nil = เควสไปคุย ไม่มีจำนวน)
local function ratio(q)
	local have = state.active[q.id]
	if q.kind == "talk" then return nil end
	if q.kind == "collect" then local a, b = 0, 0; for id, n in pairs(q.items) do a = a + math.min(state.items[id] or 0, n); b = b + n end; return a / b end
	if q.kind == "multi" then local a, b = 0, 0; for i, t in ipairs(q.tasks) do a = a + math.min(G.taskHave(q, i, have, state.items), t.count) / t.count; b = b + 1 end; return a / b end
	return math.clamp(have / q.count, 0, 1)
end
local whereL -- บรรทัดบอกทางของเควสที่กำลังนำทาง
local GREEN = U.green
local function drawQuests()
	if not state then return end
	for _, c in ipairs(track:GetChildren()) do if c:IsA("GuiButton") then c:Destroy() end end
	whereL = nil
	local function entry(name, title, line, color, on, r, fn)
		local h = on and (r and 74 or 64) or 44
		local f = U.button({ Name = name, Size = OFF(290, h + 8), Text = "", BackgroundColor3 = U.bg, BackgroundTransparency = on and 0.25 or 0.4 }, track, fn)
		U.new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.45, 0.35), NumberSequenceKeypoint.new(1, 0) }) }, f)
		local function text(y, props) props.Position, props.Size, props.TextXAlignment, props.TextWrapped, props.TextTruncate, props.FontFace = OFF(0, y + 3), UDim2.new(1, -10, 0, 22), Enum.TextXAlignment.Right, false, Enum.TextTruncate.AtEnd, U.font; return U.float(props, f) end
		text(0, { Text = title, TextSize = on and 18 or 16 })
		text(on and 22 or 20, { Text = line, TextSize = 15, TextColor3 = color or U.text })
		if on then
			whereL = text(42, { Text = "", TextSize = 14, TextColor3 = U.gold })
			if r then local b, back = U.slim({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -10, 0, 70), Size = OFF(180, 4) }, U.gold, f); b.Size = UDim2.fromScale(r, 1) end
		end
	end
	local shown = 0
	for i, q in ipairs(G.quests) do
		if state.active[q.id] then
			shown = shown + 1
			local on, ready = T.id == q.id, QG.isReady(q, state.active[q.id], state.items)
			-- กดที่เควสเพื่อเปิดหรือปิดการนำทาง (เควสที่นำทางอยู่ขึ้นก่อน)
			entry((on and "0" or "1") .. string.format("%02d", i), q.title, questLine(q), ready and GREEN or nil, on, ratio(q), function() T.toggle(q.id) end)
		end
	end
	-- เควสรายวัน: งานที่นำทางอยู่ขึ้นบนสุด ส่วนแถวสรุปกดแล้วเปิดหน้าต่างเควส
	if state.daily then
		local done, list = 0, D.pick(state.daily.day, state.daily.lv)
		for i, q in ipairs(list) do
			local have = state.daily.have[i]
			if have >= q.count then done = done + 1 elseif T.id == q.id then entry("000", "รายวัน: " .. q.title, D.what(q) .. " " .. have .. "/" .. q.count, nil, true, have / q.count, function() T.toggle(q.id) end) end
		end
		entry("300", "เควสรายวัน", done >= #list and "ครบแล้ว พรุ่งนี้มีใหม่" or "เสร็จ " .. done .. "/" .. #list .. "  กดเพื่อดู", done >= #list and GREEN or nil, false, nil, function() toggleWin("quest") end)
	end
	if shown < G.MAX_QUESTS and next(state.markers) then
		local on = T.id == "find"
		entry("299", on and "หาเควสใหม่" or "หาเควสใกล้ ๆ", on and "กำลังพาไป" or "กดเพื่อให้พาไป", nil, on, nil, function() T.toggle("find") end)
	end
end

me:GetAttributeChangedSignal("HorseTrust"):Connect(function() if state and state.active.first_horse then drawQuests() end end)
workspace:GetAttributeChangedSignal("SitaRaid"):Connect(function() if state and state.active.sita_raid then drawQuests() end end)

---------------- ล่างกลาง: เลือด ความอึด ช่องอาวุธ ----------------
local SLOTS = touch and 5 or 9
local SW, SG = touch and 66 or 54, 7
local LW = SLOTS * (SW + SG) - SG
local low = U.new("Frame", { AnchorPoint = V2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -16), Size = OFF(LW, 106), BackgroundTransparency = 1 }, play)
local hpText = U.float({ Size = UDim2.new(0.5, 0, 0, 20), FontFace = U.font, TextSize = 14, Text = "" }, low)
local armL = U.float({ AnchorPoint = V2(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(0.5, 0, 0, 20), TextXAlignment = Enum.TextXAlignment.Right, FontFace = U.font, TextSize = 14, TextWrapped = false, Text = "" }, low)
local hpFill = U.slim({ Position = OFF(0, 22), Size = UDim2.new(1, 0, 0, 10) }, U.red, low)
local stFill = U.slim({ Position = OFF(0, 36), Size = UDim2.new(1, 0, 0, 4) }, WHITE, low)
-- แถวเลือกอาวุธ: โผล่เหนือหลอดเลือดตอนกดปุ่มเปลี่ยนอาวุธ แล้วหายเอง
local slotF = U.new("Frame", { Position = OFF(0, -62), Size = UDim2.new(1, 0, 0, 54), BackgroundTransparency = 1, Visible = false }, low)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, SG), HorizontalAlignment = Enum.HorizontalAlignment.Center, SortOrder = Enum.SortOrder.LayoutOrder }, slotF)
local slots, tools, cells, holding = {}, {}, {}, nil
local drawWin
local function heldId() local t = me.Character and me.Character:FindFirstChildOfClass("Tool"); return t and t:GetAttribute("WeaponId") end
local function plus(id) local u = state and state.up and state.up[id]; return u and u.lv or 0 end
local function paintSlots()
	for i = 0, #cells do -- ช่อง 0 = ปุ่มเปลี่ยนอาวุธ โชว์เล่มที่ถือ
		local c, id = cells[i], slots[i]; if i == 0 then id = holding end
		local on = i > 0 and id ~= nil and id == holding
		c.b.BackgroundColor3, c.b.BackgroundTransparency = on and Color3.fromRGB(246, 248, 249) or U.bg, on and 0.05 or 0.38
		c.key.TextColor3 = on and U.bg or U.text; c.line.BackgroundTransparency = id and 0 or 1
		if id then c.line.BackgroundColor3 = G.tiers[G.weapons[id].tier].color end
		local lv = id and plus(id) or 0
		c.up.Text = lv > 0 and "+" .. lv or ""; local _, glow = N.look(lv); c.up.TextColor3 = glow or U.gold
		if i == 0 then
			-- เตรียมรูปทุกเล่มไว้ก่อน (จางจนมองไม่เห็น) สลับแล้วรูปขึ้นทันที
			c.id, c.lv, c.views = id, lv, c.views or {}
			local keep = {}
			for n = 0, #slots do
				local x = n == 0 and id or slots[n]
				if x then local k = x .. ":" .. plus(x); keep[k] = true; c.views[k] = c.views[k] or Thumbs.weapon(x, c.b, plus(x)); c.views[k].ImageTransparency = x == id and 0 or 0.99; if x == id then c.thumb = c.views[k] end end
			end
			for k, v in pairs(c.views) do if not keep[k] then v:Destroy(); c.views[k] = nil end end
		elseif c.id ~= id or c.lv ~= lv then
			c.id, c.lv = id, lv; if c.thumb then c.thumb:Destroy(); c.thumb = nil end
			if id then c.thumb = Thumbs.weapon(id, c.b, lv) end
		end
	end
	local w = holding and G.weapons[holding]
	armL.Text = me:GetAttribute("Ammo") or w and N.name(holding, plus(holding)) or "มือเปล่า"
end
-- ถืออาวุธ: ถ้าไม่ได้อยู่ในช่อง ให้เข้าแทนช่องที่ถืออยู่ (หรือช่องสุดท้าย)
local function equip(id)
	local hum = me.Character and me.Character:FindFirstChildOfClass("Humanoid")
	if not (hum and hum.Health > 0 and tools[id]) then return end
	if heldId() == id then hum:UnequipTools(); return end
	if not table.find(slots, id) then slots[holding and table.find(slots, holding) or #slots < SLOTS and #slots + 1 or SLOTS] = id end
	hum:EquipTool(tools[id])
end
-- สลับอาวุธ: by = 1 เล่มถัดไป, -1 เล่มก่อน
local swapAt, lastArm = 0, nil
local function swap(by)
	if #slots == 0 then return end
	swapAt = os.clock(); slotF.Visible = true
	task.delay(2.6, function() if os.clock() - swapAt >= 2.5 then slotF.Visible = false end end)
	local now = heldId(); if now then lastArm = now end
	local at = now and table.find(slots, now)
	local id = at and slots[(at - 1 + by) % #slots + 1] or not now and lastArm and tools[lastArm] and lastArm or slots[1]
	if id ~= now then equip(id) end
end
for i = 0, SLOTS do
	local b = U.button({ Size = OFF(i == 0 and 54 or SW, 54), Text = "", LayoutOrder = i }, i == 0 and low or slotF, function() if i == 0 then swap(1) elseif slots[i] then swapAt = os.clock(); equip(slots[i]) end end)
	if i == 0 then b.Position = touch and UDim2.new(0.5, -27, 0, 50) or UDim2.new(0.5, -155, 0, 50); if not touch then local function at() b.Position = UDim2.new(0.5, me:GetAttribute("YantBar") and -297 or -155, 0, 50) end; me:GetAttributeChangedSignal("YantBar"):Connect(at); at() end; U.new("UIStroke", { Color = U.gold, Thickness = 1.6, Transparency = 0.25, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b) end
	local key = U.label({ AnchorPoint = V2(1, 1), Position = UDim2.new(1, -5, 1, -1), Size = OFF(16, 16), TextXAlignment = Enum.TextXAlignment.Right, FontFace = U.font, TextSize = 12, TextTransparency = 0.2, Text = i == 0 and not touch and "Z" or "", ZIndex = 4 }, b)
	local line = U.round(U.new("Frame", { AnchorPoint = V2(0.5, 1), Position = UDim2.new(0.5, 0, 1, 0), Size = UDim2.new(0.5, 0, 0, 2), ZIndex = 4 }, b), 1)
	local up = U.float({ Position = OFF(5, 1), Size = OFF(34, 18), TextWrapped = false, FontFace = U.font, TextSize = 13, ZIndex = 4, Text = "" }, b)
	cells[i] = { b = b, key = key, line = line, up = up }
end
local pending = false
local function rescan()
	if pending then return end
	pending = true
	task.delay(0.05, function()
		pending = false
		local order = {}
		tools = {}
		for _, c in ipairs({ me.Character or false, me:FindFirstChildOfClass("Backpack") or false }) do
			for _, t in ipairs(c and c:GetChildren() or {}) do local id = t:IsA("Tool") and t:GetAttribute("WeaponId"); if id and G.weapons[id] then tools[id] = t; table.insert(order, id) end end
		end
		if #order == 0 then holding = nil; paintSlots(); return end -- กำลังเกิดใหม่ เก็บลำดับช่องเดิมไว้
		for i = #slots, 1, -1 do if not tools[slots[i]] then table.remove(slots, i) end end
		table.sort(order, function(a, b) local x, y = G.weapons[a], G.weapons[b]; if x.tier ~= y.tier then return x.tier > y.tier end; return x.damage > y.damage end)
		for _, id in ipairs(order) do if #slots < SLOTS and not table.find(slots, id) then table.insert(slots, id) end end
		holding = heldId()
		paintSlots(); if drawWin then drawWin() end
	end)
end
local function hookChar(char)
	char.ChildAdded:Connect(function(c) if c:IsA("Tool") then rescan() end end); char.ChildRemoved:Connect(function(c) if c:IsA("Tool") then rescan() end end)
	local bag = me:WaitForChild("Backpack", 10)
	if bag then bag.ChildAdded:Connect(rescan); bag.ChildRemoved:Connect(rescan) end
	core(); rescan()
end
me.CharacterAdded:Connect(hookChar); if me.Character then task.spawn(hookChar, me.Character) end
me:GetAttributeChangedSignal("Ammo"):Connect(paintSlots)

---------------- ล่างซ้าย: ปุ่มที่ใช้ได้ตอนนี้ ----------------
local hintF = U.new("Frame", { AnchorPoint = V2(0, 1), Position = UDim2.new(0, 24, 1, -20), Size = OFF(420, 26), BackgroundTransparency = 1, Visible = not touch }, play)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, 7), VerticalAlignment = Enum.VerticalAlignment.Center, SortOrder = Enum.SortOrder.LayoutOrder }, hintF)
local hintKey
local function drawHints(list)
	local k = table.concat(list, "|")
	if k == hintKey then return end
	hintKey = k
	for _, c in ipairs(hintF:GetChildren()) do if c:IsA("GuiObject") then c:Destroy() end end
	for i = 1, #list, 2 do
		local b = U.round(U.new("Frame", { Size = OFF(#list[i] > 15 and 70 or #list[i] > 1 and 46 or 24, 24), BackgroundTransparency = 1, LayoutOrder = i }, hintF), 6); U.new("UIStroke", { Color = WHITE, Thickness = 1.6, Transparency = 0.1 }, b)
		U.float({ Size = UDim2.fromScale(1, 1), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 13, Text = list[i] }, b)
		U.float({ Size = OFF(0, 24), AutomaticSize = Enum.AutomaticSize.X, TextWrapped = false, TextSize = 14, Text = list[i + 1] .. "   ", LayoutOrder = i + 1 }, hintF)
	end
end

-- บทสนทนา
local dlg = U.panel({ AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -28), Size = UDim2.fromOffset(620, 236), Visible = false, ZIndex = 8, BackgroundTransparency = 0.05 }, root)
local dName = U.label({ Position = UDim2.fromOffset(20, 10), Size = UDim2.new(1, -40, 0, 26), FontFace = U.font, TextSize = 20, TextColor3 = U.gold, RichText = true, Text = "" }, dlg)
local dText = U.label({ Position = UDim2.fromOffset(20, 38), Size = UDim2.new(1, -40, 1, -142), TextSize = 17, TextYAlignment = Enum.TextYAlignment.Top, Text = "" }, dlg)
local dInfo = U.label({ AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 20, 1, -58), Size = UDim2.new(1, -40, 0, 44), TextSize = 15, RichText = true, Text = "" }, dlg)
local dOpts = U.new("Frame", { AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -16, 1, -12), Size = UDim2.new(1, -32, 0, 40), BackgroundTransparency = 1 }, dlg)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Right, Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder }, dOpts)
local dNpc
local function dialog(d)
	dNpc = d.npc
	dName.Text = d.name .. '  <font size="15" color="#B0BCC2">' .. d.title .. "</font>"
	dText.Text = d.text
	local q = d.quest and G.questById[d.quest]
	local work = ""
	if q and q.kind == "multi" then
		local t = {}
		for i, w in ipairs(q.tasks) do table.insert(t, (w.kind == "item" and G.items[w.id].name or "ปราบ" .. (w.target == "ghost" and "ผี" or G.enemies[w.target].name)) .. " " .. (state and state.active[q.id] and G.taskHave(q, i, state.active[q.id], state.items) .. "/" or "") .. w.count) end
		work = '<font color="#FFCF5A">งาน</font>  ' .. table.concat(t, ", ") .. "\n"
	end
	local more = work ~= "" and 58 or 0
	dlg.Size, dInfo.Size, dText.Size = UDim2.fromOffset(620, 236 + more), UDim2.new(1, -40, 0, 44 + more), UDim2.new(1, -40, 1, -142 - more)
	dInfo.Text = q and work .. '<font color="#FFCF5A">จุดหมาย</font>  ' .. whereText(q) .. '\n<font color="#FFCF5A">รางวัล</font>  ' .. QG.rewardText(q) or ""
	for _, c in ipairs(dOpts:GetChildren()) do if c:IsA("TextButton") then c:Destroy() end end
	local opts = #d.options > 0 and d.options or { { id = "close", label = "ตกลง" } }
	for i, o in ipairs(opts) do
		U.button({ Size = UDim2.fromOffset(150, 40), Text = o.label, LayoutOrder = -i, TextColor3 = i == 1 and U.ink or U.text, BackgroundColor3 = i == 1 and U.gold or U.bg2 }, dOpts, function()
			dlg.Visible = false
			if o.id ~= "close" then Request:FireServer("dialog", d.npc, o.id) end
		end)
	end
	dlg.Visible = true
end

---------------- หน้าต่างเลื่อนจากขวา: กระเป๋า ตีอาวุธ ชุดพิเศษ เควส ร้านค้า ----------------
local WW, COLS = 580, 5
local win = U.new("Frame", { Position = UDim2.new(1, 0, 0, 0), Size = UDim2.new(0, WW, 1, 0), BackgroundColor3 = U.bg, BackgroundTransparency = 0.07, Visible = false, Active = true, ZIndex = 6 }, root)
local fade = U.new("Frame", { AnchorPoint = V2(1, 0), Size = UDim2.new(0, 220, 1, 0), BackgroundColor3 = U.bg }, win); U.new("UIGradient", { Transparency = NumberSequence.new(1, 0.45) }, fade)
local tabF = U.new("Frame", { Position = OFF(34, 22), Size = UDim2.new(1, -100, 0, 38), BackgroundTransparency = 1 }, win)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, 26), SortOrder = Enum.SortOrder.LayoutOrder }, tabF)
local subL = U.label({ Position = OFF(34, 66), Size = UDim2.new(1, -68, 0, 22), TextSize = 15, TextColor3 = U.dim, RichText = true, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = "" }, win)
local DH = 196
local list = U.new("ScrollingFrame", { Position = OFF(34, 96), Size = UDim2.new(1, -56, 1, -96 - DH - 26), BackgroundTransparency = 1, ScrollBarThickness = 4, ScrollBarImageColor3 = WHITE, ScrollBarImageTransparency = 0.5, CanvasSize = UDim2.new(), AutomaticCanvasSize = Enum.AutomaticSize.Y }, win)
U.new("UIListLayout", { Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder }, list)
U.new("UIPadding", { PaddingLeft = UDim.new(0, 3), PaddingTop = UDim.new(0, 3), PaddingBottom = UDim.new(0, 6) }, list)
-- ล่าง: รายละเอียดของที่เลือก
local det = U.new("Frame", { AnchorPoint = V2(0, 1), Position = UDim2.new(0, 34, 1, -18), Size = UDim2.new(1, -68, 0, DH), BackgroundTransparency = 1 }, win)
U.new("Frame", { Size = UDim2.new(1, 0, 0, 1), BackgroundColor3 = WHITE, BackgroundTransparency = 0.75 }, det)
local dThumb = U.new("Frame", { Position = OFF(-4, 18), Size = OFF(108, 108), BackgroundTransparency = 1 }, det)
local dTitle = U.label({ Position = OFF(120, 14), Size = UDim2.new(1, -262, 0, 32), FontFace = U.font, TextSize = 24, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = "" }, det)
local dTier = U.label({ Position = OFF(120, 45), Size = UDim2.new(1, -262, 0, 20), FontFace = U.font, TextSize = 15, Text = "" }, det)
local dBody = U.label({ Position = OFF(120, 68), Size = UDim2.new(1, -120, 1, -70), TextSize = 15, RichText = true, TextYAlignment = Enum.TextYAlignment.Top, LineHeight = 1.1, Text = "" }, det)
local dBtns = {}
for i = 1, 2 do dBtns[i] = U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, 0, 0, 18 + (i - 1) * 50), Size = OFF(130, 44), Text = "", Visible = false }, det) end
local action = {}
for i = 1, 2 do dBtns[i].Activated:Connect(function() if action[i] then action[i]() end end) end
local function setBtn(i, text, fn, quiet)
	local b = dBtns[i]; b.Visible = text ~= nil; action[i] = fn
	if text then b.Text = text; local main = fn and not quiet; b.BackgroundColor3, b.BackgroundTransparency = main and U.gold or U.bg2, fn and 0 or 0.4; b.TextColor3, b.TextTransparency = main and U.ink or U.text, fn and 0 or 0.35; b.AutoButtonColor = fn ~= nil end
end
local mode, winAt, sel, detKey = nil, nil, {}, nil
local function hex(c) return "#" .. c:ToHex() end
local STYLE = { blade = "ดาบมือเดียว", twin = "ดาบคู่", axe = "ขวานคู่", great = "ดาบสองมือ", pole = "หอกและง้าว", rifle = "ปืนยาว", pistol = "ปืนพกคู่", archer = "ธนู", crossbow = "หน้าไม้" }
local THUMB = { w = Thumbs.weapon, i = Thumbs.item, a = Thumbs.armor }
-- แต่ละหน้าเก็บช่องไว้ใช้ซ้ำ ไม่สร้างโมเดลใหม่ทุกครั้งที่ของเปลี่ยน
local pages = {}
local function page(m)
	if pages[m] then return pages[m] end
	local f = U.new("Frame", { Size = UDim2.new(1, -8, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, BackgroundTransparency = 1, Visible = false }, list)
	U.new("UIListLayout", { Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder }, f)
	pages[m] = { f = f, secs = {}, tiles = {}, n = 0 }
	return pages[m]
end
local function section(p, name)
	if p.secs[name] then return p.secs[name] end
	p.n = p.n + 2
	local h = U.label({ Size = UDim2.new(1, 0, 0, 22), LayoutOrder = p.n, FontFace = U.font, TextSize = 15, TextColor3 = U.dim, Text = name }, p.f)
	local g = U.new("Frame", { Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = p.n + 1, BackgroundTransparency = 1 }, p.f)
	U.new("UIGridLayout", { CellSize = OFF(94, 94), CellPadding = OFF(8, 8), SortOrder = Enum.SortOrder.LayoutOrder }, g)
	p.secs[name] = { h = h, g = g }
	return p.secs[name]
end
-- kind: w อาวุธ, i ของ, a ชุด   o = { order, count, on, dim, tier }
local function tile(p, sec, kind, id, o)
	local key = sec .. kind .. id
	local t = p.tiles[key]
	if not t then
		local b = U.button({ Size = OFF(94, 94), Text = "", BackgroundColor3 = WHITE }, section(p, sec).g, function() sel[mode] = key; drawWin() end)
		t = { b = b, kind = kind, id = id, thumb = THUMB[kind](id, b) }
		t.ring = U.new("UIStroke", { Color = WHITE, Thickness = 2.5, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b)
		U.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, U.new("Frame", { Position = OFF(9, 9), Size = OFF(8, 8), BackgroundColor3 = G.tiers[o.tier].color, ZIndex = 3 }, b))
		t.count = U.float({ AnchorPoint = V2(1, 1), Position = UDim2.new(1, -7, 1, -3), Size = UDim2.new(1, -10, 0, 20), TextXAlignment = Enum.TextXAlignment.Right, TextWrapped = false, FontFace = U.font, TextSize = 15, ZIndex = 4, Text = "" }, b)
		p.tiles[key] = t
	end
	-- อาวุธตีบวก: เปลี่ยนรูปย่อและบอกระดับมุมขวาบน
	if kind == "w" then
		local lv = plus(id)
		if lv ~= (t.lv or 0) then
			t.lv = lv; t.thumb:Destroy(); t.thumb = Thumbs.weapon(id, t.b, lv)
			t.up = t.up or U.float({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -7, 0, 3), Size = OFF(50, 20), TextXAlignment = Enum.TextXAlignment.Right, TextWrapped = false, FontFace = U.font, TextSize = 16, ZIndex = 4, Text = "" }, t.b)
			local _, glow = N.look(lv); t.up.Text, t.up.TextColor3 = lv > 0 and "+" .. lv or "", glow or U.gold
		end
	end
	t.seen, t.b.LayoutOrder, t.b.Visible, t.count.Text = true, o.order, true, o.count or ""
	local on = sel[mode] == key
	t.b.BackgroundTransparency, t.ring.Transparency = on and 0.8 or 0.93, on and 0 or 1
	t.thumb.ImageTransparency = o.dim and 0.55 or 0
	return key
end
local function near(tagName, d) local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart"); if not r then return false end; for _, f in ipairs(CS:GetTagged(tagName)) do if (f:GetPivot().Position - r.Position).Magnitude < d then return true end end return false end
local function detail(kind, id, tier, title, body)
	local lv = kind == "w" and plus(id) or nil
	local k = kind and kind .. id .. (lv or "")
	if k ~= detKey then detKey = k; dThumb:ClearAllChildren(); if k then THUMB[kind](id, dThumb, lv) end end
	dTitle.Text, dTier.Text, dBody.Text = title or "", tier and G.tiers[tier].name or "", body or ""
	if tier then dTier.TextColor3 = G.tiers[tier].color:Lerp(WHITE, 0.25) end
	setBtn(1); setBtn(2)
end
local TABS = { { "bag", "กระเป๋า" }, { "forge", "ตีอาวุธ" }, { "armor", "ชุดพิเศษ" }, { "quest", "เควส" }, { "shop", "ร้านยายจัน" } }
local tabB = {}
for i, t in ipairs(TABS) do
	local b = U.button({ Size = OFF(0, 36), AutomaticSize = Enum.AutomaticSize.X, BackgroundTransparency = 1, Text = t[2], TextSize = 18, LayoutOrder = t[1] == "shop" and 0 or i }, tabF, function() if mode ~= t[1] then toggleWin(t[1]) end end)
	tabB[t[1]] = { b = b, line = U.round(U.new("Frame", { AnchorPoint = V2(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 3), BackgroundColor3 = U.gold }, b), 2) }
end
local function costText(cost)
	local t, ok, miss = {}, true, nil
	for _, item in ipairs(G.itemOrder) do
		local n = cost[item]
		if n then local have = state.items[item] or 0; if have < n then ok = false; miss = miss or item end; table.insert(t, '<font color="' .. (have >= n and "#B0EC8C" or "#FF9C88") .. '">' .. G.items[item].name .. " " .. have .. "/" .. n .. "</font>") end
	end
	return table.concat(t, "   "), ok, miss
end
local function weaponInfo(w, id) return STYLE[w.style or "blade"] .. "   แรง " .. N.damage(id, plus(id)) .. (w.effect and "   " .. G.effects[w.effect] or "") end
local ownBig -- ชื่อและเลือดมุมซ้ายล่างตอนเปิดหน้าต่าง
function drawWin()
	if not (win.Visible and state and mode) then return end
	for m, p in pairs(pages) do p.f.Visible = m == mode; for _, t in pairs(p.tiles) do t.seen = false end end
	for m, t in pairs(tabB) do t.line.Visible = m == mode; t.b.TextTransparency = m == mode and 0 or 0.45; t.b.Visible = m ~= "shop" or mode == "shop" end
	local p = page(mode); p.f.Visible = true
	local first
	local function add(...) local k = tile(p, ...); first = first or k end
	local money = '<font color="#FFCF5A">' .. G.MONEY .. " " .. state.money .. "</font>"
	det.Visible = mode ~= "quest"
	list.Size = UDim2.new(1, -56, 1, mode == "quest" and -116 or -96 - DH - 26)
	-- วางช่อง
	if mode == "bag" then
		subL.Text = money .. "      " .. (state.path and "ศิษย์" .. G.pathNames[state.path] or "ยังไม่ได้เรียนวิชา")
		for i, id in ipairs(G.itemOrder) do local n = state.items[id] or 0; if n > 0 then add("ของ", "i", id, { order = i, count = tostring(n), tier = G.items[id].tier }) end end
		local ws = {}; for id in pairs(tools) do table.insert(ws, id) end
		for _, id in ipairs(ws) do add("อาวุธ", "w", id, { order = 1000 - G.weapons[id].tier * 100 - G.weapons[id].damage / 10, count = id == holding and "ถืออยู่" or "", tier = G.weapons[id].tier }) end
	elseif mode == "forge" then
		subL.Text = "เลเวล " .. state.level .. "      " .. (near("Forge", 28) and '<font color="#B0EC8C">อยู่ที่ทั่งแล้ว ตีได้เลย</font>' or "ดูสูตรได้ทุกที่ ตอนตีต้องไปที่ทั่งของช่างตีดาบ")
		for i, id in ipairs(G.weaponOrder) do local w = G.weapons[id]; local _, ok = costText(w.cost); add("อาวุธทั้งหมด", "w", id, { order = i, tier = w.tier, count = state.weapons[id] and "มีแล้ว" or ok and state.level >= G.tiers[w.tier].level and "ตีได้" or "", dim = not state.weapons[id] and not ok }) end
	elseif mode == "armor" then
		subL.Text = state.armor and "สวม" .. G.armors[state.armor].name or "ตอนนี้ใส่ชุดปกติ"
		for i, id in ipairs(G.armorOrder) do add("ชุดจากเควสยาก", "a", id, { order = i, tier = G.armors[id].tier, count = state.armor == id and "สวมอยู่" or "", dim = not (state.armors[id] or state.all) }) end
	elseif mode == "shop" then
		subL.Text = money
		for i, g in ipairs(G.shop) do local n = state.items[g.id] or 0
			local buy = g.buy and math.floor(g.buy * (state.cut or 1) + 1e-6)
			if g.buy then add("ซื้อ", "i", g.id, { order = i, count = tostring(buy), tier = G.items[g.id].tier, dim = state.money < buy }) end
			if g.sell and n > 0 then add("ขายของที่มี", "i", g.id, { order = i, count = "x" .. n, tier = G.items[g.id].tier }) end
		end
	end
	for _, t in pairs(p.tiles) do if not t.seen then t.b.Visible = false end end
	for name, s in pairs(p.secs) do local any = false; for _, t in pairs(p.tiles) do if t.seen and t.b.Parent == s.g then any = true end end; s.h.Visible, s.g.Visible = any, any end
	-- รายละเอียดของช่องที่เลือก (ถ้าของหมดแล้วให้เลือกช่องแรก)
	if mode ~= "quest" then
		local cur = sel[mode] and p.tiles[sel[mode]]
		if not (cur and cur.seen) then
			sel[mode] = first; cur = first and p.tiles[first]
			if cur then cur.b.BackgroundTransparency, cur.ring.Transparency = 0.8, 0 end
		end
		if not cur then detail(nil, nil, nil, "ยังไม่มีของ", "ออกไปขุดแร่ เก็บสมุนไพร หรือปราบโจรดู"); return end
		local id = cur.id
		if cur.kind == "w" then
			local w = G.weapons[id]
			if mode == "bag" then detail("w", id, w.tier, N.name(id, plus(id)), weaponInfo(w, id)); setBtn(1, id == holding and "เก็บ" or "ถือ", function() equip(id) end, id == holding); if state.weapons[id] or state.free then setBtn(2, "ตีบวก", function() me:SetAttribute("OpenUpgrade", id) end, true) end
			else
				local text, ok, miss = costText(w.cost); local need = G.tiers[w.tier].level
				detail("w", id, w.tier, N.name(id, plus(id)), weaponInfo(w, id) .. "\n" .. text .. (miss and "\nหา" .. G.items[miss].name .. "ได้ที่ " .. (G.items[miss].from or "ตลาด") or ""))
				if state.free and not state.weapons[id] then setBtn(2, "ตีบวก", function() me:SetAttribute("OpenUpgrade", id) end, true) end
				if state.weapons[id] then setBtn(1, "ตีบวก", function() me:SetAttribute("OpenUpgrade", id) end) elseif state.level < need then setBtn(1, "ต้องเลเวล " .. need) elseif not ok then setBtn(1, "ของไม่พอ") elseif not near("Forge", 28) then setBtn(1, "ไปตีที่ทั่ง") else setBtn(1, "ตี", function() Request:FireServer("craft", id) end) end
			end
		elseif cur.kind == "a" then
			local a = G.armors[id]; local q = G.questById[a.quest]; local own = state.armors[id] or state.all
			detail("a", id, a.tier, a.name, '<font color="#FFCF5A">เลือด +' .. a.hp .. "   ความอึด +" .. a.stamina .. "   พลัง +" .. math.floor(a.power * 100 + 0.5) .. "%   กันความเสียหาย " .. math.floor(a.guard * 100 + 0.5) .. "%</font>\n" .. (state.armors[id] and a.about or "ได้จากเควส " .. q.title .. " ของ" .. npcName[q.npc] .. " (เลเวล " .. q.level .. ")"))
			if state.armor == id then setBtn(1, "ถอด", function() Request:FireServer("armor") end, true) elseif own then setBtn(1, "สวม", function() Request:FireServer("armor", id) end) else setBtn(1, "ยังไม่ได้") end
		else
			local item, n = G.items[id], state.items[id] or 0
			detail("i", id, item.tier, item.name, "มี " .. n .. " ชิ้น" .. (item.heal and "   ฟื้นเลือด " .. math.floor(item.heal * 100) .. "%" or "") .. (item.from and "\nหาได้จาก " .. item.from or ""))
			if mode == "bag" and item.use then setBtn(1, item.use, function() Request:FireServer("use", id) end) end
			if mode == "bag" and item.heal then setBtn(1, "กิน", function() Request:FireServer("use", id) end) end
			if mode == "shop" then
				local g; for _, x in ipairs(G.shop) do if x.id == id then g = x end end
				if sel[mode]:find("^ซื้อ") then local buy = math.floor(g.buy * (state.cut or 1) + 1e-6); setBtn(1, "ซื้อ " .. buy, state.money >= buy and function() Request:FireServer("buy", id) end or nil) else setBtn(1, "ขาย " .. g.sell, n > 0 and function() Request:FireServer("sell", id) end or nil) end
			end
		end
	else
		-- เควส: เขียนใหม่ทุกครั้ง มีไม่กี่แถว
		for _, c in ipairs(p.f:GetChildren()) do if c:IsA("Frame") or c:IsA("TextLabel") then c:Destroy() end end
		local n = 0
		if state.daily then
			local s = state.daily; local list, done = D.pick(s.day, s.lv), 0
			for i, q in ipairs(list) do if s.have[i] >= q.count then done = done + 1 end end
			local left = D.left()
			local h = U.new("Frame", { Size = UDim2.new(1, 0, 0, 46), LayoutOrder = -10, BackgroundTransparency = 1 }, p.f)
			U.label({ Size = UDim2.new(1, -170, 0, 24), FontFace = U.font, TextSize = 18, TextColor3 = U.gold, Text = "เควสรายวัน  " .. done .. "/" .. #list }, h)
			U.label({ AnchorPoint = V2(1, 0), Position = UDim2.fromScale(1, 0), Size = OFF(170, 24), TextXAlignment = Enum.TextXAlignment.Right, TextSize = 14, TextColor3 = U.dim, Text = "งานใหม่อีก " .. (left >= 3600 and math.floor(left / 3600) .. " ชม. " or "") .. math.floor(left % 3600 / 60) .. " นาที" }, h)
			U.label({ Position = OFF(0, 24), Size = UDim2.new(1, 0, 0, 20), TextSize = 14, TextColor3 = s.all and GREEN or U.dim, Text = s.all and "ทำครบ 3 งานแล้ว ได้โบนัสของวันนี้แล้ว" or "ทำครบ 3 งานได้เพิ่ม " .. QG.rewardText({ reward = D.bonus(s.lv) }), TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd }, h)
			for i, q in ipairs(list) do
				local have, on = s.have[i], T.id == q.id; local ok = have >= q.count
				local f = U.round(U.new("Frame", { Size = UDim2.new(1, 0, 0, 80), LayoutOrder = i - 10, BackgroundColor3 = WHITE, BackgroundTransparency = on and 0.86 or 0.94 }, p.f), 12)
				U.label({ Position = OFF(18, 7), Size = UDim2.new(1, -170, 0, 24), FontFace = U.font, TextSize = 18, Text = q.title, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd }, f)
				U.label({ Position = OFF(18, 30), Size = UDim2.new(1, -170, 0, 20), TextSize = 15, TextColor3 = ok and GREEN or U.text, Text = ok and "เสร็จแล้ว ได้รางวัลแล้ว" or D.what(q) .. " " .. have .. "/" .. q.count .. (q.target == "ghost" and "  (ตอนกลางคืน)" or ""), TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd }, f)
				U.label({ Position = OFF(18, 49), Size = UDim2.new(1, -170, 0, 18), TextSize = 13, TextColor3 = U.dim, Text = "รางวัล " .. QG.rewardText(q), TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd }, f)
				U.slim({ Position = OFF(18, 70), Size = UDim2.new(1, -170, 0, 4) }, ok and GREEN or U.gold, f).Size = UDim2.fromScale(math.min(1, have / q.count), 1)
				if not ok then U.button({ AnchorPoint = V2(1, 0.5), Position = UDim2.new(1, -16, 0.5, 0), Size = OFF(120, 40), Text = on and "หยุดนำทาง" or "นำทาง", TextSize = 16, BackgroundColor3 = on and U.bg2 or U.gold, TextColor3 = on and U.text or U.ink }, f, function() T.toggle(q.id) end)
				else U.label({ AnchorPoint = V2(1, 0.5), Position = UDim2.new(1, -16, 0.5, 0), Size = OFF(120, 40), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 16, TextColor3 = GREEN, Text = "สำเร็จ" }, f) end
			end
			U.label({ Size = UDim2.new(1, 0, 0, 30), LayoutOrder = 0, FontFace = U.font, TextSize = 18, TextColor3 = U.gold, TextYAlignment = Enum.TextYAlignment.Bottom, Text = "เควสที่รับมา" }, p.f)
		end
		for i, q in ipairs(G.quests) do
			if state.active[q.id] then
				n = n + 1
				local on, ready, r = T.id == q.id, QG.isReady(q, state.active[q.id], state.items), ratio(q)
				local f = U.round(U.new("Frame", { Size = UDim2.new(1, 0, 0, 112), LayoutOrder = i, BackgroundColor3 = WHITE, BackgroundTransparency = on and 0.86 or 0.94 }, p.f), 12)
				U.label({ Position = OFF(18, 10), Size = UDim2.new(1, -170, 0, 26), FontFace = U.font, TextSize = 19, Text = q.title, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd }, f)
				U.label({ Position = OFF(18, 36), Size = UDim2.new(1, -170, 0, 22), TextSize = 16, TextColor3 = ready and GREEN or U.text, Text = questLine(q), TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd }, f)
				U.label({ Position = OFF(18, 58), Size = UDim2.new(1, -170, 0, 20), TextSize = 14, TextColor3 = U.dim, Text = "รางวัล " .. QG.rewardText(q), TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd }, f)
				if r then U.slim({ Position = OFF(18, 90), Size = UDim2.new(1, -170, 0, 5) }, ready and GREEN or U.gold, f).Size = UDim2.fromScale(r, 1) end
				U.button({ AnchorPoint = V2(1, 0.5), Position = UDim2.new(1, -16, 0.5, 0), Size = OFF(120, 44), Text = on and "หยุดนำทาง" or "นำทาง", TextSize = 16, BackgroundColor3 = on and U.bg2 or U.gold, TextColor3 = on and U.text or U.ink }, f, function() T.toggle(q.id) end)
			end
		end
		subL.Text = "กำลังทำ " .. n .. " จาก " .. G.MAX_QUESTS .. " เควส"
		if n < G.MAX_QUESTS and next(state.markers) then
			local on = T.id == "find"
			local f = U.round(U.new("Frame", { Size = UDim2.new(1, 0, 0, 68), LayoutOrder = 999, BackgroundColor3 = WHITE, BackgroundTransparency = 0.94 }, p.f), 12)
			U.label({ Position = OFF(18, 0), Size = UDim2.new(1, -170, 1, 0), FontFace = U.font, TextSize = 17, Text = "มีคนรอให้เควสอยู่" }, f)
			U.button({ AnchorPoint = V2(1, 0.5), Position = UDim2.new(1, -16, 0.5, 0), Size = OFF(120, 44), Text = on and "หยุดนำทาง" or "พาไปหา", TextSize = 16, BackgroundColor3 = U.bg2 }, f, function() T.toggle("find") end)
		end
	end
end
T.changed:Connect(function() drawQuests(); if mode == "quest" then drawWin() end end)
local inCannon = false
local dlgOpen = function() return false end
local function layout() local w = mode ~= nil; root.Visible = not me:GetAttribute("Upgrading"); play.Visible = not (w or inCannon or dlgOpen() or big.Visible); lowShade.Visible = not inCannon; if ownBig then ownBig.Visible = w end end
-- ในประตูศึก: ซ่อนแผนที่ย่อกับเควส ให้แถบภารกิจศึกแทน (War.client.lua)
local function inWar() local w = me:GetAttribute("WarGate") == true; miniBox.Visible, track.Visible, play.Clock.Visible = not w, not w, not w end
me:GetAttributeChangedSignal("WarGate"):Connect(inWar)
-- ปุ่มท่า (Skills.client.lua) โชว์พร้อมหน้าหลักเท่านั้น
local function tell() me:SetAttribute("HudPlay", play.Visible and root.Visible) end
play:GetPropertyChangedSignal("Visible"):Connect(tell); root:GetPropertyChangedSignal("Visible"):Connect(tell); tell()
me:GetAttributeChangedSignal("Upgrading"):Connect(function() layout() end)
local function closeWin()
	if not mode then return end
	mode = nil; layout()
	local t = Tween:Create(win, TweenInfo.new(0.18, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Position = UDim2.new(1, 230, 0, 0) }); t:Play()
	t.Completed:Once(function(s) if s == Enum.PlaybackState.Completed and not mode then win.Visible = false end end)
end
function toggleWin(m)
	if inCannon then return end
	big.Visible = false
	if mode == m then closeWin(); return end
	local fresh = mode == nil
	mode = m; win.Visible = true
	if fresh then win.Position = UDim2.new(1, 230, 0, 0); Tween:Create(win, TweenInfo.new(0.24, Enum.EasingStyle.Quint, Enum.EasingDirection.Out), { Position = UDim2.new(1, -WW, 0, 0) }):Play() end
	list.CanvasPosition = Vector2.zero
	layout(); drawWin()
	local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart"); winAt = r and r.Position
end
do
	local b = U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -24, 0, 18), Size = OFF(44, 44), Text = "", BackgroundTransparency = 1 }, win, closeWin)
	local f = Icons.draw("x", 26, WHITE, b); f.AnchorPoint, f.Position = V2(0.5, 0.5), UDim2.fromScale(0.5, 0.5)
end
ownBig = U.new("Frame", { AnchorPoint = V2(0, 1), Position = UDim2.new(0, 44, 1, -36), Size = OFF(340, 84), BackgroundTransparency = 1, Visible = false }, root)
local bigName = U.float({ Size = UDim2.new(1, 0, 0, 38), FontFace = U.font, TextSize = 30, TextWrapped = false, Text = me.DisplayName }, ownBig)
local bigSub = U.float({ Position = OFF(0, 38), Size = UDim2.new(1, 0, 0, 24), TextSize = 17, TextWrapped = false, Text = "" }, ownBig)
local bigHp = U.slim({ Position = OFF(0, 70), Size = OFF(260, 8) }, U.red, ownBig)

-- ป้ายชื่อ NPC และเครื่องหมายเควส
local tags = {}
local function npcTag(npc)
	if tags[npc] then return end
	local bb = U.new("BillboardGui", { Size = UDim2.fromOffset(220, 74), StudsOffsetWorldSpace = Vector3.new(0, 5.2, 0), MaxDistance = 110, AlwaysOnTop = false, Adornee = npc:FindFirstChild("Torso") }, gui)
	U.label({ AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.fromScale(0.5, 1), Size = UDim2.new(1, 0, 0, 40), RichText = true, TextXAlignment = Enum.TextXAlignment.Center, TextStrokeTransparency = 0.3, TextSize = 15, FontFace = U.font, Text = npc:GetAttribute("DisplayName") .. '\n<font size="12" color="#F0D49A">' .. npc:GetAttribute("Title") .. "</font>" }, bb)
	local mk = U.label({ AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, 0), Size = UDim2.fromOffset(40, 34), TextXAlignment = Enum.TextXAlignment.Center, TextSize = 34, FontFace = U.font, TextStrokeTransparency = 0, TextColor3 = Color3.fromRGB(255, 214, 60), Text = "" }, bb)
	tags[npc] = { bb = bb, mk = mk, id = npc:GetAttribute("NpcId") }
end
local function drawMarks()
	if not state then return end
	for _, t in pairs(tags) do t.mk.Text = state.markers[t.id] or "" end
	for id, d in pairs(dots) do local m = state.markers[id]; d.Text = m or ""; d.BackgroundColor3 = m == "?" and Color3.fromRGB(150, 230, 110) or m and Color3.fromRGB(255, 214, 60) or Color3.fromRGB(170, 150, 120) end
end
for _, n in ipairs(CS:GetTagged("NPC")) do task.spawn(npcTag, n) end
CS:GetInstanceAddedSignal("NPC"):Connect(function(n) npcTag(n); drawMarks() end)
CS:GetInstanceRemovedSignal("NPC"):Connect(function(n) if tags[n] then tags[n].bb:Destroy(); tags[n] = nil end end)

-- ตัวเลขดาเมจ
local function hitText(pos, n, color)
	local a = Instance.new("Attachment"); a.WorldPosition = pos; a.Parent = workspace.Terrain
	local bb = U.new("BillboardGui", { Size = UDim2.fromOffset(120, 40), AlwaysOnTop = true, Adornee = a }, gui)
	local l = U.label({ Size = UDim2.fromScale(1, 1), Text = tostring(n), TextSize = 26, FontFace = U.font, TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = color or Color3.fromRGB(255, 226, 120), TextStrokeTransparency = 0 }, bb)
	Tween:Create(bb, TweenInfo.new(0.7), { StudsOffset = Vector3.new(0, 4, 0) }):Play(); Tween:Create(l, TweenInfo.new(0.7), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
	task.delay(0.8, function() bb:Destroy(); a:Destroy() end)
end

local function setState(s)
	state = s
	levelL.Text = "เลเวล " .. s.level; moneyL.Text = tostring(s.money); pathL.Text = s.path and "ศิษย์" .. G.pathNames[s.path] or ""
	xpFill.Size = UDim2.fromScale(math.clamp(s.xp / s.need, 0, 1), 1)
	bigSub.Text = "เลเวล " .. s.level .. "  ·  " .. (s.armor and G.armors[s.armor].name or "ชุดปกติ")
	T.setState(s)
	drawQuests(); drawMarks(); drawWin(); paintSlots()
end
dlgOpen = function() return dlg.Visible end
dlg:GetPropertyChangedSignal("Visible"):Connect(layout); big:GetPropertyChangedSignal("Visible"):Connect(layout)
Event.OnClientEvent:Connect(function(kind, a, b, c, d, e)
	if kind == "state" then setState(a) elseif kind == "notify" then toast(a, b) elseif kind == "dialog" then closeWin(); dialog(a) elseif kind == "forge" or kind == "shop" or kind == "armor" then dlg.Visible = false; if mode ~= kind then toggleWin(kind) else drawWin() end
	elseif kind == "forged" then local w = G.weapons[a]; announce("ตีอาวุธสำเร็จ  ระดับ" .. G.tiers[w.tier].name, w.name, "เลือกถือได้จากช่องอาวุธหรือกระเป๋า", G.tiers[w.tier].color)
	elseif kind == "omen" then -- ผีพายุโผล่: a = ชนิด, b = ตำแหน่ง
		local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart"); local from = r and r.Position or Vector3.new()
		announce("พายุพาผีมา", G.enemies[a].name, "แถว" .. QG.place(b) .. "  ทางทิศ" .. QG.direction(from, b) .. "  ราว " .. QG.meters((b - from).Magnitude) .. " ม.", Color3.fromRGB(150, 214, 255))
	elseif kind == "bossdown" then announce(G.enemies[a].storm and "ปราบผีพายุสำเร็จ" or a == "pret" and "เปรตยักษ์ล้มแล้ว" or "บอสถูกล้มแล้ว", G.enemies[a].name, "ผู้ร่วมปราบ: " .. b, Color3.fromRGB(255, 170, 90))
	elseif kind == "level" then announce("เลเวลอัป", "เลเวล " .. a, "เลือดเต็ม และตีแรงขึ้น")
	elseif kind == "war" then -- ข้อความจากประตูศึก: b = หัวเรื่อง (ไม่มี = แถบเล็ก), c = ข้อความ, d = รายละเอียด, e = สี
		if a == "say" then if b then announce(b, c, d or "", e == "bad" and Color3.fromRGB(255, 140, 110) or e == "good" and Color3.fromRGB(170, 236, 130) or U.gold) else toast(c, e) end end
	elseif kind == "daily" then -- a = งานที่เท่าไร (0 = ครบทั้งวัน), b = ชื่องาน, c = รางวัล
		announce(a == 0 and "เควสรายวันครบแล้ว" or "เควสรายวันสำเร็จ", a == 0 and "โบนัสประจำวัน" or b, QG.rewardText({ reward = c }), a == 0 and U.gold or Color3.fromRGB(170, 236, 130))
	elseif kind == "quest" then
		local q = G.questById[b]
		if a == "new" then
			state.active[b] = state.active[b] or (q.kind == "multi" and {} or 0)
			T.set(b)
			local w, t = whereText(q)
			announce("รับเควสใหม่", q.title, t.text .. "  ที่  " .. w)
		elseif a == "ready" then T.set(b); announce("ทำครบแล้ว", q.title, "กลับไปส่งเควสกับ" .. npcName[q.npc], Color3.fromRGB(170, 236, 130))
		else announce("เควสสำเร็จ", q.title, QG.rewardText({ reward = c or q.reward }), Color3.fromRGB(170, 236, 130)) end
	elseif kind == "hit" then hitText(a, b) elseif kind == "mined" then hitText(a + Vector3.new(0, 3, 0), "ขุด!", b)
	elseif kind == "cannon" then inCannon = a ~= nil; closeWin(); layout(); head.Visible = a == nil end
end)
Request:FireServer("ready")

local OPEN = { [Enum.KeyCode.B] = "bag", [Enum.KeyCode.N] = "armor", [Enum.KeyCode.J] = "quest" }
UIS.InputBegan:Connect(function(i, busy)
	if busy or not gui.Enabled then return end
	local k = i.KeyCode
	if OPEN[k] then toggleWin(OPEN[k]) elseif k == Enum.KeyCode.M then openMap() elseif k == Enum.KeyCode.G then dressing() elseif k == Enum.KeyCode.H then Request:FireServer("horse") end
	if k == Enum.KeyCode.K then me:SetAttribute("OpenClass", os.clock()) end
	if k == Enum.KeyCode.U then me:SetAttribute("OpenArts", os.clock()) end
	if k == Enum.KeyCode.P then me:SetAttribute("OpenParty", os.clock()) end
	if k == Enum.KeyCode.L then me:SetAttribute("OpenYant", os.clock()) end
	if inCannon then return end
	if k == Enum.KeyCode.Z then swap(1) end
	-- จอยเกม: L1/R1 สลับอาวุธ
	if (k == Enum.KeyCode.ButtonL1 or k == Enum.KeyCode.ButtonR1) and #slots > 0 then
		swap(k == Enum.KeyCode.ButtonR1 and 1 or -1)
	end
end)
-- แถวบนต้องหลบปุ่มของ Roblox ที่มุมซ้าย
local function place()
	local bar = GS.TopbarInset; local s = scaler.Scale
	head.Position = OFF(math.max(bar.Min.X, 60) / s + 14, math.max(bar.Height, 36) / 2 / s + 3)
end
GS:GetPropertyChangedSignal("TopbarInset"):Connect(place); scaler:GetPropertyChangedSignal("Scale"):Connect(place); place()

while true do
	task.wait(0.08)
	local char = me.Character
	local r, hum = char and char:FindFirstChild("HumanoidRootPart"), char and char:FindFirstChildOfClass("Humanoid")
	if r and hum then
		local x, y = V.pos(r.Position.X, r.Position.Z, K)
		mapF.Position = OFF(MS / 2 - x, MS / 2 - y)
		local l = r.CFrame.LookVector
		arrow.Rotation = math.deg(math.atan2(l.X, -l.Z))
		if bigArrow and big.Visible then local bx, by = V.pos(r.Position.X, r.Position.Z, BK); bigArrow.Position = OFF(bx, by); bigArrow.Rotation = arrow.Rotation end
		local hp = math.clamp(hum.Health / hum.MaxHealth, 0, 1)
		hpFill.Size = UDim2.fromScale(hp, 1); bigHp.Size = hpFill.Size; hpText.Text = math.ceil(hum.Health) .. " / " .. math.floor(hum.MaxHealth)
		local st, mx = me:GetAttribute("Stam") or 100, me:GetAttribute("MaxStamina") or 100
		stFill.Size = UDim2.fromScale(math.clamp(st / mx, 0, 1), 1)
		stFill.BackgroundColor3 = os.clock() - (me:GetAttribute("StamLow") or -9) < 0.3 and U.red or WHITE
		local kind = char:GetAttribute("Mount"); local w = holding and G.weapons[holding]
		if kind then drawHints({ "Shift", "วิ่ง", "H", "ลง" })
		elseif not w then drawHints({ "คลิก", "ต่อย", "F", "เตะหนัก", "Z", "หยิบอาวุธ", "H", "เรียกม้า" })
		elseif w.bow and not w.bow.cross then drawHints({ "คลิกค้าง", "ง้างแล้วปล่อย", "เมาส์ขวา", "เล็ง", "Q", "หลบ" })
		elseif w.bow then drawHints({ "เมาส์ขวา", "เล็ง", "Q", "หลบ", "Shift", "วิ่ง" })
		elseif w.gun then drawHints({ "เมาส์ขวา", "เล็ง", "R", "บรรจุกระสุน", "Q", "หลบ", "Shift", "วิ่ง" }) else drawHints({ "F", "ฟันหนัก", "Q", "หลบ", "Shift", "วิ่ง" }) end
		-- เดินออกห่างแล้วปิดหน้าต่างให้เอง
		-- NPC ไกล ๆ โหลดตัวทีหลังหรือหายไปแล้วกลับมาใหม่ ให้ป้ายชื่อเกาะตัวใหม่เสมอ
		for npc, t in pairs(tags) do local a = t.bb.Adornee; if not a or not a.Parent then t.bb.Adornee = npc:FindFirstChild("Torso") end end
		if dlg.Visible then
			local close = false
			for _, t in pairs(tags) do if t.id == dNpc and t.bb.Adornee and (t.bb.Adornee.Position - r.Position).Magnitude < 28 then close = true end end
			if not close then dlg.Visible = false end
		end
		if mode == "shop" and winAt and (winAt - r.Position).Magnitude > 24 then closeWin() end
	end
	-- จุดหมาย: ข้อความใต้เควส มินิแมพ และแผนที่ใหญ่
	local goalT = T.target
	miniPath(T.route, Color3.fromRGB(255, 120, 60))
	miniTarget.Visible = goalT ~= nil
	if goalT and r then
		if whereL then whereL.Text = goalT.note or (goalT.place .. "  ·  ทิศ" .. QG.direction(r.Position, goalT.pos) .. "  ·  " .. QG.meters(T.distance) .. " ม."); whereL.TextColor3 = goalT.ready and GREEN or U.gold end
		local dx, dy = (goalT.pos.X - r.Position.X) * K, (goalT.pos.Z - r.Position.Z) * K
		local s = math.min(1, (MS / 2 - 9) / math.max(math.abs(dx), math.abs(dy), 0.01))
		miniTarget.Position = UDim2.new(0.5, dx * s, 0.5, dy * s)
	end
	if big.Visible and bigPath then
		bigPath(T.route, Color3.fromRGB(255, 120, 60))
		bigTarget.Visible = goalT ~= nil
		if goalT then local bx, by = V.pos(goalT.pos.X, goalT.pos.Z, BK); bigTarget.Position = OFF(bx, by) end
	end
	setClock(Lighting.ClockTime)
end
