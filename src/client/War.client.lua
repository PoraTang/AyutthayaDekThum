-- ประตูศึกฝั่งผู้เล่น: หน้าเลือกศึก ป้ายตอบรับ เลือกพร แถบภารกิจ ช่วยเพื่อน และหน้าสรุปผล   กติกาอยู่ที่ src/server/WarGate.lua
local RS, Players, UIS, Run, CS, Tween = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("UserInputService"), game:GetService("RunService"), game:GetService("CollectionService"), game:GetService("TweenService")
local Shared = RS:WaitForChild("Shared")
local X, K, G = require(Shared:WaitForChild("War")), require(Shared:WaitForChild("Classes")), require(Shared:WaitForChild("GameData"))
local U, Icons, Fx = require(script.Parent:WaitForChild("UI")), require(script.Parent:WaitForChild("Icons")), require(script.Parent:WaitForChild("Fx"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me = Players.LocalPlayer
local V2, V3, OFF, C, WHITE = Vector2.new, Vector3.new, UDim2.fromOffset, Color3.fromRGB, Color3.new(1, 1, 1)
local CEN, RIGHT = Enum.TextXAlignment.Center, Enum.TextXAlignment.Right
local FIRE, GREEN = C(255, 150, 60), U.green
local state, rows, info = nil, nil, nil -- ข้อมูลผู้เล่น, คนในปาร์ตี้, ข้อมูลศึกตอนนี้
local function stroke(f, c, t) return U.new("UIStroke", { Color = c, Thickness = t or 1.5, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, f) end
local function clear(f) for _, c in ipairs(f:GetChildren()) do if c:IsA("GuiObject") then c:Destroy() end end end
local function shade(parent, a) return U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = a, Text = "", AutoButtonColor = false, Active = true }, parent) end

---------------- หน้าเลือกศึก ----------------
local gui, root = U.gui("WarPage", 6); gui.IgnoreGuiInset, gui.Enabled = true, false
local back = shade(root, 0.45)
local box = U.panel({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(980, 600), BackgroundTransparency = 0.05, Active = true }, back); stroke(box, U.gold)
U.label({ Position = OFF(28, 14), Size = OFF(300, 40), FontFace = U.font, TextSize = 30, TextColor3 = U.gold, Text = "ประตูศึก" }, box)
local seals = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -78, 0, 18), Size = OFF(300, 32), TextXAlignment = RIGHT, FontFace = U.font, TextSize = 17, Text = "" }, box)
local pick, mode, class, waitTill = "tiger", "easy", nil, 0
local draw
local function close() gui.Enabled = false; if me:GetAttribute("Upgrading") == "war" then me:SetAttribute("Upgrading", nil) end end
U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -16, 0, 14), Size = OFF(46, 38), Text = "X" }, box, close)
local listB, modeB, classB, team = {}, {}, {}, nil
for i, b in ipairs(X.battles) do
	local f = U.button({ Position = OFF(28, 66 + (i - 1) * 100), Size = OFF(270, 90), Text = "", BackgroundTransparency = 0.25 }, box, function() if not b.soon then pick = b.id; draw() end end)
	f.AutoButtonColor = not b.soon; local num = U.round(U.new("Frame", { Position = OFF(14, 20), Size = OFF(50, 50), BackgroundColor3 = b.soon and U.bg or C(120, 50, 34) }, f), 25)
	U.label({ Size = UDim2.fromScale(1, 1), TextXAlignment = CEN, FontFace = U.font, TextSize = 24, TextColor3 = b.soon and U.dim or U.gold, Text = tostring(i) }, num)
	U.label({ Position = OFF(78, 16), Size = OFF(184, 28), FontFace = U.font, TextSize = 18, TextWrapped = false, TextColor3 = b.soon and U.dim or U.text, Text = b.name }, f)
	U.label({ Position = OFF(78, 44), Size = OFF(184, 22), TextSize = 15, TextWrapped = false, TextColor3 = U.dim, Text = b.soon and "เร็ว ๆ นี้" or "แนะนำเลเวล " .. b.level }, f)
	listB[b.id] = { f = f, s = stroke(f, U.gold, 2) }
