-- หน้าตีบวกอาวุธ: เปิดจากหน้า "ตีอาวุธ" หรือกระเป๋า  (เรทและราคาอยู่ใน shared/Upgrade.lua เซิร์ฟเวอร์เป็นคนตัดสินผล)
local RS = game:GetService("ReplicatedStorage")
local CS = game:GetService("CollectionService")
local Run = game:GetService("RunService")
local Tween = game:GetService("TweenService")
local UIS = game:GetService("UserInputService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local N = require(RS.Shared:WaitForChild("Upgrade"))
local U = require(script.Parent:WaitForChild("UI"))
local Thumbs = require(script.Parent:WaitForChild("Thumbs"))
local Icons = require(script.Parent:WaitForChild("Icons"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me = game:GetService("Players").LocalPlayer
local V2, OFF, WHITE = Vector2.new, UDim2.fromOffset, Color3.new(1, 1, 1)
local CENTER, RIGHT, GOOD, BAD = Enum.TextXAlignment.Center, Enum.TextXAlignment.Right, Color3.fromRGB(110, 214, 120), Color3.fromRGB(255, 140, 120)
local gui, root = U.gui("Upgrade", 6)
gui.IgnoreGuiInset, gui.Enabled = true, false
local back = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 0.45, Text = "", AutoButtonColor = false, Active = true }, root)
local box = U.panel({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(994, 560), BackgroundTransparency = 0.05, Active = true }, back)
U.new("UIStroke", { Color = U.gold, Thickness = 1.5 }, box)
local function text(x, y, w, h, size, o) o = o or {}; o.Position, o.Size, o.TextSize, o.TextWrapped = OFF(x, y), OFF(w, h), size, false; o.Text = o.Text or ""; return U.label(o, box) end
text(28, 14, 400, 36, 28, { FontFace = U.font, TextColor3 = U.gold, Text = "ตีบวกอาวุธ" })
local noteL = text(430, 18, 470, 28, 16, { TextXAlignment = RIGHT, TextColor3 = U.dim })

local state, id, busy, shownKey, close
-- รูปก่อนและหลัง
local function card(x)
	local f = U.round(U.new("CanvasGroup", { Position = OFF(x, 64), Size = OFF(231, 280), BackgroundColor3 = WHITE }, box), 10)
	local wall = U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = WHITE }, f) -- ไล่สีเฉพาะพื้นหลัง ไม่ย้อมตัวหนังสือ
	U.new("UIGradient", { Rotation = 90, Color = ColorSequence.new(Color3.fromRGB(150, 144, 166), Color3.fromRGB(120, 104, 108)) }, wall)
	local pic = U.new("Frame", { Size = OFF(231, 238), BackgroundTransparency = 1 }, f)
	local bar = U.new("Frame", { AnchorPoint = V2(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 42), BackgroundColor3 = U.bg, BackgroundTransparency = 0.1, ZIndex = 3 }, f)
	local name = U.label({ Size = UDim2.fromScale(1, 1), TextXAlignment = CENTER, FontFace = U.font, TextSize = 19, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, ZIndex = 4, Text = "" }, bar)
	return { f = f, pic = pic, name = name }
end
local A, B = card(28), card(350)
local arrow = U.new("Frame", { Position = OFF(272, 172), Size = OFF(66, 60), BackgroundTransparency = 1 }, box)
U.new("Frame", { Position = OFF(4, 20), Size = OFF(32, 20), BackgroundColor3 = U.gold }, arrow)
do local clip = U.new("Frame", { Position = OFF(34, 0), Size = OFF(32, 60), BackgroundTransparency = 1, ClipsDescendants = true }, arrow); U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = OFF(0, 30), Size = OFF(40, 40), Rotation = 45, BackgroundColor3 = U.gold }, clip) end
text(28, 354, 70, 30, 17, { TextColor3 = U.dim, Text = "แรงตี" })
local dmgL = text(98, 354, 190, 30, 21, { FontFace = U.font, RichText = true })
text(350, 354, 60, 30, 17, { TextColor3 = U.dim, Text = "ผลใหม่" })
local lookL = text(412, 354, 190, 30, 17, { FontFace = U.font })

