-- จุดพักเติมเลือดที่ด่านทหาร: ยืนพักในลาน ไม่โดนตีมา 4 วินาที เลือดค่อย ๆ เต็ม
local Players, CS = game:GetService("Players"), game:GetService("CollectionService")
local P = require(script.Parent.Profiles)
local R = {}
function R.start()
	local spots, last, told = CS:GetTagged("RestPoint"), {}, {}
	Players.PlayerRemoving:Connect(function(plr) last[plr], told[plr] = nil, nil end)
	task.spawn(function()
		while true do
			task.wait(0.5)
			for _, plr in ipairs(Players:GetPlayers()) do
				local c = plr.Character; local h, r = c and c:FindFirstChildOfClass("Humanoid"), c and c:FindFirstChild("HumanoidRootPart")
				if h and r and h.Health > 0 then
					local s = last[plr] or { hp = h.Health, t = 0 }; last[plr] = s
					if h.Health < s.hp - 0.5 then s.t = os.clock() end
					local inside = false
					for _, b in ipairs(spots) do local q = b.CFrame:PointToObjectSpace(r.Position); if math.abs(q.X) < b.Size.X / 2 and math.abs(q.Z) < b.Size.Z / 2 and math.abs(q.Y) < 20 then inside = true end end
					if inside and h.Health < h.MaxHealth and os.clock() - s.t > 4 then
						if not told[plr] then told[plr] = true; P.notify(plr, "พักที่ด่านทหาร เลือดกำลังฟื้น", "good") end
						h.Health = math.min(h.MaxHealth, h.Health + h.MaxHealth * 0.05)
					elseif not inside then told[plr] = nil end
					s.hp = h.Health
				end
			end
		end
	end)
end
return R