end
local title = U.label({ Position = OFF(326, 64), Size = OFF(620, 34), FontFace = U.font, TextSize = 24, Text = "" }, box)
local line = U.label({ Position = OFF(326, 98), Size = OFF(620, 24), TextSize = 17, TextColor3 = U.dim, Text = "" }, box)
local starL = U.label({ Position = OFF(326, 124), Size = OFF(620, 66), TextSize = 15, TextYAlignment = Enum.TextYAlignment.Top, RichText = true, Text = "" }, box)
for i, m in ipairs(X.modes) do
	local f = U.button({ Position = OFF(326 + (i - 1) * 210, 200), Size = OFF(200, 62), Text = "" }, box, function() if not m.soon then mode = m.id; draw() end end); f.AutoButtonColor = not m.soon
	local a = U.label({ Position = OFF(8, 6), Size = UDim2.new(1, -16, 0, 26), TextXAlignment = CEN, FontFace = U.font, TextSize = 19, Text = m.name }, f)
	local b = U.label({ Position = OFF(8, 32), Size = UDim2.new(1, -16, 0, 22), TextXAlignment = CEN, TextSize = 13, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = m.soon and "เร็ว ๆ นี้" or m.lead and "ศัตรูและบอสเก่งขึ้น" or m.line }, f)
	modeB[m.id] = { f = f, a = a, b = b, soon = m.soon }
end
U.label({ Position = OFF(326, 272), Size = OFF(620, 24), FontFace = U.font, TextSize = 16, Text = "อาชีพของเราในศึกนี้" }, box)
for i, id in ipairs(K.order) do
	local c = K.list[id]; local f = U.button({ Position = OFF(326 + (i - 1) * 157, 300), Size = OFF(148, 74), Text = "" }, box, function() class = id; Request:FireServer("warClass", id); draw() end)
	local ic = Icons.draw(c.skills[1].icon, 26, c.color, f); ic.AnchorPoint, ic.Position = V2(0, 0.5), UDim2.new(0, 12, 0.5, 0)
	U.label({ Position = OFF(48, 12), Size = OFF(98, 26), FontFace = U.font, TextSize = 18, TextColor3 = c.color, TextWrapped = false, Text = c.name }, f); U.label({ Position = OFF(48, 34), Size = OFF(98, 34), TextSize = 12, TextColor3 = U.dim, TextYAlignment = Enum.TextYAlignment.Top, Text = c.line }, f)
	classB[id] = { f = f, s = stroke(f, c.color, 2) }
