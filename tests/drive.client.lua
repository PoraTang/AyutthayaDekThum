game:GetService("RunService"):BindToRenderStep("TestDrive", 2001, function()
	local v = workspace:GetAttribute("TestDrive")
	local c = game:GetService("Players").LocalPlayer.Character
	local h = c and c:FindFirstChildOfClass("Humanoid")
	if v == 1 and h and h.SeatPart and h.SeatPart:IsA("VehicleSeat") then h.SeatPart.ThrottleFloat = 1; h.SeatPart.Throttle = 1 end
end)
-- กล้องสำหรับถ่ายภาพ: Cam = "x,y,z,มองx,มองy,มองz" (ว่าง = กล้องปกติ)
game:GetService("RunService"):BindToRenderStep("TestCam", 2002, function()
	local v = workspace:GetAttribute("Cam")
	local fo = workspace:GetAttribute("Follow"); local ch = game:GetService("Players").LocalPlayer.Character
	if fo and ch and ch:FindFirstChild("HumanoidRootPart") then local p = ch.HumanoidRootPart.Position - Vector3.new(0, 1.5, 0); workspace.CurrentCamera.CFrame = CFrame.lookAt(p + fo, p) return end
	if v and v ~= "" then
		local n = {}; for s in v:gmatch("[^,]+") do table.insert(n, tonumber(s)) end
		workspace.CurrentCamera.CFrame = CFrame.lookAt(Vector3.new(n[1], n[2], n[3]), Vector3.new(n[4], n[5], n[6]))
	end
end)
-- จำลองการกดของผู้เล่น: เซิร์ฟเวอร์ตั้ง attribute แล้วฝั่งผู้เล่นกดให้
local RS, CS, me = game:GetService("ReplicatedStorage"), game:GetService("CollectionService"), game:GetService("Players").LocalPlayer
local function press(p) p:InputHoldBegin(); task.wait(p.HoldDuration + 0.3); p:InputHoldEnd() end
local function click(text)
	for _, b in ipairs(me.PlayerGui:GetDescendants()) do
		if b:IsA("TextButton") and b.Text == text and b.Visible then print("found button " .. text, b.AbsolutePosition, b.AbsoluteSize); return true end
	end
