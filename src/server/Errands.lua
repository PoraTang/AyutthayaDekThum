-- งานตามช้างที่หลงป่า (lead) และงานขนของด้วยเกวียนจากท่าสำเภา (haul)
local RS, CS, Players = game:GetService("ReplicatedStorage"), game:GetService("CollectionService"), game:GetService("Players")
local G, Map = require(RS.Shared.GameData), require(RS.Shared.MapData)
local P, Q, M = require(script.Parent.Profiles), require(script.Parent.Quests), require(script.Parent.Mounts)
local R = { lost = {} }
local HERD, MARKET = Vector3.new(Map.herd[1], 0, Map.herd[2]), Vector3.new(Map.spawn[1], 0, Map.spawn[2])
local KIND, prompt = "Elephant1", nil
local function flat(a, b) return Vector2.new(a.X - b.X, a.Z - b.Z).Magnitude end
local function working(plr, id) local d = P.get(plr); local q = G.questById[id]; return d and d.active[id] and (d.active[id] or 0) < q.count end
local function clear(plr) local m = R.lost[plr]; R.lost[plr] = nil; if m then m:Destroy() end; if plr.Parent then plr:SetAttribute("LeadSpot", nil) end end
-- ช้างหลงยืนรอเจ้าของงานมาจูงกลับ
local function put(plr, at)
	clear(plr)
	local m = RS.Assets[KIND .. "Mount"]:Clone(); local h = m.PrimaryPart.Position.Y
	for _, p in ipairs(m:GetDescendants()) do if p:IsA("BasePart") then p.Anchored, p.CanCollide, p.CanTouch = true, false, false end end
	local rp = RaycastParams.new(); rp.FilterType, rp.FilterDescendantsInstances = Enum.RaycastFilterType.Include, { workspace.Terrain }; rp.IgnoreWater = true
	local g = workspace:Raycast(at + Vector3.new(0, 200, 0), Vector3.new(0, -400, 0), rp); local y = g and g.Position.Y or 0
	m.Name = "LostElephant"; m:SetAttribute("Owner", plr.UserId); m.ModelStreamingMode = Enum.ModelStreamingMode.Atomic
	m:PivotTo(CFrame.new(at.X, y + h, at.Z) * CFrame.Angles(0, math.random() * 6.28, 0) * m.PrimaryPart.PivotOffset); m.Parent = workspace
	R.lost[plr] = m; plr:SetAttribute("LeadSpot", Vector3.new(at.X, y, at.Z))
	prompt(m.PrimaryPart, "ขี่กลับหมู่บ้าน", "ช้างที่หลงป่า", 0.3, 20, function(who)
		if who ~= plr then P.notify(who, "ช้างเชือกนี้มีคนมาตามแล้ว", "bad"); return end
		if not working(plr, "stray") then return end
		M.mount(plr, KIND)
		if M.riding[plr] then M.riding[plr].lead = true; clear(plr); P.notify(plr, "ขี่ช้างกลับไปที่คอกในหมู่บ้านเลี้ยงช้าง", "good") end
	end)
end
local function label(m, on)
	local r = m.PrimaryPart; local b = r:FindFirstChild("CargoTag"); if b then b:Destroy() end
	if not on then return end
	b = Instance.new("BillboardGui"); b.Name, b.Size, b.StudsOffsetWorldSpace, b.MaxDistance = "CargoTag", UDim2.fromOffset(150, 30), Vector3.new(0, 13, 0), 140
	local t = Instance.new("TextLabel"); t.Size, t.BackgroundColor3, t.BackgroundTransparency, t.TextColor3 = UDim2.fromScale(1, 1), Color3.fromRGB(12, 19, 23), 0.25, Color3.fromRGB(255, 207, 90)
	t.FontFace, t.TextSize, t.Text = Font.new("rbxasset://fonts/families/Sarabun.json", Enum.FontWeight.Bold), 18, "บรรทุกของจากท่าสำเภา"
	local c = Instance.new("UICorner"); c.Parent = t; t.Parent = b; b.Parent = r
end
function R.unload(m) if m:GetAttribute("Cargo") then m:SetAttribute("Cargo", nil); label(m, false) end end
local function cartOf(plr) local h = plr.Character and plr.Character:FindFirstChildOfClass("Humanoid"); local s = h and h.SeatPart; local m = s and s:FindFirstAncestorOfClass("Model"); return m and m:GetAttribute("Kind") == "Cart" and s.Name == "Driver" and m or nil end
local function step(plr)
	local root = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart"); if not root then return end
	if working(plr, "stray") then
		local r = M.riding[plr]
		if r and r.lead then
			if flat(root.Position, HERD) < 62 then M.dismount(plr); Q.progress(plr, "lead", "herd"); P.notify(plr, "ช้างกลับถึงคอกแล้ว", "good") end
			R.last = R.last or {}; R.last[plr] = root.Position
		elseif not R.lost[plr] then
			local at = R.last and R.last[plr]; if R.last then R.last[plr] = nil end
			if not at then local l = Map.lost[math.random(#Map.lost)]; at = Vector3.new(l[1], 0, l[2]) end
			put(plr, at)
		end
	elseif R.lost[plr] then clear(plr) end
	local id = plr.UserId
	if working(plr, "cargo") then
		local m, port = cartOf(plr), Q.npcs.port
		local mine; for _, v in ipairs(CS:GetTagged("Vehicle")) do if v:GetAttribute("Cargo") == id then mine = v end end
		if m and not mine and port and flat(m.PrimaryPart.Position, port:GetPivot().Position) < 130 and not m:GetAttribute("Cargo") then
			m:SetAttribute("Cargo", id); label(m, true); mine = m; P.notify(plr, "ขนของขึ้นเกวียนแล้ว ขับไปส่งยายจันที่ตลาดกลางเมือง", "good")
		end
		plr:SetAttribute("Loaded", mine ~= nil)
		if m and m == mine and flat(m.PrimaryPart.Position, MARKET) < 75 then R.unload(m); Q.progress(plr, "haul", "market"); P.notify(plr, "ของถึงตลาดแล้ว ไปคุยกับยายจัน", "good") end
	else plr:SetAttribute("Loaded", nil) end
end
function R.start(p)
	prompt = p
	Players.PlayerRemoving:Connect(function(plr) clear(plr); if R.last then R.last[plr] = nil end; for _, v in ipairs(CS:GetTagged("Vehicle")) do if v:GetAttribute("Cargo") == plr.UserId then R.unload(v) end end end)
	task.spawn(function() while true do task.wait(0.5); for _, plr in ipairs(Players:GetPlayers()) do local ok, err = pcall(step, plr); if not ok then warn("งานตามช้าง/ขนของ: " .. tostring(err)) end end end end)
end
return R
