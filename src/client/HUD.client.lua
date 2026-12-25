-- หน้าจอหลัก: เลือด เลเวล เควส กระเป๋า ตีอาวุธ บทสนทนา ปุ่มสกิล มินิแมพ
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local CS = game:GetService("CollectionService")
local UIS = game:GetService("UserInputService")
local Lighting = game:GetService("Lighting")
local Tween = game:GetService("TweenService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local U = require(script.Parent:WaitForChild("UI"))
local V = require(script.Parent:WaitForChild("MapView"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me = Players.LocalPlayer
local gui, root = U.gui("HUD", 1)
local touch = UIS.TouchEnabled and not UIS.MouseEnabled
local state

-- แถบสถานะ
local stat = U.panel({ Position = UDim2.fromOffset(12, 8), Size = UDim2.fromOffset(270, 104) }, root)
local nameL = U.label({ Position = UDim2.fromOffset(12, 6), Size = UDim2.new(1, -24, 0, 24), FontFace = U.font, TextSize = 18, TextColor3 = U.gold, Text = me.DisplayName, TextTruncate = Enum.TextTruncate.AtEnd, TextWrapped = false }, stat)
local function bar(y, h, color)
	local b = U.round(U.new("Frame", { Position = UDim2.fromOffset(12, y), Size = UDim2.new(1, -24, 0, h), BackgroundColor3 = Color3.fromRGB(18, 10, 8) }, stat), 5)
	local fill = U.round(U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = color }, b), 5)
	local t = U.label({ Size = UDim2.fromScale(1, 1), TextXAlignment = Enum.TextXAlignment.Center, TextSize = h - 3, FontFace = U.font, Text = "", ZIndex = 3 }, b)
	return fill, t
end
local hpFill, hpText = bar(34, 18, U.red)
local xpFill, xpText = bar(56, 14, Color3.fromRGB(196, 146, 52))
local moneyL = U.label({ Position = UDim2.fromOffset(12, 74), Size = UDim2.new(1, -24, 0, 22), TextSize = 15, Text = "" }, stat)

-- ข้อความแจ้งเตือน
local toasts = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 10), Size = UDim2.fromOffset(460, 200), BackgroundTransparency = 1 }, root)
U.new("UIListLayout", { Padding = UDim.new(0, 5), HorizontalAlignment = Enum.HorizontalAlignment.Center, SortOrder = Enum.SortOrder.LayoutOrder }, toasts)
local tn = 0
local function toast(text, tone)
	tn = tn + 1
	local f = U.label({ AutomaticSize = Enum.AutomaticSize.XY, BackgroundTransparency = 0.15, BackgroundColor3 = U.bg, Text = text, TextSize = 17, FontFace = U.font, LayoutOrder = tn, TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = tone == "good" and Color3.fromRGB(190, 230, 140) or tone == "bad" and Color3.fromRGB(255, 160, 130) or U.text }, toasts)
	U.round(f, 8); U.new("UIPadding", { PaddingLeft = UDim.new(0, 14), PaddingRight = UDim.new(0, 14), PaddingTop = UDim.new(0, 5), PaddingBottom = UDim.new(0, 5) }, f)
	U.new("UISizeConstraint", { MaxSize = Vector2.new(450, 90) }, f)
	local n = 0
	for _, c in ipairs(toasts:GetChildren()) do if c:IsA("TextLabel") then n = n + 1 end end
	if n > 4 then for _, c in ipairs(toasts:GetChildren()) do if c:IsA("TextLabel") then c:Destroy(); break end end end
	task.delay(3.4, function() if f.Parent then Tween:Create(f, TweenInfo.new(0.4), { TextTransparency = 1, BackgroundTransparency = 1 }):Play(); task.wait(0.4); f:Destroy() end end)
end

