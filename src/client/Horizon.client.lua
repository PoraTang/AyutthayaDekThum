-- เขาและแนวต้นไม้ไกล ๆ เป็นชั้น ๆ รอบขอบฟ้า สร้างในเครื่องผู้เล่นและเลื่อนตามกล้อง ไม่มีการชน ไม่มีเงา
local Players = game:GetService("Players")
local Run = game:GetService("RunService")
local cam = workspace.CurrentCamera
local C = Color3.fromRGB
local rng = Random.new(1767)
local folder = Instance.new("Folder"); folder.Name = "Horizon"
local parts, offs, cfs = {}, {}, {}

-- r = ระยะจากกล้อง, n = จำนวน, w = กว้าง, h = สูง (เฉพาะส่วนพ้นดิน), col = สีสองปลาย
local LAYERS = {
	{ r = 2350, n = 20, w = { 1100, 1900 }, h = { 130, 290 }, col = { C(120, 140, 150), C(140, 156, 160) } },
	{ r = 1800, n = 26, w = { 800, 1400 }, h = { 45, 115 }, col = { C(92, 124, 104), C(112, 140, 112) } },
	{ r = 1350, n = 150, w = { 60, 130 }, h = { 10, 30 }, col = { C(66, 98, 58), C(88, 118, 66) } },
}
for _, L in ipairs(LAYERS) do
	for i = 1, L.n do
		local a = (i + rng:NextNumber(-0.35, 0.35)) / L.n * math.pi * 2
		local w, h = rng:NextNumber(L.w[1], L.w[2]), rng:NextNumber(L.h[1], L.h[2])
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
		p.Material, p.Color = Enum.Material.SmoothPlastic, L.col[1]:Lerp(L.col[2], rng:NextNumber())
		p.Size = Vector3.new(w, h * 2, w * 0.3)
		local mesh = Instance.new("SpecialMesh"); mesh.MeshType = Enum.MeshType.Sphere; mesh.Parent = p
		p.Parent = folder
		local pos = Vector3.new(math.cos(a) * L.r, -6, math.sin(a) * L.r)
		table.insert(parts, p); table.insert(offs, CFrame.lookAt(pos, Vector3.new(0, -6, 0)) * CFrame.Angles(0, 0, math.rad(rng:NextNumber(-5, 5) * 40 / math.max(40, w / 20))))
	end
end
folder.Parent = workspace

local last, shown = Vector3.new(1e6, 0, 0), true
Run.RenderStepped:Connect(function()
	local p = cam.CFrame.Position
	local show = p.Y > -20 and not Players.LocalPlayer:GetAttribute("DressRoom")
	if show ~= shown then shown = show; folder.Parent = show and workspace or nil end
	if not show or (p - last).Magnitude < 1 then return end
	last = p
	local at = Vector3.new(p.X, 0, p.Z)
	for i, o in ipairs(offs) do cfs[i] = o + at end
	workspace:BulkMoveTo(parts, cfs, Enum.BulkMoveMode.FireCFrameChanged)
end)