end
U.label({ Position = OFF(326, 386), Size = OFF(620, 24), FontFace = U.font, TextSize = 16, Text = "ทีม 1 ถึง 4 คน" }, box)
team = U.new("Frame", { Position = OFF(326, 414), Size = OFF(620, 60), BackgroundTransparency = 1 }, box)
local pay = U.label({ Position = OFF(326, 494), Size = OFF(390, 76), TextSize = 15, RichText = true, TextYAlignment = Enum.TextYAlignment.Center, Text = "" }, box)
local go = U.button({ AnchorPoint = V2(1, 0), Position = OFF(946, 500), Size = OFF(210, 64), Text = "เริ่มศึก", TextSize = 24, BackgroundColor3 = U.gold, TextColor3 = U.ink }, box, function() if os.clock() > waitTill then Request:FireServer("warStart", pick, mode) end end)
local function myClass() return class or state and state.class or "tank" end
local function lead() return not rows or rows[1].id == me.UserId end
function draw()
	if not (gui.Enabled and state) then return end
	local b, m = X.of(pick), X.mode(mode); title.Text, line.Text = b.name, b.line .. "   ·   แนะนำเลเวล " .. b.level
	local best = state.war and state.war[pick .. "_" .. mode] or 0
	starL.Text = '<font color="#FFCF5A">ดาว 3 ดวง</font>  ชนะศึก  ·  ไม่เสียชีวิตสำรอง  ·  ' .. b.special .. "\nสถิติของเรา " .. (best > 0 and best .. " ดาว" or "ยังไม่เคยชนะ") .. "\nท่าในศึกเป็นท่าอาชีพ ออกมาแล้วกลับเป็นวิชาเดิม ไม่มีอาวุธก็มีให้ยืม"
	for id, x in pairs(listB) do local on = id == pick; x.s.Transparency = on and 0 or 1; x.f.BackgroundColor3 = on and C(74, 62, 30) or U.bg2 end
	for id, x in pairs(modeB) do local on = id == mode; x.f.BackgroundColor3 = on and U.gold or U.bg2; x.a.TextColor3 = on and U.ink or x.soon and U.dim or U.text; x.b.TextColor3 = on and U.ink or U.dim end
	for id, x in pairs(classB) do x.s.Transparency = id == myClass() and 0 or 1 end
	clear(team); local list = rows or { { id = me.UserId, name = me.DisplayName, level = state.level } }
	for i = 1, 4 do
		local p = list[i]; local f = p and U.round(U.new("Frame", { Position = OFF((i - 1) * 157, 0), Size = OFF(148, 58), BackgroundColor3 = U.bg2, BackgroundTransparency = 0.25 }, team), 10) or U.button({ Position = OFF((i - 1) * 157, 0), Size = OFF(148, 58), Text = "+ ชวนเพื่อน", TextSize = 16, BackgroundTransparency = 0.6, TextColor3 = U.dim }, team, function() close(); me:SetAttribute("OpenParty", os.clock()) end)
		if p then stroke(f, GREEN, 1.5); U.label({ Position = OFF(10, 6), Size = OFF(130, 24), FontFace = U.font, TextSize = 15, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = p.name }, f); U.label({ Position = OFF(10, 30), Size = OFF(130, 20), TextSize = 13, TextColor3 = U.dim, Text = "เลเวล " .. p.level .. (i == 1 and rows and "  ·  หัวหน้า" or "") }, f) end
	end
	local r, n = X.reward(state.level, m, 1, 3); local r3, n3 = X.reward(state.level, m, 3, 3)
	pay.Text = '<font color="#FFCF5A">รางวัล</font>  ' .. r.money .. " ถึง " .. r3.money .. " " .. G.MONEY .. "  ·  " .. r.xp .. " ถึง " .. r3.xp .. " XP\nตราศึก " .. n .. " ถึง " .. n3 .. " อัน ตามจำนวนดาว"
	seals.Text = "ตราศึกของเรา " .. (state.seal or 0); local w = os.clock() < waitTill
	go.Text = w and "รอเพื่อนตอบ" or lead() and "เริ่มศึก" or "รอหัวหน้าเริ่ม"; go.BackgroundColor3 = (w or not lead()) and U.bg2 or U.gold; go.TextColor3 = (w or not lead()) and U.dim or U.ink; go.TextSize = (w or not lead()) and 19 or 24
end
local function open() if not me:GetAttribute("Upgrading") and me:GetAttribute("HudPlay") then gui.Enabled = true; me:SetAttribute("Upgrading", "war"); draw() end end

---------------- ป้ายชวนเข้าศึก ----------------
local agui, aroot = U.gui("WarAsk", 8); agui.IgnoreGuiInset = true
local card = U.panel({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0, 74), Size = OFF(470, 124), BackgroundTransparency = 0.06, Visible = false, Active = true }, aroot); stroke(card, U.gold)
local askT = U.label({ Position = OFF(16, 8), Size = OFF(438, 52), TextXAlignment = CEN, FontFace = U.font, TextSize = 18, Text = "" }, card)
local askClock = U.slim({ Position = OFF(16, 114), Size = OFF(438, 3) }, U.gold, card); local ask
local function reply(yes) if ask then Request:FireServer("warAnswer", ask.id, yes); ask = nil; card.Visible = false end end
U.button({ Position = OFF(16, 64), Size = OFF(214, 42), Text = U.touch and "ไปด้วย" or "ไปด้วย  (Y)", BackgroundColor3 = U.gold, TextColor3 = U.ink }, card, function() reply(true) end)
U.button({ Position = OFF(240, 64), Size = OFF(214, 42), Text = U.touch and "ยังไม่ไป" or "ยังไม่ไป  (O)" }, card, function() reply(false) end)
UIS.InputBegan:Connect(function(i, used) if used or not card.Visible then return end; if i.KeyCode == Enum.KeyCode.Y then reply(true) elseif i.KeyCode == Enum.KeyCode.O then reply(false) end end)

