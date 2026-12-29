"""เรนเดอร์ของตกแต่ง 48 แบบใหม่ ด้วยหุ่นและแสงชุดเดียวกับงานบอส   python redo.py <โฟลเดอร์> <เลข> ..."""
import os, sys, math
import misc, misc2, folk
folk.use(misc, misc2)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'class_yant'))
import fx, dress
IT = misc.IT+misc2.IT2; YAW = {38: -28}; misc.GLOW.add(0xE0A048); NI = {21, 23, 24, 47, 48}
def make(i):
    m = IT[i-1][2](); i in dress.ADD and dress.ADD[i](m); dress.edge(m, i)
    for j, (q, c, s, R, col) in enumerate(m):
        if max(s[0], s[2]) > 6.5 and c[1]-s[1]/2 < -2: t = c[1]+s[1]/2; m[j] = (q, misc.V(c[0], (t-1.6)/2, c[2]), misc.V(s[0], t+1.6, s[2]), R, col)
    GL = {(int(h) >> 16 & 255, int(h) >> 8 & 255, int(h) & 255) for h in misc.GLOW}
    for j, (q, c, s, R, col) in enumerate(m):
        if tuple(int(v) for v in col) in GL: m[j] = (q, c, s, R, misc.np.floor(col)+.5)
    return m
if __name__ == '__main__':
    for a in sys.argv[2:]:
        i = int(a); fx.shot(make(i), 560, 480, YAW.get(i, 26), 16, (.42, .46, .78) if i in NI else (.97, .94, .88), int(os.environ.get('SS', 1)), .95).save(os.path.join(sys.argv[1], 'm%d.png' % i))
