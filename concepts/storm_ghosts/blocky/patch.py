import re,os
T=os.path.dirname(os.path.abspath(__file__)); g=T+'/concepts/npcs/ghosts.py'; o=T+'/ghosts_orig.py'
if not os.path.exists(o): open(o,'w',encoding='utf8').write(open(g,encoding='utf8').read())
s=open(o,encoding='utf8').read(); a=s.index("X = [('กระสือสาว'")
n=open(T+'/scary.py.txt',encoding='utf8').read()+open(T+'/storm.py.txt',encoding='utf8').read()+"guts = lambda m, y, seed: gore(m, y, seed)\n"
open(g,'w',encoding='utf8').write(s[:a]+n+s[a:])
f=T+'/tools/foeart.py'; s=open(f,encoding='utf8').read()
if 'ผีชุดใหม่' not in s:
    s=s.replace("0xFF3A20}","0xFF3A20, 0xFF2A1A, 0xFFD23A, 0xFF8A1E, 0xD8FF7A, 0xC8FF6A, 0xFF5A2A, 0xE0261C}",1)
    s=s.replace("        if kind == 'krasue':\n","        if t in ('head', 'body', 'orbit', 'armR', 'armL'): pass      # ผีชุดใหม่บอกส่วนมาเอง\n        elif kind == 'krasue':\n",1)
    s=s.replace("(('krasue', 1), ('krasue', 1), ('krahang', 1), ('tani', 1), ('tani', 1.12), ('takian', 1.06)","(('krasue', 1.35), ('krasue', 1.45), ('krahang', 1.4), ('tani', 1.45), ('tani', 1.75), ('takian', 1.6)",1)
    open(f,'w',encoding='utf8').write(s)
