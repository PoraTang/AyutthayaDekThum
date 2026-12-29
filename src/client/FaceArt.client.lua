-- ใส่ภาพหน้าให้ตัวละครที่เซิร์ฟเวอร์แต่งไว้ (ใช้เฉพาะตอนภาพยังไม่ได้อัปโหลด)
local Tags = game:GetService("CollectionService")
local Faces = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Faces"))
local function fill(d) if d:IsA("Decal") then Faces.show(d, d:GetAttribute("Show")) end end
Tags:GetInstanceAddedSignal("FaceArt"):Connect(fill)
for _, d in ipairs(Tags:GetTagged("FaceArt")) do fill(d) end
