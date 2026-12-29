-- พิธีลงยันต์และมินิเกม 3 ช่วง: ลงเส้น จังหวะเข็ม ตั้งจิต (สายขาว) หรือคุมผี (สายดำ)  ฉากอยู่ใน RitualStage คะแนนส่งให้ server/Ritual.lua
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local UIS = game:GetService("UserInputService")
local Tween = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local Assets = game:GetService("AssetService")
local StarterGui = game:GetService("StarterGui")
local L = require(RS:WaitForChild("Shared"):WaitForChild("Yantra"))
local U = require(script.Parent:WaitForChild("UI"))
local Fx = require(script.Parent:WaitForChild("Fx"))
local Y = require(script.Parent:WaitForChild("YantFx"))
local Icons = require(script.Parent:WaitForChild("Icons"))
local Stage = require(script.Parent:WaitForChild("RitualStage"))
local Path = require(script.Parent:WaitForChild("YantPath"))
local Wardrobe = require(RS.Shared:WaitForChild("Wardrobe"))
local Event, Request = RS:WaitForChild("Event"), RS:WaitForChild("Request")
local me, cam = Players.LocalPlayer, workspace.CurrentCamera
local V2, V3, C, OFF, WHITE, MID = Vector2.new, Vector3.new, Color3.fromRGB, UDim2.fromOffset, Color3.new(1, 1, 1), Vector2.new(0.5, 0.5)
local CENTER, touch = Enum.TextXAlignment.Center, U.touch
local PURPLE = C(196, 120, 255)
-- ตัวเลขของมินิเกม: แต่ละช่วงทำให้ความขลังลดได้ไม่เกิน MAX  (เวลาเป็นวินาที)
local MAX = { 35, 40, 25 }
local LINE = { time = 28, catch = touch and 0.075 or 0.055, off = touch and 0.13 or 0.09, slip = 3 }
local BEAT = { step = 0.56, beats = 22, perfect = 0.085, good = 0.17, reach = 0.26 }
local CALM = { time = 9, pull = 2.1, push = 4.6, sway = 1.5 }
local GHOST = { time = 8, force = 0.25, tap = 0.055 }

---------------- หน้าจอ ----------------
local og = U.new("ScreenGui", { Name = "RitualArt", ResetOnSpawn = false, IgnoreGuiInset = true, DisplayOrder = 28, Enabled = false, ZIndexBehavior = Enum.ZIndexBehavior.Sibling }, me:WaitForChild("PlayerGui"))
local catch = U.new("TextButton", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, Text = "", AutoButtonColor = false, Active = true }, og)
-- ขอบจอมืดแบบส่องไฟเฉพาะหลัง
local vig = U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, Visible = false }, og)
for i, r in ipairs({ 0, 180, 90, 270 }) do
	local flat = i > 2
	U.new("UIGradient", { Rotation = r, Transparency = NumberSequence.new(0, 1) }, U.new("Frame", { AnchorPoint = V2(i == 2 and 1 or 0, i == 4 and 1 or 0), Position = UDim2.fromScale(i == 2 and 1 or 0, i == 4 and 1 or 0), Size = UDim2.fromScale(flat and 1 or 0.36, flat and 0.2 or 1), BackgroundColor3 = C(8, 5, 10), BackgroundTransparency = 0.08 }, vig))
