f='src/server/Enemies.lua'; s=open(f,encoding='utf8').read()
a='	motor("Neck", torso, head, CFrame.new(0, 1, 0) * up,'; assert s.count(a)==1
s=s.replace(a,'	motor("Neck", torso, head, CFrame.new(0, s.ghost and kind ~= "pret" and 2.2 or 1, 0) * up,')
s=s.replace("Color3.fromRGB(255, 60, 40) or","Color3.fromRGB(255, 120, 80) or").replace("14, 0.55;","14, kind == \"krasue\" and 0.3 or 0.55;"); open(f,'w',encoding='utf8').write(s)
f='night.server.lua'; s=open(f,encoding='utf8').read(); i=s.index('	local L = {'); j=s.index('	end\nend)\nck("no errors"')
s=s[:i]+'''	local L = { { "x1", "krasue", -888, 0 }, { "x2", "krasue", -888, 0 }, { "x3", "krahang", -1128, -440 }, { "x6", "takian", 352, -1460, -4 }, { "x4", "tani", -848, 640, 0, true }, { "x5", "tani", -848, 640, 0, true } }
	for _, s in ipairs(L) do
		local x, z = s[3] + (s[5] or 0), s[4]; pcall(plr.RequestStreamAroundAsync, plr, Vector3.new(x, 5, z), 6)
		for m, e in pairs(E.list) do if (e.data.ghost or e.data.night) and (e.root.Position - Vector3.new(x, 5, z)).Magnitude < 90 then E.list[m] = nil; m:Destroy() end end
		if s[6] then -- หาที่โล่งใกล้ดงกล้วย: ไม่มีอะไรบังระหว่างกล้องกับผี
			local best, bc = nil, 1e9
			for ix = -4, 4 do for iz = -3, 3 do local p = Vector3.new(x + ix * 9, 9, z + iz * 9); local c = #workspace:GetPartBoundsInBox(CFrame.new(p + Vector3.new(0, 0, 7)), Vector3.new(12, 12, 24)); if c < bc then best, bc = p, c end end end
			x, z = best.X, best.Z; print("open", x, z, bc)
		end
		local e = E.spawn(s[2], x, z, 0, nil, nil, s[1]); e.busy = 1e12; e.root.Anchored = true; e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.rad(192), 0)
		local y = E.groundAt(x, z) or 0; if typeof(y) == "Vector3" then y = y.Y end
		char:PivotTo(CFrame.new(x + 5.2, y + 3.1, z + 1.5) * CFrame.Angles(0, math.rad(180), 0))
		cam(x + 1.6, y + 4.6, z + 14.5, x + 1.6, y + 4.6, z); Lt.ClockTime = 20.6; task.wait(3.6); shot(s[1]); 
		-- ตีกันได้จริงไหม: เราตีถึงผี และผีเดินมาตีเรา
		if s[1] ~= "x2" and s[1] ~= "x5" then
			local pos = e.root.Position; root.Anchored = false; char:PivotTo(CFrame.new(x, y + 3.1, z + 7)); task.wait(0.2)
			ck("we reach " .. s[1], #E.within(root.Position, (Vector3.new(pos.X, root.Position.Y, pos.Z) - root.Position).Unit, 8, 100) > 0, e.size)
			local hp = hum.Health; e.root.Anchored = false; e.busy = 0; local t = os.clock(); repeat task.wait(0.1) until hum.Health < hp or os.clock() - t > 7
			ck("ghost hits " .. s[1], hum.Health < hp, ("%.1fs"):format(os.clock() - t)); local h2 = e.hum.Health; E.damage(plr, e, 5); ck("ghost hurt " .. s[1], e.hum.Health < h2); root.Anchored = true
		end
		E.list[e.model] = nil; e.model:Destroy()
'''+s[j:]
open(f,'w',encoding='utf8').write(s)
