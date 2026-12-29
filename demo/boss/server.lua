-- ฝั่งเซิร์ฟเวอร์ของไฟล์ลองสู้: เลือดผู้เล่น ดาบ และการเกิดใหม่
local Net = game.ReplicatedStorage.Net
local Players = game:GetService("Players")
Players.CharacterAutoLoads = true
local function dress(ch)
	local hum = ch:WaitForChild("Humanoid"); hum.MaxHealth = 184; hum.Health = 184 -- เลือดผู้เล่นเลเวล 8 ในเกมจริง
	local reg = ch:WaitForChild("Health", 3); if reg then reg:Destroy() end
	local hand = ch:WaitForChild("RightHand", 5) or ch:FindFirstChild("Right Arm"); if not hand then return end
	local function p(name, size, cf, color, mat)
		local q = Instance.new("Part"); q.Name = name; q.Size = size; q.Color = color; q.Material = mat or Enum.Material.SmoothPlastic; q.CanCollide = false; q.CanQuery = false; q.Massless = true
		local w = Instance.new("Weld"); w.Part0 = hand; w.Part1 = q; w.C0 = CFrame.new(0, -.2, 0) * CFrame.Angles(math.rad(-90), 0, 0) * cf; w.Parent = q; q.Parent = ch
	end
	p("Grip", Vector3.new(.25, 1.2, .25), CFrame.new(), Color3.fromRGB(58, 36, 21)); p("Guard", Vector3.new(.7, .15, .7), CFrame.new(0, .65, 0), Color3.fromRGB(217, 162, 51)); p("Blade", Vector3.new(.12, 3.6, .38), CFrame.new(0, 2.5, 0), Color3.fromRGB(214, 220, 230), Enum.Material.Metal)
end
Players.PlayerAdded:Connect(function(pl) pl.CharacterAdded:Connect(dress); if pl.Character then dress(pl.Character) end end)
for _, pl in Players:GetPlayers() do pl.CharacterAdded:Connect(dress); if pl.Character then task.spawn(dress, pl.Character) end end
Players.RespawnTime = 2
Net.OnServerEvent:Connect(function(pl, what, n)
	local hum = pl.Character and pl.Character:FindFirstChildOfClass("Humanoid")
	if what == "hurt" and hum then hum:TakeDamage(n)
	elseif what == "heal" and hum then hum.Health = hum.MaxHealth
	elseif what == "end" then game:GetService("StudioTestService"):EndTest("PASS " .. tostring(n)) end
end)
