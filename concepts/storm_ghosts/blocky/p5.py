def ed(f,L):
    s=open(f,encoding='utf8').read()
    for a,b in L: assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    open(f,'w',encoding='utf8').write(s)
ed('storm.py.txt',[("m.at(0, 7.5, -.32, 0, .82, 8)","m.at(0, 7.42, -.42, 0, .86, 24)")])
ed('src/client/Ghosts.client.lua',[("turn.head = turn.body * ANG(0.12 +","turn.head = turn.body * ANG((u.k > 4 and -0.12 or 0.12) +")])
ed('src/server/Enemies.lua',[('kind ~= "pret" and 2.2 or 1, 0)','kind ~= "pret" and 2.2 or s.art == "x9" and 5 or 1, 0)'),('m:ScaleTo(2.8)','m:ScaleTo(s.art == "x9" and 6 or 2.8)')])
s=open('storm.server.lua',encoding='utf8').read(); i=s.index('	local L = {'); j=s.index('	local x, z = -1128')
s=s[:i]+'	local L = { { "x9", "pret", C3(170, 190, 190) }, { "x12", "takian", C3(150, 210, 255) }, { "x11", "takian", C3(90, 255, 200) }, { "x14", "takian", C3(255, 210, 130) }, { "x15", "takian", C3(150, 215, 255) } }\n'+s[j:]
for a,b in (('k * far * 0.72','k * far * 0.9'),('x + (big and 11 or 6.2)','x + (big and -11 or 6.2)'),('big and 2 or 1.6','big and 1 or 1.6'),('cam(x + 2, y + 13, z + 58, x + 2, y + 25, z)','cam(x - 9, y + 15, z + 60, x - 2, y + 26, z)'),
 ('task.wait(3.4); shot(s[1]); st:Destroy()','if big or s[1] == "x12" then task.wait(3.4); shot(s[1]) else task.wait(1) end; st:Destroy()'),
 ('if not big and s[1] ~= "x15" and s[1] ~= "x11" and s[1] ~= "x14" then','if s[1] ~= "x12" then\n			ck("we reach " .. s[1], (function() char:PivotTo(CFrame.new(x, y + 3.1, z + 8)); task.wait(0.2); local h = #E.within(root.Position, Vector3.new(0, 0, -1), 8, 100) > 0; local a = e.hum.Health; E.damage(plr, e, 5); return h and e.hum.Health < a end)(), e.size)')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open('storm.server.lua','w',encoding='utf8').write(s)
