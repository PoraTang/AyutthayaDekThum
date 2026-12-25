-- เครื่องมือสร้าง UI ที่ใช้ร่วมกัน แก้สีหรือฟอนต์ที่นี่ที่เดียว
local U = {}
U.bg, U.bg2, U.gold, U.text, U.dim, U.red, U.green = Color3.fromRGB(38, 22, 17), Color3.fromRGB(64, 36, 26), Color3.fromRGB(224, 176, 84), Color3.fromRGB(250, 238, 214), Color3.fromRGB(196, 174, 146), Color3.fromRGB(196, 62, 48), Color3.fromRGB(104, 168, 88)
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
	U.round(f, 10); U.new("UIStroke", { Color = U.gold, Thickness = 1.5, Transparency = 0.35 }, f)
	f.Parent = parent
	return f
end
function U.label(props, parent)
	local l = U.new("TextLabel", { BackgroundTransparency = 1, TextColor3 = U.text, FontFace = U.fontBody, TextSize = 16, TextXAlignment = Enum.TextXAlignment.Left, TextWrapped = true }, nil)
	for k, v in pairs(props) do l[k] = v end
	l.Parent = parent
	return l
end
function U.button(props, parent, fn)
	local b = U.new("TextButton", { BackgroundColor3 = U.bg2, TextColor3 = U.text, FontFace = U.font, TextSize = 17, AutoButtonColor = true, TextWrapped = true }, nil)
	for k, v in pairs(props) do b[k] = v end
	U.round(b, 8); U.new("UIStroke", { Color = U.gold, Thickness = 1, Transparency = 0.45, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b)
	b.Parent = parent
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
