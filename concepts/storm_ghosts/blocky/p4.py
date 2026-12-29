def ed(f,L):
    s=open(f,encoding='utf8').read()
    for a,b in L: assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    open(f,'w',encoding='utf8').write(s)
ed('storm.py.txt',[("(None, 0xE8FBFF), 'slit'","(0xE8FBFF, None), 'slit'"),("(.42, .5, .58, .6, .4)[i], .12, (0x6A4632, 0x59606A, 0x6A4632, 0x4E555E, 0x6A4632)[i]","(.34, .4, .46, .42, .22)[i], .1, (0x5E564E, 0x676460, 0x5C4A3C, 0x6A6864, 0x5E564E)[i]"),
 ("m.cy(0, 1.18, .06, 1.1, .12, 0x1A1412)","m.cy(0, 1.18, .06, 1.0, .1, 0x1A1412); [m.bc(.36*math.sin(a), 1.28, .06-.34*math.cos(a), .2, .12, .5, 0x1A1412, (20, -math.degrees(a), 0), 1.2) for a in np.arange(0, 6.2, .8)]")])
ed('tools/foeart.py',[("0xE0261C}","0xE0261C, 0x7FDCFF, 0xE8FBFF, 0x3CFFB0, 0xFFC860}"),("if t in ('head', 'body', 'orbit', 'armR', 'armL'): pass","if t in ('head', 'body', 'orbit', 'armR', 'armL', 'legR', 'legL'): pass"),
 ("rows = []; piv = PIV[kind]","rows = []; piv = ghosts.SPIV.get(fn.__name__) or PIV[kind]; more = ''.join('%s = true, ' % k for k in ('walk', 'hop') if getattr(fn, k, 0))"),
 ("""'{ kind = "%s", scale = %s, pivot""","""'{ kind = "%s", %sscale = %s, pivot"""),("% (kind, n(scale), P,","% (kind, more, n(scale), P,"),
 ("('pret', 1.75)), 1)","('pret', 1.75), ('pret', 6), ('storm', 1.55), ('storm', 1.6), ('storm', 1.6), ('storm', 1.6), ('storm', 1.55), ('storm', 2.1)), 1)"),
 ("PIV = dict(","PIV = dict(storm=dict(HUM, legR=(.45, 2.0, 0), legL=(-.45, 2.0, 0)), ")])
ed('src/client/Ghosts.client.lua',[("takian = 7.5","takian = 7.5, storm = 9"),
 ("base = at * CF(0, 0.45 + 0.18 * sin(t * 1.5) + 0.3 * up,","local amp = clamp(speed / 12, 0, 1); u.p = (u.p + dt * speed / (6 * u.k)) % 1; local s = sin(u.p * 2 * pi)\n		turn.legR, turn.legL = ANG(0.6 * s * amp, 0, 0), ANG(-0.6 * s * amp, 0, 0)\n		base = at * CF(0, (u.art.hop and 1.6 * math.abs(s) * amp or u.art.walk and 0.12 * math.abs(s) * amp or 0.45 + 0.18 * sin(t * 1.5)) + 0.3 * up,")])
