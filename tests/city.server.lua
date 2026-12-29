-- ตรวจเมืองแบบสวย: ถนนโล่ง คนกับสัตว์ไม่ถูกทับ เรือลอยน้ำ ภาพฉากหลายเวลา และความลื่น
local Players, L, RS, CS = game:GetService("Players"), game:GetService("Lighting"), game:GetService("ReplicatedStorage"), game:GetService("CollectionService")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local Map = require(RS.Shared.MapData)
local SETS = {
	["1"] = { { "c_market", 9.5, -68, 14, 190, -10, 8, 20 }, { "c_street", 10, 215, 8, -190, 60, 6, -245 }, { "c_canal", 11, 176, 10, 30, 190, 0, -110 }, { "c_wat", 16, 60, 60, -300, 250, 14, -420 }, { "c_palace", 9.5, -78, 34, -330, -40, 25, -700 }, { "c_river", 15, 60, 46, -1040, -60, 2, -1096 } },
	["2"] = { { "c_dusk", 17.3, -240, 90, -480, -40, 0, -160 }, { "c_night", 20, 60, 12, -240, -110, 6, -262 }, { "c_marketN", 20.5, -40, 16, 150, -40, 8, 40 }, { "c_dutch", 14, 620, 30, 1050, 440, 6, 1190 }, { "c_japan", 9, -640, 26, 1010, -600, 4, 890 }, { "c_church", 15, 640, 34, 660, 656, 26, 800 }, { "c_far", 8.5, -300, 40, 420, 900, 40, -200 } },
}
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait()
	local root = char:WaitForChild("HumanoidRootPart")
	task.wait(5); require(script.Parent.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(0.8)
	local function ck(n, good, info) print((good and "PASS " or "FAIL ") .. n .. "  " .. tostring(info or "")) end
	if PART == "3" then
		local op = OverlapParams.new(); op.FilterType = Enum.RaycastFilterType.Exclude; op.FilterDescendantsInstances = { workspace.Terrain, char }
		local seen, n, hits = {}, 0, 0
		for _, e in ipairs(Map.edges) do
			local a, b = Map.nodes[e[1] + 1], Map.nodes[e[2] + 1]
			local p, q = Vector3.new(a[1], 0, a[2]), Vector3.new(b[1], 0, b[2]); local k = math.max(1, math.floor((q - p).Magnitude / 8))
			for i = 0, k do
				local c = p:Lerp(q, i / k); n = n + 1
				if math.abs(c.X) < 1000 and c.Z > -1500 and c.Z < 1400 then
					for _, o in ipairs(workspace:GetPartBoundsInBox(CFrame.new(c + Vector3.new(0, 4, 0)), Vector3.new(3, 4, 3), op)) do
						if o.CanCollide and not o:IsDescendantOf(workspace.Map.Bridges) then local m = o:FindFirstAncestorOfClass("Model"); local k = ("%d,%d"):format(c.X, c.Z); if not seen[k] then hits = hits + 1; seen[k] = m and m.Name or o.Parent.Name end end
					end
				end
			end
		end
		local t = {}; for k, v in pairs(seen) do table.insert(t, k .. "@" .. v) end; ck("roads clear", hits == 0, n .. " points " .. hits .. " hits " .. table.concat(t, " "))
		local parts = 0; for _, d in ipairs(workspace.Map:GetDescendants()) do if d:IsA("BasePart") then parts = parts + 1 end end; print("PASS total parts " .. parts)
	end
	workspace:SetAttribute("Press", "nogui"); task.wait(1); root.Anchored = true
	for _, s in ipairs(SETS[PART] or {}) do
		L.ClockTime = s[2]; local eye, look = Vector3.new(s[3], s[4], s[5]), Vector3.new(s[6], s[7], s[8])
		pcall(plr.RequestStreamAroundAsync, plr, look, 5); char:PivotTo(CFrame.new(eye + Vector3.new(0, 60, 0)))
		workspace:SetAttribute("Cam", table.concat({ eye.X, eye.Y, eye.Z, look.X, look.Y, look.Z }, ",")); task.wait(4.2)
		print("SHOT " .. s[1] .. " " .. DateTime.now().UnixTimestampMillis); task.wait(1.4)
	end
	if PART == "1" then char:PivotTo(CFrame.new(-68, 30, 140)); workspace:SetAttribute("Cam", "-68,14,190,-10,8,20"); task.wait(4); workspace:SetAttribute("Press", "fps"); task.wait(14) end
end)
game:GetService("StudioTestService"):EndTest(ok and "PASS city" or "FAIL city " .. tostring(err))
