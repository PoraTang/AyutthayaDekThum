"""blender -b -P make_game.py -- cannon|khun|elephant|house   ทำรุ่นลงเกมแล้วเรนเดอร์ให้เทียบ"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bk import *
import importlib
SET = dict(cannon=('cannon', 14000, ((0, .3, 1.35), 15, 38, 17, 58), 4.6), khun=('khun', 16000, ((0, 0, 3.3), 17.5, 24, 9, 78), 2.9), elephant=('elephant', 18000, ((0, -1.2, 5.0), 29, 38, 9, 70), 5.4), house=('house', 32000, ((0, -2.6, 5.9), 47, 36, 13, 62), 11.4))
n = sys.argv[-1]; f, bud, cam, R = SET[n]; reset(); getattr(importlib.import_module(n), f)(); game(n, bud, 1024 if n != 'house' else 2048)
if n == 'house': MATS['base'] = MATS['grass']
shot(os.path.join(HERE, 'game', n+'.png'), *cam, R=R)
