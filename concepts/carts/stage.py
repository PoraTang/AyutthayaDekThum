import sys; from rbx import *; import carts, kit
src=open('../trees/stage.py',encoding='utf8').read(); exec(src[src.index('def lights'):src.index('top=[]')])
top=[]; ws=lights(top); b=B(ws,0,0,0)
for i,k in enumerate(carts.CARTS): n=STATS['parts']; carts.build(b.at(i*70,0,0),k); print(k,STATS['parts']-n)
n=STATS['parts']; kit.vehicle(b.at(-70,0,0),'Cart'); print('old',STATS['parts']-n)
o=['<roblox version="4">']; [i.write(o) for i in top]; o.append('</roblox>'); open('stage.rbxlx','w',encoding='utf8').write(''.join(o))
