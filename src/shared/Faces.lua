-- หน้าตาผู้เล่น: ภาพโปร่งใสซ้อนกันบนหัว (ตา คิ้ว ปาก จมูก ลายหน้า) ภาพมาจาก concepts/player_faces/export.py
-- มีเลขภาพใน FaceIds (อัปโหลดแล้ว) = ใช้ภาพที่อัปโหลด, ยังไม่มี = เครื่องผู้เล่นสร้างภาพเองจาก FaceArt
local Assets, Tags, Run = game:GetService("AssetService"), game:GetService("CollectionService"), game:GetService("RunService")
local Ids = require(script.Parent:WaitForChild("FaceIds"))
local F = { failed = 0 }
local GREY = 0.6 -- ความสว่างของม่านตาในภาพ ต้องหารกลับตอนย้อมสี
function F.iris(hex) local c = Color3.fromHex(hex); return Color3.new(math.min(1, c.R / GREY), math.min(1, c.G / GREY), math.min(1, c.B / GREY)) end

---------------- ภาพ ----------------
local art, ready, wait_, busy = nil, {}, {}, false
local function load()
	art = {}
	for i = 1, 9 do local m = script.Parent:FindFirstChild("FaceArt" .. i); if m then for k, v in pairs(require(m)) do art[k] = v end end end
end
local function make(key)
	if not art then load() end
	if not art[key] then return end
	local E = game:GetService("EncodingService")
	local b = E:DecompressBuffer(E:Base64Decode(buffer.fromstring(art[key])), Enum.CompressionAlgorithm.Zstd)
	local size = Vector2.new(512, 512); local im = Assets:CreateEditableImage({ Size = size }); im:WritePixelsBuffer(Vector2.zero, size, b)
	-- ภาพแบบแก้ได้มีโควตาน้อย แปลงเป็นภาพคงที่แล้วทิ้งตัวแก้
	local ok, res, c = pcall(Assets.CreateDataModelContentAsync, Assets, Content.fromObject(im))
	if ok and typeof(c) == "Content" and c.SourceType ~= Enum.ContentSourceType.None then im:Destroy(); return c end
	F.why = tostring(res); return Content.fromObject(im)
end
-- ทำทีละภาพ ไม่ให้เครื่องกระตุก
local function work()
	if busy then return end
	busy = true
	while true do
		local key, list = next(wait_)
		if not key then break end
		local ok, c = pcall(make, key)
		if ok and c then ready[key] = c else F.failed += 1; F.why = tostring(c); ready[key] = false end
		wait_[key] = nil
		if ready[key] then for _, d in ipairs(list) do if d:GetAttribute("Show") == key then d.TextureContent = ready[key] end end end
		task.wait()
	end
	busy = false
end
-- ให้แผ่นนี้แสดงภาพ key (nil = ซ่อน)
function F.show(d, key)
	d:SetAttribute("Show", key); d.Transparency = key and 0 or 1
	if not key then return end
	if Ids[key] then d.Texture = Ids[key]; return end
	if not Run:IsClient() then return end
	if ready[key] then d.TextureContent = ready[key]
	elseif ready[key] == nil then
		if not wait_[key] then wait_[key] = {} end
		table.insert(wait_[key], d); task.spawn(work)
	end
end
function F.waiting() return next(wait_) ~= nil end

---------------- ประกอบหน้า ----------------
local PLAIN = { oval = true, shut = true, shutf = true } -- ตาที่ไม่มีม่านตาให้ย้อมสี
local function keys(look)
	local n = function(kind) local v = look[kind]; return v and v ~= "none" and kind .. "_" .. v or nil end
	return { Mark = n("mark"), Nose = n("nose"), Mouth = n("mouth"), Iris = not PLAIN[look.eye] and "iris_" .. look.eye or nil, Eye = n("eye"), Brow = n("brow") }
end
local Z = { Mark = 1, Nose = 2, Mouth = 2, Iris = 3, Eye = 4, Brow = 5 }
local ORDER = { "Mark", "Nose", "Mouth", "Iris", "Eye", "Brow" }
function F.put(part, look)
	local k = keys(look)
	for _, n in ipairs(ORDER) do
		local d = Instance.new("Decal"); d.Name, d.Face, d.ZIndex = n, Enum.NormalId.Front, k[n] == "mark_scar" and 6 or Z[n]
		d:SetAttribute("Img", k[n]); F.show(d, k[n])
		if not Ids[k[n] or ""] then Tags:AddTag(d, "FaceArt") end
		d.Parent = part
	end
	F.paint(part, look)
end
function F.paint(part, look)
	local i, b = part:FindFirstChild("Iris"), part:FindFirstChild("Brow")
	if i then i.Color3 = F.iris(look.eyeC) end
	if b then b.Color3 = Color3.fromHex(look.browC) end
end

---------------- สีหน้าตอนสู้ ----------------
local MOODS = {
	fight = { Brow = "brow_angry", Mouth = "mouth_flat" },
	yell = { Brow = "brow_angry", Mouth = "mouth_grit" },
	sad = { Brow = "brow_sad", Mouth = "mouth_frown" },
	hurt = { Brow = "brow_sad", Mouth = "mouth_frown", Eye = "eye_shut", Iris = false },
}
function F.custom(part) return part:FindFirstChild("Mouth") ~= nil end
function F.express(part, name)
	local m = MOODS[name or ""] or {}
	for _, n in ipairs(ORDER) do
		local d = part:FindFirstChild(n)
		if d then local v = m[n]; if v == nil then v = d:GetAttribute("Img") end; F.show(d, v or nil) end
	end
end
return F
