-- ตรวจผังเมืองใหม่: W เดินตามถนนทุกเส้น คน สัตว์ · 1 2 3 ภาพฉาก · F ความลื่น
local Players, L, RS, CS = game:GetService("Players"), game:GetService("Lighting"), game:GetService("ReplicatedStorage"), game:GetService("CollectionService")
local PART = game:GetService("StudioTestService"):GetTestArgs().part
local Map = require(RS.Shared.MapData)
local V3 = Vector3.new
local function ck(n, ok, i) print((ok and "PASS " or "FAIL ") .. n .. "  " .. tostring(i or "")) end
local SETS = {
	["1"] = { { "m_street", 9, -470, 16, -240, -300, 6, -240 }, { "m_ring", 9, -470, 13, 20, -440, 5, 130 }, { "m_block", 10, 100, 60, 330, 220, 0, 200 }, { "m_noble", 9, -300, 70, -560, -420, 0, -700 }, { "m_eleph", 9, -960, 34, -1240, -1090, 4, -1340 }, { "m_corral", 9, -1030, 12, -1300, -1106, 6, -1340 } },
	["2"] = { { "m_ruin", 10, -1390, 26, -1700, -1475, 12, -1810 }, { "m_guard", 9, 850, 36, 850, 930, 4, 935 }, { "m_port", 9, 640, 40, 1600, 520, 4, 1705 }, { "m_fish", 9, 400, 24, 1840, 470, 4, 1740 }, { "m_bridgeW", 9, -300, 34, -1190, -440, 6, -1262 }, { "m_rafts", 10, -640, 34, 20, -560, 0, -120 } },
	["3"] = { { "m_east", 9, 700, 24, 30, 722, 4, 200 }, { "m_north", 9, 60, 24, -1200, -120, 4, -1275 }, { "m_field", 16, -1180, 40, 200, -1060, 0, 380 }, { "m_jp", 9, -470, 34, 1040, -560, 2, 930 }, { "m_pt", 9, 240, 40, 1370, 120, 0, 1280 }, { "m_aerial", 10, 0, 420, 700, 0, 0, 100 } },
}
local ok, err = pcall(function()
	local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
	local char = plr.Character or plr.CharacterAdded:Wait(); local root = char:WaitForChild("HumanoidRootPart")
	task.wait(5); require(script.Parent.Dress).choose(plr, require(RS.Shared.Wardrobe).default); task.wait(0.8); workspace:SetAttribute("Press", "nogui"); task.wait(1); root.Anchored = true
	if PART == "W" then
		local foes = {}; for _, h in ipairs(workspace:GetDescendants()) do if h:IsA("Humanoid") then table.insert(foes, h.Parent) end end
		local rp = RaycastParams.new(); rp.FilterDescendantsInstances = foes; rp.RespectCanCollide = true; rp.IgnoreWater = true
		local seen, n, hits, wetN, cave = {}, 0, 0, 0, 0
		for _, e in ipairs(Map.edges) do
			local a, b = Map.nodes[e[1] + 1], Map.nodes[e[2] + 1]; local p, q = V3(a[1], 0, a[2]), V3(b[1], 0, b[2]); local k = math.max(1, math.floor((q - p).Magnitude / 3)); local last
			for i = 0, k do
				local c = p:Lerp(q, i / k); n += 1
				local r = workspace:Raycast(V3(c.X, last and last + 7 or 17, c.Z), V3(0, -40, 0), rp)
				local y = r and r.Position.Y or -99
				if y < -3 then wetN += 1; local key = "wet " .. math.floor(c.X / 20) * 20 .. "," .. math.floor(c.Z / 20) * 20; seen[key] = "" end
				if last and math.abs(y) < 60 then
					local from, to = V3(p:Lerp(q, (i - 1) / k).X, last + 3.2, p:Lerp(q, (i - 1) / k).Z), V3(c.X, y + 3.2, c.Z)
					local w = workspace:Raycast(from, to - from, rp)
					if w then hits += 1; local m = w.Instance:FindFirstAncestorOfClass("Model"); seen[("%d,%d"):format(c.X // 12 * 12, c.Z // 12 * 12)] = m and m.Name or w.Instance.Name end
				end
				last = y
			end
		end
		local t = {}; for k, v in pairs(seen) do table.insert(t, k .. "@" .. v) end; table.sort(t); print("INFO rror roads", n, "points blocked", hits, "wet", wetN); for i = 1, #t, 9 do print("INFO rror  " .. table.concat(t, "  ", i, math.min(#t, i + 8))) end
		local op = OverlapParams.new(); op.FilterDescendantsInstances = { workspace.Terrain, char }; op.RespectCanCollide = true
		local bad = {}
		for _, d in ipairs(Map.npcs) do
			local g = workspace:Raycast(V3(d[4], d[5] + 5, d[6]), V3(0, -12, 0), rp); if not g then table.insert(bad, d[1] .. " no floor") end
		end
		for _, m in ipairs(CS:GetTagged("Mount")) do
			local f, s = m:GetBoundingBox()
			for _, o in ipairs(workspace:GetPartBoundsInBox(f + V3(0, 1.5, 0), V3(s.X * 0.7, s.Y * 0.6, s.Z * 0.7), op)) do if not o:IsDescendantOf(m) and not o:IsDescendantOf(workspace.Map.Nature) then table.insert(bad, ("%s %d,%d in %s"):format(tostring(m:GetAttribute("Kind")), f.X, f.Z, o:GetFullName())); break end end
			local g = workspace:Raycast(f.Position, V3(0, -30, 0), rp); if not g or math.abs(g.Position.Y - (f.Y - s.Y / 2)) > 2 then table.insert(bad, ("%s %d,%d floats %.1f"):format(tostring(m:GetAttribute("Kind")), f.X, f.Z, g and f.Y - s.Y / 2 - g.Position.Y or 99)) end
		end
		ck("people and animals stand free", #bad == 0, #bad); for _, b in ipairs(bad) do print("INFO rror  " .. b) end
		local parts = 0; for _, d in ipairs(workspace.Map:GetDescendants()) do if d:IsA("BasePart") then parts += 1 end end; print("PASS total parts " .. parts)
	end
	for _, s in ipairs(SETS[PART] or {}) do
		L.ClockTime = s[2]; local eye, look = V3(s[3], s[4], s[5]), V3(s[6], s[7], s[8])
		pcall(plr.RequestStreamAroundAsync, plr, look, 5); char:PivotTo(CFrame.new(eye + V3(0, 60, 0)))
		workspace:SetAttribute("Cam", table.concat({ eye.X, eye.Y, eye.Z, look.X, look.Y, look.Z }, ",")); task.wait(4.4)
		print("SHOT " .. s[1] .. " " .. DateTime.now().UnixTimestampMillis); task.wait(1.3)
	end
	if PART == "F" then
		for _, s in ipairs({ { "market", -68, 14, 190, -10, 8, 20 }, { "south", 0, 30, 560, 40, 0, 300 }, { "forest", -1390, 26, -1700, -1475, 12, -1810 } }) do
			char:PivotTo(CFrame.new(s[2], s[3] + 40, s[4])); workspace:SetAttribute("Cam", table.concat(s, ",", 2)); task.wait(6); workspace:SetAttribute("Press", "fps"); task.wait(9)
		end
	end
end)
if err then print("rror " .. tostring(err)) end
game:GetService("StudioTestService"):EndTest(ok and "PASS map" or "FAIL map " .. tostring(err))