A=[('x10','ผีฟ้าผ่า',1.55),('x11','พรายสายฝน',1.6),('x12','ขุนศึกหัวขาด',1.6),('x13','ปอบคลั่ง',1.6),('x14','กองกอยพายุ',1.55),('x15','รามสูร',2.1)]
s=open('src/shared/GameData.lua',encoding='utf8').read(); import re
i=s.index('takian = { { art = "x6"'); j=s.index('} },',i); s=s[:j+1]+''.join(', { art = "%s", name = "%s", w = 0, scale = %s }'%a for a in A)+s[j+1:]
i=s.index('pret = { { art = "x7"'); s=s[:i]+'pret = { { art = "x9", name = "เปรตยักษ์", w = 0 }, '+s[i+len('pret = { '):]
open('src/shared/GameData.lua','w',encoding='utf8').write(s)
s=open('night.server.lua',encoding='utf8').read(); i=s.index('	local L = {'); j=s.index('	end\nend)\nck("no errors"')
s=s[:i]+'''	-- ฝนและฟ้าแลบสำหรับถ่ายรูป
	local function storm(c, far)
		local f = Instance.new("Folder"); f.Name = "PhotoStorm"; local r = Random.new(5)
		local function rod(a, b, w, col, tr) local p = Instance.new("Part"); p.Anchored, p.CanCollide, p.CanQuery, p.CastShadow = true, false, false, false; p.Material, p.Color, p.Transparency = Enum.Material.Neon, col, tr; p.Size = Vector3.new(w, w, (a - b).Magnitude); p.CFrame = CFrame.lookAt((a + b) / 2, b); p.Parent = f end
		for i = 1, 420 do local z = r:NextNumber(-far, 11); local s = 1.1 * (18 - z) / 2 + 6; local a = c + Vector3.new(r:NextNumber(-s, s), r:NextNumber(0, s * 1.3 + 4), z); rod(a, a + Vector3.new(0.35, -2.6, 0), 0.035 + math.max(0, -z) * 0.0016, Color3.fromRGB(170, 195, 220), 0.55) end
		for k = -1, 1, 2 do local p = c + Vector3.new(k * far * 0.72, far * 1.3, -far); for _ = 1, 11 do local q = p + Vector3.new(r:NextNumber(-7, 7), -far * 0.12, 0); rod(p, q, 0.5, Color3.fromRGB(215, 235, 255), 0); if r:NextNumber() < 0.35 then rod(q, q + Vector3.new(r:NextNumber(-14, 14), -9, 0), 0.25, Color3.fromRGB(190, 220, 255), 0.1) end; p = q end end
		f.Parent = workspace; return f
	end
	local C3 = Color3.fromRGB
	local L = { { "x10", "takian", C3(120, 200, 255) }, { "x11", "takian", C3(90, 255, 200) }, { "x12", "takian", C3(150, 210, 255) }, { "x13", "takian", C3(255, 120, 100) }, { "x14", "takian", C3(255, 210, 130) }, { "x15", "takian", C3(150, 215, 255) }, { "x9", "pret", C3(200, 220, 230) } }
	local x, z = -1128, -440
	for _, s in ipairs(L) do
		pcall(plr.RequestStreamAroundAsync, plr, Vector3.new(x, 5, z), 4)
		for m, e in pairs(E.list) do if (e.data.ghost or e.data.night) and (e.root.Position - Vector3.new(x, 5, z)).Magnitude < 90 then E.list[m] = nil; m:Destroy() end end
		local big = s[1] == "x9"
		local e = E.spawn(s[2], x, z, 0, nil, nil, s[1]); e.busy = 1e12; e.root.Anchored = true; e.root.CFrame = CFrame.new(e.root.Position) * CFrame.Angles(0, math.rad(192), 0)
		for _, l in ipairs(e.model:GetDescendants()) do if l:IsA("PointLight") then l.Color, l.Brightness, l.Range = s[3], big and 2 or 1.6, big and 60 or 20 end end
		local y = E.groundAt(x, z) or 0; if typeof(y) == "Vector3" then y = y.Y end
		char:PivotTo(CFrame.new(x + (big and 11 or 6.2), y + 3.1, z + (big and 8 or 2)) * CFrame.Angles(0, math.rad(180), 0))
		if big then cam(x + 2, y + 13, z + 58, x + 2, y + 25, z) else local k = s[1] == "x15" and 1.45 or 1; cam(x + 1.8, y + 5, z + 15.5 * k, x + 1.8, y + 5.4 * k, z) end
		local st = storm(Vector3.new(x + 1.8, y, z), big and 60 or 45); Lt.ClockTime = 20.6; task.wait(3.4); shot(s[1]); st:Destroy()
		if not big and s[1] ~= "x15" and s[1] ~= "x11" and s[1] ~= "x14" then
			root.Anchored = false; char:PivotTo(CFrame.new(x, y + 3.1, z + 8)); local hp = hum.Health; e.root.Anchored = false; e.busy = 0; local t = os.clock(); repeat task.wait(0.1) until hum.Health < hp or os.clock() - t > 6
			ck("ghost hits " .. s[1], hum.Health < hp, ("%.1fs"):format(os.clock() - t)); root.Anchored = true
		end
		E.list[e.model] = nil; e.model:Destroy()
'''+s[j:]
open('storm.server.lua','w',encoding='utf8').write(s)
