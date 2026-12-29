
-- เฉพาะไฟล์ทดสอบ: กดปุ่มแทนผู้เล่น
workspace:GetAttributeChangedSignal("Strike"):Connect(function() if workspace:GetAttribute("Strike") == -1 then close(); print((me:GetAttribute("Upgrading") == nil and "PASS " or "FAIL ") .. "upgrade closes") else needle.Position = UDim2.fromScale(0.5, 0.5); strike() end end)