end
workspace:GetAttributeChangedSignal("Press"):Connect(function()
	local what = workspace:GetAttribute("Press")
	local root = me.Character.HumanoidRootPart
	if what == "prompt" then
		local best, bd = nil, 20
		for _, p in ipairs(workspace:GetDescendants()) do
			if p:IsA("ProximityPrompt") and p.Enabled and p.Parent:IsA("BasePart") then local d = (p.Parent.Position - root.Position).Magnitude; if d < bd then best, bd = p, d end end
		end
		if best then press(best) end
		task.wait(0.4); click("รับเควส")
	elseif what == "attack" then local t = me.Character:FindFirstChildOfClass("Tool"); if t then t:Activate() end
	elseif what == "sounds" then
		local ids, res = {}, {}; for _, d in ipairs({ "rbxassetid://12222216", "rbxassetid://12222225", "rbxassetid://12222208", "rbxasset://sounds/impact_water.mp3", "rbxasset://sounds/impact_explosion_03.mp3", "rbxasset://sounds/ouch.ogg", "rbxasset://sounds/action_jump.mp3" }) do local s = Instance.new("Sound"); s.SoundId = d; s.Parent = workspace; task.spawn(function() game:GetService("ContentProvider"):PreloadAsync({ s }); local t0 = os.clock(); while not s.IsLoaded and os.clock() - t0 < 4 do task.wait(0.1) end; print((s.IsLoaded and "PASS " or "FAIL ") .. "sound " .. d .. " " .. s.TimeLength) end) end
	elseif what == "track" then
		local T = require(me.PlayerScripts:WaitForChild("Track"))
		local function ck(n, ok) print((ok and "PASS " or "FAIL ") .. n) end
		if T.id ~= "burma" then T.toggle("burma") end
		task.wait(1); ck("tracking: finished quest points to its giver", T.target ~= nil and T.target.npc == "palace" and T.target.ready and #T.route >= 2)
		T.toggle("blade"); task.wait(1); ck("tracking: switch quest", T.target ~= nil and T.target.resource == true and T.distance > 1500)
		T.toggle("blade"); task.wait(1); ck("tracking: tap again to stop", T.id == nil and T.target == nil)
	elseif what and what:match("^horsewatch") then
		-- ตรวจท่าม้าจากตำแหน่งกีบจริงทุกเฟรม
		local name, secs = what:match("^horsewatch:(%w+):(%d+)")
		local HA = require(me.PlayerScripts:WaitForChild("HorseAnim")); local mm = me.Character:WaitForChild("MountModel"); local rp = RaycastParams.new(); rp.FilterDescendantsInstances, rp.RespectCanCollide = { me.Character }, true
		local worst = ""; local rg = require(RS.Shared.HorseRig).of(mm); local t0, lo, hi, n, bends, air, top, off, pmin, pmax = os.clock(), 9, -9, 0, 0, 0, 0, 0, 99, -99
		while os.clock() - t0 < tonumber(secs) and mm.Parent do
			game:GetService("RunService").Heartbeat:Wait()
			local h = workspace:Raycast(root.Position, Vector3.new(0, -60, 0), rp); local st = HA.state(mm)
			if h and st then
				local low = 99
				for i = 1, 4 do local c = mm["HHoof" .. i]; local y = (c.CFrame * CFrame.new(0, -c.Size.Y / 2, 0)).Position.Y - h.Position.Y; low = math.min(low, y); off = math.max(off, (mm["HLo" .. i].CFrame * Vector3.new(0, -rg.lo / 2, 0) - c.CFrame * Vector3.new(0, rg.foot, 0)).Magnitude) end
				if low < lo then worst = ("%s y=%.1f gap=%.2f at %s"):format(h.Instance:GetFullName(), h.Position.Y, st.gap, tostring(root.Position)) end; n = n + 1; lo, hi = math.min(lo, low), math.max(hi, low); if st.fly then air = air + 1 end; top = math.max(top, st.s)
				local px = me.Character.HumanoidRootPart.CFrame:ToObjectSpace(mm.Body.CFrame):ToOrientation(); pmin, pmax = math.min(pmin, math.deg(px)), math.max(pmax, math.deg(px))
			end
		end
		print(("INFO rror horse %s frames=%d hoofLow=%.2f..%.2f airFrames=%d top=%.0f pitch=%.0f..%.0f jointGap=%.3f worst=%s"):format(name, n, lo, hi, air, top, pmin, pmax, off, worst))
		local ok = n > 20 and lo > -0.45 and off < 0.05 and (name ~= "jump" or (air > 5 and hi > 2)) and (name == "jump" or air == 0)
		print((ok and "PASS " or "FAIL ") .. "horse pose " .. name)
	elseif what and what:match("^gaitwatch") then
		-- ช้าง/ควาย: เท้าที่แตะพื้นต้องอยู่กับที่ (ไม่ไถล) ไม่จมพื้น ข้อไม่หลุด
		local name, secs, want = what:match("^gaitwatch:(%w+):([%d%.]+):([%d%.]+)")
		local HA = require(me.PlayerScripts:WaitForChild("HorseAnim")); local mm = me.Character:WaitForChild("MountModel"); local rg = require(RS.Shared.HorseRig).of(mm)
		local rp = RaycastParams.new(); rp.FilterDescendantsInstances, rp.RespectCanCollide = { me.Character }, true
		local t0, last, slip, go, lo, off, sp, n, up = os.clock(), {}, 0, 0, 9, 0, 0, 0, 0
		while os.clock() - t0 < tonumber(secs) and mm.Parent do
			local dt = game:GetService("RunService").Heartbeat:Wait()
			local h = workspace:Raycast(root.Position, Vector3.new(0, -60, 0), rp); local st = HA.state(mm)
			if h and st then
				n = n + 1; local any = false; local r = root.CFrame; local v = root.AssemblyLinearVelocity; sp = sp + Vector3.new(v.X, 0, v.Z).Magnitude
				for i = 1, 4 do
					local c = mm["HHoof" .. i]; local s = c.CFrame * CFrame.new(0, -rg.foot, 0); local y = s.Position.Y - (r.Position.Y - me.Character.Humanoid.HipHeight - root.Size.Y / 2); lo = math.min(lo, y)
					off = math.max(off, (mm["HLo" .. i].CFrame * Vector3.new(0, -rg.lo / 2, 0) - c.CFrame * Vector3.new(0, rg.foot, 0)).Magnitude)
					local down = y < 0.12 * (rg.size or 1)
					if down then any = true end
					if down and last[i] then local d = (s.Position - last[i]); slip = slip + Vector3.new(d.X, 0, d.Z).Magnitude; go = go + Vector3.new(v.X, 0, v.Z).Magnitude * dt end
					last[i] = down and s.Position or nil
				end
				if not any then up = up + 1 end
			end
		end
		sp = sp / math.max(n, 1)
		do -- คนขี่ห่างจากอานเท่าไร (จุดต่ำสุดของแต่ละชิ้น เทียบกับผิวอาน)
			local G = require(RS.Shared.GameData); local ch = me.Character; local info = G.mounts[ch:GetAttribute("Mount")]; local out = {}
			for _, k in ipairs({ "LowerTorso", "LeftUpperLeg", "RightUpperLeg", "LeftLowerLeg", "RightLowerLeg", "LeftFoot" }) do
				local p = ch[k]; local c = mm.Body.CFrame:ToObjectSpace(p.CFrame); local z = p.Size / 2
				table.insert(out, ("%s %.2f"):format(k, c.Y - math.abs(c.UpVector.Y) * z.Y - math.abs(c.RightVector.Y) * z.X - math.abs(c.LookVector.Y) * z.Z + rg.body.Y - info.lift - 1.6))
			end
			print("INFO rror rider " .. name .. " " .. ch.LowerTorso.Root.ClassName .. " " .. table.concat(out, " "))
		end
		print(("INFO rror gait %s frames=%d speed=%.1f slip=%.0f%% low=%.2f joint=%.3f air=%.0f%%"):format(name, n, sp, 100 * slip / math.max(go, 0.01), lo, off, 100 * up / math.max(n, 1)))
		print(((n > 15 and off < 0.05 and lo > -0.4 and slip / math.max(go, 0.01) < 0.25 and math.abs(sp - tonumber(want)) < 1.5) and "PASS " or "FAIL ") .. "gait " .. name)
	elseif what == "legs" then
		local mm, lo, hi = me.Character.MountModel, 9, -9
		for _ = 1, 40 do game:GetService("RunService").Heartbeat:Wait(); local x = mm.Body.CFrame:ToObjectSpace(mm.HUp1.CFrame):ToOrientation(); lo, hi = math.min(lo, x), math.max(hi, x) end
		print((hi - lo > 0.2 and "PASS " or "FAIL ") .. "elephant legs swing " .. math.floor(math.deg(hi - lo)))
	elseif what == "tire" then require(RS.Shared.GameData).mountStamina.run = 45
	elseif what == "nogui" then
		for _, g in ipairs(me.PlayerGui:GetChildren()) do if g:IsA("ScreenGui") then g.Enabled = false end end
		for _, d in ipairs(me.PlayerGui:GetDescendants()) do if d:IsA("BillboardGui") then d.Enabled = false end end
		pcall(function() game:GetService("StarterGui"):SetCoreGuiEnabled(Enum.CoreGuiType.All, false); game:GetService("StarterGui"):SetCore("TopbarEnabled", false) end)
	elseif what == "horse" then RS.Request:FireServer("horse") end
end)
-- เดินช้า ๆ เหมือนดันคันโยกเบา ๆ
game:GetService("RunService"):BindToRenderStep("TestWalk", 2003, function() local w = workspace:GetAttribute("WalkTest"); if w then me.Character.Humanoid:Move(Vector3.new(0, 0, -w)) end end)
workspace:GetAttributeChangedSignal("JumpNow"):Connect(function() me.Character.Humanoid.Jump = true end)

workspace:GetAttributeChangedSignal("Press"):Connect(function()
	local w = workspace:GetAttribute("Press") or ""; local id = w:match("^person:(.+)")
	local folk = workspace:FindFirstChild("People")
	if id then
		local at, hidden; for _, m in ipairs(CS:GetTagged("NPC")) do if m:GetAttribute("NpcId") == id then at = m.PrimaryPart.Position; hidden = m.PrimaryPart.LocalTransparencyModifier == 1 end end
		local got; for _, m in ipairs(folk:GetChildren()) do local r = m:FindFirstChild("HumanoidRootPart"); if r and at and (r.Position - at).Magnitude < 3 then got = m end end
		print((got and hidden and "PASS " or "FAIL ") .. "person " .. id .. "  parts " .. (got and #got:GetDescendants() or 0) .. " hidden " .. tostring(hidden))
	elseif w == "fps" then
		local St, Run = game:GetService("Stats"), game:GetService("RunService")
		local function m(tag)
			local n, t, h, c, g = 0, 0, 0, 0, 0
			while t < 3 do t = t + Run.RenderStepped:Wait(); n = n + 1; h = h + St.HeartbeatTimeMs; c = c + St.RenderCPUFrameTime; g = g + St.RenderGPUFrameTime end
			print(("PASS load %s  fps %d  heartbeat %.1f ms  render cpu %.1f ms  gpu %.1f ms  people %d  instances %d"):format(tag, n / t, h / n, c / n, g / n, #folk:GetChildren(), #folk:GetDescendants()))
		end
		m("with people"); folk.Parent = nil; task.wait(1.5); m("without people"); folk.Parent = workspace; task.wait(1.5); m("with again")
	elseif w == "walkers" then
		local a = {}; for _, m in ipairs(folk:GetChildren()) do local r = m:FindFirstChild("HumanoidRootPart"); if r then a[m] = r.Position end end
		task.wait(1.5); local n, all = 0, 0; for m, p in pairs(a) do all = all + 1; if m.Parent and (m.HumanoidRootPart.Position - p).Magnitude > 2 then n = n + 1 end end
		print((n >= 3 and "PASS " or "FAIL ") .. "people walk about  " .. n .. " of " .. all)
	end
end)

-- แผ่นท่า: ปั้นร่างเรียงแถวตามเวลา หนึ่งแถวต่อหนึ่งท่า  Press = "sheet:อาวุธ"
do
	local sheet, shown = nil, {}
	workspace:GetAttributeChangedSignal("Press"):Connect(function()
		local id, half = (workspace:GetAttribute("Press") or ""):match("^sheet:([%w_]+):(%d)")
		if not id then return end
		local ps = me.PlayerScripts; local F, M, G = require(ps.Fighter), require(RS.Shared.Moves), require(RS.Shared.GameData)
		if sheet then sheet:Destroy(); shown = {} end
		sheet = Instance.new("Folder"); sheet.Name = "Sheet"; sheet.Parent = workspace
		local st = M.of(G.weapons[id]); local tool = Instance.new("Tool"); tool.RequiresHandle = false; tool:SetAttribute("WeaponId", id)
		local base = me.Character; base.Archivable = true
		local all = { st.draw, unpack(st.steps) }; local rows = {}; for i = 1, 3 do rows[i] = all[(tonumber(half) - 1) * 3 + i] end
		local wall = Instance.new("Part"); wall.Anchored, wall.Size, wall.CFrame, wall.Color, wall.Material, wall.Parent = true, Vector3.new(140, 90, 1), CFrame.new(-60, 80, 72), Color3.fromRGB(92, 100, 112), Enum.Material.SmoothPlastic, sheet
		task.wait(0.2)
		for j, s in ipairs(rows) do for i = 0, 7 do
			local c = base:Clone(); for _, x in ipairs(c:GetDescendants()) do if x:IsA("LuaSourceContainer") or x:IsA("Tool") or x:IsA("Sound") or x.Name == "Arc" or x.Name == "SlashA" or x.Name == "SlashB" then x:Destroy() elseif x:IsA("Folder") and x.Name == "WeaponView" then x:Destroy() end end
			c.HumanoidRootPart.Anchored = true; tool:Clone().Parent = c; c.Humanoid.EvaluateStateMachine = false; c.Humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
			c.Parent = sheet; c:PivotTo(CFrame.new(-60 + (3.5 - i) * 8.2, 60 + (3 - j) * 8.6, 60) * CFrame.Angles(0, math.rad(workspace:GetAttribute("SheetYaw") or 35), 0))
			local f = F.track(c); f.still = true; table.insert(shown, { f = f, s = s, u = 0.06 + i / 7 * 0.66 })
		end end
	end)
	game:GetService("RunService").PreSimulation:Connect(function(dt)
		for _, x in ipairs(shown) do
			local s, f = x.s, x.f
			f.act = { kind = "step", step = s, keys = s.keys, dur = s.dur, speed = 0, t = x.u * s.dur, u = x.u, cut = true, g = 9 }
			local ok, e = pcall(require(me.PlayerScripts.Fighter).step, f, dt, os.clock()); if not ok then warn("sheet error " .. e) end
			if f.main and s.trail and not s.thrust then
				local F = require(me.PlayerScripts.Fighter)
				if not x.made and f.c then x.made = true; if not s.left or s.both then F.cut(f, s) end; if f.off and (s.left or s.both) then F.cut(f, s, true) end end
				for _, r in ipairs(f.ribbons) do r.on = true; r.t = x.u * s.dur end
			end
		end
	end)
end
-- แถวกองโจร: เล่นท่าเดียวกันแล้วหยุดคนละจังหวะ  Press = "foestep:ท่าที่" หรือ "foeflinch"
workspace:GetAttributeChangedSignal("Press"):Connect(function()
	local v = workspace:GetAttribute("Press") or ""; local n = tonumber(v:match("^foestep:(%d)"))
	if not n and v ~= "foeflinch" then return end
	local F = require(me.PlayerScripts.Fighter); local all = {}
	for m, f in pairs(F.foes) do if f.skin and not m:GetAttribute("Boss") and (m:GetPivot().Position - me.Character:GetPivot().Position).Magnitude < 40 then table.insert(all, { m, f }) end end
	table.sort(all, function(a, b) return a[1]:GetPivot().X < b[1]:GetPivot().X end)
	print("INFO foes with bodies " .. #all)
	for i, x in ipairs(all) do
		local m, f = x[1], x[2]
		if n then F.foeAct(m, "swing", 0.46, 0.45); f.act.step = f.skin.st.steps[math.min(n, #f.skin.st.steps)]; f.act.reach = 2; task.delay(0.2 + i * 0.075, function() F.foeStop(m, 2.2) end)
		else F.foeAct(m, "flinch", 0, i > 3 and 0.75 or 0.34); task.delay(((i - 1) % 3 + 1) * (i > 3 and 0.14 or 0.08), function() F.foeStop(m, 2.2) end) end
	end
end)
-- หน้าตีบวก: UpTest = "open:อาวุธ" "strike" "close" "send:อาวุธ"
workspace:GetAttributeChangedSignal("UpTest"):Connect(function()
	local c, v = (workspace:GetAttribute("UpTest") or ""):match("(%w+):?(.*)")
	local function button(t) local g = me.PlayerGui:FindFirstChild("Upgrade"); for _, b in ipairs(g and g:GetDescendants() or {}) do if b:IsA("TextButton") and b.Text == t then return b end end end
	if c == "open" then me:SetAttribute("OpenUpgrade", v); task.wait(0.8)
		local cut = {}; for _, l in ipairs(me.PlayerGui.Upgrade:GetDescendants()) do if l:IsA("TextLabel") and l.Visible and l.Text ~= "" and not l.TextFits then table.insert(cut, l.Text) end end
		print((#cut == 0 and "PASS " or "FAIL ") .. "upgrade text fits " .. v .. "  " .. table.concat(cut, " | "))
	elseif c == "send" or c == "send2" then RS.Request:FireServer("upgrade", v, 0)
	elseif c == "strike" then workspace:SetAttribute("Strike", os.clock())
	elseif c == "close" then workspace:SetAttribute("Strike", -1) end
end)

-- ต้นไม้ละเอียดใกล้กล้อง: นับ และเทียบภาระเครื่องตอนมีกับไม่มี (ใช้กับ tests/trees.server.lua)
workspace:GetAttributeChangedSignal("Press"):Connect(function()
	local w = tostring(workspace:GetAttribute("Press")):match("^trees:(.+)"); if not w then return end
	local box, St, Run = workspace.TreeDetail, game:GetService("Stats"), game:GetService("RunService"); local n, parts = #box:GetChildren(), 0
	for _, f in ipairs(box:GetChildren()) do parts = parts + #f:GetChildren() end
	local function m() local k, t, c, g = 0, 0, 0, 0; while t < 1.6 do t = t + Run.RenderStepped:Wait(); k = k + 1; c = c + St.RenderCPUFrameTime; g = g + St.RenderGPUFrameTime end; return ("fps %d cpu %.1f gpu %.1f draws %d triangles %dk"):format(k / t, c / k, g / k, St.SceneDrawcallCount, St.SceneTriangleCount / 1000) end
	local a = m(); box.Parent = nil; task.wait(0.4); local b = m(); box.Parent = workspace
	print((n > 0 and "PASS " or "FAIL ") .. "detail " .. w .. "  trees " .. n .. " parts " .. parts .. "  with: " .. a .. "  without: " .. b)
end)

-- เกวียน: ล้อหมุนและขาวัวขยับจริงไหม / ลม: ใบขยับจริงไหม และกินเวลาเครื่องเท่าไร (ใช้กับ tests/carts.server.lua)
workspace:GetAttributeChangedSignal("Press"):Connect(function()
	local w, Run = tostring(workspace:GetAttribute("Press")), game:GetService("RunService")
	if w == "cart" then
		local m = me.Character.Humanoid.SeatPart.Parent; local r = m.PrimaryPart; task.wait(0.8); local hub, turn, lo, hi, gap = m.Hub1, 0, 9, -9, 0; local leg; for _, a in ipairs(m:GetChildren()) do if a:IsA("Model") and a:FindFirstChild("HUp1") then leg = a end end
		local base, last = r.CFrame:ToObjectSpace(hub.CFrame).Position, r.CFrame:ToObjectSpace(hub.CFrame); local p0 = r.Position
		for _ = 1, 50 do Run.Heartbeat:Wait(); local now = r.CFrame:ToObjectSpace(hub.CFrame); turn = turn + select(2, (last:Inverse() * now):ToAxisAngle()); last = now; gap = math.max(gap, (now.Position - base).Magnitude); local x = leg.Body.CFrame:ToObjectSpace(leg.HUp1.CFrame):ToOrientation(); lo, hi = math.min(lo, x), math.max(hi, x) end
		local far = (r.Position - p0).Magnitude; print((math.abs(turn * hub:GetAttribute("R") - far) < far * 0.25 + 1 and gap < 0.1 and "PASS " or "FAIL ") .. ("wheel rolls %.1f for %.1f studs, off centre %.2f"):format(turn * hub:GetAttribute("R"), far, gap)); print((hi - lo > 0.3 and "PASS " or "FAIL ") .. ("ox legs swing %.2f"):format(hi - lo))
	elseif w:match("^wind:(.+)") then
		local c, s, n = {}, 0, 0; for _, f in ipairs(workspace.TreeDetail:GetChildren()) do for _, p in ipairs(f:GetChildren()) do if p.Name == "Leaf" then c[p] = p.Position end end end
		local t0, k = os.clock(), 0; while os.clock() - t0 < 1.5 do Run.RenderStepped:Wait(); k = k + 1 end
		for p, a in pairs(c) do local d = (p.Position - a).Magnitude; if d > 0.005 then n = n + 1; s = math.max(s, d) end end
		print((n > 30 and s < 1.5 and "PASS " or "FAIL ") .. ("wind %s: %d leaves move, most %.2f studs, petals %d, fps %d"):format(w, n, s, #workspace.Petals:GetChildren(), k / 1.5))
	end
end)