-- แถบจังหวะ
local beat = U.round(U.new("Frame", { Position = OFF(28, 396), Size = OFF(553, 138), BackgroundColor3 = U.bg2 }, box), 10)
local beatL = U.label({ Position = OFF(16, 8), Size = OFF(520, 26), FontFace = U.font, TextSize = 17, TextWrapped = false, RichText = true, Text = "" }, beat)
local lane = U.round(U.new("Frame", { Position = OFF(16, 48), Size = OFF(521, 32), BackgroundColor3 = Color3.fromRGB(18, 25, 29) }, beat), 16)
U.new("Frame", { AnchorPoint = V2(0.5, 0), Position = UDim2.fromScale(0.5, 0), Size = UDim2.fromScale(N.EDGE * 2, 1), BackgroundColor3 = Color3.fromRGB(226, 160, 66) }, lane)
U.new("Frame", { AnchorPoint = V2(0.5, 0), Position = UDim2.fromScale(0.5, 0), Size = UDim2.fromScale(N.ZONE * 2, 1), BackgroundColor3 = Color3.fromRGB(255, 232, 140) }, lane)
local needle = U.round(U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(7, 48), BackgroundColor3 = WHITE, ZIndex = 3 }, lane), 3)
local resultL = U.label({ Position = OFF(16, 96), Size = OFF(521, 34), TextXAlignment = CENTER, FontFace = U.font, TextSize = 19, TextWrapped = false, Text = "" }, beat)

-- ของที่ใช้
local X, W = 614, 352
local needL = text(X, 60, W, 28, 18, { FontFace = U.font, TextColor3 = U.gold, Text = "ของที่ใช้" })
local rows = {}
for i = 1, 6 do
	local f = U.round(U.new("Frame", { Position = OFF(X, 92 + (i - 1) * 42), Size = OFF(W, 38), BackgroundColor3 = U.bg2 }, box), 9)
	local pic = U.new("Frame", { Position = OFF(6, 1), Size = OFF(36, 36), BackgroundTransparency = 1 }, f)
	rows[i] = { f = f, pic = pic, name = U.label({ Position = OFF(50, 0), Size = OFF(170, 38), FontFace = U.font, TextSize = 17, TextWrapped = false, Text = "" }, f),
		n = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 0), Size = OFF(130, 38), TextXAlignment = RIGHT, FontFace = U.font, TextSize = 17, TextWrapped = false, Text = "" }, f) }
end
text(X, 350, 180, 30, 17, { TextColor3 = U.dim, Text = "โอกาสสำเร็จ" })
local rateL = text(X + 130, 346, W - 130, 36, 27, { TextXAlignment = RIGHT, FontFace = U.font, TextColor3 = U.gold })
local rateF = U.slim({ Position = OFF(X, 386), Size = OFF(W, 14) }, U.gold, box)
local safeL = text(X, 404, W, 24, 16, { TextColor3 = GOOD, FontFace = U.font, Text = "พลาดแล้วอาวุธไม่พัง ระดับไม่ลด" })
local pityL = text(X, 427, W, 22, 15, { TextColor3 = U.dim })
local go = U.button({ Position = OFF(X, 462), Size = OFF(W, 72), Text = "ตีเลย", TextSize = 28 }, box)

local function nearForge()
	local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart")
	if r then for _, f in ipairs(CS:GetTagged("Forge")) do if (f:GetPivot().Position - r.Position).Magnitude < 28 then return true end end end
	return false
