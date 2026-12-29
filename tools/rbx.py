"""Minimal Roblox place (.rbxlx) writer plus a small local-frame part builder."""
import math, struct, base64
from xml.sax.saxutils import escape
MAT = dict(Plastic=256, SmoothPlastic=272, Neon=288, Wood=512, WoodPlanks=528, Marble=784, Slate=800, Concrete=816, Granite=832,
           Brick=848, Pebble=864, Cobblestone=880, Rock=896, Sandstone=912, Basalt=788, Limestone=820, Pavement=836, CorrodedMetal=1040,
           Foil=1072, Metal=1088, Grass=1280, LeafyGrass=1284, Sand=1296, Fabric=272, Mud=1344, Ground=1360, Glass=1568,
           # Fabric is drawn as SmoothPlastic: Roblox's own Fabric texture turns bright cloth almost black
           Cardboard=2304, Carpet=2305, CeramicTiles=2306, ClayRoofTiles=2307, RoofShingles=2308, Leather=2309, Plaster=2310)
_id = [0]
class Inst:
    __slots__ = ('cls', 'props', 'kids', 'id', 'attrs', 'tags', 'name')
    def __init__(s, cls, name=None, parent=None, **props):
        s.cls = cls; s.name = name or cls; s.props = []; s.kids = []; s.attrs = {}; s.tags = []
        _id[0] += 1; s.id = 'R%d' % _id[0]
        if parent is not None: parent.kids.append(s)
        for k, v in props.items(): s.set(k, v)
    def set(s, k, v):
        if isinstance(v, bool): x = '<bool name="%s">%s</bool>' % (k, str(v).lower())
        elif isinstance(v, int): x = '<int name="%s">%d</int>' % (k, v)
        elif isinstance(v, float): x = '<float name="%s">%.5g</float>' % (k, v)
        elif isinstance(v, str): x = '<string name="%s">%s</string>' % (k, escape(v))
        else: x = v.xml(k)
        s.props.append(x); return s
    def tag(s, *t): s.tags += t; return s
    def attr(s, **k): s.attrs.update(k); return s
    def write(s, out):
        out.append('<Item class="%s" referent="%s"><Properties><string name="Name">%s</string>' % (s.cls, s.id, escape(s.name)))
        out.extend(s.props)
        if s.attrs:
            b = struct.pack('<I', len(s.attrs))
            for k, v in s.attrs.items():
                kb = k.encode(); b += struct.pack('<I', len(kb)) + kb
                if isinstance(v, bool): b += b'\x03' + bytes([v])
                elif isinstance(v, str): vb = v.encode(); b += b'\x02' + struct.pack('<I', len(vb)) + vb
                else: b += b'\x06' + struct.pack('<d', v)
            out.append('<BinaryString name="AttributesSerialize">%s</BinaryString>' % base64.b64encode(b).decode())
        if s.tags: out.append('<BinaryString name="Tags">%s</BinaryString>' % base64.b64encode('\0'.join(s.tags).encode()).decode())
        out.append('</Properties>')
        for k in s.kids: k.write(out)
        out.append('</Item>\n')
class Tok:
    def __init__(s, v): s.v = v
    def xml(s, k): return '<token name="%s">%d</token>' % (k, s.v)
class V3:
    def __init__(s, x, y, z): s.v = (x, y, z)
    def xml(s, k): return '<Vector3 name="%s"><X>%.4g</X><Y>%.4g</Y><Z>%.4g</Z></Vector3>' % ((k,) + s.v)
class C3:
    def __init__(s, c): s.c = rgb(c)
    def xml(s, k): return '<Color3 name="%s"><R>%.4f</R><G>%.4f</G><B>%.4f</B></Color3>' % ((k,) + tuple(v / 255 for v in s.c))
class Raw:
    def __init__(s, t): s.t = t
    def xml(s, k): return s.t.replace('@', k)
def Src(t): return Raw('<ProtectedString name="@"><![CDATA[' + t.replace(']]>', ']] >') + ']]></ProtectedString>')
def FontFace(w=700): return Raw('<Font name="@"><Family><url>rbxasset://fonts/families/Sarabun.json</url></Family><Weight>%d</Weight><Style>Normal</Style></Font>' % w)
def UD2(a, b, c, d): return Raw('<UDim2 name="@"><XS>%g</XS><XO>%d</XO><YS>%g</YS><YO>%d</YO></UDim2>' % (a, b, c, d))
def rgb(c): return ((c >> 16) & 255, (c >> 8) & 255, c & 255) if isinstance(c, int) else tuple(c)
def shade(c, f): return tuple(max(0, min(255, int(v * f))) for v in rgb(c))

def rot(rx=0, ry=0, rz=0):
    """Degrees; R = Ry * Rx * Rz, row-major 9-tuple."""
    a, b, c = (math.radians(v) for v in (rx, ry, rz))
    sx, cx, sy, cy, sz, cz = math.sin(a), math.cos(a), math.sin(b), math.cos(b), math.sin(c), math.cos(c)
    return (cy*cz + sy*sx*sz, -cy*sz + sy*sx*cz, sy*cx, cx*sz, cx*cz, -sx, -sy*cz + cy*sx*sz, sy*sz + cy*sx*cz, cy*cx)
I3 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
def mm(a, b): return tuple(sum(a[3*i+k] * b[3*k+j] for k in range(3)) for i in range(3) for j in range(3))
def mv(a, v): return tuple(a[3*i]*v[0] + a[3*i+1]*v[1] + a[3*i+2]*v[2] for i in range(3))
def cfxml(name, p, R):
    n = ('R00', 'R01', 'R02', 'R10', 'R11', 'R12', 'R20', 'R21', 'R22')
    return '<CoordinateFrame name="%s"><X>%.6g</X><Y>%.6g</Y><Z>%.6g</Z>%s</CoordinateFrame>' % (name, *p, ''.join('<%s>%.6g</%s>' % (a, b, a) for a, b in zip(n, R)))
