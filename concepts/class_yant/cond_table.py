"""ตารางสรุปเงื่อนไขรับยันต์ เรียงตามเลเวล   python cond_table.py"""
from cards import *
def table(x):
    L = CO.B if x else CO.W; n = 15; RH, W0 = 118, 2300; bg, ln, hd, tx, dm, ac = ('#1a1420', '#3a2c46', '#e88cff', '#f0e6f6', '#b79ac8', '#ffb45a') if x else ('#f3ebd9', '#d8c8a8', '#9a2a1c', '#3a2415', '#8a6a4a', '#b0641a')
    F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s); I = Image.new('RGB', (W0, 210+RH*n+70), bg); d = ImageDraw.Draw(I)
    label(d, 40, 22, 'เงื่อนไขรับยันต์สาย'+('ดำ' if x else 'ขาว'), F(60, 1), hd); X = (150, 470, 640, 1330, 1960); [label(d, a, 138, t, F(32, 1), dm) for a, t in zip(X, ('ยันต์', 'เลเวล', 'ภารกิจ', 'ของที่ถวาย', 'ทำไมถึงเป็นแบบนี้'))]
    for k, i in enumerate(sorted(range(n), key=lambda i: L[i][1])):
        r = L[i]; y = 200+k*RH; d.line([(30, y), (W0-30, y)], fill=ln, width=2); I.paste(YA.cloth((Y15.BLACK_ if x else Y15.WHITE_)[i], 220, 220, x, i).resize((104, 104), Image.LANCZOS), (34, y+7)); big = i in (4, 9, 14)
        label(d, X[0], y+(16 if big else 34), f'{i+1}. {r[0]}', F(34, 1), hd); big and label(d, X[0], y+62, 'ท่าใหญ่', F(26), ac)
        label(d, X[1], y+(12 if r[5] else 28), str(r[1]), F(44, 1), tx); r[5] and label(d, X[1], y+66, ('กรรม ' if x else 'บุญ ')+str(r[5]), F(27, 1), ac)
        label(d, X[2], y+(18 if r[6] else 36), r[3], F(31), tx); r[6] and label(d, X[2], y+64, 'ต้องทำระบบเพิ่ม', F(25), ac)
        it = '  '.join(f'{CO.ITEM[a][0]} {b}' for a, b in r[4].items()); m = f'{r[2]:,} พดด้วง' if r[2] else ''
        T = [t for t in (it, m) if t] or ['ฟรี']; [label(d, X[3], y+(18 if len(T) > 1 else 36)+j*44, t, F(31), tx if j == 0 else dm) for j, t in enumerate(T)]; label(d, X[4], y+38, r[7], F(27), dm)
        for a, b, t, f in ((X[2], X[3], r[3], F(31)), (X[3], X[4], it, F(31)), (X[4], W0-10, r[7], F(27))): assert d.textlength(t, f) < b-a-10, (r[0], t)
    y = 200+n*RH; d.line([(30, y), (W0-30, y)], fill=ln, width=2); label(d, 40, y+14, 'ปราบผีตอนกลางคืน 1 ตน ได้แต้ม'+('กรรม 1' if x else 'บุญ 1')+'   ของถูกใช้ตอนลงยันต์สำเร็จเท่านั้น', F(30, 1), ac); I.save(f'yant_cond_{"dark" if x else "white"}.png')
if __name__ == '__main__': [table(x) for x in (0, 1)]
