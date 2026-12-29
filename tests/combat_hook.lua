
-- เฉพาะไฟล์ทดสอบ: เล็งใส่ศัตรูที่ใกล้สุด ตรวจกล้อง และค้างท่าหลบไว้ถ่ายภาพ  CbTest = "head" "chest" "state:ชื่อ" | CbPose = "front:0.3"
do
	local want
	Run:BindToRenderStep("CbLook", Enum.RenderPriority.Camera.Value - 2, function()
		if not (want and clean) then return end
		local _, r = body(); local b, bd = nil, 1e9; each(function(m, er) local d = (er.Position - r.Position).Magnitude; if d < bd then b, bd = m, d end end)
		if b then local p = want == "head" and b.Head.Position or b.HumanoidRootPart.Position; local c = CFrame.lookAt(clean.Position, p); clean = c; dirty = c; cam.CFrame = c end
	end)
	workspace:GetAttributeChangedSignal("CbTest"):Connect(function()
		local v = workspace:GetAttribute("CbTest") or ""
		if v == "head" or v == "chest" then want = v elseif v == "free" then want = nil; task.spawn(function() for i = 1, 8 do task.wait(0.12); print(("INFO rror drift %d pitch %.3f clean %.3f delta %s same %s rmb %s"):format(i, cam.CFrame.LookVector.Y, clean and clean.LookVector.Y or 9, tostring(UIS:GetMouseDelta()), tostring(cam.CFrame == dirty), tostring(UIS:IsMouseButtonPressed(Enum.UserInputType.MouseButton2)))) end end)
		elseif v:find("state") then
			local _, r = body(); local w, f = weapon(); local foe = aiming and select(2, scope(r, w))
			print(("INFO rror state %s aiming %s foe %s bloom %.2f fov %.1f dist %.1f mouse %s icon %s auto %s face %.2f way %s"):format(v, tostring(aiming), tostring(foe ~= nil and foe ~= false), bloom, cam.FieldOfView, (cam.CFrame.Position - r.Position).Magnitude, UIS.MouseBehavior.Name, tostring(UIS.MouseIconEnabled), tostring(r.Parent.Humanoid.AutoRotate), r.CFrame.LookVector:Dot((cam.CFrame.LookVector * V3(1, 0, 1)).Unit), tostring(f and f.act and f.act.way)))
		end
	end)
	Run.Heartbeat:Connect(function()
		local v = workspace:GetAttribute("CbPose"); local f = me.Character and F.of(me.Character); if not f then return end
		if v and v ~= "" then local way, u = v:match("(%a+):([%d.]+)"); if not f.act or f.act.tag ~= v then local o = F.play(me.Character, "roll", { way = way }); o.tag, o.dur, o.g = v, 9999, 1e9; o.t = tonumber(u) * 9999 end; f.fight = os.clock() + 2
		elseif f.act and f.act.tag then f.act = nil end
	end)
end