class CF:
    def __init__(s, p, R=I3): s.p, s.R = p, R
    def xml(s, k): return cfxml(k, s.p, s.R)
STATS = {'parts': 0}
class B:
    """Builds parts under `parent` in a local frame (position + rotation)."""
    def __init__(s, parent, x=0, y=0, z=0, yaw=0, R=None): s.o = parent; s.p = (x, y, z); s.R = R or rot(0, yaw, 0)
    def world(s, x, y, z): v = mv(s.R, (x, y, z)); return tuple(a + b for a, b in zip(s.p, v))
    def at(s, x, y, z, yaw=0, parent=None): return B(parent or s.o, *s.world(x, y, z), R=mm(s.R, rot(0, yaw, 0)))
    def model(s, name, cls='Model'): m = Inst(cls, name, s.o); return B(m, *s.p, R=s.R)
    def part(s, x, y, z, sx, sy, sz, color, mat='SmoothPlastic', r=None, cls='Part', shape=None, name='P', solid=True, tr=0.0, shadow=True, anchored=True):
        """x,y,z = CENTRE in the local frame; r = (rx,ry,rz) degrees."""
        R = mm(s.R, rot(*r)) if r else s.R
        i = Inst(cls, name, s.o); c = rgb(color); STATS['parts'] += 1
        i.props += [cfxml('CFrame', s.world(x, y, z), R),
            '<Vector3 name="size"><X>%.4g</X><Y>%.4g</Y><Z>%.4g</Z></Vector3>' % (max(sx, .05), max(sy, .05), max(sz, .05)),
            '<Color3uint8 name="Color3uint8">%d</Color3uint8><token name="Material">%d</token><token name="TopSurface">0</token><token name="BottomSurface">0</token>' % (0xFF000000 | c[0] << 16 | c[1] << 8 | c[2], MAT[mat])]
        if anchored: i.props.append('<bool name="Anchored">true</bool>')
        if shape is not None: i.props.append('<token name="shape">%d</token>' % shape)
        if not solid: i.props.append('<bool name="CanCollide">false</bool><bool name="CanTouch">false</bool><bool name="CanQuery">false</bool>')
        if tr: i.props.append('<float name="Transparency">%g</float>' % tr)
        if not shadow: i.props.append('<bool name="CastShadow">false</bool>')
        return i
    def box(s, x, y0, z, sx, sy, sz, color, mat='SmoothPlastic', **k): return s.part(x, y0 + sy / 2, z, sx, sy, sz, color, mat, **k)
    def cyl(s, x, y0, z, d, h, color, mat='SmoothPlastic', **k):
        return s.part(x, y0 + h / 2, z, h, d, d, color, mat, r=(0, 0, 90), shape=2, **k)
    def ball(s, x, y, z, d, color, mat='SmoothPlastic', **k): return s.part(x, y, z, d, d, d, color, mat, shape=0, **k)
    def gable(s, x, y0, z, w, h, t, color, mat, **k):
        """Triangle in the local X/Y plane, thickness t along Z, w = full width."""
        s.part(x - w/4, y0 + h/2, z, t, h, w/2, color, mat, r=(0, 90, 0), cls='WedgePart', **k)
        s.part(x + w/4, y0 + h/2, z, t, h, w/2, color, mat, r=(0, -90, 0), cls='WedgePart', **k)
    def slopes(s, x, y0, z, wi, wo, h, L, t, color, mat, **k):
        """Pair of roof slabs, ridge along Z: from half-width wi (top) to wo (bottom)."""
        run = wo - wi; ln = math.hypot(run, h); a = math.degrees(math.atan2(h, run))
        for sg in (1, -1):
            s.part(x + sg * (wi + wo) / 2, y0 + h / 2, z, ln, t, L, color, mat, r=(0, 0, -sg * a), **k)
    def pyramid(s, x, y0, z, w, d, h, color, mat, **k):
        for sx, sz, ry in ((1, 1, 90), (-1, 1, 0), (-1, -1, -90), (1, -1, 180)):
            a, b = (w/2, d/2) if ry % 180 == 0 else (d/2, w/2)
            s.part(x + sx*w/4, y0 + h/2, z + sz*d/4, a, h, b, color, mat, r=(0, ry, 0), cls='CornerWedgePart', **k)
    def light(s, part, color=0xFFA24A, rng=34, br=2.0, tag='NightLight'):
        l = Inst('PointLight', 'Light', part, Brightness=float(br), Range=float(rng), Shadows=False, Color=C3(color), Enabled=tag != 'NightLight'); l.tag(tag); return l
    def sign(s, x, y, z, w, h, text, color=0x5A3216, tc=0xFFE7B0, yaw=0, both=True, thick=.6):
        p = s.part(x, y, z, w, h, thick, color, 'Wood', r=(0, yaw, 0), name='Sign', solid=False)
        for face in ((5, 2) if both else (5,)):
            g = Inst('SurfaceGui', 'Gui', p, Face=Tok(face), SizingMode=Tok(1), PixelsPerStud=24.0, LightInfluence=.4, MaxDistance=260.0)
            Inst('TextLabel', 'T', g, Size=UD2(.86, 0, .86, 0), Position=UD2(.07, 0, .07, 0), BackgroundTransparency=1.0, Text=text, TextScaled=True, TextColor3=C3(tc), FontFace=FontFace(), TextWrapped=True)
        return p
