-- ปาร์ตี้ฝั่งผู้เล่น: แถบเพื่อนในทีมด้านซ้าย หน้าชวนเพื่อน (ปุ่ม P) และป้ายคำชวน   กติกาอยู่ใน src/server/Party.lua
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local UIS = game:GetService("UserInputService")
local me = Players.LocalPlayer
local U = require(script.Parent:WaitForChild("UI"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local V2, OFF, C = Vector2.new, UDim2.fromOffset, Color3.fromRGB
local MATE, MAX = C(120, 224, 140), 4
local CEN = Enum.TextXAlignment.Center
local rows, asks = nil, {} -- rows = คนในทีมจากเซิร์ฟเวอร์ (คนแรกคือหัวหน้า)

---------------- แถบเพื่อนในทีม ----------------
local hud, hroot = U.gui("PartyBars", 2); hud.IgnoreGuiInset = true
local bars = U.new("Frame", { Position = OFF(18, 74), Size = OFF(210, 220), BackgroundTransparency = 1 }, hroot)
U.new("UIListLayout", { Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder }, bars)
local bar = {}
for i = 1, MAX - 1 do
	local f = U.round(U.new("Frame", { Size = OFF(200, 40), BackgroundColor3 = U.bg, BackgroundTransparency = 0.45, LayoutOrder = i, Visible = false }, bars), 8)
	U.new("Frame", { Size = UDim2.new(0, 3, 1, -12), Position = OFF(5, 6), BackgroundColor3 = MATE }, f)
	local n = U.float({ Position = OFF(15, 3), Size = OFF(128, 20), FontFace = U.font, TextSize = 15, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = "" }, f)
	local s = U.float({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -10, 0, 3), Size = OFF(64, 20), TextXAlignment = Enum.TextXAlignment.Right, TextSize = 13, TextWrapped = false, TextColor3 = U.dim, Text = "" }, f)
	bar[i] = { f = f, name = n, side = s, hp = U.slim({ Position = OFF(15, 27), Size = OFF(175, 6) }, U.red, f) }
end
local function meters(p) local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart"); return p and r and math.floor((p - r.Position).Magnitude * 0.28 + 0.5) end
local function drawBars()
	local i, dots = 0, {}
	for k, m in ipairs(rows or {}) do
		if m.id ~= me.UserId and i < #bar then
			i = i + 1; local b = bar[i]; local d = meters(m.pos); b.f.Visible = true
			b.name.Text = (k == 1 and "★ " or "") .. m.name; b.side.Text = m.hp <= 0 and "ล้มอยู่" or d and d > 12 and d .. " ม." or "Lv " .. m.level; b.side.TextColor3 = m.hp <= 0 and U.red or U.dim
			b.hp.Size = UDim2.fromScale(math.clamp(m.hp / math.max(m.max, 1), 0, 1), 1)
			if m.pos then table.insert(dots, math.floor(m.pos.X) .. "," .. math.floor(m.pos.Z)) end
		end
	end
	for k = i + 1, #bar do bar[k].f.Visible = false end
	me:SetAttribute("Mates", #dots > 0 and table.concat(dots, ";") or nil) -- จุดเพื่อนบนแผนที่ (HUD วาด)
end

---------------- หน้าชวนเพื่อน ----------------
local gui, root = U.gui("Party", 6); gui.IgnoreGuiInset, gui.Enabled = true, false
local back = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 0.45, Text = "", AutoButtonColor = false, Active = true }, root)
local box = U.panel({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(760, 470), BackgroundTransparency = 0.05, Active = true }, back); U.new("UIStroke", { Color = U.gold, Thickness = 1.5 }, box)
U.label({ Position = OFF(26, 12), Size = OFF(300, 38), FontFace = U.font, TextSize = 28, TextColor3 = U.gold, Text = "ปาร์ตี้" }, box)
local function close() gui.Enabled = false; if me:GetAttribute("Upgrading") == "party" then me:SetAttribute("Upgrading", nil) end end
U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 12), Size = OFF(46, 38), Text = "X" }, box, close)
local function column(x, title)
	U.label({ Position = OFF(x, 58), Size = OFF(340, 24), FontFace = U.font, TextSize = 17, Text = title }, box)
	local s = U.new("ScrollingFrame", { Position = OFF(x, 88), Size = OFF(344, 290), BackgroundTransparency = 1, ScrollBarThickness = 5, ScrollBarImageColor3 = U.dim, AutomaticCanvasSize = Enum.AutomaticSize.Y, CanvasSize = UDim2.new() }, box)
	U.new("UIListLayout", { Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder }, s); return s
