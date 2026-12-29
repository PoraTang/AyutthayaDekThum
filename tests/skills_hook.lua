
-- เฉพาะไฟล์ทดสอบ: กดปุ่มท่าและเปิดหน้าอาชีพแทนผู้เล่น  SkTest = "use:1" "open" "pick:tank" "close" "bar"
workspace:GetAttributeChangedSignal("SkTest"):Connect(function()
	local c, v = (workspace:GetAttribute("SkTest") or ""):match("(%a+):?(.*)")
	local function fits(g, name) local cut = {}; for _, l in ipairs(g:GetDescendants()) do if (l:IsA("TextLabel") or l:IsA("TextButton")) and l.Visible and l.Text ~= "" and not l.TextFits then table.insert(cut, l.Text) end end; print((#cut == 0 and "PASS " or "FAIL ") .. "text fits " .. name .. "  " .. table.concat(cut, " | ")) end
	if c == "use" then use(tonumber(v))
	elseif c == "open" then me:SetAttribute("OpenClass", os.clock()); task.wait(0.4); print((wg.Enabled and not bar.Visible and "PASS " or "FAIL ") .. "class window opens"); fits(wg, "class window")
	elseif c == "pick" then Request:FireServer("class", v)
	elseif c == "close" then close(); task.wait(0.3); print((not wg.Enabled and bar.Visible and "PASS " or "FAIL ") .. "class window closes")
	elseif c == "bar" then local n = 0; for i, x in ipairs(btn) do if x.edge.Transparency < 0.1 then n = n + 1 end end; print("INFO rror lit " .. n .. " pos " .. tostring(bar.AbsolutePosition) .. " cd " .. btn[1].left.Text); if v ~= "" then print((n == tonumber(v) and "PASS " or "FAIL ") .. "lit buttons " .. v) end end
end)
