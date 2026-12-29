-- แต่งตัว: ผู้เล่นใหม่ต้องแต่งตัวก่อนเริ่มเล่น หลังจากนั้นใส่ชุดที่บันทึกไว้ให้ทุกครั้งที่เกิด
local RS = game:GetService("ReplicatedStorage")
local W = require(RS.Shared.Wardrobe)
local Look = require(RS.Shared.Look)
local P = require(script.Parent.Profiles)
local M = require(script.Parent.Mounts)
local C = require(script.Parent.Cannons)
local D = {}
local last = {}

local function hold(plr, char, on)
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if root then root.Anchored = on end
	plr:SetAttribute("Dressing", on or nil)
end
local worn = setmetatable({}, { __mode = "k" }) -- หุ่นที่ตัวละครนี้ใช้อยู่
local function wear(plr, char)
	local d, hum = P.get(plr), char:FindFirstChildOfClass("Humanoid")
	if not d or not hum or plr.Character ~= char then return end
	local look = W.clean(d.look)
	if worn[char] ~= look.body then
		local hp = hum.Health / math.max(hum.MaxHealth, 1)
		local ok, err = pcall(hum.ApplyDescription, hum, Look.desc(look))
		if ok then worn[char] = look.body; hum.Health = hp * hum.MaxHealth else warn("เปลี่ยนหุ่นไม่สำเร็จ: " .. tostring(err)) end
	end
	if char.Parent then Look.apply(char, look, nil, P.armor and P.armor(plr)) end
end
function D.refresh(plr) if plr.Character and P.get(plr) and P.get(plr).look then wear(plr, plr.Character) end end
-- เรียกทุกครั้งที่ตัวละครเกิด
function D.character(plr, char)
	local d = P.get(plr)
	if not d then return end
	if not d.look then hold(plr, char, true) end
	while plr.Character == char and not char:IsDescendantOf(workspace) do task.wait() end -- เปลี่ยนหุ่นได้ต่อเมื่อเข้าฉากแล้ว
	wear(plr, char)
end
-- ผู้เล่นกดยืนยันชุด
function D.choose(plr, t)
	local d, char = P.get(plr), plr.Character
	if not d or os.clock() - (last[plr] or 0) < 0.5 then return end
	last[plr] = os.clock()
	d.look = W.clean(t)
	if d.armor then d.armor = nil; P.applyLevel(plr); P.push(plr) end -- แต่งตัวใหม่ = ถอดชุดพิเศษให้เห็นเสื้อที่เลือก
	if char then
		local hum = char:FindFirstChildOfClass("Humanoid")
		M.dismount(plr); C.release(plr)
		if hum and hum.SeatPart then hum.Sit = false; task.wait(0.2) end
		wear(plr, char)
		if plr:GetAttribute("Dressing") then hold(plr, char, false) end
	end
	return true
end
game:GetService("Players").PlayerRemoving:Connect(function(plr) last[plr] = nil end)
return D
