
-- เฉพาะไฟล์ทดสอบ: กดแทนผู้เล่น  DyTest = "open" "nav1" "next" "fits" "press"
workspace:GetAttributeChangedSignal("DyTest"):Connect(function()
	local v = workspace:GetAttribute("DyTest")
	local function pass(n, ok, x) print((ok and "PASS " or "FAIL ") .. n, tostring(x or "")) end
	if not v then return end
	if v:sub(1, 4) == "open" then if mode ~= "quest" then toggleWin("quest") end; task.wait(0.6); pass("quest window", mode == "quest" and win.Visible)
	elseif v == "nav1" then T.set("daily1"); task.wait(1); closeWin(); task.wait(0.4); pass("daily guides", T.target ~= nil and T.target.pos ~= nil, T.target and T.target.text .. " " .. T.target.place)
	elseif v == "next" then pass("guide moves on when done", T.id ~= "daily1" and T.id ~= nil, T.id)
	elseif v == "fits" then local cut = {}; for _, l in ipairs(pages.quest.f:GetDescendants()) do if l:IsA("TextLabel") and not l.TextFits then table.insert(cut, l.Text) end end; pass("daily text fits", #cut == 0, table.concat(cut, " | "))
	elseif v:find("press") then
		local best, bd; local r = me.Character.HumanoidRootPart
		for _, t in ipairs({ "Herb", "Ore" }) do for _, m in ipairs(CS:GetTagged(t)) do local p = m.PrimaryPart and m.PrimaryPart:FindFirstChildOfClass("ProximityPrompt"); local d = p and (m.PrimaryPart.Position - r.Position).Magnitude; if d and p.Enabled and (not bd or d < bd) then best, bd = p, d end end end
		if best then best:InputHoldBegin(); task.wait(0.15); best:InputHoldEnd() end
	end
end)
