
-- เฉพาะไฟล์ทดสอบ: กดแทนผู้เล่น  WrTest = "press" "open" "go" "boon" "yes" "quit" "fits" (ต่อท้ายด้วย _เลข เพื่อสั่งซ้ำ)
workspace:GetAttributeChangedSignal("WrTest"):Connect(function()
	local v = (workspace:GetAttribute("WrTest") or ""):match("^%a+"); local function pass(n, ok, x) print((ok and "PASS " or "FAIL ") .. n, tostring(x or "")) end
	if v == "press" then
		local r, best, bd = me.Character.HumanoidRootPart, nil, 22
		for _, f in ipairs({ workspace:FindFirstChild("War"), CS:GetTagged("WarGate")[1] }) do for _, p in ipairs(f:GetDescendants()) do if p:IsA("ProximityPrompt") and p.Enabled then local d = (p.Parent.Position - r.Position).Magnitude; if d < bd then best, bd = p, d end end end end
		if best then best:InputHoldBegin(); task.wait(best.HoldDuration + 0.3); best:InputHoldEnd() else pass("prompt near", false) end
	elseif v == "open" then pass("page open", gui.Enabled)
	elseif v == "go" then Request:FireServer("warStart", pick, mode)
	elseif v == "boon" then pass("boon cards", bgui.Enabled and bList ~= nil and #bList == 3, bList and table.concat(bList, ",")); choose(1)
	elseif v == "yes" then pass("ask card", card.Visible, askT.Text); reply(true)
	elseif v == "quit" then pass("result page", rgui.Enabled); rgui.Enabled = false; Request:FireServer("warQuit")
	elseif v == "fits" then local cut = {}; for _, g in ipairs({ gui, hgui, bgui, rgui, agui }) do if g.Enabled then for _, l in ipairs(g:GetDescendants()) do if (l:IsA("TextLabel") or l:IsA("TextButton")) and l.Visible and l.Text ~= "" and not l.TextFits then table.insert(cut, l.Text) end end end end; pass("war text fits", #cut == 0, table.concat(cut, " | ")) end
end)
