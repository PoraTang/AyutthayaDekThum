-- แพข้ามฟาก: กดปุ่มที่ท่าเพื่อข้ามหรือเรียกแพกลับ ข้ามฟรี ขึ้นได้ทั้งคน ม้า และเกวียน
local RS, CS = game:GetService("ReplicatedStorage"), game:GetService("CollectionService")
local FM = require(RS.Shared.FerryMath)
local F = {}
local raft, home
local function now() return workspace:GetServerTimeNow() end
local function gates()
	local side, go = raft:GetAttribute("Side"), raft:GetAttribute("T0") > 0
	for n, open in pairs({ GateA = side == 0 and not go, GateB = side == 1 and not go }) do raft[n].CanCollide = not open; raft[n .. "Bar"].Transparency = open and 1 or 0 end
end
local function cfAt(t) return home + FM.offset(raft, t) end
-- รถที่จอดว่างบนแพ จดตำแหน่งเทียบแพไว้ให้เลื่อนไปด้วยกัน
function F.adopt(m)
	if not raft or raft:GetAttribute("T0") == 0 or m:GetAttribute("Ferry") then return end
	local cf, r = cfAt(now()), m.PrimaryPart
	if FM.on(cf, r.Position) then m:SetAttribute("Ferry", cf:ToObjectSpace(r.CFrame)) end
end
function F.busy(m) return m:GetAttribute("Ferry") ~= nil end
function F.press(plr)
	local c = plr.Character; local r = c and c:FindFirstChild("HumanoidRootPart"); if not raft or not r or raft:GetAttribute("T0") > 0 then return end
	local a, b = home.Position, home.Position + Vector3.new(raft:GetAttribute("DX"), 0, raft:GetAttribute("DZ"))
	if math.min((r.Position - a).Magnitude, (r.Position - b).Magnitude) > 75 then return end
	local go = now() + FM.WAIT
	raft:SetAttribute("T0", go); gates()
	task.delay(FM.WAIT, function() for _, m in ipairs(CS:GetTagged("Vehicle")) do if m.PrimaryPart and m.PrimaryPart.Anchored then F.adopt(m) end end end)
	task.delay(FM.WAIT + FM.TIME, function()
		local side = 1 - raft:GetAttribute("Side")
		local cf = home + Vector3.new(raft:GetAttribute("DX") * side, 0, raft:GetAttribute("DZ") * side)
		raft:PivotTo(cf * raft.PrimaryPart.PivotOffset); raft:SetAttribute("Side", side); raft:SetAttribute("T0", 0)
		for _, m in ipairs(CS:GetTagged("Vehicle")) do local rel = m:GetAttribute("Ferry"); if rel then m.PrimaryPart.CFrame = cf * rel; m:SetAttribute("Ferry", nil) end end
		gates()
	end)
end
function F.start()
	raft = CS:GetTagged("Ferry")[1]; if not raft then return end
	home = raft.PrimaryPart.CFrame; gates()
	require(script.Parent.Vehicles).ferry = F
end
return F
