import sys,os,glob,json; sys.path.insert(0,'/tmp/w')
from v4 import F
from PIL import Image,ImageDraw
import numpy as np
INK=(28,28,30)
t=Image.new('RGB',(400,60),'white'); d=ImageDraw.Draw(t); d.text((0,0),'당일 발송',font=F('Bold',34),fill=INK)
bb=t.getbbox(); T=np.asarray(t.convert('L'),dtype=np.int16)[:,:bb[2]+2]; th,tw_=T.shape
res={}
for c in sorted(os.listdir('/home/user/repo/v5_tiles')):
    p=f'/home/user/repo/v5_tiles/{c}'
    if not os.path.isdir(p): continue
    for f in sorted(x for x in os.listdir(p) if x[:2].isdigit()):
        A=np.asarray(Image.open(f'{p}/{f}').convert('L'),dtype=np.int16)
        for x0 in (290,):
            R=A[:,x0:x0+tw_]
            for y in range(0,A.shape[0]-th):
                diff=np.abs(R[y:y+th]-T).mean()
                if diff<6: res.setdefault(c,[]).append((f,y,round(float(diff),2)))
print(json.dumps(res,ensure_ascii=False))
