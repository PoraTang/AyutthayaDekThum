-- ตรวจวงเวียนกลางตลาด  W = จุดเกิด เดินข้ามสะพานสี่ทิศ ขับเกวียนวนรอบ  1 = ภาพกลางวัน  2 = ภาพกลางคืนและภาพรอบ ๆ
local Players, L, RS = game:GetService("Players"), game:GetService("Lighting"), game:GetService("ReplicatedStorage")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local Map, V3 = require(RS.Shared.MapData), Vector3.new
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local function mark(n) print("SHOT " .. n .. " " .. (DateTime.now().UnixTimestampMillis - 750)); task.wait(1) end
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	task.wait(5); require(script.Parent.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(1.5)
	char = plr.Character; root, hum = char:WaitForChild("HumanoidRootPart"), char:WaitForChild("Humanoid")
	local C = V3(Map.spawn[1], 0, Map.spawn[2])
	if PART == "W" then
		L.ClockTime = 14
		local d = root.Position - C; ck("spawns on the lotus floor", V3(d.X, 0, d.Z).Magnitude < 11 and root.Position.Y > 2.5 and root.Position.Y < 6, root.Position)
		local signs = 0; for _, x in ipairs(workspace.Map:GetDescendants()) do if x:IsA("TextLabel") and x.Text:find("เกาะเมือง") then signs += 1 end end; ck("old sign is gone", signs == 0, signs)
		ck("war gate, granny still here", workspace.Map:FindFirstChild("WarGate", true) ~= nil and #Map.npcs > 5)
		for i, n in ipairs({ "east", "south", "west", "north" }) do
			local a = (i - 1) * math.pi / 2; local v = V3(math.cos(a), 0, math.sin(a)); char:PivotTo(CFrame.new(C + V3(0, 4, 0), C + V3(0, 4, 0) + v)); task.wait(0.6)
			local t0 = os.clock(); local far = 0; while os.clock() - t0 < 7 and far < 44 do hum:Move(v, false); hum:MoveTo(root.Position + v * 12); task.wait(0.1); far = (root.Position - C):Dot(v) end; ck("walk out " .. n, far >= 44, far)
			t0 = os.clock(); while os.clock() - t0 < 7 and far > 3 do hum:MoveTo(C + V3(0, 3, 0)); task.wait(0.1); far = (root.Position - C):Dot(v) end; ck("walk back in " .. n, far < 4 and root.Position.Y > 2.5, far)
		end
		-- ตกสระแล้วขึ้นได้
		char:PivotTo(CFrame.new(C + V3(13.4 * math.cos(0.45), 4, 13.4 * math.sin(0.45)))); task.wait(1); local v = V3(math.cos(0.45), 0, math.sin(0.45)); local t0 = os.clock(); local far = 0
		while os.clock() - t0 < 6 and far < 19 do hum:MoveTo(root.Position + v * 10); hum.Jump = true; task.wait(0.1); far = (root.Position - C):Dot(v) end; ck("jump out of the pond", far >= 19, far)
		-- ที่ว่างสำหรับเกวียน (กว้าง 9) วนรอบถนนวง และถนนสี่สาย
		local op = OverlapParams.new(); op.FilterDescendantsInstances = { workspace.Terrain, char }; op.RespectCanCollide = true; local bad = {}
		local function free(p, yaw) for _, x in ipairs(workspace:GetPartBoundsInBox(CFrame.new(p) * CFrame.Angles(0, yaw, 0), V3(9, 6, 14), op)) do if not x:FindFirstAncestorWhichIsA("Model"):FindFirstChildWhichIsA("Humanoid") then local m = x:FindFirstAncestorWhichIsA("Model"); bad[(m and m.Name or "?") .. "/" .. x.Name .. " " .. math.floor(p.X) .. "," .. math.floor(p.Z)] = true end end end
		for a = 0, 355, 5 do local r = math.rad(a); free(C + V3(math.cos(r) * 26, 4.2, math.sin(r) * 26), -r) end
		for k = 0, 3 do local r = k * math.pi / 2; for q = 34, 95, 6 do free(C + V3(math.cos(r) * q, 4.2, math.sin(r) * q), math.pi / 2 - r) end end
		local t = {}; for k in pairs(bad) do table.insert(t, k) end; ck("carts can go round", #t == 0, #t .. " " .. table.concat(t, " | ", 1, math.min(#t, 12)))
		-- เส้นทางนำทาง
		local Nav = require(RS.Shared.Nav); local worst, inside = 0, 0
		for _, n in ipairs(Map.npcs) do local pts, len = Nav.route(Vector2.new(C.X, C.Z), Vector2.new(n[4], n[6])); if #pts < 2 or len == math.huge then worst += 1 end
			for i = 2, #pts - 1 do if i > 2 and (pts[i] - Vector2.new(C.X, C.Z)).Magnitude < 20 then inside += 1 end end end; ck("guide finds everyone, round the circle", worst == 0 and inside == 0, worst .. " " .. inside)
		return
	end
	workspace:SetAttribute("Press", "nogui"); task.wait(1)
	local function shot(n, time, p, q) L.ClockTime = time; workspace:SetAttribute("Cam", ("%g,%g,%g,%g,%g,%g"):format(C.X + p[1], p[2], C.Z + p[3], C.X + q[1], q[2], C.Z + q[3])); task.wait(3.2); mark(n) end
	root.Anchored = false
	if PART == "1" then
		shot("pz_high", 15, { 0, 62, 88 }, { 0, 0, 6 }); shot("pz_eye", 9.5, { 5, 8, 24 }, { -3, 5, -10 }); shot("pz_ne", 16, { 48, 24, 48 }, { 0, 3, 0 }); shot("pz_top", 13, { 0, 190, 2 }, { 0, 0, 0 })
	else
		shot("pz_night", 20.5, { -36, 26, 56 }, { 0, 4, 0 }); shot("pz_dusk", 17.8, { 30, 7, 30 }, { -6, 6, -8 }); shot("pz_south", 10, { 14, 14, 110 }, { 0, 4, 30 }); shot("pz_west", 10, { -100, 16, 14 }, { -20, 4, -4 })
	end
end)
if not ok then print("FAIL script " .. tostring(err)) end
task.wait(0.3); game:GetService("StudioTestService"):EndTest(true)
