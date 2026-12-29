import sys, random; sys.path.insert(0,'.')
from rbx import *; import trees, kit
kinds=list(trees.KINDS); GAP=60
def lights(top):
    def svc(c): i=Inst(c,c); top.append(i); return i
    ws=svc('Workspace'); t=Inst('Terrain','Terrain',ws); t.set('Decoration',True).set('GrassLength',.1); Inst('Clouds','Clouds',t,Cover=.5,Density=.35,Color=C3(0xFFF3E2))
    li=svc('Lighting'); li.set('ClockTime',8.5).set('Brightness',3.0).set('GeographicLatitude',14.3).set('GlobalShadows',True).set('EnvironmentDiffuseScale',.6).set('EnvironmentSpecularScale',.4).set('Technology',Tok(4))
    li.set('Ambient',C3(0x5A5048)).set('OutdoorAmbient',C3(0x8A7F70)).set('ShadowSoftness',.3).set('ExposureCompensation',.25)
    Inst('Atmosphere','Atmosphere',li,Density=.28,Offset=.15,Haze=1.4,Glare=.2,Color=C3(0xE8CFA6),Decay=C3(0xB98A5A)); Inst('Sky','Sky',li,SunAngularSize=11.0)
    Inst('ColorCorrectionEffect','Warm',li,TintColor=C3(0xFFF4E0),Saturation=.06,Contrast=.08); Inst('BloomEffect','Bloom',li,Intensity=.35,Size=20.0,Threshold=1.4)
    return ws
top=[]; ws=lights(top); b=B(ws,0,0,0)
for i,k in enumerate(kinds):
    n=STATS['parts']; trees.tree(b.at(i*GAP,0,0),k); a=STATS['parts']-n
    n=STATS['parts']; o=k if k in('bodhi','mango','palm','banana','bamboo','golden','flame','frangipani','sakura','pine','dead') else {'tan':'palm','lamphu':'mango'}.get(k,'bodhi'); kit.tree(b.at(i*GAP,0,300),o); print(k,a,'old',STATS['parts']-n)
T=lambda k,x,z,s=1,y=0: trees.tree(b.at(x,y,-1000+z,x*7%360),k,s)
for a in (('tan',-34,40,1),('tan',-22,62,1.1),('tan',-52,70,.95),('tan',6,96,1.05),('tan',-10,110,.95),('mango',30,46,1.1),('banana',14,26,1),('bamboo',52,40,1.1),('golden',-62,34,1),('palm',62,74,1.1),('palm',74,60,.95),('banyan',44,130,1.2),('flame',-90,90,1.1),('takian',-40,150,1.1),('bodhi',96,120,1.1),('mango',-70,130,1.2),('bamboo',10,150,1.2),('mango',-120,140,1.2),('golden',110,70,1)): T(*a)
T('lamphu',500,0,1.15); T('lamphu',526,16,1); T('lamphu',474,14,.95); T('palm',552,40,1); T('tan',450,60,1); T('tan',462,74,1.1); T('bamboo',500,56,1.1)
o=['<roblox version="4">']; [i.write(o) for i in top]; o.append('</roblox>'); open('stage.rbxlx','w',encoding='utf8').write(''.join(o))
