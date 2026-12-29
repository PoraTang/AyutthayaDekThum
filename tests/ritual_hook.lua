
-- เฉพาะไฟล์ทดสอบ: เล่นมินิเกมแทนผู้เล่น  RtTest = "auto:1" (เก่ง) "auto:0.5" "auto:0" (ไม่ทำอะไร)  "use" "again" "quit"
local skill, real = 1, 0 -- real = คลิกจริงจากเมาส์ระหว่างมินิเกม (มีคนขยับเมาส์ในหน้าต่างทดสอบ)
UIS.InputBegan:Connect(function(i) if ph and isPress(i) then real = real + 1 end end)
workspace:GetAttributeChangedSignal("RtTest"):Connect(function()
	local c, v = (workspace:GetAttribute("RtTest") or ""):match("(%a+):?(.*)")
	if c == "auto" then skill = tonumber(v)
	elseif c == "again" then res.Visible = false; Request:FireServer("yantTake", id)
	elseif c == "use" then res.Visible = false; Request:FireServer("ritualQuit"); shut()
	elseif c == "quit" then Request:FireServer("ritualQuit"); shut() end
end)
task.spawn(function()
	local now, t1, side, worst, nf = nil, 0, 0, 0, 0
	Run.Heartbeat:Connect(function(dt) if ph then nf = nf + 1; worst = math.max(worst, dt) end end)
	while true do
		Run.Heartbeat:Wait(); local q = ph
		if q ~= now then
			if now then print(("INFO rror phase done lost %.1f %.1f %.1f worst frame %.0f ms slips %s combo %s real clicks %d"):format(lost[1], lost[2], lost[3], worst * 1000, tostring(now.slips), tostring(now.best), real)); real = 0 end
			now = q; t1 = os.clock(); worst, nf = 0, 0
			if q and skill == 0 then q.press = function() end; if q.steer then q.steer = function() end end end -- วัดคะแนนของคนที่ไม่ทำอะไร จึงไม่รับคลิกจริง
			if q then local cut = {}; for _, l in ipairs(gui:GetDescendants()) do if (l:IsA("TextLabel") or l:IsA("TextButton")) and l.Text ~= "" and not l.TextFits then local p, up = l, true; while p and p ~= gui do if p:IsA("GuiObject") and not p.Visible then up = false end; p = p.Parent end; if up then table.insert(cut, l.Text) end end end; print((#cut == 0 and "PASS " or "FAIL ") .. "text fits in phase  " .. table.concat(cut, " | ")) end
		end
		if q and skill > 0 and not q.over then
			if q.strokes and not q.done then
				local s = q.strokes[q.si]; local t = s[q.pi]
				if os.clock() - t1 > 0.09 then
					t1 = os.clock()
					if not q.holding then local x, y = screen(t.X, t.Y); q.press(V2(x, y)) end
					local n = s[math.min(#s, q.pi + 1)]; local j = (1 - skill) * 0.12; local x, y = screen(n.X + (math.random() - 0.5) * j, n.Y + (math.random() - 0.5) * j); q.move(V2(x, y))
				end
			elseif q.notes then
				for _, n in ipairs(q.notes) do n.err = n.err or (math.random() - 0.5) * (1 - skill) * 0.7; if not n.done and not n.on and q.t >= n.at + n.err then q.press() elseif n.on and not n.done and q.t >= n.at + n.hold then q.release() end end
			elseif q.steer then local a = q.x + q.v * 0.35; q.steer(a > 0.06 / skill and -1 or a < -0.06 / skill and 1 or 0)
			elseif q.p and os.clock() - t1 > 0.14 / skill then t1 = os.clock(); q.press() end
		end
	end
end)
