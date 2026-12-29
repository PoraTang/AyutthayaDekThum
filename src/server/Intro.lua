-- ฉากเปิดเรื่องฝั่งเซิร์ฟเวอร์: ผู้เล่นใหม่แต่งตัวเสร็จแล้วดูหนึ่งครั้ง (ภาพทั้งหมดอยู่ใน Intro.client.lua) ดูซ้ำได้ที่ยายบัว
local RS, Players = game:GetService("ReplicatedStorage"), game:GetService("Players")
local P, E, M, Raid = require(script.Parent.Profiles), require(script.Parent.Enemies), require(script.Parent.Mounts), require(script.Parent.Raid)
local I = {}
local LIMIT = 100 -- วินาที รวมเวลาเตรียมฉาก เลยนี้ปล่อยตัวเองกันค้าง
local run = {}
local function play(plr, d)
	local c = plr.Character; local h, r = c and c:FindFirstChildOfClass("Humanoid"), c and c:FindFirstChild("HumanoidRootPart")
	if not (h and r) or h.Health <= 0 then return end
	M.dismount(plr); local key = {}; run[plr] = key; plr:SetAttribute("Intro", true)
	local p = r.Position; r.Anchored = true; r.AssemblyLinearVelocity = Vector3.zero
	c:PivotTo(CFrame.new(p.X, E.groundAt(p.X, p.Z) + h.HipHeight + r.Size.Y / 2, p.Z) * r.CFrame.Rotation)
	RS.Event:FireClient(plr, "intro", d.look)
	task.delay(LIMIT, function() if run[plr] == key then I.done(plr) end end)
end
-- เรียกหลังตัวละครเกิดหรือแต่งตัวเสร็จ
function I.begin(plr)
	local d = P.get(plr); if not d or not d.look or d.intro or plr:GetAttribute("Dressing") or not Raid.newbie(d) then return end
	play(plr, d)
end
function I.ready(plr) local d = P.get(plr); if run[plr] and d then RS.Event:FireClient(plr, "intro", d.look) end end
-- ขอดูอีกครั้งจากยายบัว
function I.again(plr)
	local d = P.get(plr); if not d or not d.look or run[plr] then return end
	if workspace:GetAttribute("SitaRaid") or not Raid.near(plr) then P.notify(plr, "ตอนนี้ยังเล่าไม่ได้ รอให้สงบก่อน", "bad"); return end
	play(plr, d)
end
function I.done(plr)
	if not run[plr] then return end
	run[plr] = nil; plr:SetAttribute("Intro", nil); local d = P.get(plr); if d then d.intro = true end
	local r = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart"); if r then r.Anchored = false end
end
Players.PlayerRemoving:Connect(function(plr) run[plr] = nil end)
-- เกิดใหม่ระหว่างดู: เริ่มนับใหม่
function I.reset(plr) run[plr] = nil; plr:SetAttribute("Intro", nil) end
return I
