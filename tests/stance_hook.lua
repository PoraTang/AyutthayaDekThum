
-- เฉพาะไฟล์ทดสอบ: ตรวจว่าอาวุธอยู่ในมือหรือที่เก็บ และบังคับเดิน
do
	local go = false
	game:GetService("RunService"):BindToRenderStep("StWalk", 2003, function() local c = Players.LocalPlayer.Character; local h = c and c:FindFirstChildOfClass("Humanoid"); if go and h then h:Move(Vector3.new(0, 0, -1)) end end)
	game:GetService("RunService").Heartbeat:Connect(function() local f = workspace:GetAttribute("Hot") and F.list[Players.LocalPlayer.Character]; if f then f.fight = os.clock() + 1 end end)
	workspace:GetAttributeChangedSignal("StTest"):Connect(function()
		local v = workspace:GetAttribute("StTest"); local f = F.list[Players.LocalPlayer.Character]
		if v == "walk" then go = true elseif v == "stop" then go = false else
			local want = v:find("stowed") ~= nil; local s = f and f.sets and f.sets[1]; local part = s and s.list[1].w.Part0
			print(((f and (f.stowed == true) == want and part and (part.Name ~= "RightHand") == want) and "PASS " or "FAIL ") .. "st " .. v .. "  " .. tostring(part))
			local up = false; for _, t in ipairs(f.char.Humanoid.Animator:GetPlayingAnimationTracks()) do if t.Name:find("ToolNone") then up = true end end; print((up and "FAIL " or "PASS ") .. "st no lifted arm " .. v)
		end
	end)
end