-- มินิแมพ
local MS, K = 178, 0.16
local mini = U.panel({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -12, 0, 8), Size = UDim2.fromOffset(MS, MS), ClipsDescendants = true, BackgroundTransparency = 0 }, root)
local mapF = V.build(mini, K)
local arrow = U.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(20, 20), BackgroundTransparency = 1, ZIndex = 20 }, mini)
local arrowText = U.new("TextLabel", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, Text = "▲", TextSize = 20, TextColor3 = Color3.fromRGB(255, 70, 50), TextStrokeTransparency = 0, FontFace = U.font, ZIndex = 20 }, arrow)
local clock = U.label({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -12, 0, 190), Size = UDim2.fromOffset(MS, 22), TextXAlignment = Enum.TextXAlignment.Center, FontFace = U.font, TextSize = 15, TextStrokeTransparency = 0.4, Text = "" }, root)
local dots = {}
local function dot(parent, x, z, k, color, size, text)
	local px, py = V.pos(x, z, k)
	local d = U.round(U.new("TextLabel", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(px, py), Size = UDim2.fromOffset(size, size), BackgroundColor3 = color, Text = text or "", TextSize = size, FontFace = U.font, TextColor3 = U.bg, ZIndex = 10 }, parent), size)
	return d
end
for _, n in ipairs(V.data.npcs) do dots[n[1]] = dot(mapF, n[4], n[6], K, U.gold, 13) end

-- แผนที่ใหญ่
local big = U.panel({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(452, 610), Visible = false, ZIndex = 5, BackgroundTransparency = 0 }, root)
local BK = 0.118
local bigArrow
local function openMap()
	big.Visible = not big.Visible
	if big.Visible and not bigArrow then
		local f = V.build(big, BK); f.Position = UDim2.fromOffset(14, 18)
		for _, l in ipairs(V.data.labels) do
			local x, y = V.pos(l[2], l[3], BK)
			U.label({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(x, y), Size = UDim2.fromOffset(120, 16), Text = l[1], TextSize = 13, FontFace = U.font, TextXAlignment = Enum.TextXAlignment.Center, TextStrokeTransparency = 0.15, TextStrokeColor3 = U.bg, ZIndex = 12 }, f)
		end
		bigArrow = U.new("TextLabel", { AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(20, 20), BackgroundTransparency = 1, Text = "▲", TextSize = 20, TextColor3 = Color3.fromRGB(255, 60, 40), TextStrokeTransparency = 0, FontFace = U.font, ZIndex = 14 }, f)
	end
end
U.button({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -6, 0, 6), Size = UDim2.fromOffset(36, 32), Text = "X", ZIndex = 20 }, big, openMap)
local tap = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, Text = "", ZIndex = 25 }, mini)
tap.Activated:Connect(openMap)

-- รายการเควส
local track = U.new("Frame", { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -12, 0, 218), Size = UDim2.fromOffset(230, 230), BackgroundTransparency = 1 }, root)
U.new("UIListLayout", { Padding = UDim.new(0, 4), HorizontalAlignment = Enum.HorizontalAlignment.Right, SortOrder = Enum.SortOrder.Name }, track)
local npcName = {}
for _, n in ipairs(V.data.npcs) do npcName[n[1]] = n[2] end
local function questLine(q)
	if q.kind == "talk" then return "ไปหา" .. npcName[q.target] end
	if q.kind == "collect" then
		local t, all = {}, true
		for id, n in pairs(q.items) do local have = state.items[id] or 0; if have < n then all = false end; table.insert(t, G.items[id].name .. " " .. math.min(have, n) .. "/" .. n) end
		return all and "ครบแล้ว กลับไปหา" .. npcName[q.npc] or table.concat(t, ", ")
	end
	local have = state.active[q.id]
	if have >= q.count then return "ครบแล้ว กลับไปหา" .. npcName[q.npc] end
	local what = q.kind == "kill" and "ปราบ" .. (q.target == "ghost" and "ผี" or G.enemies[q.target].name) or q.kind == "cannon" and "ยิงแพเป้า" or "ขี่" .. G.mounts[q.target].name
	return what .. " " .. have .. "/" .. q.count
