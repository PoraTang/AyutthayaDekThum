
-- แทรกในหน้าจอหลักเฉพาะไฟล์ทดสอบ: ให้เซิร์ฟเวอร์สั่งเปิดหน้าต่าง เลือกช่อง และตรวจผล
workspace:GetAttributeChangedSignal("UITest"):Connect(function()
	local c, v = (workspace:GetAttribute("UITest") or ""):match("([%w_]+):?(.*)")
	local function ck(n, ok, x) print((ok and "PASS " or "FAIL ") .. "ui " .. n, tostring(x or "")) end
	if c == "open" then if mode ~= v then toggleWin(v) end; task.wait(0.5); local n = 0; for _, t in pairs(pages[v].tiles) do if t.seen then n = n + 1 end end
		ck("open " .. v, mode == v and win.Visible and not play.Visible and ownBig.Visible and math.abs(win.AbsolutePosition.X + win.AbsoluteSize.X - gui.AbsoluteSize.X) < 3, "tiles " .. n .. " x " .. win.AbsolutePosition.X)
	elseif c == "pick" then sel[mode] = v; drawWin(); ck("pick " .. v, dTitle.Text ~= "" and sel[mode] == v, dTitle.Text .. " / " .. dBtns[1].Text)
	elseif c == "act" then local f = action[1]; ck("has action", f ~= nil, dBtns[1].Text); if f then f() end
	elseif c == "scroll" then list.CanvasPosition = Vector2.new(0, tonumber(v))
	elseif c == "close" then closeWin(); task.wait(0.4); ck("close", not win.Visible and play.Visible and not ownBig.Visible)
	elseif c == "map" then openMap(); task.wait(0.3); ck("map", big.Visible == (v == "1"))
	elseif c == "slot" then local id = slots[tonumber(v)]; equip(id); task.wait(0.4); ck("slot " .. v, heldId() == id and holding == id and cells[tonumber(v)].thumb ~= nil, id)
	elseif c == "clock" then
		-- นาฬิกา: เทียบข้อความกับเวลาที่ควรเป็นครบทุกชั่วโมง แล้วดูว่าไม่ล้นกล่อง
		local want = { [0] = "เที่ยงคืน", "ตี 1", "ตี 2", "ตี 3", "ตี 4", "ตี 5", "6 โมงเช้า", "7 โมงเช้า", "8 โมงเช้า", "9 โมงเช้า", "10 โมงเช้า", "11 โมงเช้า", "เที่ยงวัน", "บ่ายโมง", "บ่าย 2 โมง", "บ่าย 3 โมง", "4 โมงเย็น", "5 โมงเย็น", "6 โมงเย็น", "1 ทุ่ม", "2 ทุ่ม", "3 ทุ่ม", "4 ทุ่ม", "5 ทุ่ม" }
		local bad = {}
		for h = 0, 23 do
			setClock(h + 0.255); local d, w
			for _, l in ipairs(play:GetDescendants()) do if l:IsA("TextLabel") then if l.Text == string.format("%02d:15", h) then d = l elseif l.Text == want[h] then w = l end end end
			if not (d and w and w.TextFits and d.TextFits) then table.insert(bad, h) end
		end
		ck("clock text", #bad == 0, table.concat(bad, ","))
	elseif c == "swap" then local a = heldId(); swap(1); task.wait(0.4); ck("swap changes weapon", heldId() ~= nil and heldId() ~= a and slotF.Visible and cells[0].id == heldId() and cells[0].thumb ~= nil, heldId())
	elseif c == "strip" then ck("weapon row hides", not slotF.Visible)
	elseif c == "off" then equip(holding); task.wait(0.4); ck("unequip", heldId() == nil and armL.Text == "มือเปล่า", armL.Text)
	elseif c == "info" then
		local n = 0; for _, id in ipairs(slots) do if tools[id] then n = n + 1 end end
		ck("slots", #slots == SLOTS and n == SLOTS, table.concat(slots, ","))
		ck("game hotbar off", not StarterGui:GetCoreGuiEnabled(Enum.CoreGuiType.Backpack))
		local a, b = head.AbsolutePosition, GS.TopbarInset; print("INFO rror head", a, "inset", b, "scale", scaler.Scale, "menu", menu.AbsolutePosition, "mini", miniBox.AbsolutePosition, "row end", headRow.UIListLayout.AbsoluteContentSize)
	end
end)
