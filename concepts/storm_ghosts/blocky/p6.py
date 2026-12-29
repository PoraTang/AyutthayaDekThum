def ed(f,L):
    s=open(f,encoding='utf8').read()
    for a,b in L: assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    open(f,'w',encoding='utf8').write(s)
ed('storm.py.txt',[("m.at(0, 7.42, -.42, 0, .86, 24)","m.at(0, 7.5, -.5, 0, .9, -24)"),("m.at(0, 3.8, -.3, 0, 1.15, 12)","m.at(0, 3.8, -.3, 0, 1.15, -6)"),("m.at(0, 2.5, -1.75, 0, 1.45, 4)","m.at(0, 2.5, -1.75, 0, 1.45, -3)")])
ed('src/server/Enemies.lua',[('s.art == "x9" and 5 or 1','s.art == "x9" and 6.4 or 1')])
s=open('storm.server.lua',encoding='utf8').read(); i=s.index('	local L = {'); j=s.index('	local x, z = -1128')
s=s[:i]+'	local L = { { "x9", "pret", C3(170, 190, 190) }, { "x11", "takian", C3(90, 255, 200) }, { "x13", "takian", C3(255, 120, 100) } }\n'+s[j:]
s=s.replace('or s[1] == "x12" then task.wait(3.4)','or true then task.wait(3.4)').replace('if s[1] ~= "x12" then','if s[1] == "x13" then')
open('storm.server.lua','w',encoding='utf8').write(s)