end
local mine, others = column(26, "ทีมของเรา"), column(390, "คนในเซิร์ฟเวอร์นี้")
local foot = U.label({ Position = OFF(26, 392), Size = OFF(500, 62), TextSize = 15, TextColor3 = U.dim, TextYAlignment = Enum.TextYAlignment.Center, Text = "อยู่ใกล้กันตอนปราบศัตรู ทุกคนได้ผลงานเควส\nคนที่ไม่ได้ตีได้เงินและประสบการณ์ 60%" }, box)
local leave = U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -26, 0, 402), Size = OFF(170, 44), Text = "ออกจากปาร์ตี้", BackgroundColor3 = C(120, 40, 34) }, box, function() Request:FireServer("partyLeave") end)
local sent = {}
local function row(parent, o, name, sub, btn, fn, live, duel)
	local f = U.round(U.new("Frame", { Size = OFF(334, 48), BackgroundColor3 = U.bg2, BackgroundTransparency = 0.25, LayoutOrder = o }, parent), 10)
	U.label({ Position = OFF(14, 4), Size = OFF(duel and 142 or 206, 22), FontFace = U.font, TextSize = 16, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, Text = name }, f)
	U.label({ Position = OFF(14, 25), Size = OFF(duel and 142 or 206, 18), TextSize = 13, TextColor3 = U.dim, TextWrapped = false, Text = sub }, f)
	if duel then U.button({ AnchorPoint = V2(1, 0.5), Position = UDim2.new(1, -108, 0.5, 0), Size = OFF(66, 34), TextSize = 15, Text = "ดวล", BackgroundColor3 = C(150, 46, 36) }, f, duel) end
	if btn then local b = U.button({ AnchorPoint = V2(1, 0.5), Position = UDim2.new(1, -10, 0.5, 0), Size = OFF(92, 34), TextSize = 15, Text = btn, Active = live ~= false, AutoButtonColor = live ~= false, BackgroundColor3 = live ~= false and U.gold or U.bg, TextColor3 = live ~= false and U.ink or U.dim }, f, live ~= false and fn or nil); return b end
end
local shown
local function level(p) local ls = p:FindFirstChild("leaderstats"); local v = ls and ls:FindFirstChild("เลเวล"); return v and v.Value or 1 end
local function draw()
	if not gui.Enabled then return end
	local lead = not rows or rows[1].id == me.UserId; local team = {}; for _, m in ipairs(rows or {}) do team[m.id] = true end
	-- วาดใหม่เฉพาะตอนข้อมูลเปลี่ยน ปุ่มจะได้ไม่หายใต้นิ้ว
	local key = { tostring(lead) }; for _, m in ipairs(rows or {}) do table.insert(key, m.id .. ":" .. m.level) end
	for _, p in ipairs(Players:GetPlayers()) do table.insert(key, p.UserId .. "=" .. level(p) .. tostring(p:GetAttribute("Party")) .. tostring((sent[p.UserId] or 0) > os.clock())) end
	key = table.concat(key, "|"); if key == shown then return end; shown = key
	for _, s in ipairs({ mine, others }) do for _, c in ipairs(s:GetChildren()) do if c:IsA("GuiObject") then c:Destroy() end end end
	for i, m in ipairs(rows or { { id = me.UserId, name = me.DisplayName, level = level(me) } }) do
		row(mine, i, m.name .. (m.id == me.UserId and " (เรา)" or ""), "เลเวล " .. m.level .. (rows and i == 1 and "  ·  หัวหน้า" or ""), rows and lead and m.id ~= me.UserId and "เอาออก" or nil, function() Request:FireServer("partyKick", m.id) end)
	end
	local n, full = 0, rows and #rows >= MAX
	for _, p in ipairs(Players:GetPlayers()) do
		if p ~= me and not team[p.UserId] then
			n = n + 1; local busy, wait = p:GetAttribute("Party") ~= nil, (sent[p.UserId] or 0) > os.clock(); local ok = lead and not busy and not wait and not full
			row(others, n, p.DisplayName, "เลเวล " .. level(p) .. (busy and "  ·  มีปาร์ตี้แล้ว" or ""), wait and "ชวนแล้ว" or "ชวน", function() sent[p.UserId] = os.clock() + 30; Request:FireServer("partyInvite", p.UserId); draw() end, ok, function() Request:FireServer("duelAsk", p.UserId) end)
		end
	end
	if n == 0 then U.label({ Size = OFF(330, 60), TextSize = 16, TextColor3 = U.dim, TextXAlignment = CEN, Text = "ตอนนี้ยังไม่มีคนอื่นให้ชวน" }, others) end
	leave.Visible = rows ~= nil
