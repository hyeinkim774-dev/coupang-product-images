import sys,os; sys.path.insert(0,'/tmp/v5'); sys.path.insert(0,'/tmp/w')
from v5 import *
from v4 import stack,W
import numpy as np
from PIL import Image
R='/home/user/repo/v5_tiles'
J={
'CH5984555':([('구성','6.5m × 2롤'),('폭','25mm'),('소재','PTM / 양면테이프'),('제조국','대한민국')],('용도','창호·문 틈막이'),None),
'CH5995345':([('소재','알루미늄'),('규격','36mm / 45mm'),('설치','무타공 부착'),('제조국','중국')],('구성','거치대 + 본드'),[('블랙',(40,40,42)),('실버',(170,172,176))]),
'CH5995295':([('크기','36 × 13 × 15cm'),('소재','철제'),('설치','무타공 부착'),('제조국','중국')],('형태','오픈형 와이어'),[('블랙',(30,30,32)),('화이트',(245,245,245))]),
'CH6007665':([('소재','폴리에스터 + 스펀지'),('크기','약 11 × 38cm'),('무게','약 40g'),('제조국','중국')],('구성','좌우 2장 1세트'),None),
'CH6009144':([('구성','4개입'),('크기','27.5 × 4 × 5.5cm'),('소재','PP'),('제조국','중국')],('무게','약 170g'),None),
}
os.makedirs('/tmp/gf',exist_ok=True)
for c,(old,new,col) in J.items():
    a=glance(old,col); b=glance([x if x[0]!='제조국' else new for x in old],col)
    A=np.asarray(a.convert('L'),dtype=np.int16); B=b.convert('RGB')
    fs=sorted(f for f in os.listdir(f'{R}/{c}') if f[:2].isdigit() and f.endswith('.jpg'))[:6]
    tiles=[Image.open(f'{R}/{c}/{f}').convert('RGB') for f in fs]
    full=stack(tiles); G=np.asarray(full.convert('L'),dtype=np.int16)
    best=None
    for y in range(0,G.shape[0]-A.shape[0]):
        d=np.abs(G[y:y+A.shape[0]:4,::4]-A[::4,::4]).mean()
        if best is None or d<best[0]: best=(d,y)
    d,y=best; print(c,'diff',round(d,2),'y',y,'h',A.shape[0],'tiles',[(y)//860+1,(y+A.shape[0]-1)//860+1])
    full.paste(B,(0,y))
    ch=[]
    for t in range(y//860,(y+A.shape[0]-1)//860+1):
        tile=full.crop((0,t*860,860,(t+1)*860)); tile.save(f'/tmp/gf/{c}_{t+1:02d}.jpg',quality=92); ch.append(t+1)
    print(' changed',ch)