end
local function level() local u = state.up and state.up[id]; return u and u.lv or 0, u and u.f or 0 end
local ready = false
local function draw()
	if not (gui.Enabled and state and id) then return end
	local lv, fails = level(); local full = lv >= N.MAX; local nxt = math.min(lv + 1, N.MAX)
	local key = id .. lv
	if key ~= shownKey then
		shownKey = key
		for i, c in ipairs({ A, B }) do
			local l = i == 1 and lv or nxt
			c.pic:ClearAllChildren(); Thumbs.forge(id, c.pic, l)
			local _, glow = N.look(l); c.name.Text, c.name.TextColor3 = N.name(id, l), glow or U.text
		end
	end
	B.f.Visible, arrow.Visible = not full, not full
	dmgL.Text = N.damage(id, lv) .. (full and "" or '   <font color="#6ED678">เป็น ' .. N.damage(id, nxt) .. "</font>")
	local a, _, now = N.look(lv); local b, glow, new = N.look(nxt)
	lookL.Text, lookL.TextColor3 = full and now or b ~= a and new or now or "แรงขึ้นอย่างเดียว", glow or U.text
	noteL.Text = state.free and "โหมดทดสอบใน Studio: ไม่หักของ ไม่บันทึก" or nearForge() and "อยู่ที่ทั่งแล้ว ตีได้เลย" or "ต้องไปตีที่ทั่งของช่าง"
	local list, ok = {}, true
	if not full then
		local cost, money = N.cost(id, nxt)
		for _, item in ipairs(G.itemOrder) do if cost[item] then table.insert(list, { item, G.items[item].name, state.items[item] or 0, cost[item] }) end end
		table.insert(list, { "money", G.MONEY, state.money, money })
	end
	for i, r in ipairs(rows) do
		local x = list[i]; r.f.Visible = x ~= nil
		if x then
			if r.id ~= x[1] then r.id = x[1]; r.pic:ClearAllChildren(); if x[1] == "money" then local c = Icons.draw("coin", 24, U.gold, r.pic); c.AnchorPoint, c.Position = V2(0.5, 0.5), UDim2.fromScale(0.5, 0.5) else Thumbs.item(x[1], r.pic) end end
			local enough = x[3] >= x[4]; if not enough then ok = false end
			r.name.Text, r.n.Text, r.n.TextColor3 = x[2], x[3] .. " / " .. x[4], enough and GOOD or BAD
		end
	end
	local rate = full and 100 or N.chance(nxt, fails)
	rateL.Text = full and "เต็มแล้ว" or rate .. "%"; rateF.Size = UDim2.fromScale(rate / 100, 1)
	pityL.Text = full and "" or fails > 0 and "พลาดมา " .. fails .. " ครั้ง ได้โอกาสเพิ่มแล้ว " .. rate - N.rate[nxt] .. "%" or "พลาดหนึ่งครั้ง โอกาสครั้งต่อไปเพิ่ม " .. N.pity(nxt) .. "%"
	safeL.Visible, beat.Visible, needL.Visible = not full, not full, not full
	beatL.Text = rate >= 100 and "ครั้งนี้สำเร็จแน่นอน" or "ตีให้ตรงจังหวะ ได้โอกาสเพิ่มสูงสุด " .. N.BONUS .. "%"
	local why = full and "ตีบวกเต็มแล้ว" or not nearForge() and "ไปตีที่ทั่ง" or not (ok or state.free) and "ของไม่พอ" or nil
	ready = why == nil
	go.Text = why or "ตีเลย"; go.BackgroundColor3, go.TextColor3 = why and U.bg2 or U.gold, why and U.dim or U.ink
end
function close() gui.Enabled, id, shownKey = false, nil, nil; busy = nil; A.pic:ClearAllChildren(); B.pic:ClearAllChildren(); me:SetAttribute("Upgrading", nil) end
local function open(which)
	if not (state and G.weapons[which]) then return end
	id, busy, shownKey, resultL.Text = which, nil, nil, ""
	gui.Enabled = true; me:SetAttribute("Upgrading", true); draw()
end
local x = U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -18, 0, 14), Size = OFF(38, 38), Text = "", BackgroundColor3 = Color3.fromRGB(214, 74, 56) }, box, function() close() end)
do local f = Icons.draw("x", 20, WHITE, x); f.AnchorPoint, f.Position = V2(0.5, 0.5), UDim2.fromScale(0.5, 0.5) end
me:GetAttributeChangedSignal("OpenUpgrade"):Connect(function() local w = me:GetAttribute("OpenUpgrade"); if w then me:SetAttribute("OpenUpgrade", nil); open(w) end end)