end
local pad = U.new("Frame", { AnchorPoint = MID, BackgroundTransparency = 1, Visible = false }, og) -- กรอบเท่าลายบนหลัง
local gui, root, scaler = U.gui("Ritual", 30); gui.IgnoreGuiInset, gui.Enabled = true, false
local function card(props) local f = U.panel(props, root); f.BackgroundTransparency = 0.08; U.round(f, 10); return f, U.new("UIStroke", { Thickness = 1.5 }, f) end
local TOP = 60
local head, headS = card({ Position = OFF(24, TOP), Size = OFF(390, 66) })
local hName = U.label({ Position = OFF(16, 7), Size = OFF(366, 30), FontFace = U.font, TextSize = 22, TextWrapped = false }, head)
local hSub = U.label({ Position = OFF(16, 36), Size = OFF(366, 22), TextSize = 15, TextWrapped = false }, head)
local pot = card({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -24, 0, TOP), Size = OFF(210, 66) })
U.label({ Position = OFF(14, 8), Size = OFF(110, 24), TextSize = 16, TextColor3 = U.dim, Text = "ความขลัง" }, pot)
local pNum = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 6), Size = OFF(60, 28), TextXAlignment = Enum.TextXAlignment.Right, FontFace = U.font, TextSize = 22, TextColor3 = U.gold }, pot)
local pBar = U.slim({ Position = OFF(14, 42), Size = OFF(182, 12) }, U.gold, pot)
local quit = U.button({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -24, 0, TOP + 76), Size = OFF(120, 34), Text = "เลิกกลางคัน", TextSize = 15 }, root)
local info = card({ AnchorPoint = V2(0, 1), Position = UDim2.new(0, 24, 1, -24), Size = OFF(210, 66) })
local iTop = U.label({ Position = OFF(16, 6), Size = OFF(180, 30), FontFace = U.font, TextSize = 21, TextWrapped = false }, info)
local iSub = U.label({ Position = OFF(16, 36), Size = OFF(180, 22), TextSize = 15, TextColor3 = U.dim, TextWrapped = false }, info)
local clock_ = card({ AnchorPoint = V2(1, 1), Position = UDim2.new(1, -24, 1, -24), Size = OFF(210, 66) })
local cTop = U.label({ Position = OFF(0, 6), Size = UDim2.new(1, 0, 0, 30), FontFace = U.font, TextSize = 18, TextXAlignment = CENTER, TextWrapped = false }, clock_)
local cBar = U.slim({ Position = OFF(14, 42), Size = OFF(182, 12) }, C(120, 196, 255), clock_)
local beatL = U.float({ AnchorPoint = V2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -40), Size = OFF(700, 50), TextXAlignment = CENTER, FontFace = U.font, TextSize = 32, TextColor3 = WHITE, TextWrapped = false }, root)
local hint = U.float({ AnchorPoint = MID, Position = UDim2.fromScale(0.5, 0.5), Size = OFF(900, 60), TextXAlignment = CENTER, FontFace = U.font, TextSize = 34, TextColor3 = U.gold, TextWrapped = false, Text = "" }, root)
-- ช่วงที่ 2: ราง
local rail = U.round(U.new("Frame", { AnchorPoint = V2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -44), Size = OFF(640, 84), BackgroundColor3 = U.bg, BackgroundTransparency = 0.12, Visible = false }, root), 42); local railS = U.new("UIStroke", { Thickness = 1.5, Color = PURPLE }, rail)
local lane = U.new("Frame", { Position = OFF(20, 0), Size = OFF(600, 84), BackgroundTransparency = 1, ClipsDescendants = true }, rail)
local HITX = 130
local function disc(size, color, parent, props) local f = U.new("Frame", { AnchorPoint = MID, Size = OFF(size, size), BackgroundColor3 = color }, nil); for k, v in pairs(props or {}) do f[k] = v end; U.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, f); f.Parent = parent; return f end
local hitR = disc(66, U.gold, rail, { Position = OFF(HITX + 20, 42), BackgroundTransparency = 1, ZIndex = 3 }); local hitS = U.new("UIStroke", { Thickness = 4, Color = U.gold }, hitR)
local judge = U.float({ AnchorPoint = V2(0.5, 1), Position = OFF(HITX + 20, -14), Size = OFF(240, 34), TextXAlignment = CENTER, FontFace = U.font, TextSize = 24, TextWrapped = false, Text = "" }, rail)
-- ช่วงที่ 3 สายขาว: วงดอกบัว ดวงแสง ปุ่มซ้ายขวา
local calm = U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, Visible = false }, pad)
for _, s in ipairs({ 0.3, 0.65 }) do U.new("UIStroke", { Thickness = 2.5, Color = U.gold, Transparency = s == 0.3 and 0 or 0.35 }, disc(0, WHITE, calm, { Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(s, s), BackgroundTransparency = 1 })) end
local orbG = disc(0, U.gold, calm, { Size = UDim2.fromScale(0.2, 0.2), BackgroundTransparency = 0.65, ZIndex = 4 }); local orb = disc(0, C(255, 250, 226), calm, { Size = UDim2.fromScale(0.1, 0.1), ZIndex = 5 })
local arrows = {}
for i, q in ipairs({ -1, 1 }) do local b = disc(118, U.bg, root, { AnchorPoint = V2(q < 0 and 0 or 1, 1), Position = UDim2.new(q < 0 and 0 or 1, -q * 40, 1, -110), BackgroundTransparency = 0.15, Visible = false }); U.new("UIStroke", { Thickness = 2.5, Color = U.gold }, b); U.label({ Size = UDim2.fromScale(1, 1), TextXAlignment = CENTER, TextSize = 52, TextColor3 = U.gold, Text = q < 0 and "◀" or "▶" }, b); arrows[i] = b end
-- ช่วงที่ 3 สายดำ: แถบใจเรากับแรงผี
local war = U.round(U.new("Frame", { AnchorPoint = V2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -112), Size = OFF(620, 38), BackgroundColor3 = C(128, 52, 206), Visible = false }, root), 19); U.new("UIStroke", { Thickness = 2, Color = PURPLE }, war)
local mine = U.round(U.new("Frame", { Size = UDim2.fromScale(0.5, 1), BackgroundColor3 = C(242, 152, 66) }, war), 19)
U.label({ Position = OFF(18, 0), Size = UDim2.new(0, 100, 1, 0), FontFace = U.font, TextSize = 17, TextColor3 = U.ink, ZIndex = 3, Text = "ใจเรา" }, war); U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -18, 0, 0), Size = UDim2.new(0, 100, 1, 0), TextXAlignment = Enum.TextXAlignment.Right, FontFace = U.font, TextSize = 17, ZIndex = 3, Text = "แรงผี" }, war)
local knob = U.round(U.new("Frame", { AnchorPoint = MID, Position = UDim2.fromScale(0.5, 0.5), Size = OFF(14, 54), BackgroundColor3 = C(255, 240, 200), ZIndex = 4 }, war), 5)
local mash = U.round(U.new("TextLabel", { AnchorPoint = V2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -36), Size = OFF(230, 58), BackgroundColor3 = C(242, 152, 66), TextColor3 = U.ink, FontFace = U.font, TextSize = 24, Text = "แตะรัว ๆ", Visible = false }, root), 29); local mashZ = U.new("UIScale", {}, mash)
local fadeF = U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 1, ZIndex = 50 }, U.new("ScreenGui", { Name = "RitualFade", ResetOnSpawn = false, IgnoreGuiInset = true, DisplayOrder = 40 }, me.PlayerGui))
local function fade(to, t) local w = Tween:Create(fadeF, TweenInfo.new(t), { BackgroundTransparency = to }); w:Play(); task.wait(t) end

---------------- หน้าผลลัพธ์ ----------------
local res, resS = card({ AnchorPoint = V2(1, 0.5), Position = UDim2.new(1, -40, 0.5, 10), Size = OFF(452, 500), Visible = false }); resS.Color = U.gold
local rTitle = U.label({ Position = OFF(0, 14), Size = UDim2.new(1, 0, 0, 40), TextXAlignment = CENTER, FontFace = U.font, TextSize = 27, TextColor3 = U.gold, TextWrapped = false }, res)
local rCloth = U.round(U.new("Frame", { Position = OFF(24, 64), Size = OFF(150, 150) }, res), 8)
local rNum = U.label({ Position = OFF(192, 62), Size = OFF(240, 32), FontFace = U.font, TextSize = 23, TextWrapped = false }, res)
local rBar = U.slim({ Position = OFF(192, 98), Size = OFF(236, 13) }, U.gold, res)
local rText = U.label({ Position = OFF(192, 118), Size = OFF(240, 100), TextSize = 15, TextYAlignment = Enum.TextYAlignment.Top }, res)
local rows = {}
for i, g in ipairs(L.GRADES) do
	local f = U.round(U.new("Frame", { Position = OFF(24, 228 + (i - 1) * 50), Size = OFF(404, 44), BackgroundColor3 = U.bg2 }, res), 7); local s = U.new("UIStroke", { Thickness = 1.5, Color = U.gold, Transparency = 1 }, f)
	local a = U.label({ Position = OFF(14, 0), Size = UDim2.new(0, 90, 1, 0), FontFace = U.font, TextSize = 18, Text = g[3] }, f); U.label({ Position = OFF(106, 0), Size = UDim2.new(0, 90, 1, 0), TextSize = 15, TextColor3 = U.dim, Text = L.GRADES[i + 1] and g[1] .. " ถึง " .. (L.GRADES[i + 1][1] - 1) or g[1] .. " ขึ้นไป" }, f)
	U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 0), Size = UDim2.new(0, 210, 1, 0), TextXAlignment = Enum.TextXAlignment.Right, TextSize = 15, Text = "พลัง " .. math.floor(g[2] * 100 + 0.5) .. "%" .. (i == 3 and " และลายเรืองแสง" or "") }, f)
	rows[i] = { f = f, s = s, a = a }
