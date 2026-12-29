"""python tools/build.py  ->  AyutthayaRPG.rbxlx (open in Roblox Studio)."""
import sys, os, base64, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from rbx import *
import world as w, sita, kit, animals, weapons, trees, carts, wargate, siege, plaza
from smoothgrid import encode
def lua(v):
    if isinstance(v, str): return '"%s"' % v.replace('"', '\\"').replace('\n', '\\n')
    if isinstance(v, bool): return str(v).lower()
    if isinstance(v, dict): return '{' + ','.join('%s=%s' % (k, lua(x)) for k, x in v.items()) + '}'
    if isinstance(v, (list, tuple)): return '{' + ','.join(lua(x) for x in v) + '}'
    return '%g' % round(float(v), 1)
def script(cls, name, parent, path=None, src=None): return Inst(cls, name, parent, Source=Src(src if src is not None else open(path, encoding='utf8').read()))
def terrain_colors():
    """Warmer, richer ground colours (order fixed by Roblox: 2 unused, then these 21 materials)."""
    c = [0x55803A, 0x7B776E, 0x7F7E7A, 0x96604A, 0xD6BC8A, 0x8B6D4F, 0x6F695F, 0x65B0EA, 0xC3C7DA, 0xC9A877, 0x6B5236, 0x4B4A4A, 0xA5804F, 0xE89C4A, 0x5A5650, 0xA08C72, 0x81C2E0, 0x5E8A3C, 0xC6BDB5, 0xC4B48F, 0xB09A80]
    return '<BinaryString name="MaterialColors">%s</BinaryString>' % base64.b64encode(bytes(6) + b''.join(bytes(rgb(v)) for v in c)).decode()
class Own:
    """An item copied as it is from a Roblox model file."""
    def __init__(s, xml): s.xml = xml
    def write(s, out): out.append(s.xml)
def boss_models(parent):
    """models/bosses/<id>.rbxmx -> ServerStorage/Bosses/<id>. Files with other names are listed and left out."""
    import xml.etree.ElementTree as ET
    ids = ('boss_tiger', 'boss_general', 'boss_spirit', 'boss_giant'); f = Inst('Folder', 'Bosses', parent); d = os.path.join(ROOT, 'models', 'bosses')
    for p in sorted(glob.glob(os.path.join(d, '*.rbx*'))):
        n = os.path.splitext(os.path.basename(p))[0]
        if n not in ids or not p.endswith('.rbxmx'): print('  boss model not used:', os.path.basename(p), '(need one of', ', '.join(ids), '+ .rbxmx)'); continue
        top = [i for i in ET.parse(p).getroot().findall('Item') if i.get('class') == 'Model']
        if not top: print('  boss model has no Model at the top:', p); continue
        m = top[0]; names = {i.get('class') for i in m.iter('Item')}; parts = [q.text for i in m.iter('Item') for q in i.findall("Properties/string[@name='Name']")]
        if 'Humanoid' not in names or 'HumanoidRootPart' not in parts: print('  boss model needs a Humanoid and a HumanoidRootPart:', p); continue
        next(q for q in m.findall("Properties/string") if q.get('name') == 'Name').text = n
        for i in m.iter('Item'): i.set('referent', n + '_' + i.get('referent', '')) if i.get('referent') else None
        for q in m.iter('Ref'):
            if q.text and q.text != 'null': q.text = n + '_' + q.text
        f.kids.append(Own(ET.tostring(m, encoding='unicode'))); print('  boss model:', n)