end
local function drawQuests()
	for _, c in ipairs(track:GetChildren()) do if c:IsA("Frame") then c:Destroy() end end
	local shown = 0
	for i, q in ipairs(G.quests) do
		if state.active[q.id] and shown < 4 then
			shown = shown + 1
			local f = U.panel({ Name = string.format("%02d", i), Size = UDim2.fromOffset(222, 48), BackgroundTransparency = 0.3 }, track)
			U.label({ Position = UDim2.fromOffset(10, 3), Size = UDim2.new(1, -16, 0, 20), Text = q.title, FontFace = U.font, TextSize = 15, TextColor3 = U.gold, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd }, f)
			U.label({ Position = UDim2.fromOffset(10, 23), Size = UDim2.new(1, -16, 0, 20), Text = questLine(q), TextSize = 14, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd }, f)
		end
	end
end

-- หน้าต่างกลางจอ (กระเป๋า / ตีอาวุธ)
local win = U.panel({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.47), Size = UDim2.fromOffset(470, 430), Visible = false, ZIndex = 6, BackgroundTransparency = 0.04 }, root)
local winTitle = U.label({ Position = UDim2.fromOffset(18, 10), Size = UDim2.new(1, -80, 0, 30), FontFace = U.font, TextSize = 22, TextColor3 = U.gold, Text = "" }, win)
local list = U.new("ScrollingFrame", { Position = UDim2.fromOffset(14, 48), Size = UDim2.new(1, -28, 1, -62), BackgroundTransparency = 1, ScrollBarThickness = 6, ScrollBarImageColor3 = U.gold, CanvasSize = UDim2.new(), AutomaticCanvasSize = Enum.AutomaticSize.Y }, win)
U.new("UIListLayout", { Padding = UDim.new(0, 6), SortOrder = Enum.SortOrder.LayoutOrder }, list)
local mode, winAt
local function row(order, title, sub, color, btn, fn)
	local f = U.round(U.new("Frame", { Size = UDim2.new(1, -10, 0, 52), BackgroundColor3 = U.bg2, LayoutOrder = order }, list), 8)
	U.round(U.new("Frame", { Position = UDim2.fromOffset(10, 12), Size = UDim2.fromOffset(28, 28), BackgroundColor3 = color or U.gold }, f), 6)
	U.label({ Position = UDim2.fromOffset(50, 4), Size = UDim2.new(1, -150, 0, 24), Text = title, FontFace = U.font, TextSize = 17 }, f)
	U.label({ Position = UDim2.fromOffset(50, 27), Size = UDim2.new(1, -150, 0, 20), Text = sub or "", TextSize = 14, TextColor3 = U.dim }, f)
	if btn then U.button({ AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -8, 0.5, 0), Size = UDim2.fromOffset(86, 38), Text = btn, BackgroundColor3 = fn and Color3.fromRGB(150, 60, 34) or U.bg, TextSize = 16 }, f, fn) end
end
local function drawWin()
	if not (win.Visible and state) then return end
	for _, c in ipairs(list:GetChildren()) do if c:IsA("Frame") then c:Destroy() end end
	if mode == "forge" then
		winTitle.Text = "ตีอาวุธ"
		for i, id in ipairs(G.weaponOrder) do
			local w, cost, ok = G.weapons[id], {}, true
			for _, item in ipairs(G.itemOrder) do local n = w.cost[item]; if n then local have = state.items[item] or 0; if have < n then ok = false end; table.insert(cost, G.items[item].name .. " " .. have .. "/" .. n) end end
			local own = state.weapons[id]
			row(i, w.name .. "  แรง " .. w.damage, table.concat(cost, "  "), w.color, own and "มีแล้ว" or ok and "ตี" or "แร่ไม่พอ", (not own and ok) and function() Request:FireServer("craft", id) end or nil)
		end
	else
		winTitle.Text = "กระเป๋า"
		row(0, "วิชาอาคม: " .. (state.path and G.pathNames[state.path] or "ยังไม่ได้เรียน"), "แต้มบุญ " .. state.merit .. "   แต้มกรรม " .. state.karma, state.path == "white" and Color3.fromRGB(255, 240, 190) or state.path == "dark" and Color3.fromRGB(110, 60, 150) or U.dim)
		for i, id in ipairs(G.itemOrder) do row(i, G.items[id].name, "มี " .. (state.items[id] or 0) .. " ชิ้น", G.items[id].color) end
	end
end
local function open(m) if win.Visible and mode == m then win.Visible = false else
	mode = m; win.Visible = true; drawWin()
	local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart"); winAt = r and r.Position
