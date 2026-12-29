"""ทำรูปยันต์ 30 ลาย + วงอักขระ 2 วง: PNG 1024 สำหรับอัปโหลดขึ้น Roblox (upload/yantra) และข้อมูลลาย 512x512 ที่เกมวาดเองได้ (src/client/YantArt1..8.lua)  ต้องมี node (บีบอัด zstd)"""
import sys, os, base64, subprocess, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(R, 'upload', 'yantra')
D = os.path.join(R, 'concepts', 'class_yant'); sys.path.insert(0, D); os.chdir(D)
import ornate as O, runering as G
import numpy as np
from PIL import Image
N, PER = 512, 4
def one(k):
    al = O.finish(O.FN[k][2], 1024, k) if k < 30 else G.ring(k-30, 1024); name = f'{O.FN[k][0]}_{O.FN[k][1]+1:02d}' if k < 30 else ('ring_white', 'ring_dark')[k-30]
    w = Image.new('RGBA', al.size, (255, 255, 255, 0)); w.putalpha(al); w.save(os.path.join(OUT, name+'.png'))
    q = ((np.asarray(al.resize((N, N), Image.LANCZOS)).astype(int)*7+127)//255).reshape(-1); return (q[0::2]*16+q[1::2]).astype(np.uint8).tobytes()
JS = "const z=require('zlib');let b=[];process.stdin.on('data',d=>b.push(d)).on('end',()=>process.stdout.write(z.zstdCompressSync(Buffer.concat(b),{params:{[z.constants.ZSTD_c_compressionLevel]:19}})))"
if __name__ == '__main__':
    from multiprocessing import Pool
    os.makedirs(OUT, exist_ok=True)
    with Pool(6) as p: L = p.map(one, range(32), 1)
    L = [base64.b64encode(subprocess.run(['node', '-e', JS], input=b, stdout=subprocess.PIPE, check=True).stdout).decode() for b in L]
    for i in range(0, 32, PER):
        t = f'-- สร้างโดย tools/yant_art.py: ลายยันต์ {N}x{N} จุดละ 4 บิต (0-7) บีบอัด zstd เข้ารหัส base64\nreturn {{\n' + ''.join(f'"{s}",\n' for s in L[i:i+PER]) + '}\n'; assert len(t) < 199000, len(t)
        open(os.path.join(R, 'src', 'client', f'YantArt{i//PER+1}.lua'), 'w', encoding='utf8', newline='\n').write(t); print(i//PER+1, len(t))
