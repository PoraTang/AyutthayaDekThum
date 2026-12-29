-- พม่าบุกกรุงฝั่งผู้เล่น: แถบเลือดด่าน ป้ายชี้ทางไปด่าน เสียงกลองศึก   กติกาอยู่ที่ src/server/Siege.lua
local RS, Players, Run, Tween, Debris = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("RunService"), game:GetService("TweenService"), game:GetService("Debris")
local Shared = RS:WaitForChild("Shared")
local X, QG = require(Shared:WaitForChild("Siege")), require(Shared:WaitForChild("QuestGuide"))
local U, Fx = require(script.Parent:WaitForChild("UI")), require(script.Parent:WaitForChild("Fx"))
local me = Players.LocalPlayer
local V2, V3, OFF, C = Vector2.new, Vector3.new, UDim2.fromOffset, Color3.fromRGB
local CEN, RIGHT = Enum.TextXAlignment.Center, Enum.TextXAlignment.Right
local WARM = C(255, 150, 90)
local gui, root = U.gui("Siege", 2); gui.IgnoreGuiInset = true
local box = U.panel({ AnchorPoint = V2(0.5, 0), Position = UDim2.new(0.5, 0, 0, 62), Size = OFF(430, 74), BackgroundTransparency = 0.25, Visible = false }, root)
local name = U.label({ Position = OFF(14, 6), Size = OFF(250, 24), FontFace = U.font, TextSize = 18, TextColor3 = WARM, TextWrapped = false, Text = "พม่าบุกกรุง" }, box)
local side = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 6), Size = OFF(200, 24), TextXAlignment = RIGHT, FontFace = U.font, TextSize = 16, TextWrapped = false, Text = "" }, box)
local back = U.round(U.new("Frame", { Position = OFF(14, 34), Size = UDim2.new(1, -28, 0, 9), BackgroundColor3 = Color3.new(), BackgroundTransparency = 0.45 }, box), 4)
local fill = U.round(U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = U.gold }, back), 4)
local foot = U.label({ Position = OFF(14, 47), Size = OFF(270, 20), TextSize = 15, TextWrapped = false, Text = "" }, box)
local mine = U.label({ AnchorPoint = V2(1, 0), Position = UDim2.new(1, -14, 0, 47), Size = OFF(130, 20), TextXAlignment = RIGHT, TextSize = 15, TextWrapped = false, TextColor3 = U.green, Text = "" }, box)
-- ป้ายลอยเหนือด่าน เห็นจากไกล
local spot = Instance.new("Attachment"); spot.WorldPosition = X.POST + V3(0, 33, 0); spot.Parent = workspace.Terrain
local sign = U.new("BillboardGui", { Size = OFF(150, 58), AlwaysOnTop = true, Adornee = spot, LightInfluence = 0, Enabled = false, ResetOnSpawn = false }, gui)
local dot = U.round(U.new("Frame", { AnchorPoint = V2(0.5, 0), Position = UDim2.fromScale(0.5, 0), Size = OFF(28, 28), BackgroundColor3 = C(196, 38, 30) }, sign), 14); U.new("UIStroke", { Color = U.gold, Thickness = 2 }, dot)
U.label({ Size = UDim2.fromScale(1, 1), TextXAlignment = CEN, FontFace = U.font, TextSize = 20, Text = "!" }, dot)
local far = U.label({ Position = OFF(0, 32), Size = UDim2.new(1, 0, 0, 22), TextXAlignment = CEN, FontFace = U.font, TextSize = 15, TextWrapped = false, TextStrokeTransparency = 0.3, Text = "" }, sign)

local s = nil
local function read()
	local v = workspace:GetAttribute("Siege"); if not v then s = nil; return end
	local p = v:split(";"); s = { stage = p[1], wave = tonumber(p[2]), of = tonumber(p[3]), hp = tonumber(p[4]), max = tonumber(p[5]), left = tonumber(p[6]), till = tonumber(p[7]) }