end end
U.button({ AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -8, 0, 8), Size = UDim2.fromOffset(38, 34), Text = "X" }, win, function() win.Visible = false end)

-- ปุ่มเมนูซ้าย
local menu = U.new("Frame", { Position = UDim2.fromOffset(12, 122), Size = UDim2.fromOffset(92, 170), BackgroundTransparency = 1 }, root)
U.new("UIListLayout", { Padding = UDim.new(0, 6) }, menu)
local function mbtn(text, fn) return U.button({ Size = UDim2.fromOffset(92, 40), Text = text, BackgroundTransparency = 0.15 }, menu, fn) end
mbtn(touch and "กระเป๋า" or "กระเป๋า [B]", function() open("bag") end)
mbtn(touch and "แผนที่" or "แผนที่ [M]", openMap)
local horseBtn = mbtn(touch and "เรียกม้า" or "เรียกม้า [H]", function() Request:FireServer("horse") end)

-- ปุ่มสกิลอาคม
local skills = U.new("Frame", { AnchorPoint = Vector2.new(1, 1), Position = touch and UDim2.new(1, -16, 1, -190) or UDim2.new(1, -16, 1, -16), Size = UDim2.fromOffset(268, 62), BackgroundTransparency = 1 }, root)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, 6), HorizontalAlignment = Enum.HorizontalAlignment.Right, SortOrder = Enum.SortOrder.LayoutOrder }, skills)
local KEYS, sbtn = { "Z", "X", "C", "V" }, {}
for i, k in ipairs(KEYS) do sbtn[i] = U.button({ Size = UDim2.fromOffset(60, 60), Text = touch and tostring(i) or k, TextSize = 20, LayoutOrder = i, BackgroundTransparency = 0.2 }, skills, function() Request:FireServer("skill", i) end) end

-- บทสนทนา
local dlg = U.panel({ AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -84), Size = UDim2.fromOffset(600, 196), Visible = false, ZIndex = 8, BackgroundTransparency = 0.05 }, root)
local dName = U.label({ Position = UDim2.fromOffset(20, 10), Size = UDim2.new(1, -40, 0, 26), FontFace = U.font, TextSize = 20, TextColor3 = U.gold, RichText = true, Text = "" }, dlg)
local dText = U.label({ Position = UDim2.fromOffset(20, 38), Size = UDim2.new(1, -40, 1, -96), TextSize = 17, TextYAlignment = Enum.TextYAlignment.Top, Text = "" }, dlg)
local dOpts = U.new("Frame", { AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -16, 1, -12), Size = UDim2.new(1, -32, 0, 40), BackgroundTransparency = 1 }, dlg)
U.new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Right, Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder }, dOpts)
local dNpc
local function dialog(d)
	dNpc = d.npc
	dName.Text = d.name .. '  <font size="15" color="#C4AE92">' .. d.title .. "</font>"
	dText.Text = d.text
	for _, c in ipairs(dOpts:GetChildren()) do if c:IsA("TextButton") then c:Destroy() end end
	local opts = #d.options > 0 and d.options or { { id = "close", label = "ตกลง" } }
	for i, o in ipairs(opts) do
		U.button({ Size = UDim2.fromOffset(150, 40), Text = o.label, LayoutOrder = -i, BackgroundColor3 = i == 1 and Color3.fromRGB(150, 60, 34) or U.bg2 }, dOpts, function()
			dlg.Visible = false
			if o.id ~= "close" then Request:FireServer("dialog", d.npc, o.id) end
		end)
	end
	dlg.Visible = true
end

-- ป้ายชื่อ NPC และเครื่องหมายเควส
local tags = {}
local function npcTag(npc)
	if tags[npc] then return end
	local bb = U.new("BillboardGui", { Size = UDim2.fromOffset(220, 74), StudsOffsetWorldSpace = Vector3.new(0, 5.2, 0), MaxDistance = 110, AlwaysOnTop = false, Adornee = npc:WaitForChild("Torso", 10) }, gui)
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
	nameL.Text = me.DisplayName .. "  เลเวล " .. s.level
	xpFill.Size = UDim2.fromScale(math.clamp(s.xp / s.need, 0, 1), 1); xpText.Text = "XP " .. s.xp .. "/" .. s.need
	moneyL.Text = G.MONEY .. " " .. s.money .. "     " .. (s.path and "ศิษย์" .. G.pathNames[s.path] or "ชาวบ้าน")
	for _, b in ipairs(sbtn) do b.TextTransparency = s.path and 0 or 0.55 end
	drawQuests(); drawMarks(); drawWin()