end
me:GetAttributeChangedSignal("OpenParty"):Connect(function()
	if gui.Enabled then close() elseif not me:GetAttribute("Upgrading") and me:GetAttribute("HudPlay") then gui.Enabled = true; shown = nil; me:SetAttribute("Upgrading", "party"); draw() end
end)

---------------- ป้ายคำชวน ----------------
local agui, aroot = U.gui("PartyAsk", 7); agui.IgnoreGuiInset = true
local card = U.panel({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0, 74), Size = OFF(430, 104), BackgroundTransparency = 0.08, Visible = false, Active = true }, aroot); U.new("UIStroke", { Color = MATE, Thickness = 1.5 }, card)
local askText = U.label({ Position = OFF(16, 8), Size = OFF(398, 30), TextXAlignment = CEN, FontFace = U.font, TextSize = 18, TextTruncate = Enum.TextTruncate.AtEnd, TextWrapped = false, Text = "" }, card)
local clock, all = U.slim({ Position = OFF(16, 94), Size = OFF(398, 3) }, MATE, card)
local function reply(yes) local a = table.remove(asks, 1); if a then Request:FireServer(a.duel and "duelAnswer" or "partyAnswer", a.id, yes) end end
local yesB = U.button({ Position = OFF(16, 44), Size = OFF(194, 42), Text = U.touch and "เข้าปาร์ตี้" or "เข้าปาร์ตี้  (Y)", BackgroundColor3 = MATE, TextColor3 = U.ink }, card, function() reply(true) end)
local noB = U.button({ Position = OFF(220, 44), Size = OFF(194, 42), Text = U.touch and "ไม่เข้า" or "ไม่เข้า  (O)" }, card, function() reply(false) end)
UIS.InputBegan:Connect(function(i, used) if used or not card.Visible then return end; if i.KeyCode == Enum.KeyCode.Y then reply(true) elseif i.KeyCode == Enum.KeyCode.O then reply(false) end end)

Event.OnClientEvent:Connect(function(kind, a, b, c)
	if kind == "party" then rows = a; drawBars(); draw()
	elseif kind == "partyAsk" or kind == "duelAsk" then local duel = kind == "duelAsk"; for i, x in ipairs(asks) do if x.id == a and x.duel == duel then table.remove(asks, i); break end end; table.insert(asks, { duel = duel, id = a, name = b, till = os.clock() + c, long = c }) end
end)
task.spawn(function()
	while true do
		task.wait(0.1)
		while asks[1] and os.clock() > asks[1].till do table.remove(asks, 1) end
		local a = asks[1]; card.Visible = a ~= nil and not me:GetAttribute("Dressing"); bars.Visible = me:GetAttribute("HudPlay") == true
		if a then askText.Text = a.name .. (a.duel and " ท้าดวลตัวต่อตัว" or " ชวนเข้าปาร์ตี้"); local y, o = a.duel and "รับคำท้า" or "เข้าปาร์ตี้", a.duel and "ไม่รับ" or "ไม่เข้า"; yesB.Text, noB.Text = U.touch and y or y .. "  (Y)", U.touch and o or o .. "  (O)"; clock.Size = UDim2.fromScale(math.clamp((a.till - os.clock()) / a.long, 0, 1), 1) end
		if gui.Enabled then draw(); if not me:GetAttribute("Upgrading") then close() end end
	end
end)
