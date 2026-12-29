-- พิธีลงยันต์ฝั่งเซิร์ฟเวอร์: เริ่ม รับคะแนน และเลิก  ของกับเงินหักตอนลงเสร็จเท่านั้น (ฉากและมินิเกมอยู่ใน client/Ritual.client.lua)
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")
local G = require(RS.Shared.GameData)
local L = require(RS.Shared.Yantra)
local P = require(script.Parent.Profiles)
local F = require(script.Parent.Fight)
local M = require(script.Parent.Mounts)
local Y = require(script.Parent.Yantra)
local R = { MIN = 18, MAX = 240 } -- วินาที: เร็วกว่านี้เล่นไม่จบจริง / ช้ากว่านี้ถือว่าเลิก
local on = {} -- ผู้เล่น -> { id, t0, night, root }

local block = F.block
function F.block(plr, ...) if on[plr] then return 0 end; return block(plr, ...) end -- ระหว่างพิธีไม่โดนตี
function R.stop(plr)
	local s = on[plr]; if not s then return end
	on[plr] = nil; plr:SetAttribute("Ritual", nil)
	if s.root.Parent then s.root.Anchored = false end
	F.guardTime(plr, 3) -- เผื่อเวลาให้ตั้งตัวก่อนศัตรูตี
	return s
end
function R.start(plr, id)
	local old = on[plr]; if old and not old.done or not Y.may(plr, id) then return end
	local c = plr.Character; local hum, root = c and c:FindFirstChildOfClass("Humanoid"), c and c:FindFirstChild("HumanoidRootPart")
	if not (hum and root) or hum.Health <= 0 or (root.Anchored and not old) or plr:GetAttribute("Dressing") then return end
	if M.riding[plr] or hum.SeatPart then P.notify(plr, "ลงจากพาหนะก่อน จึงลงยันต์ได้", "bad"); return end
	local s = { id = id, t0 = os.clock(), night = G.isNight(Lighting.ClockTime), root = root }
	on[plr] = s; root.Anchored = true; plr:SetAttribute("Ritual", id)
	hum.Died:Once(function() if on[plr] == s then R.stop(plr); RS.Event:FireClient(plr, "ritualend") end end)
	task.delay(R.MAX, function() if on[plr] == s then R.stop(plr); RS.Event:FireClient(plr, "ritualend") end end)
	RS.Event:FireClient(plr, "ritual", id)
	return true
end
function R.finish(plr, score)
	local s = on[plr]
	if not s or s.done or type(score) ~= "number" or score ~= score or os.clock() - s.t0 < R.MIN then return end
	score = math.clamp(math.floor(score + 0.5), 0, 100)
	local d = P.get(plr); local free, again = P.free(plr), P.yantState(plr).own[s.id] ~= nil
	local ok = Y.take(plr, s.id, score, s.night); s.done = true -- ยังคุ้มครองอยู่จนกว่าจะปิดหน้าผลลัพธ์
	if not ok then R.stop(plr); RS.Event:FireClient(plr, "ritualend"); return end
	RS.Event:FireClient(plr, "ritualdone", s.id, score, L.score(P.yantState(plr).own[s.id]), not free and L.fee(s.id) or 0, d.money, again)
	for _, o in ipairs(Players:GetPlayers()) do if o ~= plr then RS.Event:FireClient(o, "ritualseal", plr, s.id) end end
	return true
end
Players.PlayerRemoving:Connect(function(plr) on[plr] = nil end)
return R