end
Event.OnClientEvent:Connect(function(kind, a, b)
	if kind == "state" then setState(a) elseif kind == "notify" then toast(a, b) elseif kind == "dialog" then win.Visible = false; dialog(a) elseif kind == "forge" then mode = nil; dlg.Visible = false; open("forge")
	elseif kind == "hit" then hitText(a, b) elseif kind == "mined" then hitText(a + Vector3.new(0, 3, 0), "ขุด!", b)
	elseif kind == "mount" then horseBtn.Text = a and (touch and "ลง" or "ลง [H]") or (touch and "เรียกม้า" or "เรียกม้า [H]")
	elseif kind == "cannon" then stat.Visible = a == nil; menu.Visible = a == nil; skills.Visible = a == nil end
end)
Request:FireServer("ready")

UIS.InputBegan:Connect(function(i, busy)
	if busy then return end
	local k = i.KeyCode
	if k == Enum.KeyCode.M then openMap() elseif k == Enum.KeyCode.B then open("bag") elseif k == Enum.KeyCode.H then Request:FireServer("horse") end
	for n, name in ipairs(KEYS) do if k == Enum.KeyCode[name] then Request:FireServer("skill", n) end end
end)
-- โจมตี: คลิกหรือแตะจอขณะถืออาวุธ
local function onChar(char)
	local function hook(t)
		if not t:IsA("Tool") or t:GetAttribute("Hooked") then return end
		t:SetAttribute("Hooked", true)
		t.Activated:Connect(function()
			Request:FireServer("attack")
			local v = Instance.new("StringValue"); v.Name, v.Value, v.Parent = "toolanim", "Slash", t
			local s = Instance.new("Sound"); s.SoundId, s.Volume, s.Parent = "rbxasset://sounds/swordslash.wav", 0.35, t; s:Play()
			task.delay(1, function() s:Destroy() end)
		end)
	end
	char.ChildAdded:Connect(hook)
	for _, c in ipairs(char:GetChildren()) do hook(c) end
end
if me.Character then onChar(me.Character) end
me.CharacterAdded:Connect(onChar)

while true do
	task.wait(0.08)
	local char = me.Character
	local r, hum = char and char:FindFirstChild("HumanoidRootPart"), char and char:FindFirstChildOfClass("Humanoid")
	if r and hum then
		local x, y = V.pos(r.Position.X, r.Position.Z, K)
		mapF.Position = UDim2.fromOffset(MS / 2 - x, MS / 2 - y)
		local l = r.CFrame.LookVector
		arrow.Rotation = math.deg(math.atan2(l.X, -l.Z))
		if bigArrow and big.Visible then local bx, by = V.pos(r.Position.X, r.Position.Z, BK); bigArrow.Position = UDim2.fromOffset(bx, by); bigArrow.Rotation = arrow.Rotation end
		hpFill.Size = UDim2.fromScale(math.clamp(hum.Health / hum.MaxHealth, 0, 1), 1); hpText.Text = math.ceil(hum.Health) .. " / " .. math.floor(hum.MaxHealth)
		-- เดินออกห่างแล้วปิดหน้าต่างให้เอง
		if dlg.Visible then
			local near = false
			for _, t in pairs(tags) do if t.id == dNpc and t.bb.Adornee and (t.bb.Adornee.Position - r.Position).Magnitude < 28 then near = true end end
			if not near then dlg.Visible = false end
		end
		if win.Visible and mode == "forge" and winAt and (winAt - r.Position).Magnitude > 24 then win.Visible = false end
	end
	local t = Lighting.ClockTime
	clock.Text = string.format("%s  %02d:%02d น.", G.isNight(t) and "กลางคืน" or "กลางวัน", math.floor(t), math.floor(t % 1 * 60))
end