end
local rNote = U.label({ Position = OFF(24, 380), Size = OFF(404, 40), TextXAlignment = CENTER, TextSize = 15, TextColor3 = U.dim }, res)
local again = U.button({ Position = OFF(24, 430), Size = OFF(196, 50), TextSize = 17, Text = "ลงซ้ำให้คมขึ้น" }, res)
local use = U.button({ Position = OFF(232, 430), Size = OFF(196, 50), TextSize = 19, Text = "ใช้ยันต์นี้", BackgroundColor3 = U.gold, TextColor3 = U.ink }, res)

---------------- สถานะ ----------------
local S, id, def, dark, look, wearing    -- ฉาก ลายที่กำลังลง
local job, ph, mode = 0, nil, "wide"   -- job = เลขรอบ (เปลี่ยนเมื่อเลิก), ph = ช่วงมินิเกมที่เล่นอยู่
local lost, shown = { 0, 0, 0 }, 100
local rect = { x = 0, y = 0, s = 1 }     -- ลายบนจอ (พิกเซล)
local opened, hidden, bound, controls = false, {}, false, nil
task.spawn(function() pcall(function() controls = require(me:WaitForChild("PlayerScripts"):WaitForChild("PlayerModule", 20)):GetControls() end) end)
local function total() return math.clamp(100 - math.min(MAX[1], lost[1]) - math.min(MAX[2], lost[2]) - math.min(MAX[3], lost[3]), 0, 100) end
local function pop(l, text, color) l.Text, l.TextColor3 = text, color; l.TextTransparency, l.TextStrokeTransparency = 0, 0.4; local z = l:FindFirstChild("Pop") or U.new("UIScale", { Name = "Pop" }, l); z.Scale = 1.25; Tween:Create(z, TweenInfo.new(0.16), { Scale = 1 }):Play(); l:SetAttribute("At", os.clock()) end

---------------- หมึก: ค่อย ๆ เผยลายตรงที่เข็มผ่าน ----------------
local SIZE = 256
local ink = {}
local function dropInk() if ink.im then ink.im:Destroy() end; ink = {} end
local function newInk()
	dropInk(); local art = def.image == 0 and Y.art(id) or nil; ink.art = art
	if not art then return end
	pcall(function()
		local all = V2(SIZE, SIZE); local src = art:ReadPixelsBuffer(V2(), all); local b = buffer.create(SIZE * SIZE * 4); buffer.fill(b, 0, 255); for i = 3, SIZE * SIZE * 4 - 1, 4 do buffer.writeu8(b, i, 0) end
		local im = Assets:CreateEditableImage({ Size = all }); im:WritePixelsBuffer(V2(), all, b); ink.src, ink.buf, ink.im = src, b, im
	end)
end
local function brush(u, v, r, most) -- u v เป็นสัดส่วน 0-1, r = พิกเซล, most = ความเข้มสูงสุด
	if not ink.im then return end
	local cx, cy = u * SIZE, v * SIZE; local x0, y0, x1, y1 = math.max(0, math.floor(cx - r)), math.max(0, math.floor(cy - r)), math.min(SIZE - 1, math.ceil(cx + r)), math.min(SIZE - 1, math.ceil(cy + r)); local w, h = x1 - x0 + 1, y1 - y0 + 1
	if w < 1 or h < 1 then return end
	local out, r8, w8 = buffer.create(w * h * 4), buffer.readu8, buffer.writeu8; buffer.fill(out, 0, 255)
	for y = y0, y1 do for x = x0, x1 do
		local i = (y * SIZE + x) * 4 + 3; local d = math.sqrt((x - cx) ^ 2 + (y - cy) ^ 2) / r; local a = r8(ink.buf, i)
		if d < 1 then a = math.max(a, math.floor(r8(ink.src, i) * (most or 1) * math.min(1, (1 - d) * 3))); w8(ink.buf, i, a) end
		w8(out, ((y - y0) * w + x - x0) * 4 + 3, a)
	end end
	ink.im:WritePixelsBuffer(V2(x0, y0), V2(w, h), out)
end
local function flood(k) if ink.im then for i = 3, SIZE * SIZE * 4 - 1, 4 do buffer.writeu8(ink.buf, i, math.max(buffer.readu8(ink.buf, i), math.floor(buffer.readu8(ink.src, i) * k))) end; ink.im:WritePixelsBuffer(V2(), V2(SIZE, SIZE), ink.buf) end end
local layers = {}
local function lay(parent, im, size, color, tr) local l = U.new("ImageLabel", { BackgroundTransparency = 1, AnchorPoint = MID, Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(size, size), ImageColor3 = color, ImageTransparency = tr, ScaleType = Enum.ScaleType.Fit }, nil); if im then l.ImageContent = Content.fromObject(im) elseif def.image ~= 0 then l.Image = "rbxassetid://" .. def.image end; l.Parent = parent; return l end
local function paint() -- วางลายบนหลัง: ร่างจาง หมึก และแสง
	S.gui:ClearAllChildren(); local _, _, v = Color3.fromHex(look.skin):ToHSV(); local col = dark and C(255, 78, 60) or v < 0.5 and C(196, 52, 34) or C(136, 24, 20)
	layers = { sketch = lay(S.gui, ink.art, 1, C(40, 20, 14), 1), ink = lay(S.gui, ink.im or ink.art, 1, col, 0), halo = lay(S.gui, ink.im or ink.art, 1.03, S.kind == "kong" and C(255, 130, 10) or S.color, 1), glow = lay(S.gui, ink.im or ink.art, 1, S.kind == "kong" and C(255, 226, 90) or S.color:Lerp(WHITE, 0.3), 1), col = col }
	if not ink.im then layers.ink.ImageTransparency = 1 end
	if not ink.art and def.image == 0 then local f = Icons.draw("yant", 300, col, S.gui); f.AnchorPoint, f.Position = MID, UDim2.fromScale(0.5, 0.5) end -- เครื่องวาดลายไม่ได้
end

---------------- กล้องและทุกเฟรม ----------------
local pan, zoomK = 0, 0
local function hideOthers()
	for _, g in ipairs(me.PlayerGui:GetChildren()) do if g:IsA("ScreenGui") and g.Enabled and g ~= og and g ~= gui and g.Name ~= "RitualFade" and g.Name ~= "Dresser" then g.Enabled = false; hidden[g] = true end end