---------------- เลือกพร ----------------
local bgui, broot = U.gui("WarBoons", 7); bgui.IgnoreGuiInset, bgui.Enabled = true, false
shade(broot, 0.5)
U.float({ AnchorPoint = V2(0.5, 0), Position = UDim2.fromScale(0.5, 0.14), Size = OFF(700, 44), TextXAlignment = CEN, FontFace = U.font, TextSize = 34, TextColor3 = U.gold, Text = "เลือกพรศึก 1 อย่าง" }, broot)
U.float({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0.14, 44), Size = OFF(700, 26), TextXAlignment = CEN, TextSize = 17, Text = "ใช้ได้จนจบศึกนี้" }, broot)
local deck = U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.54), Size = OFF(840, 300), BackgroundTransparency = 1 }, broot)
local bClock = U.slim({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0.54, 172), Size = OFF(420, 5) }, U.gold, broot); local bTill, bLong, bList = 0, 1, nil
local function choose(i) if bList and bList[i] then Request:FireServer("warBoon", i); bList = nil; bgui.Enabled = false; Fx.sound("draw", workspace.CurrentCamera.CFrame.Position, 1.4) end end
local function boons(list, secs)
	bList = list; bgui.Enabled = list ~= nil; if not list then return end
	bTill, bLong = os.clock() + secs, secs; clear(deck); local w = 260
	for i, id in ipairs(list) do
		local b = X.boons[id]; local f = U.button({ Position = OFF(420 - (#list * (w + 20) - 20) / 2 + (i - 1) * (w + 20), 0), Size = OFF(w, 300), Text = "", BackgroundColor3 = U.bg, BackgroundTransparency = 0.05 }, deck, function() choose(i) end); stroke(f, U.gold, 2)
		local ic = Icons.draw(b.icon, 74, U.gold, f); ic.AnchorPoint, ic.Position = V2(0.5, 0), UDim2.new(0.5, 0, 0, 34)
		U.label({ Position = OFF(12, 126), Size = UDim2.new(1, -24, 0, 34), TextXAlignment = CEN, FontFace = U.font, TextSize = 24, Text = b.name }, f); U.label({ Position = OFF(20, 164), Size = UDim2.new(1, -40, 0, 74), TextXAlignment = CEN, TextYAlignment = Enum.TextYAlignment.Top, TextSize = 17, TextColor3 = U.dim, Text = b.about }, f)
		U.label({ Position = OFF(12, 252), Size = UDim2.new(1, -24, 0, 30), TextXAlignment = CEN, FontFace = U.font, TextSize = 18, TextColor3 = U.gold, Text = U.touch and "แตะเพื่อเลือก" or "กด " .. i }, f)
	end
end
UIS.InputBegan:Connect(function(i) if bgui.Enabled then for n, k in ipairs({ "One", "Two", "Three" }) do if i.KeyCode == Enum.KeyCode[k] then choose(n) end end end end)

---------------- แถบภารกิจมุมขวาบน ----------------
local hgui, hroot = U.gui("WarHud", 2); hgui.IgnoreGuiInset = true
local hud = U.panel({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -18, 0, 64), Size = OFF(280, 176), BackgroundTransparency = 0.25, Visible = false }, hroot)
local hName = U.label({ Position = OFF(14, 8), Size = OFF(180, 24), FontFace = U.font, TextSize = 17, TextColor3 = U.gold, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = "" }, hud)
local hTime = U.label({ AnchorPoint = V2(1, 0), Position = OFF(266, 8), Size = OFF(70, 24), TextXAlignment = RIGHT, FontFace = U.font, TextSize = 17, Text = "" }, hud)
local hGoal, hLives = {}, nil
for i = 1, 3 do hGoal[i] = U.label({ Position = OFF(14, 34 + (i - 1) * 25), Size = OFF(254, 22), TextSize = 15, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = "" }, hud) end
hLives = U.label({ Position = OFF(14, 112), Size = OFF(254, 22), FontFace = U.font, TextSize = 15, Text = "" }, hud)
local sure = 0
local quit = U.button({ Position = OFF(14, 138), Size = OFF(252, 28), TextSize = 14, Text = "ออกจากศึก", BackgroundTransparency = 0.3 }, hud, function() if os.clock() < sure then Request:FireServer("warQuit") else sure = os.clock() + 3 end end)
local boonF = U.new("Frame", { AnchorPoint = V2(1, 0), Position = UDim2.new(1, -18, 0, 248), Size = OFF(280, 40), BackgroundTransparency = 1 }, hroot)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Right, Padding = UDim.new(0, 8) }, boonF)
local function boonIcons()
	clear(boonF)
	for id in (me:GetAttribute("Boons") or ""):gmatch("%a+") do local b = X.boons[id]; if b then local f = U.round(U.new("Frame", { Size = OFF(38, 38), BackgroundColor3 = U.bg, BackgroundTransparency = 0.25 }, boonF), 19); stroke(f, U.gold); local ic = Icons.draw(b.icon, 22, U.gold, f); ic.AnchorPoint, ic.Position = V2(0.5, 0.5), UDim2.fromScale(0.5, 0.5) end end
end
me:GetAttributeChangedSignal("Boons"):Connect(boonIcons)
-- ล้มอยู่: บอกเวลาที่เหลือ
local downF = U.panel({ AnchorPoint = V2(0.5, 0), Position = UDim2.fromScale(0.5, 0.62), Size = OFF(420, 82), BackgroundTransparency = 0.15, Visible = false }, hroot); stroke(downF, U.red)
local downT = U.label({ Position = OFF(12, 8), Size = OFF(396, 32), TextXAlignment = CEN, FontFace = U.font, TextSize = 22, TextColor3 = U.red, Text = "" }, downF)
local downS = U.label({ Position = OFF(12, 42), Size = OFF(396, 28), TextXAlignment = CEN, TextSize = 16, Text = "" }, downF)
local veil = U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 1, ZIndex = 40 }, hroot)

