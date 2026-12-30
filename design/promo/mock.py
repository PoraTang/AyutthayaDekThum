"""python mock.py fps from to step touch(0/1) -> luau bundle to stdout file"""
import sys,os,re,glob
sys.path.insert(0,'tools'); P=os.environ['P']
import animals as A, sita, numpy as np
fps,fr,to,st,touch=sys.argv[1:6]; out=sys.argv[6]
rd=lambda p:open(p,encoding='utf8').read()
def lua(v):
    if isinstance(v,dict): return '{'+','.join('[%s]=%s'%(lua(k),lua(x)) for k,x in v.items())+'}'
    if isinstance(v,(list,tuple)): return '{'+','.join(map(lua,v))+'}'
    if isinstance(v,str): return '"%s"'%v
    if v is None: return 'nil'
    if isinstance(v,bool): return str(v).lower()
    return repr(round(float(v),4))
s=['TOUCH=%s; VW,VH=1280,592; FPS,FROM,TO,STEP=%s,%s,%s,%s'%('true' if touch=='1' else 'false',fps,fr,to,st),rd(P+'/mock.luau')]
def mod(n,w,src): s.append('addmod("%s","%s",function(script)\n%s\nend)'%(n,w,src))
for n in 'Look Wardrobe Hair Faces HorseRig IntroArt IntroSets FolkArt MasterArt SitaArt MonkeyArt Moves'.split(): mod(n,'shared',rd('src/shared/%s.lua'%n))
mod('FaceIds','shared','return {}'); mod('MapData','shared','return {}'); mod('GameData','shared','return {mounts={},enemies={}}')
if os.path.exists('src/shared/HairMesh.lua'): mod('HairMesh','shared',rd('src/shared/HairMesh.lua'))
for n in 'Poses Bodies FoeParts HeavyGait HorseAnim Folk Fx UI IntroCast'.split(): mod(n,'client',rd('src/client/%s.lua'%n))
mod('IntroMain','client',rd('src/client/Intro.client.lua')); s.append('INTRO=client.IntroMain')
turn=A.rot(0,0,90)
for k in ('HorseHero','Horse8','Elephant2','ElephantFoe','Horse3','Horse4','Horse5','Horse6','Horse7'):
    p,J,rig=A.parts(k); body=next(c for _,c,_,_,_,t,_ in p if t=='Body'); rows=[]
    for kk,c,z,R,col,t,mat in p:
        if kk=='c': R=R@turn; z=(z[1],z[0],z[2])
        rows.append([t,kk,*z,[*c,*np.array(R).ravel()],'%02X%02X%02X'%tuple(int(v*.8) for v in col)]+(['%.4g,%.4g,%.4g'%tuple(J[t]-body)] if t in J else []))
    s.append('asset("%sMount","%s",%s)'%(k,rig,lua(rows)))
s.append('LOOKME=table.clone(require(shared.Wardrobe).default); LOOKME.hair="%s"; LOOKME.eye="%s"; LOOKME.brow="%s"; LOOKME.mouth="%s"'%tuple(os.environ.get('LOOK','messy sharp thick small').split()))
s.append((rd(P+'/pr/pre.luau')+rd(P+'/pr/shots.luau')+'\nSID="'+os.environ['SID']+'"\n'+rd(P+'/pr/post.luau'))); open(out,'w',encoding='utf8').write('\n'.join(s))