end
workspace:GetAttributeChangedSignal("Siege"):Connect(read); read()
local function away() local r = me.Character and me.Character:FindFirstChild("HumanoidRootPart"); if not r then return 1e6, V3() end; local d = r.Position - X.POST; return V3(d.X, 0, d.Z).Magnitude, r.Position end
local function draw()
	local on = s ~= nil and me:GetAttribute("HudPlay") == true and not me:GetAttribute("WarGate") and not me:GetAttribute("Upgrading") and not me:GetAttribute("Duel"); box.Visible = on; if not on then sign.Enabled = false; if me:GetAttribute("TopPad") then me:SetAttribute("TopPad", nil) end; return end
	local chief = false; for _, m in ipairs(workspace:FindFirstChild("Enemies") and workspace.Enemies:GetChildren() or {}) do local r = m:GetAttribute("Boss") and m.PrimaryPart; if r and (r.Position - workspace.CurrentCamera.CFrame.Position).Magnitude < 125 then chief = true end end
	local pad = chief and 46 or 0; box.Position = UDim2.new(0.5, 0, 0, 62 + pad); me:SetAttribute("TopPad", 26 + pad) -- หลบหลอดเลือดบอสที่อยู่บนสุด
	local d, from = away(); local close = d < X.NEAR; local t = math.max(0, math.ceil(s.till - workspace:GetServerTimeNow()))
	sign.Enabled = d > 45 and s.stage ~= "won" and s.stage ~= "lost"; far.Text = "ด่านหน้ากรุง  " .. QG.meters(d) .. " ม."
	local fight = s.stage == "fight" or s.stage == "boss"
	side.Text = s.stage == "warn" and "ทัพมาถึงใน " .. t .. " วิ" or s.stage == "rest" and "ระลอกต่อไป " .. t .. " วิ" or fight and (s.stage == "boss" and "นายกองหน้า" or "ระลอก " .. s.wave .. "/" .. s.of) or ""
	local v = s.max > 0 and s.hp / s.max or 1; fill.Size = UDim2.fromScale(math.clamp(v, 0, 1), 1); fill.BackgroundColor3 = v < 0.35 and U.red or v < 0.6 and WARM or U.gold
	foot.Text = s.stage == "won" and "รักษาด่านไว้ได้แล้ว" or s.stage == "lost" and "ด่านแตกแล้ว" or not close and "ไปช่วยที่ด่าน ทางทิศ" .. QG.direction(from, X.POST) .. " " .. QG.meters(d) .. " ม." or "ด่านหน้ากรุง " .. s.hp .. "/" .. s.max .. (fight and "  ·  เหลือศัตรู " .. s.left or "")
	mine.Text = (me:GetAttribute("SiegePts") or 0) > 0 and "ผลงาน " .. me:GetAttribute("SiegePts") .. " แต้ม" or ""
end
task.spawn(function() while true do draw(); task.wait(0.2) end end)

---------------- เสียงและแรงกระแทก ----------------
local function drum()
	if me:GetAttribute("WarGate") then return end
	local v = away() < 700 and 0.7 or 0.35
	for i, gap in ipairs({ 0, 0.55, 0.28, 0.28, 0.55, 0.28, 0.28 }) do
		task.wait(gap); local q = Instance.new("Sound"); q.SoundId, q.Volume, q.PlaybackSpeed, q.Parent = "rbxasset://sounds/impact_explosion_03.mp3", v * (i % 3 == 1 and 1 or 0.7), i % 3 == 1 and 0.62 or 0.78, workspace; q:Play(); Debris:AddItem(q, 3)
	end
end
local last = 0
RS:WaitForChild("Event").OnClientEvent:Connect(function(kind, what, at)
	if kind ~= "siege" then return end
	if what == "drum" then drum()
	elseif what == "hit" and away() < 160 then
		Fx.burst(at, 7, C(176, 134, 86)); if os.clock() - last > 0.25 then last = os.clock(); Fx.sound("stick", at, 0.7) end
		fill.BackgroundTransparency = 0.6; Tween:Create(fill, TweenInfo.new(0.3), { BackgroundTransparency = 0 }):Play()
	end
end)
