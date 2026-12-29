
-- เฉพาะไฟล์ทดสอบ
workspace:GetAttributeChangedSignal("HsTest"):Connect(function()
	local c, v = (workspace:GetAttribute("HsTest") or ""):match("(%a+):?(%w*)")
	if c == "sel" then sel = v; draw() elseif c == "tab" then tab = v; draw() elseif c == "close" then close()
	elseif c == "try" then sel = v; Request:FireServer("horseTry", sel); close() elseif c == "pick" then Request:FireServer("horsePick", v) elseif c == "buy" then Request:FireServer("horseBuy", v) end
end)
