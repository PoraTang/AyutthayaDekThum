-- หน้าซื้อม้ากับนายม้า ตามภาพ concepts/stable/stable_shop.png  (ราคาและเงื่อนไขอยู่ใน G.horses เซิร์ฟเวอร์เป็นคนตัดสิน)
local RS = game:GetService("ReplicatedStorage")
local CS = game:GetService("CollectionService")
local UIS = game:GetService("UserInputService")
local G = require(RS:WaitForChild("Shared"):WaitForChild("GameData"))
local U = require(script.Parent:WaitForChild("UI"))
local Thumbs = require(script.Parent:WaitForChild("Thumbs"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me = game:GetService("Players").LocalPlayer
local V2, OFF = Vector2.new, UDim2.fromOffset
local CENTER, RIGHT = Enum.TextXAlignment.Center, Enum.TextXAlignment.Right
local GOOD, SPECIAL, WELL = Color3.fromRGB(94, 196, 108), Color3.fromRGB(214, 170, 255), Color3.fromRGB(30, 38, 43)
local function money(n) local s = tostring(n); while true do local k; s, k = s:gsub("^(%d+)(%d%d%d)", "%1,%2"); if k == 0 then return s end end end

local gui, root = U.gui("Stable", 6)
gui.IgnoreGuiInset, gui.Enabled = true, false
local back = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 0.45, Text = "", AutoButtonColor = false, Active = true }, root)
local box = U.panel({ AnchorPoint = V2(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = OFF(1120, 650), BackgroundTransparency = 0.05, Active = true }, back)
U.new("UIStroke", { Color = U.gold, Thickness = 1.5 }, box)
local function text(p, x, y, w, h, size, o) o = o or {}; o.Position, o.Size, o.TextSize = OFF(x, y), OFF(w, h), size; if o.TextWrapped == nil then o.TextWrapped = false end; o.Text = o.Text or ""; return U.label(o, p) end
local face = U.round(U.new("Frame", { Position = OFF(24, 14), Size = OFF(66, 66), BackgroundColor3 = U.bg2, ClipsDescendants = true }, box), 10)
text(box, 104, 12, 500, 38, 30, { FontFace = U.font, TextColor3 = U.gold, Text = "โรงม้านายม้า" })
text(box, 104, 52, 560, 24, 16, { TextColor3 = U.dim, Text = "ม้าดีมีทุกสี เลือกได้เลย ลองขี่ก่อนก็ได้" })
local moneyL = text(box, 720, 26, 310, 32, 20, { FontFace = U.font, TextColor3 = U.gold, TextXAlignment = RIGHT })

local state, sel, tab, npc = nil, "Horse", "shop", nil
local draw
local function close() gui.Enabled, npc = false, nil; me:SetAttribute("Upgrading", nil) end
U.button({ Position = OFF(1048, 22), Size = OFF(40, 40), Text = "×", TextSize = 26, BackgroundColor3 = U.red }, box, close)
local tabs = {}
for i, t in ipairs({ { "shop", "ซื้อม้า" }, { "mine", "ม้าของฉัน" } }) do
	tabs[t[1]] = U.button({ Position = OFF(24 + (i - 1) * 142, 92), Size = OFF(134, 36), Text = t[2], TextSize = 18 }, box, function() tab = t[1]; if tab == "mine" and state and not state.horses.own[sel] then sel = state.horses.pick end; draw() end)
end

---------------- การ์ดม้า ----------------
local CW, CH, GAP = 124, 160, 8
local cards = {}
for _, h in ipairs(G.horses) do
	local b = U.round(U.new("TextButton", { Size = OFF(CW, CH), BackgroundColor3 = U.bg2, Text = "", AutoButtonColor = false }, box), 10)
	local line = U.new("UIStroke", { Color = U.gold, Thickness = 2, Enabled = false, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b)
	local pic = U.round(U.new("Frame", { Position = OFF(5, 5), Size = OFF(CW - 10, 88), BackgroundColor3 = WELL }, b), 7)
	local function row(y, size, o) o.TextXAlignment, o.TextTruncate = CENTER, Enum.TextTruncate.AtEnd; return text(b, 2, y, CW - 4, 20, size, o) end
	local c = { h = h, b = b, line = line, pic = pic, name = row(95, 15, { FontFace = U.font, Text = h.name }), price = row(115, 14, { FontFace = U.font }), note = row(136, 12, { TextColor3 = U.dim, Text = h.note or h.level and "เลเวล " .. h.level or "" }) }
	b.Activated:Connect(function() sel = h.id; draw() end)
	table.insert(cards, c)
end

---------------- รายละเอียด ----------------
local side = U.round(U.new("Frame", { Position = OFF(696, 92), Size = OFF(400, 540), BackgroundColor3 = U.bg2 }, box), 12)
local big = U.round(U.new("Frame", { Position = OFF(12, 12), Size = OFF(376, 226), BackgroundColor3 = WELL }, side), 10)
local nameL = text(side, 18, 242, 364, 36, 27, { FontFace = U.font, TextColor3 = U.gold })
local descL = text(side, 18, 278, 364, 24, 16, { TextColor3 = U.dim })
local base = G.mounts.Horse
local bars = {}
for i, t in ipairs({ { "ความเร็ว", function(m) return m.speed / base.speed end }, { "ความอึด", function(m) return m.stam or 1 end }, { "กระโดด", function(m) return m.jump / base.jump end } }) do
	local y = 308 + (i - 1) * 29
	text(side, 18, y, 90, 24, 16, { Text = t[1] })
	local fill = U.slim({ Position = OFF(106, y + 6), Size = OFF(196, 13) }, U.gold, side)
	bars[i] = { fill = fill, of = t[2], v = text(side, 304, y, 78, 24, 15, { FontFace = U.font, TextXAlignment = RIGHT }) }
end
local needL = text(side, 18, 400, 210, 28, 16, { FontFace = U.font })
local priceL = text(side, 190, 398, 192, 30, 20, { FontFace = U.font, TextColor3 = U.gold, TextXAlignment = RIGHT })
local msgL = text(side, 18, 432, 364, 26, 15, { TextXAlignment = CENTER, FontFace = U.font })
local function send(kind) return function() Request:FireServer(kind, sel) end end
local tryB = U.button({ Position = OFF(12, 470), Size = OFF(150, 56), Text = "", TextSize = 18, BackgroundColor3 = Color3.fromRGB(62, 76, 84) }, side, function() Request:FireServer("horseTry", sel); close() end)
local buyB = U.button({ Position = OFF(172, 470), Size = OFF(216, 56), Text = "", TextSize = 21, BackgroundColor3 = U.gold, TextColor3 = U.ink }, side, function()
	if not state then return end
	if state.horses.own[sel] then send("horsePick")() elseif G.horseById[sel].price then send("horseBuy")() end
end)

local shown
function draw()
	if not (gui.Enabled and state and state.horses) then return end
	local own, pick = state.horses.own, state.horses.pick
	moneyL.Text = money(state.money) .. " " .. G.MONEY
	for k, b in pairs(tabs) do b.BackgroundColor3, b.TextColor3 = k == tab and U.gold or U.bg2, k == tab and U.ink or U.text end
	local n = 0
	for _, c in ipairs(cards) do
		local h, mine = c.h, own[c.h.id]
		c.b.Visible = tab == "shop" or mine == true
		if c.b.Visible then
			c.b.Position = OFF(24 + n % 5 * (CW + GAP), 136 + n // 5 * (CH + GAP)); n = n + 1
			if not c.view then c.view = Thumbs.horse(h.id, c.pic) end
			c.view.ImageColor3 = (mine or h.price) and Color3.new(1, 1, 1) or Color3.fromRGB(150, 150, 150)
			local on = h.id == sel
			c.b.BackgroundColor3, c.line.Enabled, c.name.TextColor3 = on and Color3.fromRGB(74, 62, 34) or U.bg2, on, on and U.gold or U.text
			c.price.Text = mine and (h.id == pick and "ใช้อยู่" or "มีแล้ว") or h.price and money(h.price) .. " " .. G.MONEY or "รับจากภารกิจ"
			c.price.TextColor3 = mine and GOOD or h.price and U.gold or SPECIAL
		end
	end
	local h, m, mine = G.horseById[sel], G.mounts[sel], own[sel]
	if shown ~= sel then shown = sel; for _, v in ipairs(big:GetChildren()) do if v:IsA("ViewportFrame") then v:Destroy() end end; Thumbs.horse(sel, big) end
	nameL.Text, descL.Text = h.name, h.desc
	for _, b in ipairs(bars) do
		local k = b.of(m); local up = math.floor((k - 1) * 100 + 0.5)
		b.fill.Size = UDim2.fromScale(math.clamp(0.6 + (k - 1) * 1.1, 0.05, 1), 1); b.fill.BackgroundColor3 = up > 0 and GOOD or U.gold
		b.v.Text, b.v.TextColor3 = up == 0 and "เท่าเดิม" or ("%+d%%"):format(up), up > 0 and GOOD or U.dim
	end
	local low = h.level and state.level < h.level and not state.free
	needL.Text = mine and "เป็นของคุณแล้ว" or h.level and "ต้องเลเวล " .. h.level or h.price and "" or "ได้จาก: " .. h.note
	needL.TextColor3 = low and Color3.fromRGB(255, 140, 120) or not (mine or h.price) and SPECIAL or GOOD
	priceL.Text = not mine and h.price and (state.free and "ฟรีตอนทดสอบ" or money(h.price) .. " " .. G.MONEY) or ""
	tryB.Text = mine and "ขี่เลย" or "ลองขี่ " .. G.HORSE_TRY .. " วิ"
	local poor = not mine and h.price and state.money < h.price and not state.free
	local can = mine and sel ~= pick or not mine and h.price and not low and not poor
	buyB.Text = mine and (sel == pick and "ใช้ตัวนี้อยู่" or "ใช้ม้าตัวนี้") or not h.price and "ไม่มีขาย" or poor and "เงินไม่พอ" or "ซื้อม้าตัวนี้"
	buyB.BackgroundColor3, buyB.TextColor3, buyB.Active, buyB.AutoButtonColor = can and U.gold or Color3.fromRGB(62, 70, 74), can and U.ink or U.dim, can == true, can == true
end

---------------- หน้านายม้า ----------------
local function portrait()
	if face:FindFirstChild("Face") then return end
	local v = U.new("ViewportFrame", { Name = "Face", Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, Ambient = Color3.fromRGB(150, 150, 155), LightColor = Color3.fromRGB(255, 250, 240), LightDirection = Vector3.new(-0.5, -1, 1) }, face)
	local Bodies, Folk = require(script.Parent:WaitForChild("Bodies")), require(script.Parent:WaitForChild("Folk"))
	local ok, u = pcall(Bodies.build, Folk.list.stable)
	if not (ok and u) then v:Destroy(); return end
	local head, rt = u.m:FindFirstChild("Head"), u.root.CFrame
	for _, p in ipairs(u.m:GetDescendants()) do if p:IsA("BasePart") then p.Anchored = true end end
	local at = head.Position
	u.m.Parent = v
	local cam = U.new("Camera", { FieldOfView = 22, CFrame = CFrame.lookAt(at + rt:VectorToWorldSpace(Vector3.new(-1.6, 0.5, -7.4)), at + Vector3.new(0, -0.15, 0)) }, v)
	v.CurrentCamera = cam
end

---------------- เปิดปิด และเวลาลองขี่ ----------------
local tg, troot = U.gui("StableTry", 5)
local tryL = U.float({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0, 96), Size = OFF(420, 30), TextSize = 20, FontFace = U.font, TextColor3 = U.gold, TextXAlignment = CENTER, Visible = false, Text = "" }, troot)
local trying = 0
Event.OnClientEvent:Connect(function(kind, a, b)
	if kind == "state" then state = a; draw()
	elseif kind == "notify" then if gui.Enabled then msgL.Text = a; msgL.TextColor3 = b == "bad" and Color3.fromRGB(255, 140, 120) or GOOD; local t = a; task.delay(4, function() if msgL.Text == t then msgL.Text = "" end end) end
	elseif kind == "horseshop" then
		if gui.Enabled or me:GetAttribute("Upgrading") then return end
		npc, tab, msgL.Text = a, "shop", ""; gui.Enabled = true; me:SetAttribute("Upgrading", "stable"); draw(); task.spawn(portrait)
	elseif kind == "horsetry" then
		trying = trying + 1; local my, till = trying, os.clock() + b
		task.wait(0.3)
		while my == trying and os.clock() < till and me.Character and me.Character:GetAttribute("Mount") == a do tryL.Visible = true; tryL.Text = "ลองขี่" .. G.horseById[a].name .. " เหลือ " .. math.ceil(till - os.clock()) .. " วินาที"; task.wait(0.2) end
		if my == trying then tryL.Visible = false end
	end
end)
UIS.InputBegan:Connect(function(i) if gui.Enabled and (i.KeyCode == Enum.KeyCode.ButtonB or i.KeyCode == Enum.KeyCode.Q) then close() end end)
task.spawn(function()
	while true do
		task.wait(0.4)
		if gui.Enabled then
			local r, at = me.Character and me.Character:FindFirstChild("HumanoidRootPart"), nil
			for _, m in ipairs(CS:GetTagged("NPC")) do if m:GetAttribute("NpcId") == npc then at = m:GetPivot().Position end end
			local h = me.Character and me.Character:FindFirstChildOfClass("Humanoid")
			if not r or not h or h.Health <= 0 or at and (at - r.Position).Magnitude > 28 then close() end
		end
	end
end)
