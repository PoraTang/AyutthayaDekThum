"""ลายสักบนตัวควายธนู (ระนาบ z,y ด้านข้าง) -> models/buff_tattoo.json"""
from saklib import *
y = Y(); text(ABC)
def put(t, z, h, s, a=0): tr(y, t, z, h, s, a, 1, 1)     # พิกัด 1 หน่วย = 0.01 สตัด  y ลงล่าง
c = Y(); [c.o(0, 0, r, 3) for r in (62, 50)]; spiral(c, 0, 0, 34, 3, 1, 2.4); put(c, 60, -560, 1.0)
for dx, L in ((-38, 62), (0, 96), (38, 62)): put(una(L, 3.4, 1.0), 60+dx, -628+abs(dx)*.35, 1.0)
for z, h, r in ((330, -560, 58), (-190, -560, 60), (300, -430, 34), (-120, -430, 30)): t = Y(); spiral(t, 0, 0, r, 3, 1, 2.6); put(t, z, h, 1)
for z, h, L in ((330, -628, 70), (-190, -632, 78)): put(una(L, 3.2, .9), z, h, 1)
for h, a, b in ((-452, -40, 230), (-416, -20, 210)): rowtext(y, None, a, b, h, 14)
P = curve([(-330, -742), (-180, -800), (0, -745), (200, -700), (380, -660)], 10); S = [0]
for a, b in zip(P, P[1:]): S.append(S[-1]+math.dist(a, b))
pt = lambda t: tuple(np.interp(t*S[-1], S, [p[k] for p in P]) for k in (0, 1))
run(y, pt, S[-1], lambda t: math.degrees(math.atan2(pt(min(1, t+.02))[1]-pt(max(0, t-.02))[1], pt(min(1, t+.02))[0]-pt(max(0, t-.02))[0])), 14, None)
def thin(P, e=1.3):
    P = [tuple(p) for p in P]
    if len(P) < 3: return P
    a, b = np.array(P[0]), np.array(P[-1]); d = b-a; n = np.hypot(*d); Q = np.array(P)-a; D = abs(Q[:, 0]*d[1]-Q[:, 1]*d[0])/n if n > 1e-6 else np.hypot(Q[:, 0], Q[:, 1]); i = int(D.argmax())
    return [P[0], P[-1]] if D[i] < e else thin(P[:i+1], e)[:-1]+thin(P[i:], e)
o = [[[round(float(a)/100, 3), round(-float(b)/100, 3)] for a, b in thin(q)] for q, w, f in y if len(q) > 1]; json.dump(o, open('models/buff_tattoo.json', 'w')); print(len(o), sum(map(len, o)))
