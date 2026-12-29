import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
E=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'; H=os.getcwd()
if not os.path.exists('bg.jpg'): Image.open('../tgho/build/shots/p_pz_night.png').convert('RGB').crop((0,40,2300,1160)).resize((1600,780)).resize((1600,900)).save('bg.jpg',quality=88)
def go(d):
    o=f'{H}/w{d}.png'
    if os.path.exists(o): os.remove(o)
    subprocess.run([E,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={H}/prof{d}','--window-size=1600,1000','--virtual-time-budget=2500',f'--screenshot={o}',f'file:///{H}/w.html?d={d}'.replace('\\','/')],capture_output=True,timeout=60)
    Image.open(o).convert('RGB').crop((0,0,1600,900)).save(o)
with ThreadPoolExecutor(3) as p: list(p.map(go,[1,2,3]))
o=Image.new('RGB',(1600,2700)); [o.paste(Image.open(f'w{d}.png'),(0,900*(d-1))) for d in (1,2,3)]; o.save('../look.png')