end
local function step(dt)
	if not S then return end
	hideOthers(); dt = math.min(dt, 0.1)
	S.close = mode == "close"; S.step(dt)
	local cf, fov = nil, 38
	if S.close then cf, fov = S.closeCam() else cf, fov = S.wideCam(pan) end
	cam.CameraType, cam.FieldOfView, cam.CFrame, cam.Focus = Enum.CameraType.Scriptable, fov, cf, S.plate.CFrame
	if S.close then
		local a, b = cam:WorldToViewportPoint(S.point(0, 0)), cam:WorldToViewportPoint(S.point(1, 1))
		rect.x, rect.y, rect.s = a.X, a.Y, b.X - a.X; pad.Position, pad.Size = OFF((a.X + b.X) / 2, (a.Y + b.Y) / 2), OFF(math.abs(rect.s), math.abs(b.Y - a.Y))
	end
	local glow = math.max(S.ch, S.bu)
	if layers.glow then layers.glow.ImageTransparency, layers.halo.ImageTransparency = 1 - glow, 1 - glow * 0.45; layers.ink.ImageTransparency = ink.im and glow * 0.35 or 1 - math.max(S.ink, 0) end
	if ph and ph.step then ph.step(dt) end
	shown = shown + (total() - shown) * (1 - math.exp(-dt * 6)); pNum.Text = tostring(math.floor(shown + 0.5)); pBar.Size = UDim2.fromScale(math.max(shown, 0) / 100, 1)
	for _, l in ipairs({ judge, hint }) do local at = l:GetAttribute("At"); if at and not l:GetAttribute("Stay") then local k = math.clamp((os.clock() - at - (l == hint and 0.9 or 0.35)) / 0.3, 0, 1); l.TextTransparency, l.TextStrokeTransparency = k, 0.4 + 0.6 * k end end
end
local function uv(p) return V2((p.X - rect.x) / rect.s, (p.Y - rect.y) / rect.s) end
local function screen(u, v) return rect.x + u * rect.s, rect.y + v * rect.s end

---------------- รับการแตะ ----------------
local finger
local function where(i) local inset = game:GetService("GuiService"):GetGuiInset(); return V2(i.Position.X + inset.X, i.Position.Y + inset.Y) end
local function isPress(i) return i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch end
UIS.InputBegan:Connect(function(i)
	if not ph then return end
	if isPress(i) then finger = i; if ph.press then ph.press(where(i)) end
	elseif i.KeyCode == Enum.KeyCode.Space then if ph.press then ph.press(nil) end
	elseif ph.steer and (i.KeyCode == Enum.KeyCode.A or i.KeyCode == Enum.KeyCode.Left) then ph.steer(-1) elseif ph.steer and (i.KeyCode == Enum.KeyCode.D or i.KeyCode == Enum.KeyCode.Right) then ph.steer(1) end
end)
UIS.InputChanged:Connect(function(i) if ph and ph.move and finger and (i == finger or i.UserInputType == Enum.UserInputType.MouseMovement and finger.UserInputType == Enum.UserInputType.MouseButton1) then ph.move(where(i)) end end)
UIS.InputEnded:Connect(function(i)
	if isPress(i) and finger and (i == finger or i.UserInputType == finger.UserInputType and i.UserInputType ~= Enum.UserInputType.Touch) then finger = nil; if ph and ph.release then ph.release() end
	elseif ph and i.KeyCode == Enum.KeyCode.Space and ph.release then ph.release()
	elseif ph and ph.steer and (i.KeyCode == Enum.KeyCode.A or i.KeyCode == Enum.KeyCode.Left or i.KeyCode == Enum.KeyCode.D or i.KeyCode == Enum.KeyCode.Right) then ph.steer(0) end
end)