---------------- ป้ายลอยในสนาม วงไฟ ----------------
local field = Instance.new("Folder"); field.Name = "WarMarks"; field.Parent = workspace
local marks, ringP, flames = {}, {}, 0
local function marker(i)
	if marks[i] then return marks[i] end
	local p = Instance.new("Part"); p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.Transparency, p.Size, p.Parent = true, false, false, false, 1, V3(1, 1, 1), field
	local b = U.new("BillboardGui", { Size = OFF(190, 62), StudsOffsetWorldSpace = V3(0, 14, 0), AlwaysOnTop = true, MaxDistance = 400 }, p)
	local a = U.float({ Size = UDim2.new(1, 0, 0, 24), TextXAlignment = CEN, FontFace = U.font, TextSize = 17, TextColor3 = U.gold, Text = "" }, b); local s = U.float({ Position = OFF(0, 23), Size = UDim2.new(1, 0, 0, 20), TextXAlignment = CEN, TextSize = 14, Text = "" }, b); local d = U.float({ Position = OFF(0, 42), Size = UDim2.new(1, 0, 0, 18), TextXAlignment = CEN, TextSize = 13, TextColor3 = U.dim, Text = "" }, b)
	marks[i] = { p = p, b = b, a = a, s = s, d = d }; return marks[i]
end
local function place(i, at, a, s, col) local m = marker(i); m.b.Enabled = at ~= nil; if not at then return end; local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart"); m.p.Position = at; m.a.Text, m.s.Text, m.a.TextColor3 = a, s, col or U.gold; m.d.Text = r and math.floor((r.Position - at).Magnitude * 0.28 + 0.5) .. " ม." or "" end
local function drawRing(on)
	local r, c = info and on and info.ring, info and info.ringAt
	if not r then for _, p in ipairs(ringP) do p.Transparency = 1 end; return end
	c = c - V3(0, 2.9, 0); for i = 1, 40 do
		local p = ringP[i]; if not p then p = Fx.part(V3(1, 1, 1), CFrame.new(), i % 2 == 0 and C(255, 120, 40) or C(255, 180, 70), 0.2); p.Parent = field; ringP[i] = p end
		local a = i / 40 * 6.2832; local h = 2.4 + math.sin(os.clock() * 6 + i * 2.1) * 1.1; p.Transparency = 0.25; p.Size = V3(r * 0.16, h, 0.7); p.CFrame = CFrame.new(c + V3(math.cos(a) * r, h / 2, math.sin(a) * r)) * CFrame.Angles(0, -a + math.pi / 2, 0)
	end
	flames = flames + 1; if flames % 5 == 0 then local a = math.random() * 6.28; Fx.burst(c + V3(math.cos(a) * r, 2, math.sin(a) * r), 4, C(255, 150, 60), { tex = "fire_main", speed = 5, size = 2.4, size2 = 0.4, life = 0.7, g = 10 }) end
end

