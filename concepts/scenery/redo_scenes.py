"""ฉากเควสและถนน ใช้หุ่นตัวป้อมกับของตกแต่งแบบใหม่ -> json ให้ ../start_warp/story_shoot.js   python redo_scenes.py quest|s1|s2 <out.json>"""
import os, sys
_D = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(_D, '..', p)) for p in ('mini_boss', 'start_warp', 'scenery')]
import misc, misc2, folk, dress, story
def patch(mod, pre, n0):
    for i in range(1, 25):
        f = getattr(mod, pre+str(i)); g = dress.ADD.get(i+n0)
        if g: setattr(mod, pre+str(i), lambda f=f, g=g: (lambda m: (g(m), m)[1])(f()))
folk.use(misc, misc2, story); patch(misc, 'a', 0); patch(misc2, 'c', 24)
if __name__ == '__main__':
    w, out = sys.argv[1:3]
    if w == 's1': L = [misc.street(1), misc.street(1, 1)]
    elif w == 's2': L = [misc2.street2(), misc2.street2(1)]
    else:
        import first_quests as Q, mini, boss
        folk.use(Q); Q.bear = lambda m, x, z, yaw=0, k=1.75, **a: boss.add(m, mini.UU[BOSS](), -4.5, 7, -12, 1.75, 0); BOSS = int(os.environ.get('BOSS', 0)); L = [Q.t1(), Q.t2(), Q.t3()]
    misc.dump(L, out)
