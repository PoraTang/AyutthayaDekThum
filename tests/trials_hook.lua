
-- เฉพาะไฟล์ทดสอบ: ตัวเล่นอัตโนมัติ เล่นแต่ละด่านด้วยการเดิน กระโดด ว่ายจริง  TrTest = "bot:tiger" "stop" "fits"
local goal, bot, jumpAt, strikes, wayS, wayN, pearlAt = nil, nil, 0, {}, nil, 0, {}
Event.OnClientEvent:Connect(function(ev, kind, id, d)
	if ev ~= "trial" then return end
	if kind == "strike" then table.insert(strikes, d) elseif kind == "path" then wayS = nil; task.delay(0.8 + #d.way * 0.45 + 1.2, function() wayS, wayN = d.way, 1 end) elseif kind == "drop" then wayS = nil elseif kind == "pearls" then pearlAt = table.clone(d.list) elseif kind == "pearl" then pearlAt[d.i] = nil elseif kind == "info" and d.node then wayN = d.node end
	if kind == "win" or kind == "lose" then bot, goal = nil, nil; print("INFO rror client " .. kind .. " " .. id .. " " .. tostring(d and d.text)) end
end)
me:GetAttributeChangedSignal("LogHits"):Connect(function() print("INFO rror log hit at " .. tostring(rootPart().Position - V3(800, 0, -1990))) end)
local function hop() local h = me.Character.Humanoid; if os.clock() > jumpAt then jumpAt = os.clock() + 0.5; h:ChangeState(Enum.HumanoidStateType.Jumping) end end
local L = { { 21, 4.4 }, { 10, 10 }, { -1.5, 15.6 }, { -13, 21.2 }, { -23, 26.8 }, { -12, 32.4 }, { -0.5, 38 }, { 11, 43.6 } }
local BOT = {}
function BOT.tiger(r) -- ยืนชิดผาบนชั้น ถ้าไม่มีซุงผ่านทางจึงกระโดดไปชั้นถัดไป
	local c = V3(800, 0, -1990); local p = r.Position - c; local at = 0; for i, l in ipairs(L) do if math.abs(p.X - l[1]) < 5.3 and p.Y > l[2] + 1.5 and p.Y < l[2] + 5 then at = i end end
	if p.Y > 50.5 then return c + V3(11, 53, 2) end
	local air = me.Character.Humanoid.FloorMaterial == Enum.Material.Air
	if air and BOT.to then return BOT.to end
	local n = L[at + 1]; if not n then BOT.to = c + V3(11, 53, 10); hop(); return BOT.to end
	local from = L[at] or { 25, 0 }
	for k = 1, TM.LOGS do for q = 0, 8 do local x, y = TM.log(k, now() + q * 0.12); if x and (math.abs(x - n[1]) < 9 or math.abs(x - from[1]) < 9) and y > from[2] - 4 and y < n[2] + 22 then BOT.to = nil; return c + V3(from[1], 0, at == 0 and 32 or 18) end end end
	local s = n[1] > from[1] and 1 or -1; local to = c + V3(n[1], n[2] + 3, 21.6)
	if at == 0 then if (flat(to - r.Position)).Magnitude < 8 then BOT.to = to; hop() end; return to end
	if s * (p.X - from[1]) > 3 then BOT.to = to; hop() end; return to
end
function BOT.fire(r) -- ยืนกลางแผ่นที่ดับ พอสลับก็ก้าวไปแผ่นหน้า
	local m = place("fire"); local v0 = m:FindFirstChild("Vent_0_1", true).Position; local p = r.Position; local t = now(); local i = math.floor((p.X - v0.X) / 6.2 + 0.5)
	if i >= 4 and (i > 4 or not TM.fireOn(4, 1, t)) and p.X > v0.X + 4 * 6.2 - 0.8 then if p.X < 297 then hop() end; return m:FindFirstChild("Goal", true).Position end
	i = math.clamp(i, -1, 4); local left = TM.FIRE - t % TM.FIRE
	if i < 4 and (i + 1 + 1 + math.floor(t / TM.FIRE)) % 2 == 1 and left > 0.7 then return V3(v0.X + (i + 1) * 6.2, p.Y, v0.Z) end
	return V3(v0.X + i * 6.2, p.Y, v0.Z)
end
function BOT.shade(r) local w = place("shade"):FindFirstChild("Way_" .. (wayN + 1), true); return w and w.Position end
function BOT.stone(r)
	if not wayS then return end
	local q = wayS[wayN]; local g; if q then g = tile(q[1], q[2]).Position; if flat(g - r.Position).Magnitude < 1.3 then wayN += 1 end else g = place("stone"):FindFirstChild("Goal", true).Position end
	return g
end
local lastShot = 0
function BOT.hawk(r)
	local a = aim; if a and a.at and not a.shot and now() > a.t0 + 1.2 and os.clock() - lastShot > 0.5 then
		lastShot = os.clock(); local cam = workspace.CurrentCamera; local v = cam:WorldToViewportPoint(a.at)
		if v.Z < 0 then cam.CameraType = Enum.CameraType.Custom; r.CFrame = CFrame.lookAt(r.Position, V3(a.at.X, r.Position.Y, a.at.Z)); cam.CFrame = CFrame.lookAt(cam.CFrame.Position, a.at); v = cam:WorldToViewportPoint(a.at) end
		if a.i == 3 then v += V3(260, 0, 0) end; shoot(V2(v.X, v.Y)) -- เป้าที่ 3 ตั้งใจยิงพลาด
	end
end
function BOT.naga(r) local best, bd; for _, p in pairs(pearlAt) do local d = (p - r.Position).Magnitude; if not bd or d < bd then best, bd = p, d end end; return best end
local plan, seenN = nil, -1
function BOT.bolt(r) -- เห็นวงแดงแล้วเลือกจุดปลอดภัยที่ใกล้ที่สุด วิ่งไปจนถึง
	local c = place("bolt"):FindFirstChild("Arena", true).Position
	if #strikes ~= seenN then
		seenN = #strikes; local t = now(); local best, bs
		for ring_ = 0, 7 do for k = 0, 15 do
			local a = k * math.pi / 8; local p = r.Position + V3(math.cos(a), 0, math.sin(a)) * ring_ * 2; local s = ring_ + flat(p - c).Magnitude * 0.06
			if flat(p - c).Magnitude > 29 then s += 50 end
			for _, d in ipairs(strikes) do if d.at > t then for _, q in ipairs(d.list) do if flat(p - q).Magnitude < 7 then s += 20 end end end end
			if not bs or s < bs then best, bs = p, s end
		end end
		plan = best
	end
	return plan
end
Run:BindToRenderStep("TrialBot", Enum.RenderPriority.Input.Value + 6, function()
	local r = rootPart(); if not (bot and r and BOT[bot]) then return end
	local ok, g = pcall(BOT[bot], r); if not ok then print("INFO rror bot " .. tostring(g)); bot = nil; return end
	if g then local d = g - r.Position; if bot ~= "naga" then d = flat(d) end; me.Character.Humanoid:Move(d.Magnitude > 0.7 and d.Unit or V3(0, 0, 0)) end
end)
workspace:GetAttributeChangedSignal("TrTest"):Connect(function()
	local c, v = (workspace:GetAttribute("TrTest") or ""):match("(%a+):?(.*)")
	if c == "bot" then bot = v; strikes = {}; plan, seenN = nil, -1 elseif c == "stop" then bot = nil
	elseif c == "fits" then local cut = {}; for _, l in ipairs(gui:GetDescendants()) do if (l:IsA("TextLabel") or l:IsA("TextButton")) and l.Visible and l.Text ~= "" and not l.TextFits then table.insert(cut, l.Text) end end; print((#cut == 0 and "PASS " or "FAIL ") .. "trial text " .. tostring(on) .. "  " .. table.concat(cut, " | ")) end
end)

-- กันจอยหรือเมาส์จริงของเครื่องเข้ามาปนตอนทดสอบ
task.spawn(function()
	local list = { Enum.UserInputType.Gamepad1 }; for _, k in ipairs(Enum.KeyCode:GetEnumItems()) do if k.Name:match("^Button") or k.Name:match("^Thumbstick") or k.Name:match("^DPad") then table.insert(list, k) end end
	game:GetService("ContextActionService"):BindActionAtPriority("TestSink", function() return Enum.ContextActionResult.Sink end, false, 1e5, table.unpack(list))
	pcall(function() require(me:WaitForChild("PlayerScripts"):WaitForChild("PlayerModule", 10)):GetControls():Disable() end)
end)
