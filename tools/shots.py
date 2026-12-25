"""python tools/shots.py place.rbxlx name:ex,ey,ez,lx,ly,lz ...  -> build/shots/name.png (Studio window captures)."""
import sys, os, time, subprocess, ctypes, re
sys.path.insert(0, os.path.dirname(__file__)); from studio_run import studio
from ctypes import wintypes as wt
from PIL import Image
u, g = ctypes.windll.user32, ctypes.windll.gdi32
u.SetProcessDPIAware(); DPI = u.GetDpiForSystem() / 96
for f in (u.GetWindowDC, g.CreateCompatibleDC, g.CreateCompatibleBitmap, g.SelectObject): f.restype = ctypes.c_void_p
def window(pid):
    r = []
    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    def cb(h, _):
        p = wt.DWORD(); u.GetWindowThreadProcessId(ctypes.c_void_p(h), ctypes.byref(p)); q = wt.RECT(); u.GetWindowRect(ctypes.c_void_p(h), ctypes.byref(q))
        if p.value == pid and u.IsWindowVisible(ctypes.c_void_p(h)): r.append(((q.right-q.left)*(q.bottom-q.top), h))
        return True
    u.EnumWindows(cb, 0); return max(r)[1] if r else None
def grab(h, path, crop=True):
    h = ctypes.c_void_p(h); q = wt.RECT(); u.GetWindowRect(h, ctypes.byref(q)); w, hh = q.right-q.left, q.bottom-q.top
    dc = ctypes.c_void_p(u.GetWindowDC(h)); md = ctypes.c_void_p(g.CreateCompatibleDC(dc)); bm = ctypes.c_void_p(g.CreateCompatibleBitmap(dc, w, hh)); g.SelectObject(md, bm); u.PrintWindow(h, md, 2)
    hdr = (ctypes.c_uint32 * 10)(40, w, (-hh) & 0xFFFFFFFF, 1 | 32 << 16, 0, 0, 0, 0, 0, 0); buf = ctypes.create_string_buffer(w*hh*4); g.GetDIBits(md, bm, 0, hh, buf, hdr, 0); g.DeleteObject(bm); g.DeleteDC(md); u.ReleaseDC(h, dc)
    im = Image.frombuffer('RGB', (w, hh), buf, 'raw', 'BGRX', 0, 1); im.save(path); return im.size
if __name__ == '__main__':
    place = os.path.abspath(sys.argv[1]); shots = [(a.split(':')[0], a.split(':')[1]) for a in sys.argv[2:]] + [('zz', '0,900,0,0,0,1')]; SH = 3.6; os.makedirs('build/shots', exist_ok=True)
    s = 'local c=workspace.CurrentCamera\nc.FieldOfView=70\n' + ''.join('c.CFrame=CFrame.lookAt(Vector3.new(%s),Vector3.new(%s)) c.Focus=c.CFrame*CFrame.new(0,0,-20) task.wait(%g) print("SHOT %s") task.wait(1.4)\n' % (','.join(v.split(',')[:3]), ','.join(v.split(',')[3:6]), 5 if i == 0 else 2.2, n) for i, (n, v) in enumerate(shots))
    f = os.path.abspath('build/_shots.lua'); open(f, 'w').write(s); out = f + '.log'
    if os.path.exists(out): os.remove(out)
    p = subprocess.Popen([studio(), '-task', 'RunScript', '-localPlaceFile', place, '-runScriptFile', f, '-outputFile', out, '-quitAfterExecution']); t0 = time.time(); caps = []; tl = None
    while p.poll() is None and time.time() - t0 < 100:
        h = window(p.pid)
        if h and u.IsIconic(ctypes.c_void_p(h)): u.ShowWindowAsync(ctypes.c_void_p(h), 4)
        if tl is None and os.path.exists(out) and 'SHOT ' + shots[-1][0] + '\n' in open(out, encoding='utf8', errors='replace').read().replace('\r', '').split('SHOT ' + shots[-1][0] + '")')[-1]: tl = time.time()
        if h and time.time() - t0 > 6: f_ = 'build/shots/_%d.png' % len(caps); grab(h, f_); caps.append((time.time(), f_))
        time.sleep(.35)
    if p.poll() is None: p.kill()
    tl = tl or caps[-1][0]
    ims = []
    for i, (n, _) in enumerate(shots[:-1]):
        want = tl + .6 - SH - 3.6 * (len(shots) - 1 - i); c = min(caps, key=lambda c: abs(c[0] - want)); im = Image.open(c[1]); im = im.crop((345, 188, im.size[0], im.size[1])); im.save('build/shots/%s.png' % n); ims.append(im)
    for _, f_ in caps: os.remove(f_)
    cw, ch = ims[0].size; k = 3 if len(ims) > 4 else 2; sh = Image.new('RGB', (cw*k, ch*-(-len(ims)//k)))
    for i, im in enumerate(ims): sh.paste(im, (i%k*cw, i//k*ch))
    sh.save('build/shots/sheet.png'); print(len(caps), 'captures', round(time.time() - t0), 's')
