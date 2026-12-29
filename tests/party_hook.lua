
-- เฉพาะไฟล์ทดสอบ: กดปุ่มแทนผู้เล่น  PtTest = "yes" "open" "leave" "close"
workspace:GetAttributeChangedSignal("PtTest"):Connect(function()
	local v = workspace:GetAttribute("PtTest")
	if v == "yes" then reply(true) elseif v == "open" then me:SetAttribute("OpenParty", os.clock()); task.wait(0.4); print((gui.Enabled and "PASS " or "FAIL ") .. "party page opens") elseif v == "leave" then Request:FireServer("partyLeave") else close() end
	task.wait(0.3); local cut = {}; for _, g in ipairs({ gui, hud, agui }) do for _, l in ipairs(g:GetDescendants()) do if (l:IsA("TextLabel") or l:IsA("TextButton")) and l.Visible and l.Text ~= "" and not l.TextFits then table.insert(cut, l.Text) end end end; print((#cut == 0 and "PASS " or "FAIL ") .. "party text fits  " .. table.concat(cut, " | "))
end)