local function clang(pitch, vol) local s = U.new("Sound", { SoundId = "rbxassetid://12222225", Volume = vol or 0.6, PlaybackSpeed = pitch }, workspace.CurrentCamera); s:Play(); game:GetService("Debris"):AddItem(s, 3) end
-- ประกายไฟบนรูป
local function sparks(c, color, n)
	for _ = 1, n do
		local a, r = math.random() * math.pi * 2, 60 + math.random() * 90
		local p = U.new("Frame", { AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.55), Size = OFF(7, 7), Rotation = 45, BackgroundColor3 = color, ZIndex = 5 }, c.f)
		local t = Tween:Create(p, TweenInfo.new(0.5 + math.random() * 0.4, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Position = UDim2.new(0.5, math.cos(a) * r, 0.55, math.sin(a) * r), BackgroundTransparency = 1, Size = OFF(2, 2) }); t.Completed:Once(function() p:Destroy() end); t:Play()
	end
end
-- เข็มแกว่งไปมา ช้าลงที่ปลายทั้งสองข้าง
local phase = 0
Run.RenderStepped:Connect(function(dt)
	if not gui.Enabled or busy then return end
	phase = phase + dt * 2.6
	needle.Position = UDim2.fromScale(0.5 + 0.485 * math.sin(phase), 0.5)
end)
local function strike()
	if busy or not id then return end
	draw(); if not ready then return end
	local off = needle.Position.X.Scale - 0.5
	local token = {}; busy = token
	local add = N.bonus(off); local lv, fails = level()
	resultL.Text = N.chance(lv + 1, fails) >= 100 and "กำลังตี..." or add == N.BONUS and "ตรงจังหวะ! โอกาส +" .. add .. "%" or add > 0 and "เกือบตรง โอกาส +" .. add .. "%" or "ไม่ตรงจังหวะ ไม่ได้โอกาสเพิ่ม"; resultL.TextColor3 = add > 0 and U.gold or U.dim
	local mine = id
	for i = 1, 3 do clang(1.25 + i * 0.12); sparks(A, Color3.fromRGB(255, 190, 90), 8); A.f.Position = OFF(28, 69); Tween:Create(A.f, TweenInfo.new(0.16), { Position = OFF(28, 64) }):Play(); task.wait(0.2) end
	if busy ~= token or id ~= mine then return end
	Request:FireServer("upgrade", mine, off)
	task.delay(4, function() if busy == token then busy = nil; resultL.Text = "" end end)
end
go.Activated:Connect(strike)
UIS.InputBegan:Connect(function(i, used) if gui.Enabled and i.KeyCode == Enum.KeyCode.Escape then close() elseif gui.Enabled and not used and i.KeyCode == Enum.KeyCode.Space then strike() end end)
Event.OnClientEvent:Connect(function(kind, a, b, c)
	if kind == "state" then
		state = a; draw()
	elseif kind == "notify" and gui.Enabled and b == "bad" then resultL.Text, resultL.TextColor3 = a, BAD; if busy then busy = nil end
	elseif kind == "upgraded" and gui.Enabled and a == id then
		if b then
			local _, glow = N.look(c); resultL.Text, resultL.TextColor3 = "สำเร็จ! " .. N.name(a, c), GOOD
			clang(1.9, 0.8); sparks(A, glow or U.gold, 40)
		else resultL.Text, resultL.TextColor3 = "พลาด... ระดับยังอยู่ที่ +" .. c .. " โอกาสครั้งต่อไปเพิ่มขึ้น", BAD; clang(0.6) end
		task.delay(0.45, function() busy = nil end)
	elseif kind == "dialog" and gui.Enabled then close() end
end)
task.spawn(function()
	while true do
		task.wait(0.5)
		if gui.Enabled then
			local h = me.Character and me.Character:FindFirstChildOfClass("Humanoid")
			if not h or h.Health <= 0 then close() elseif not busy then draw() end
		end
	end
end)