---------------- หน้าสรุปผล ----------------
local rgui, rroot = U.gui("WarResult", 7); rgui.IgnoreGuiInset, rgui.Enabled = true, false
local rbox = U.panel({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(560, 400), BackgroundTransparency = 0.06, Active = true }, rroot); local rEdge = stroke(rbox, U.gold, 2)
local rTop = U.label({ Position = OFF(20, 18), Size = OFF(520, 46), TextXAlignment = CEN, FontFace = U.font, TextSize = 36, Text = "" }, rbox)
local rSub = U.label({ Position = OFF(20, 62), Size = OFF(520, 24), TextXAlignment = CEN, TextSize = 16, TextColor3 = U.dim, Text = "" }, rbox)
local rStars, rWhy = {}, {}
for i = 1, 3 do
	local h = U.new("Frame", { Position = OFF(20 + (i - 1) * 176, 98), Size = OFF(168, 116), BackgroundTransparency = 1 }, rbox); rStars[i] = h
	rWhy[i] = U.label({ Position = OFF(0, 70), Size = OFF(168, 42), TextXAlignment = CEN, TextYAlignment = Enum.TextYAlignment.Top, TextSize = 14, TextColor3 = U.dim, Text = "" }, h)
end
local rPay = U.label({ Position = OFF(20, 226), Size = OFF(520, 76), TextXAlignment = CEN, TextSize = 19, RichText = true, Text = "" }, rbox)
U.button({ AnchorPoint = V2(0.5, 0), Position = OFF(280, 322), Size = OFF(240, 54), Text = "กลับเมือง", TextSize = 21, BackgroundColor3 = U.gold, TextColor3 = U.ink }, rbox, function() rgui.Enabled = false; Request:FireServer("warQuit") end)
local function result(d)
	rTop.Text, rTop.TextColor3, rEdge.Color = d.won and "ชนะศึก" or "ศึกนี้ยังไม่สำเร็จ", d.won and U.gold or U.red, d.won and U.gold or U.red
	rSub.Text = d.name .. "  ·  " .. d.mode .. "  ·  " .. string.format("%d:%02d นาที", math.floor(d.time / 60), math.floor(d.time % 60))
	local got = { d.won, d.won and d.noLife, d.won and d.fast }; local why = { "ชนะศึก", "ไม่เสียชีวิตสำรอง", d.special }
	for i = 1, 3 do local o = rStars[i]:FindFirstChild("Star"); if o then o:Destroy() end; local ic = Icons.draw("star", 60, got[i] and U.gold or C(90, 100, 106), rStars[i], got[i] and 3 or 1.5); ic.Name, ic.AnchorPoint, ic.Position = "Star", V2(0.5, 0), UDim2.new(0.5, 0, 0, 2); rWhy[i].Text = why[i]; rWhy[i].TextColor3 = got[i] and U.text or U.dim end
	rPay.Text = (d.money and "+" .. d.money .. " " .. G.MONEY .. "   " or "") .. "+" .. d.xp .. " XP\n" .. '<font color="#FFCF5A">ตราศึก +' .. d.seal .. "</font>  (รวม " .. d.seals .. ")"
	task.delay(d.won and 2.6 or 1, function() if me:GetAttribute("WarGate") then rgui.Enabled = true end end)
end

