
-- ต่อท้ายหน้าแต่งตัวเฉพาะไฟล์ทดสอบ: ให้เซิร์ฟเวอร์สั่งกดแทนผู้เล่น
workspace:GetAttributeChangedSignal("DressTest"):Connect(function()
	local c, v = (workspace:GetAttribute("DressTest") or ""):match("(%w+):?([%w%.]*)")
	if c == "mood" then local o = {}; for _, d in ipairs(me.Character.LookParts.Face:GetChildren()) do if d:IsA("Decal") then table.insert(o, d.Name .. "=" .. tostring(d:GetAttribute("Show"))) end end; print("PASS mood " .. v .. " " .. table.concat(o, " "))
	elseif c == "tab" then select(v) elseif c == "pick" then look[tab] = v; redraw(); refresh(true) elseif c == "mix" then mixing = true; drawColors()
	elseif c == "body" then pickBody(v)
	elseif c == "sub" then sub = v; refresh(true) elseif c == "face" then W.setFace(look, v); redraw(); refresh(true) elseif c == "part" then look[sub] = v; redraw(); refresh(true) elseif c == "slot" then slot = tonumber(v); drawColors() elseif c == "group" then group = v; refresh(true)
	elseif c == "scroll" then for _, q in ipairs(area:GetChildren()) do if q:IsA("ScrollingFrame") then q.CanvasPosition = Vector2.new(0, tonumber(v)) end end
	elseif c == "shape" then local h, w = v:match("(%d+)x(%d+)"); look.h, look.w = h / 100, w / 100; redraw(); refresh(true)
	elseif c == "random" then look = W.random(Random.new(tonumber(v))); rebuild(); refresh(true) elseif c == "color" then setColor(v); drawColors() elseif c == "turn" then yaw = tonumber(v) elseif c == "go" then confirm() end
	print("INFO dress " .. c .. " open=" .. tostring(isOpen) .. " thumbs=" .. #thumbs)
end)
