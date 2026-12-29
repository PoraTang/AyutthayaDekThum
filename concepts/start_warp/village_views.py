"""ภาพเดินในหมู่บ้านบ้านสีทา 6 มุม -> json ให้ story_shoot.js ถ่าย   python village_views.py <ไฟล์ json ปลายทาง>"""
from story import *
V6 = [([44, 34, -78], [0, 3, 4], 46, 0), ([4, 7.5, -26], [4, 9, 20], 60, 0), ([-4, 8, -30], [-36, 10, -8], 60, 0), ([22, 7, -31], [34, 5.5, -10], 60, 0), ([98, 9, 26], [58, 8.5, 9], 52, 0), ([-14, 6, -45], [14, 5, -16], 58, 0)]
R_ = random.Random(5); glow = {EMB, FLA, 0xFFE08A, 0xFFF4C8, 0xFFD45A, 0xFFC458, 0xFF6A1E, CY, CY2}; out = []
for cam, at, fov, night in V6:
    m, E = new(); morning(m, random.Random(19), E); [m.b(q*170, -1.02, 62, 200, 1, 180, 0x93AE5A) for q in (-1, 1)]; m.b(0, -1.4, -190, 700, .6, 300, WATER); m.b(0, -1.5, -420, 900, 3, 200, 0x7E9E50); road(m, (68, 14), (180, 40), 9, 0xCDB07E); [m.tree(q*R_.uniform(84, 200), R_.uniform(44, 140), 2.4) for q in (-1, 1) for _ in range(16)]; [m.tree(R_.uniform(-220, 220), R_.uniform(-350, -330), 3) for _ in range(40)]; E.update(SUNNY, cam=cam, at=at, fov=fov, roll=0, fill=[0xFFF0DC, 2, [cam[0]-at[0], 20, cam[2]-at[2]]]); P = []
    for k, c, s, R, col in m: h = int(col[0]) << 16 | int(col[1]) << 8 | int(col[2]); P.append([k, *(round(float(v), 3) for v in (*c, *s, *R.flatten())), h, int(h in glow)])
    E['parts'] = P; out.append(E)
json.dump(out, open(sys.argv[1], 'w'))