---------------- ช่วงที่ 1 ลงเส้น ----------------
local function phaseLine()
	local strokes = {}; for i, s in ipairs(Path[id]) do local p = {}; for j = 1, #s, 2 do p[#p + 1] = V2(s[j] / 999, s[j + 1] / 999) end; strokes[i] = p end
	local q = { si = 1, pi = 1, strokes = strokes, slips = 0, left = LINE.time, holding = false, dev = 0, n = 0, done = false }
	local all, got = 0, 0; for _, p in ipairs(strokes) do all = all + #p - 1 end
	local dots, ring = {}, disc(26, U.gold, og, { BackgroundTransparency = 1, ZIndex = 6 }); local rs = U.new("UIStroke", { Thickness = 3, Color = U.gold }, ring)
	-- เข็ม (ภาพบนจอ) ปลายอยู่ที่จุดที่กำลังลง
	local need = U.new("Frame", { AnchorPoint = V2(0, 0.5), Size = OFF(0, 0), BackgroundTransparency = 1, ZIndex = 8 }, og); local body = U.new("Frame", { AnchorPoint = MID, BackgroundColor3 = dark and C(233, 224, 200) or C(176, 142, 85), ZIndex = 8 }, og); U.new("UIStroke", { Thickness = 1, Color = C(60, 40, 24) }, body); local tip = U.new("Frame", { AnchorPoint = MID, BackgroundColor3 = dark and PURPLE or U.gold, ZIndex = 9 }, og)
	need:Destroy(); local nx, ny
	local function fresh() for _, d in ipairs(dots) do d:Destroy() end; dots = {}; local p = strokes[q.si]; if p then for j = 1, #p do if j % 2 == 1 or j == #p then dots[j] = disc(j == #p and 13 or 9, C(255, 250, 226), og, { ZIndex = 5 }); U.new("UIStroke", { Thickness = 1.5, Color = C(90, 50, 20) }, dots[j]) end end end end
	fresh()
	local function finishLine()
		q.si, q.pi, q.holding = q.si + 1, 1, false; Fx.sound("draw", nil, 1.5)
		if strokes[q.si] then fresh() else for _, d in ipairs(dots) do d:Destroy() end; dots = {}; q.done = true end
	end
	function q.press(p) if q.done or not p then return end; q.down = true; local t = strokes[q.si][q.pi]; if (uv(p) - t).Magnitude < LINE.off then q.holding = true; q.move(p) end end
	function q.release() q.down, q.holding = false, false end
	function q.move(p)
		if q.done then return end
		local at, s = uv(p), strokes[q.si]; q.at = at
		if not q.holding then if q.down and (at - s[q.pi]).Magnitude < LINE.catch then q.holding = true else return end end
		local near, to = 9, nil
		for j = q.pi, math.min(#s, q.pi + 4) do
			local d = (at - s[j]).Magnitude; if j > q.pi and d < LINE.catch then to = j end
			if j < #s then local a, b = s[j], s[j + 1]; local ab = b - a; local k = math.clamp((at - a):Dot(ab) / math.max(ab:Dot(ab), 1e-6), 0, 1); d = (at - (a + ab * k)).Magnitude end; near = math.min(near, d)
		end
		if near > LINE.off then
			q.holding = false; q.slips = q.slips + 1; lost[1] = math.min(MAX[1], lost[1] + LINE.slip); S.shake = 1; Fx.sound("hit", nil, 0.7); pop(hint, "หลุดเส้น", U.red); return
		end
		q.dev, q.n = q.dev + near, q.n + 1
		if to then
			for j = q.pi + 1, to do brush(s[j].X, s[j].Y, 17); if dots[j] then dots[j]:Destroy(); dots[j] = nil end end
			if to // 4 ~= q.pi // 4 then Fx.sound("hit", nil, 2.1) end
			got = got + to - q.pi; q.pi = to; S.ink = 0.5 * got / all; if to == #s then finishLine() end
		end
	end
	function q.step(dt)
		if q.over then return end
		q.left = q.left - dt; cTop.Text = "เหลือ " .. math.max(0, math.ceil(q.left)) .. " วินาที"; cBar.Size = UDim2.fromScale(math.clamp(q.left / LINE.time, 0, 1), 1)
		local avg = q.n > 0 and q.dev / q.n or 0; iTop.Text, iTop.TextColor3 = q.slips >= 4 and "มือยังสั่น" or avg < 0.016 and "แม่นมาก" or avg < 0.028 and "ดี" or "ระวังเส้น", (q.slips >= 4 or avg >= 0.028) and U.red or U.green; iSub.Text = "หลุดเส้น " .. q.slips .. " ครั้ง"
		local s = strokes[q.si]
		if s then
			local t = s[q.pi]; local x, y = screen(t.X, t.Y); S.tipUV = t; ring.Position = OFF(x, y); local z = 26 + 7 * math.sin(os.clock() * 6); ring.Size = OFF(z, z); rs.Color = q.holding and WHITE or U.gold
			if dots[q.pi] then dots[q.pi].Visible = false end; for j, d in pairs(dots) do local a, b = screen(s[j].X, s[j].Y); d.Position = OFF(a, b); d.BackgroundTransparency = math.clamp((j - q.pi - 10) / 14, 0, 0.6) end
			local gx, gy = x, y; if q.holding and q.at then gx, gy = screen(q.at.X, q.at.Y) end; nx, ny = nx and nx + (gx - nx) * math.min(1, dt * 26) or gx, ny and ny + (gy - ny) * math.min(1, dt * 26) or gy
			local jab = q.holding and 5 * math.abs(math.sin(os.clock() * 34)) or 14; local len, ang = math.abs(rect.s) * 0.5, math.rad(-52); local dx, dy = math.cos(ang), math.sin(ang); local ox, oy = nx + dx * jab, ny + dy * jab
			tip.Size, body.Size = OFF(len * 0.24, math.max(4, len * 0.032)), OFF(len, math.max(7, len * 0.06)); tip.Rotation, body.Rotation = -52, -52; tip.Position = OFF(ox + dx * len * 0.12, oy + dy * len * 0.12); body.Position = OFF(ox + dx * len * 0.7, oy + dy * len * 0.7)
		end
		if q.done or q.left <= 0 then
			q.over = true; if not q.done then lost[1] = lost[1] + MAX[1] * (1 - got / all) end
			lost[1] = math.min(MAX[1], lost[1] + 7 * math.clamp((avg - 0.014) / 0.03, 0, 1)); ring.Visible, tip.Visible, body.Visible = false, false, false
		end
	end
	function q.close() for _, d in pairs(dots) do d:Destroy() end; ring:Destroy(); tip:Destroy(); body:Destroy() end
	return q
end

---------------- ช่วงที่ 2 จังหวะเข็ม ----------------
local function phaseBeat()
	local r = Random.new(def.n * 7 + (dark and 100 or 0)); local notes, b = {}, 0
	while b < BEAT.beats do
		local k = r:NextNumber(); if b > 3 and k < 0.2 then table.insert(notes, { at = b * BEAT.step, hold = 1.5 * BEAT.step }); b = b + 3 elseif b > 3 and k < 0.42 then table.insert(notes, { at = b * BEAT.step }); table.insert(notes, { at = (b + 0.5) * BEAT.step }); b = b + 1 + r:NextInteger(0, 1) else table.insert(notes, { at = b * BEAT.step }); b = b + r:NextInteger(1, 2) end
	end
	local q = { t = -2.4, notes = notes, combo = 0, best = 0, good = 0 }; local SPEED, cells, ci = 210, {}, 0
	for y = 0, 7 do for x = 0, 7 do table.insert(cells, V2((x + 0.5) / 8, (y + 0.5) / 8)) end end
	for _, n in ipairs(notes) do
		if n.hold then n.bar = U.round(U.new("Frame", { AnchorPoint = V2(0, 0.5), Size = OFF(n.hold * SPEED, 20), BackgroundColor3 = C(142, 70, 226), BackgroundTransparency = 0.35 }, lane), 10) end
		n.f = disc(n.hold and 50 or 36, n.hold and C(142, 58, 222) or C(196, 54, 44), lane, { ZIndex = 2 }); U.new("UIStroke", { Thickness = 2.5, Color = C(255, 226, 196) }, n.f); if n.hold then U.label({ Size = UDim2.fromScale(1, 1), TextXAlignment = CENTER, FontFace = U.font, TextSize = 15, ZIndex = 3, Text = "ค้าง", TextWrapped = false }, n.f) end
	end
	local per = MAX[2] / #notes
	local function mark(n, k, text, color) -- k = เสียเท่าไรของโน้ตนี้
		n.done = true; lost[2] = lost[2] + per * k; n.f.Visible = false; if n.bar then n.bar.Visible = false end
		q.combo = k < 0.6 and q.combo + 1 or 0; q.best = math.max(q.best, q.combo); pop(judge, text, color); iTop.Text = tostring(q.combo)
		if k < 0.6 then S.tap = 1; Fx.sound("hit", nil, 1.5); hitS.Thickness = 9; Tween:Create(hitS, TweenInfo.new(0.2), { Thickness = 4 }):Play() else S.shake = 0.7 end
		for _ = 1, math.ceil(64 / #notes) do ci = ci + 1; local c = cells[ci]; if c then brush(c.X, c.Y, 27, k < 0.6 and 1 or 0.45); S.tipUV = c end end; S.ink = 0.5 + 0.5 * math.min(1, ci / 64)
	end
	function q.press()
		local best, bd = nil, BEAT.reach; for _, n in ipairs(notes) do if not n.done and not n.on then local d = math.abs(q.t - n.at); if d < bd then best, bd = n, d end end end
		if not best then return end
		if bd > BEAT.good then return mark(best, 1, "พลาด", U.red) end
		if best.hold then best.on, best.k = true, bd < BEAT.perfect and 0 or 0.35; pop(judge, "ค้างไว้", PURPLE); Fx.sound("hit", nil, 1.5)
		else mark(best, bd < BEAT.perfect and 0 or 0.35, bd < BEAT.perfect and "ตรงจังหวะ!" or "ดี", bd < BEAT.perfect and U.gold or U.green) end
	end
	function q.release() for _, n in ipairs(notes) do if n.on and not n.done then local early = n.at + n.hold - q.t; if early > 0.2 then mark(n, 0.7, "ปล่อยเร็วไป", U.red) else mark(n, n.k, n.k == 0 and "ตรงจังหวะ!" or "ดี", n.k == 0 and U.gold or U.green) end end end end
	function q.step(dt)
		local old = q.t; q.t = q.t + dt
		if math.floor(old / BEAT.step) ~= math.floor(q.t / BEAT.step) and q.t < (BEAT.beats + 1) * BEAT.step then Fx.sound("slam", nil, math.floor(q.t / BEAT.step) % 4 == 0 and 0.62 or 0.8); hitR.Size = OFF(74, 74); Tween:Create(hitR, TweenInfo.new(0.22), { Size = OFF(66, 66) }):Play() end
		local open = false
		for _, n in ipairs(notes) do if not n.done then
			open = true; local x = HITX + (n.at - q.t) * SPEED; if n.on then x = HITX; n.bar.Size = OFF(math.max(0, (n.at + n.hold - q.t) * SPEED), 20); if q.t > n.at + n.hold + 0.12 then q.release() end end
			n.f.Position = OFF(x, 42); n.f.Visible = x < 640; if n.bar then n.bar.Position = OFF(x, 42); n.bar.Visible = x < 640 end
			if not n.on and q.t > n.at + BEAT.good + 0.03 then mark(n, 1, "พลาด", U.red) end
		end end
		if not open and not q.over then q.over = true; lost[2] = math.min(MAX[2], lost[2]) end
	end
	function q.close() lane:ClearAllChildren() end
	return q
end

---------------- ช่วงที่ 3 ----------------
local function phaseCalm()
	local q = { x = 0.12, v = 0, key = 0, side = 0, left = CALM.time, seed = math.random() * 50 }
	function q.press(p) if p then q.side = p.X < cam.ViewportSize.X / 2 and -1 or 1 end end
	function q.move() end
	function q.release() q.side = 0 end
	function q.steer(k) q.key = k end
	function q.step(dt)
		if q.over then return end
		q.left = q.left - dt; local t = CALM.time - q.left; local push = q.side ~= 0 and q.side or q.key
		local wind = math.noise(t * 0.9, q.seed) * 2 * CALM.sway; q.v = q.v + (q.x * CALM.pull + wind + push * CALM.push - q.v * 1.3) * dt; q.x = q.x + q.v * dt; if math.abs(q.x) > 1 then q.x = math.sign(q.x); q.v = 0 end
		local d = math.abs(q.x); local pos = UDim2.fromScale(0.5 + q.x * 0.46, 0.5 + 0.035 * math.sin(t * 2.3)); orb.Position, orbG.Position = pos, pos; orbG.BackgroundTransparency = d < 0.3 and 0.45 or 0.75; local z = d < 0.3 and 0.24 or 0.17; orbG.Size = UDim2.fromScale(z, z)
		lost[3] = lost[3] + MAX[3] * dt / CALM.time * (d < 0.3 and 0 or d < 0.65 and 0.55 or 1); layers.glow.ImageTransparency = d < 0.3 and 0.82 or 0.95
		for i, b in ipairs(arrows) do b.BackgroundColor3 = push == (i == 1 and -1 or 1) and C(110, 84, 30) or U.bg end
		iTop.Text, iTop.TextColor3 = d < 0.3 and "จิตนิ่ง" or d < 0.65 and "เริ่มไหว" or "หลุดจากกลางบัว", d < 0.3 and U.green or d < 0.65 and U.gold or U.red
		cTop.Text = "นิ่งไว้อีก " .. math.max(0, math.ceil(q.left)) .. " วินาที"; cBar.Size = UDim2.fromScale(math.clamp(q.left / CALM.time, 0, 1), 1); if q.left <= 0 then q.over = true end
	end
	function q.close() end
	return q
end
local function phaseGhost()
	local q = { p = 0.55, left = GHOST.time }
	function q.press() q.p = math.min(1, q.p + GHOST.tap); S.shake = 0.35; mashZ.Scale = 0.92; Tween:Create(mashZ, TweenInfo.new(0.1), { Scale = 1 }):Play(); Fx.sound("hit", nil, 1.1 + q.p * 0.8) end
	function q.step(dt)
		if q.over then return end
		q.left = q.left - dt; local t = GHOST.time - q.left; q.p = math.clamp(q.p - (GHOST.force + 0.09 * math.sin(t * 2.1) + 0.012 * t) * dt, 0, 1)
		lost[3] = lost[3] + MAX[3] * dt / GHOST.time * math.clamp((0.6 - q.p) / 0.45, 0, 1); S.haunt = 1.15 - q.p * 0.75; layers.glow.ImageTransparency = 1 - q.p * 0.5
		mine.Size = UDim2.fromScale(math.max(q.p, 0.06), 1); knob.Position = UDim2.fromScale(math.max(q.p, 0.03), 0.5)
		iTop.Text, iTop.TextColor3 = q.p > 0.6 and "ใจเราชนะ" or q.p > 0.3 and "ผีเริ่มแรง" or "ผีกำลังคุม", q.p > 0.6 and U.green or q.p > 0.3 and U.gold or U.red
		cTop.Text = "ยันไว้อีก " .. math.max(0, math.ceil(q.left)) .. " วินาที"; cBar.Size = UDim2.fromScale(math.clamp(q.left / GHOST.time, 0, 1), 1); if q.left <= 0 then q.over = true end
	end
	function q.close() S.haunt = 0 end
	return q
end

---------------- ลำดับพิธี ----------------
local function panels(which) -- line beat calm ghost หรือ nil = ไม่มีมินิเกม
	local on = which ~= nil
	pot.Visible, info.Visible, quit.Visible, vig.Visible, pad.Visible = on, on, on, on, which == "calm"; clock_.Visible = on and which ~= "beat"
	rail.Visible, calm.Visible, war.Visible, mash.Visible = which == "beat", which == "calm", which == "ghost", which == "ghost"; for _, b in ipairs(arrows) do b.Visible = which == "calm" end
	info.Position = (which == "calm") and UDim2.new(0.5, -105, 1, -24) or UDim2.new(0, 24, 1, -24)
end
local function title(a, b, color) hName.Text, hSub.Text, hName.TextColor3, headS.Color = a, b, color, color; head.Visible = true; head.Size = OFF(math.max(300, math.max(hName.TextBounds.X, hSub.TextBounds.X) + 36), 66) end
local function shut(quiet)
	if not opened then return end
	job = job + 1; if ph then ph.close(); ph = nil end
	if not quiet then fade(0, 0.25) end
	opened = false; if bound then bound = false; Run:UnbindFromRenderStep("Ritual") end; og.Enabled, gui.Enabled, res.Visible = false, false, false
	if S then S.destroy(); S = nil end; layers = {}; dropInk()
	me:SetAttribute("DressRoom", nil); me:SetAttribute("Upgrading", nil); if controls then controls:Enable() end
	for g in pairs(hidden) do if g.Parent then g.Enabled = true end end; table.clear(hidden)
	cam.CameraType, cam.FieldOfView = Enum.CameraType.Custom, 70; local h = me.Character and me.Character:FindFirstChildOfClass("Humanoid"); if h then cam.CameraSubject = h end
	fade(1, 0.35)
end
local answer -- ผลจากเซิร์ฟเวอร์
local function result(a)
	local score, best, fee, money, wasOwn = a[1], a[2], a[3], a[4], a[5]; local _, g = L.grade(score); local cloth = dark and C(30, 22, 32) or C(242, 230, 200)
	rTitle.Text = (wasOwn and "ลงซ้ำ" or "ได้ยันต์") .. def.name .. "แล้ว"; rCloth.BackgroundColor3 = cloth; rCloth:ClearAllChildren(); U.new("UICorner", { CornerRadius = UDim.new(0, 8) }, rCloth)
	lay(rCloth, ink.art, 0.95, dark and C(236, 74, 62) or C(150, 26, 22), 0); rText.Text = def.pas .. "\nร่าย: " .. def.cast; resS.Color = dark and PURPLE or U.gold
	for i, x in ipairs(rows) do local on = i == g; x.s.Transparency = on and 0 or 1; x.f.BackgroundColor3 = on and C(74, 62, 30) or U.bg2; x.a.TextColor3 = on and U.gold or U.text end
	rNote.Text = wasOwn and best > score and "คะแนนเดิม " .. best .. " ดีกว่า จึงเก็บของเดิมไว้ให้" or g == 3 and "ลายคมชัด เรืองแสงตอนร่าย" or "ลงซ้ำได้เรื่อย ๆ เก็บคะแนนที่ดีที่สุดไว้ให้"
	local can = money >= fee; again.Text = "ลงซ้ำให้คมขึ้น" .. (fee > 0 and "\nค่าครู " .. fee or ""); again.TextTransparency = can and 0 or 0.6; again.Active = can; again:SetAttribute("Can", can)
	res.Visible = true; res.Position = UDim2.new(1, 500, 0.5, 10); Tween:Create(res, TweenInfo.new(0.35, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Position = UDim2.new(1, -40, 0.5, 10) }):Play()
	task.spawn(function() local my = job; for i = 1, 24 do if job ~= my then return end; local v = math.floor(score * i / 24 + 0.5); rNum.Text = "ความขลัง " .. v; rBar.Size = UDim2.fromScale(v / 100, 1); task.wait(0.03) end end)
end
local function run(newId, short)
	job = job + 1; local my = job; local function on() return job == my and S ~= nil end
	id = newId; def = L.list[id]; dark = def.path == "dark"; lost, shown, answer = { 0, 0, 0 }, 100, nil; res.Visible = false
	fade(0, 0.3); if job ~= my then return end
	if ph then ph.close(); ph = nil end
	if S then S.destroy(); S = nil end
	opened = true; me:SetAttribute("DressRoom", true); me:SetAttribute("Upgrading", "ritual"); mode, pan = "wide", 0; head.Visible, beatL.Text, hint.Text = false, "", ""; panels(nil)
	look = look or Wardrobe.clean(Wardrobe.default)
	local s = Stage.new(id, look); if job ~= my then if s then s.destroy() end; return end
	if not s then Request:FireServer("ritualQuit"); return shut(true) end
	S = s; newInk(); paint(); local accent = dark and PURPLE or U.gold; railS.Color, hitS.Color = accent, accent; pBar.BackgroundColor3, pNum.TextColor3 = accent, accent
	og.Enabled, gui.Enabled = true, true; if not bound then bound = true; Run:BindToRenderStep("Ritual", Enum.RenderPriority.Camera.Value + 6, step) end; if controls then controls:Disable() end
	local sch = L.schools[s.kind]
	local function say(t) beatL.Text = t; beatL.TextTransparency = 1; Tween:Create(beatL, TweenInfo.new(0.35), { TextTransparency = 0 }):Play() end
	local function wait_(t) local t0 = os.clock(); while on() and os.clock() - t0 < t do task.wait() end; return on() end
	local function to(k, v, t) local a, t0 = S[k], os.clock(); while on() and os.clock() - t0 < t do local u = (os.clock() - t0) / t; S[k] = a + (v - a) * u * u * (3 - 2 * u); task.wait() end; if on() then S[k] = v end; return on() end
	-- 1 ไหว้ครู
	title(sch.name, sch.sub, accent); wait_(0.15); if not on() then return end
	task.spawn(fade, 1, 0.4)
	if not short then S.wai = 1; say("ไหว้ครู"); if not wait_(2.6) then return end; S.wai = 0 end
	-- 2 ลงเข็ม แล้วเข้าไปใกล้ ๆ
	S.needle = true; S.tipUV = V2(Path[id][1][1] / 999, Path[id][1][2] / 999); say("ลงเข็ม"); if not wait_(short and 0.9 or 1.7) then return end
	fade(0, 0.2); if not on() then return end; beatL.Text = ""; mode = "close"; layers.sketch.ImageTransparency = dark and 0.62 or 0.66
	local function play(make, which, name, sub, go) ph = nil; local p = make(); panels(which); title(name, sub, accent); iTop.Text, iSub.Text, cTop.Text = "", "", ""; cBar.Size = UDim2.fromScale(1, 1); iTop.TextColor3 = accent; hint:SetAttribute("Stay", nil); pop(hint, go, accent); return p end
	local function until_(p) ph = p; while on() and not p.over do task.wait() end; if not on() then return end; ph = nil; p.close(); return true end
	local p = play(phaseLine, "line", "ช่วงที่ 1: ลงเส้น", "ลากตามจุดให้ตรงเส้น เริ่มที่วงสว่าง", "ลากตามจุด"); fade(1, 0.25); if not on() or not until_(p) then return end
	if not wait_(0.35) then return end
	p = play(phaseBeat, "beat", "ช่วงที่ 2: จังหวะเข็ม", touch and "แตะตอนวงกลมถึงขอบ ตามเสียงกลอง" or "คลิกหรือกด Space ตอนวงกลมถึงขอบ ตามเสียงกลอง", "เตรียมฟังเสียงกลอง"); iTop.Text, iSub.Text = "0", "ต่อเนื่อง"; if not until_(p) then return end
	flood(1); S.ink = 1; layers.sketch.ImageTransparency = 1; if not wait_(0.35) then return end
	if dark then p = play(phaseGhost, "ghost", "ช่วงที่ 3: คุมผี (สายดำ)", "แตะรัว ๆ ดันเส้นกลับมาฝั่งเรา", "แตะรัว ๆ ไล่แรงผี") else p = play(phaseCalm, "calm", "ช่วงที่ 3: ตั้งจิต (สายขาว)", touch and "แตะซ้ายหรือขวา ประคองแสงให้อยู่กลางดอกบัว" or "กด A D หรือคลิกซ้ายขวา ประคองแสงให้อยู่กลางดอกบัว", "ประคองแสงไว้กลางบัว") end
	if not until_(p) then return end
	-- 3-5 ปลุกเสก พลังเข้าตัว ลุกขึ้น
	local score = math.floor(total() + 0.5); Request:FireServer("ritualDone", score)
	fade(0, 0.2); if not on() then return end; panels(nil); mode = "wide"; S.needle = false; title(sch.name, sch.sub, accent); hint.Text = ""; S.still = nil; say("ปลุกเสก"); task.spawn(fade, 1, 0.3)
	Fx.sound("draw", nil, 0.55); if not to("ch", 1, 1.5) then return end
	say("พลังเข้าตัว"); Fx.sound("slam", nil, 0.6); Fx.sound("heavy", nil, 0.5); if not to("bu", 1, 1) then return end
	say(""); local t0 = os.clock(); while on() and not answer and os.clock() - t0 < 6 do task.wait() end; if not on() then return end
	if not answer then Request:FireServer("ritualQuit"); return shut() end
	task.spawn(function() for k = 0, 1, 0.05 do if not on() then return end; pan = k * k * (3 - 2 * k); task.wait(0.03) end end)
	head.Visible = false; if not to("up", 1, 1) then return end
	result(answer); task.spawn(to, "bu", 0.45, 2)
	local _, g = L.grade(answer[1]); task.spawn(to, "ch", g == 3 and 1 or g == 2 and 0.55 or 0.15, 1.5)
end
quit.Activated:Connect(function() if opened and ph then Request:FireServer("ritualQuit"); shut() end end)
again.Activated:Connect(function() if res.Visible and again:GetAttribute("Can") then res.Visible = false; Request:FireServer("yantTake", id) end end)
use.Activated:Connect(function()
	if not res.Visible then return end
	res.Visible = false; Request:FireServer("ritualQuit"); local on = false; for _, k in pairs(wearing or {}) do if k == id then on = true end end; if not on then Request:FireServer("yantWear", id) end
	local my, d = id, def; shut(); local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart"); if r then Y.seal(r.Position - V3(0, 2.9, 0), 9, my, d.color, 2.6); Fx.burst(r.Position, 34, d.color, { speed = 30, size = 1.2 }); Fx.sound("draw", r, 0.6) end
end)

---------------- ยันต์ขลัง 90 ขึ้นไป: ลายเรืองแสงบนหลังตอนร่าย ----------------
local function shine(char, y)
	local ut = char and char:FindFirstChild("UpperTorso"); local a = y.image == 0 and Y.art(y.id); if not ut or not (a or y.image ~= 0) or (ut.Position - cam.CFrame.Position).Magnitude > 120 then return end
	local p = Fx.part(V3(1.9, 1.9, 0.02), ut.CFrame, WHITE, 1); p.Anchored = false; p.Massless = true; local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0, w.Parent = ut, p, CFrame.new(0, 0, ut.Size.Z / 2 + 0.34), p
	local sg = U.new("SurfaceGui", { Face = Enum.NormalId.Back, SizingMode = Enum.SurfaceGuiSizingMode.FixedSize, CanvasSize = V2(400, 400), LightInfluence = 0, Brightness = 2.2 }, p)
	for i, q in ipairs({ { 1.06, 0.5 }, { 1, 0 } }) do local l = U.new("ImageLabel", { BackgroundTransparency = 1, AnchorPoint = MID, Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(q[1], q[1]), ImageColor3 = i == 1 and y.color or y.color:Lerp(WHITE, 0.4), ImageTransparency = 1 }, nil); if a then l.ImageContent = Content.fromObject(a) else l.Image = "rbxassetid://" .. y.image end; l.Parent = sg; Tween:Create(l, TweenInfo.new(0.25), { ImageTransparency = q[2] }):Play(); task.delay(2.4, function() Tween:Create(l, TweenInfo.new(0.6), { ImageTransparency = 1 }):Play() end) end
	Debris:AddItem(p, 3.1)
end
Event.OnClientEvent:Connect(function(kind, a, b, c, d, e, f)
	if kind == "state" then look = a.look and Wardrobe.clean(a.look) or look; wearing = a.yant and a.yant.wear
	elseif kind == "ritual" then run(a, opened and id == a)
	elseif kind == "ritualdone" then answer = { b, c, d, e, f }
	elseif kind == "ritualend" then shut()
	elseif kind == "ritualseal" then local r = a.Character and a.Character:FindFirstChild("HumanoidRootPart"); if r then Y.seal(r.Position - V3(0, 2.9, 0), 9, b, L.list[b].color, 2.6) end
	elseif kind == "yant" and type(c) == "table" and c.hot then shine(a.Character, L.list[b]) end
end)