---------------- อัปเดต ----------------
local function drawHud()
	local on = me:GetAttribute("WarGate") == true and info ~= nil and me:GetAttribute("HudPlay") == true
	hud.Visible, boonF.Visible = on, on
	if not on then for _, m in pairs(marks) do m.b.Enabled = false end; downF.Visible = false; drawRing(false); return end
	hName.Text, hTime.Text = info.name .. "  " .. info.mode, string.format("%d:%02d", math.floor(info.t / 60), info.t % 60); hLives.Text = "ชีวิตสำรองของทีม  " .. info.lives; hLives.TextColor3 = info.lives > 0 and U.text or U.red
	quit.Text = os.clock() < sure and "กดอีกครั้งเพื่อออก" or "ออกจากศึก"
	local early = info.stage == "flags" or info.stage == "start"
	for i = 1, 3 do
		local f, x = info.flags[i], X.flags[i]
		if early then hGoal[i].Text = (f.done and "เผาแล้ว  " or "") .. x.name .. (f.done and "" or f.left > 0 and "  คนเฝ้าเหลือ " .. f.left or "  กดค้างเพื่อเผา"); hGoal[i].TextColor3 = f.done and GREEN or f.left == 0 and U.gold or U.text; place(i, not f.done and f.at or nil, x.name, f.left > 0 and "คนเฝ้าเหลือ " .. f.left or "เผาได้แล้ว", f.left == 0 and FIRE)
		else place(i) end
	end
	place(4, info.stage == "yard" and info.door or nil, "ลานผาเสือดำ", "บุกเข้าไปเลย")
	if not early then
		local t = info.stage == "rest" and { "เผาธงครบแล้ว", info.wait > 0 and "รอเลือกพรอีก " .. info.wait .. " คน" or "เลือกพรศึก" } or info.stage == "yard" and { "บุกเข้าลานผาเสือดำ" } or info.stage == "boss" and { "โค่นเสือคำ  ช่วงที่ " .. info.phase .. "/3", info.phase == 2 and info.foes > 1 and "ลูกน้องเหลือ " .. info.foes - 1 or info.phase == 3 and "อยู่ในวงไฟไว้" or "" } or { info.stage == "win" and "ชนะแล้ว" or "จบศึก" }
		for i = 1, 3 do hGoal[i].Text = t[i] or ""; hGoal[i].TextColor3 = i == 1 and U.gold or U.text end
	end
	if not info.ring then drawRing(false) end
	local d = info.down[tostring(me.UserId)]; downF.Visible = d ~= nil
	if d then local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart"); local p = r and r:FindFirstChild("Help"); if p then p.Enabled = false end end -- ปุ่มช่วยมีไว้ให้เพื่อนกด
	if d then downT.Text = d > 0 and "ล้มอยู่  " .. d .. " วินาที" or "ล้มอยู่"; downS.Text = (not rows or #rows < 2) and "กำลังใช้ชีวิตสำรอง" or info.lives > 0 and "รอเพื่อนมาช่วย ครบเวลาจะใช้ชีวิตสำรอง" or "รอเพื่อนมาช่วย ชีวิตสำรองหมดแล้ว" end
end
Event.OnClientEvent:Connect(function(kind, a, b, c, d, e, f)
	if kind == "state" then state = a; draw() elseif kind == "party" then rows = a; draw() end
	if kind ~= "war" then return end
	if a == "open" then open()
	elseif a == "ask" then ask = { id = b, till = os.clock() + f, long = f }; askT.Text = c .. " ชวนเข้าศึก\n" .. d .. "  ·  " .. e; card.Visible = true
	elseif a == "wait" then waitTill = os.clock() + b; draw()
	elseif a == "boons" then boons(b, c)
	elseif a == "info" then info = b; drawHud()
	elseif a == "result" then result(b)
	elseif a == "off" then info = nil; boons(nil); rgui.Enabled = false; drawHud()
	elseif a == "look" then local r, cam = me.Character and me.Character:FindFirstChild("HumanoidRootPart"), workspace.CurrentCamera; if r then cam.CFrame = CFrame.lookAt(r.Position - b * 13 + V3(0, 7, 0), r.Position + b * 8) end
	elseif a == "veil" then veil.BackgroundTransparency = 0; task.delay(b, function() Tween:Create(veil, TweenInfo.new(0.5), { BackgroundTransparency = 1 }):Play() end) end
end)
me:GetAttributeChangedSignal("WarGate"):Connect(function() close(); waitTill = 0; drawHud() end)
task.spawn(function()
	while true do
		task.wait(0.1)
		if ask then askClock.Size = UDim2.fromScale(math.clamp((ask.till - os.clock()) / ask.long, 0, 1), 1); if os.clock() > ask.till then ask = nil; card.Visible = false end end
		if bgui.Enabled then bClock.Size = UDim2.fromScale(math.clamp((bTill - os.clock()) / bLong, 0, 1), 1) end
		if gui.Enabled then if waitTill > 0 and os.clock() > waitTill then waitTill = 0; draw() end; if not me:GetAttribute("Upgrading") then close() end end
	end
end)
-- แสงในช่องประตูหมุนช้า ๆ เมื่อเดินเข้าใกล้ และวงไฟของบอส
local base = {}
Run.RenderStepped:Connect(function()
	if info and info.ring then drawRing(hud.Visible) end
	local cam = workspace.CurrentCamera.CFrame.Position
	for _, m in ipairs(CS:GetTagged("WarPortal")) do
		for i, p in ipairs(m:GetChildren()) do
			if p.Name == "Ring" then base[p] = base[p] or p.CFrame; if (p.Position - cam).Magnitude < 160 then p.CFrame = base[p] * CFrame.Angles(0, 0, os.clock() * (i % 2 == 0 and 0.5 or -0.35)) end end
		end
	end
end)
