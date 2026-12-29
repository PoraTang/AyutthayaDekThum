-- เครื่องมือสร้าง UI ที่ใช้ร่วมกัน แก้สีหรือฟอนต์ที่นี่ที่เดียว
local Tween = game:GetService("TweenService")
local U = {}
-- แบบ "เรียบใส": พื้นดำใส ตัวหนังสือขาว เน้นด้วยเหลืองทอง
U.bg, U.bg2, U.gold, U.text, U.dim, U.red, U.green = Color3.fromRGB(12, 19, 23), Color3.fromRGB(42, 52, 58), Color3.fromRGB(255, 207, 90), Color3.fromRGB(243, 246, 247), Color3.fromRGB(176, 188, 194), Color3.fromRGB(240, 74, 58), Color3.fromRGB(176, 236, 140)
local UIS = game:GetService("UserInputService")
U.touch = UIS.TouchEnabled and not UIS.MouseEnabled
U.ink = Color3.fromRGB(26, 20, 8) -- ตัวหนังสือบนปุ่มเหลือง
U.font = Font.new("rbxasset://fonts/families/Sarabun.json", Enum.FontWeight.Bold)
U.fontBody = Font.new("rbxasset://fonts/families/Sarabun.json", Enum.FontWeight.Medium)
function U.new(cls, props, parent)
	local i = Instance.new(cls)
	if i:IsA("GuiObject") then i.BorderSizePixel = 0 end
	for k, v in pairs(props) do i[k] = v end
	i.Parent = parent
	return i
end
function U.round(i, r) U.new("UICorner", { CornerRadius = UDim.new(0, r or 8) }, i); return i end
function U.panel(props, parent)
	local f = U.new("Frame", { BackgroundColor3 = U.bg, BackgroundTransparency = 0.12 }, nil)
	for k, v in pairs(props) do f[k] = v end
	U.round(f, 14)
	f.Parent = parent
	return f
end
function U.label(props, parent)
	local l = U.new("TextLabel", { BackgroundTransparency = 1, TextColor3 = U.text, FontFace = U.fontBody, TextSize = 16, TextXAlignment = Enum.TextXAlignment.Left, TextWrapped = true }, nil)
	for k, v in pairs(props) do l[k] = v end
	-- จอมือถือเล็ก ตัวหนังสือเล็กต้องขยายให้อ่านออก
	if U.touch and l.TextSize <= 17 then l.TextSize = l.TextSize + (l.TextSize <= 15 and 3 or 2) end
	l.Parent = parent
	return l
end
-- ข้อความลอยบนฉาก: มีขอบมืดบาง ๆ ให้อ่านออกทุกพื้นหลัง
function U.float(props, parent)
	local l = U.label(props, parent)
	l.TextStrokeTransparency, l.TextStrokeColor3 = 0.55, Color3.new()
	return l
end
-- หลอดบาง: คืนแถบสีที่ปรับ Size ได้
function U.slim(props, color, parent)
	local b = U.new("Frame", { BackgroundColor3 = Color3.new(), BackgroundTransparency = 0.5 }, nil)
	for k, v in pairs(props) do b[k] = v end
	U.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, b)
	local f = U.new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = color }, b)
	U.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, f)
	b.Parent = parent
	return f, b
end
function U.button(props, parent, fn)
	local b = U.new("TextButton", { BackgroundColor3 = U.bg2, TextColor3 = U.text, FontFace = U.font, TextSize = 17, AutoButtonColor = true, TextWrapped = true }, nil)
	for k, v in pairs(props) do b[k] = v end
	U.round(b, 10)
	b.Parent = parent
	local z = U.new("UIScale", {}, b)
	local function size(v) Tween:Create(z, TweenInfo.new(0.1), { Scale = v }):Play() end
	b.MouseEnter:Connect(function() size(1.05) end); b.MouseLeave:Connect(function() size(1) end)
	b.MouseButton1Down:Connect(function() size(0.95) end); b.MouseButton1Up:Connect(function() size(1) end)
	if fn then b.Activated:Connect(fn) end
	return b
end
function U.gui(name, order)
	local g = U.new("ScreenGui", { Name = name, ResetOnSpawn = false, DisplayOrder = order or 1, ZIndexBehavior = Enum.ZIndexBehavior.Sibling }, game:GetService("Players").LocalPlayer:WaitForChild("PlayerGui"))
	local root = U.new("Frame", { Name = "Root", BackgroundTransparency = 1 }, g)
	local s = U.new("UIScale", {}, root)
	local function fit()
		local v = workspace.CurrentCamera.ViewportSize
		s.Scale = math.clamp(math.min(v.X / 1180, v.Y / 680), 0.55, 1.15)
		root.Size = UDim2.fromScale(1 / s.Scale, 1 / s.Scale)
	end
	workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(fit); fit()
	return g, root, s
end
return U
