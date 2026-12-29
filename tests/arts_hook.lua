
-- เฉพาะไฟล์ทดสอบ: เปิดหน้าใส่สกิลแทนผู้เล่น  ArTest = "open" "pick:tiger" "close"
workspace:GetAttributeChangedSignal("ArTest"):Connect(function()
	local c, v = (workspace:GetAttribute("ArTest") or ""):match("(%a+):?(.*)")
	if c == "open" then me:SetAttribute("OpenArts", os.clock()); task.wait(0.3); print((gui.Enabled and "PASS " or "FAIL ") .. "arts page opens") elseif c == "close" then close() elseif c == "pick" then pick = v; draw() end
	if c ~= "close" then task.wait(0.2); local cut = {}; for _, l in ipairs(gui:GetDescendants()) do if (l:IsA("TextLabel") or l:IsA("TextButton")) and l.Visible and l.Text ~= "" and not l.TextFits then table.insert(cut, l.Text) end end; print((#cut == 0 and "PASS " or "FAIL ") .. "arts text " .. v .. "  " .. table.concat(cut, " | ")) end
end)