def main(out, extra=None):
    top = []
    def svc(c): i = Inst(c, c); top.append(i); return i
    ws = svc('Workspace'); ws.set('StreamingEnabled', True).set('StreamingTargetRadius', 700).set('StreamingMinRadius', 220).set('FallenPartsDestroyHeight', -300.0)
    if extra: ws.attr(NoSita=True)      # ไฟล์ทดสอบเดิมเริ่มที่กลางเมือง
    t = Inst('Terrain', 'Terrain', ws); t.set('Decoration', True).set('GrassLength', .35).set('WaterWaveSize', .16).set('WaterWaveSpeed', 8.0).set('WaterTransparency', .35).set('WaterReflectance', .45).set('WaterColor', C3(0x24523F)); t.props.append(terrain_colors()); Inst('Clouds', 'Clouds', t, Cover=.50, Density=.35, Color=C3(0xFFF3E2))
    m = Inst('Folder', 'Map', ws); w.build(m); plaza.build(m, w); D = w.DATA
    t.props.append('<BinaryString name="SmoothGrid"><![CDATA[%s]]></BinaryString>' % base64.b64encode(encode(w.chunks())).decode())
    b = B(m, D['spawn'][0], 0, D['spawn'][1]); s = b.part(0, plaza.TOP-.3, 0, 14, .6, 14, 0xB7A98C, 'Sandstone', cls='SpawnLocation', name='Spawn', tr=1.0); s.set('Neutral', True).set('Duration', 0)
    li = svc('Lighting'); li.set('ClockTime', 8.5).set('Brightness', 3.0).set('GeographicLatitude', 14.3).set('GlobalShadows', True).set('EnvironmentDiffuseScale', .6).set('EnvironmentSpecularScale', .4).set('Technology', Tok(4))
    li.set('Ambient', C3(0x5A5048)).set('OutdoorAmbient', C3(0x8A7F70)).set('ShadowSoftness', .3).set('ExposureCompensation', .25)
    Inst('Atmosphere', 'Atmosphere', li, Density=.28, Offset=.15, Haze=1.4, Glare=.2, Color=C3(0xE8CFA6), Decay=C3(0xB98A5A))
    Inst('Sky', 'Sky', li, StarCount=5000, SunAngularSize=11.0, MoonAngularSize=12.0, CelestialBodiesShown=True)
    Inst('ColorCorrectionEffect', 'Warm', li, TintColor=C3(0xFFF4E0), Saturation=.06, Contrast=.08); Inst('BloomEffect', 'Bloom', li, Intensity=.35, Size=20.0, Threshold=1.4); Inst('SunRaysEffect', 'Rays', li, Intensity=.06)
    rs = svc('ReplicatedStorage'); sh = Inst('Folder', 'Shared', rs)
    import caves
    mp = dict(sita=sita.data(), pool=[round(float(v), 1) for v in caves.NAGA.pools[0][:4]], spawn=D['spawn'], npcs=D['npcs'], camps=D['camps'], bosses=D['bosses'], ghosts=D['ghosts'], targets=D['targets'], labels=D['labels'], rects=D['rects'], lines=D['lines'], wall=D['wall'], ores=D['ores'], herbs=D['herbs'], elephants=D['elephants'], herd=D['herd'], lost=D['lost'], stray=D['stray'], cartSpot=D['cartSpot'], cannons=D['cannons'], nodes=D['nodes'], edges=D['edges'], water=w.water_rects(), bounds=(w.X0, w.Z0, w.NX*w.C, w.NZ*w.C))
    script('ModuleScript', 'MapData', sh, src='-- Generated by tools/build.py\nreturn ' + lua(mp) + '\n')
    as_ = Inst('Folder', 'Assets', rs)       # templates cloned by the server
    kit.horse(B(as_, 0, 0, 0), anchored=False, name='HorseMount'); kit.horse(B(as_, 0, 0, 0), anchored=False, name='WarHorseMount', war=True); [animals.build(B(as_, 0, 0, 0), k, k + 'Mount', anchored=False) for k in animals.ANIMALS]
    weapons.build(as_, ROOT)
    near = lambda mask, r: lambda x, z: bool(mask[max(0, int((z - w.Z0)/w.C) - r):int((z - w.Z0)/w.C) + r + 1, max(0, int((x - w.X0)/w.C) - r):int((x - w.X0)/w.C) + r + 1].any())
    carts.place(m, w, [b.p for _, b, _ in kit.TREES.values()])      # before the trees, so that they keep clear of the carts
    script('ModuleScript', 'TreeData', sh, src=trees.table(trees.plant(m, as_, kit.TREES, near(w.WATER, 6), near(w.paddy, 8))))
    import json; hf = Inst('Folder', 'Hair', as_); hj = json.load(open(os.path.join(ROOT, 'concepts', 'hair', 'models', 'hair.json'), encoding='utf8'))   # uploaded by the owner, ids in tools/hair_ids.json
    for n, (mesh, tex) in json.load(open(os.path.join(HERE, 'hair_ids.json'))).items():
        q = hj[n]; ct = lambda u: Raw('<Content name="@"><uri>%s</uri></Content>' % u); p = Inst('MeshPart', q['file'][3:-4].replace('_', ''), hf, MeshContent=ct(mesh), InitialSize=V3(*q['size']), size=V3(*q['size']), Anchored=True, CanCollide=False, CanTouch=False, CanQuery=False, DoubleSided=True, CastShadow=True)
        Inst('SurfaceAppearance', 'Tip', p, ColorMapContent=ct(tex), AlphaMode=Raw('<token name="@">0</token>'))
    for n in ('Event', 'Request'): Inst('RemoteEvent', n, rs)
    fi = os.path.join(HERE, 'face_ids.json'); ids = json.load(open(fi, encoding='utf8')) if os.path.exists(fi) else {}      # face pictures: uploaded ids, or the pixels themselves until the owner uploads them
    script('ModuleScript', 'FaceIds', sh, src='-- Generated by tools/build.py\nreturn ' + lua(ids) + '\n')
    if not ids:
        for f in sorted(glob.glob(os.path.join(ROOT, 'concepts', 'player_faces', 'game', 'FaceArt*.lua'))): script('ModuleScript', os.path.basename(f)[:-4], sh, src=open(f, encoding='utf8').read())
    S = os.path.join(ROOT, 'src'); sss = svc('ServerScriptService'); sp = svc('StarterPlayer'); sp.set('CameraMaxZoomDistance', 60.0); sps = Inst('StarterPlayerScripts', 'StarterPlayerScripts', sp)
    sp.set('LoadCharacterAppearance', False).set('EnableMouseLockOption', False).set('CharacterUseJumpPower', True).set('CharacterJumpPower', 50.0)
    for sub, par, cls in (('shared', sh, 'ModuleScript'), ('server', sss, None), ('client', sps, None)):
        for f in sorted(glob.glob(os.path.join(S, sub, '*.lua'))):
            if 'Horizon' in f and os.environ.get('OLDCITY'): continue
            n = os.path.basename(f)[:-4]; c = cls or ('Script' if n.endswith('.server') else 'LocalScript' if n.endswith('.client') else 'ModuleScript')
            src = open(f, encoding='utf8').read()
            if extra and n == 'Main.server': src = src.replace('Storm.run()', '').replace('Siege.run()', '')      # ไฟล์ทดสอบสั่งพายุเอง
            if extra and n == 'Dresser.client': src += open(os.path.join(ROOT, 'tests', 'dresser_hook.lua'), encoding='utf8').read()   # test copy only
            if extra and n == 'Upgrade.client': src += open(os.path.join(ROOT, 'tests', 'upgrade_hook.lua'), encoding='utf8').read()
            if extra and n == 'Folk': src = src.replace('\nreturn F', '\nfor i, s in ipairs(F.walkers) do F.list["w" .. i] = s end\nreturn F')
            if extra and n == 'Skills.client': src += open(os.path.join(ROOT, 'tests', 'skills_hook.lua'), encoding='utf8').read()
            if extra and n == 'Trials.client': src += open(os.path.join(ROOT, 'tests', 'trials_hook.lua'), encoding='utf8').read()
            if extra and n == 'War.client': src += open(os.path.join(ROOT, 'tests', 'war_hook.lua'), encoding='utf8').read()
            if extra and n in ('Duel.client', 'Combat.client'): src = src.replace('Players:GetPlayerByUserId(id)', '(Players:GetPlayerByUserId(id) or workspace:FindFirstChild("Rival") and { Character = workspace.Rival, DisplayName = "RivalTest" })').replace('game:GetService("Players"):GetPlayerByUserId(id)', '(game:GetService("Players"):GetPlayerByUserId(id) or workspace:FindFirstChild("Rival") and { Character = workspace.Rival, DisplayName = "RivalTest" })')
            if extra and n == 'Party.client': src += open(os.path.join(ROOT, 'tests', 'party_hook.lua'), encoding='utf8').read()
            if extra and n == 'Arts.client': src += open(os.path.join(ROOT, 'tests', 'arts_hook.lua'), encoding='utf8').read()
            if extra and n == 'Yantra.client': src += open(os.path.join(ROOT, 'tests', 'yantra_hook.lua'), encoding='utf8').read()
            if extra and n == 'Ritual.client': src += open(os.path.join(ROOT, 'tests', 'ritual_hook.lua'), encoding='utf8').read()
            if extra and n == 'Stable.client': src += open(os.path.join(ROOT, 'tests', 'stable_hook.lua'), encoding='utf8').read()
            if extra and n == 'Combat.client': src += open(os.path.join(ROOT, 'tests', 'combat_hook.lua'), encoding='utf8').read() + open(os.path.join(ROOT, 'tests', 'bow_hook.lua'), encoding='utf8').read()
            if extra and n == 'Fighter': src = src[:src.rindex('return F')] + open(os.path.join(ROOT, 'tests', 'stance_hook.lua'), encoding='utf8').read() + 'return F\n'
            if extra and n == 'HUD.client': src = src.replace('\nwhile true do', open(os.path.join(ROOT, 'tests', 'hud_hook.lua'), encoding='utf8').read() + open(os.path.join(ROOT, 'tests', 'daily_hook.lua'), encoding='utf8').read() + '\nwhile true do', 1)
            script(c, n.split('.')[0], par, src=src)
    if extra: script('Script', 'PlayTest', sss, extra); script('LocalScript', 'TestDrive', sps, os.path.join(ROOT, 'tests', 'drive.client.lua'))
    ss = svc('ServerStorage'); boss_models(ss); wf = Inst('Folder', 'War', ss); wargate.battle1(wf); wargate.chest(wf); wargate.gate(m.kids and {'City': next(k for k in m.kids if k.name == 'City')}['City'], B); siege.post(next(k for k in m.kids if k.name == 'City'), B); svc('StarterGui'); svc('SoundService'); svc('StarterPack')
    o = ['<roblox version="4">']
    for i in top: i.write(o)
    if os.path.exists(out) and os.path.dirname(os.path.abspath(out)) == ROOT:   # keep the previous file: it may hold edits made in Studio
        import shutil, time; os.makedirs(os.path.join(ROOT, 'backup'), exist_ok=True); shutil.copy2(out, os.path.join(ROOT, 'backup', time.strftime('%Y%m%d-%H%M%S-') + os.path.basename(out)))
    o.append('</roblox>'); open(out, 'w', encoding='utf8').write(''.join(o)); print(out, os.path.getsize(out)//1024, 'KB  parts', STATS['parts'])
if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'AyutthayaRPG.rbxlx'), sys.argv[2] if len(sys.argv) > 2 else None)
