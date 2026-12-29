
-- เฉพาะไฟล์ทดสอบ: BowAim = จุดเล็งแทนเมาส์  BowState = พิมพ์สถานะ
do
	local old = aimAt
	aimAt = function(r, w) local v = workspace:GetAttribute("BowAim"); if v then return v end; return old(r, w) end
	UIS.InputBegan:Connect(function(i, busy) if i.UserInputType ~= Enum.UserInputType.MouseMovement then print("INFO rror bow REAL INPUT " .. i.UserInputType.Name .. " " .. i.KeyCode.Name .. " busy " .. tostring(busy)) end end)
	workspace:GetAttributeChangedSignal("BowState"):Connect(function()
		local f = F.of(me.Character); local v = workspace:GetAttribute("BowState"); if not (f and f.strings) then print("INFO rror bow " .. tostring(v) .. " none"); return end
		local s = f.strings[1]; local p = (f.char.LeftHand.CFrame):PointToObjectSpace(f.char.RightHand.Position)
		print(("INFO rror bow %s pull %.2f string %.2f nock %s stowed %s flights %d hands %.2f aimP %s stam %d"):format(v, pulled(), s.q.p.Size.Z, tostring(f.nocked), tostring(f.stowed), #flights, p.Magnitude, tostring(f.aimP), stam))
	end)
	Event.OnClientEvent:Connect(function(k, a, n, at, m, vel) if k == "arrowFly" then print(("INFO rror bow fly %s from %s vel %s aiming %s held %s cam %s"):format(tostring(n), tostring(m), tostring(vel), tostring(aiming), tostring(held2), tostring(cam.CFrame.LookVector))) elseif k == "arrowHit" then print(("INFO rror bow hit #%s %s %s"):format(tostring(n), tostring(m), tostring(at))) end end)
end
