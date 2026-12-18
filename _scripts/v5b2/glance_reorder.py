import sys,os,io,json,base64; sys.path.insert(0,'/tmp/v5'); sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'/tmp/b2')
from v5 import *
from v4 import stack,W
import numpy as np
from PIL import Image
from cfg import CFG
R='/home/user/repo/v5_tiles'
TOP={'설치','구성','용도','형태','방식','조립','칸 구성','단수','거치','후크'}
SIZE={'크기','사이즈','규격','폭','높이','길이','지름'}
def rank(k): return 0 if k in TOP else 3 if k=='무게' else 2 if k in SIZE else 1
def order(f): return sorted(f,key=lambda x:rank(x[0]))
P={
'CH5984555':([('구성','6.5m × 2롤'),('폭','25mm'),('소재','PTM / 양면테이프'),('용도','창호·문 틈막이')],None),
'CH5986509':([('크기','32×14×12.5cm'),('설치','무타공 (끼워 걸기)'),('소재','철제 (화이트 코팅)'),('구성','선반 + 후크 5개')],None),
'CH5993420':([('크기','28×28×28cm'),('형태','접이식'),('소재','폴리에스터 부직포'),('색상','베이지·블랙·그레이')],None),
'CH5993431':([('크기','15×8×10.2cm'),('칸 구성','4칸 + 넓은 칸'),('소재','스테인리스'),('색상','블랙 / 실버')],None),
'CH6007491':([('크기','140×135×96mm'),('무게','약 280g'),('소재','알루미늄'),('설치','무타공 (접착식)')],[('그레이',(118,118,120)),('블랙',(32,32,34)),('아이보리',(236,230,214))]),
'CH6001484':([('무게','약 170g'),('소재','알루미늄, 고무 외'),('색상','랜덤 발송')],None),
'CH5998176':([('색상','베이지'),('사이즈','W 61 × D 38 × H 56cm'),('무게','730g'),('재질','폴리에스터, 알루미늄')],None),
'CH6001792':([('색상','흰색 / 검정'),('크기','257 × 124 × 40mm'),('소재','PP 외'),('제한 중량','2kg')],None),
'CH5995345':([('소재','알루미늄'),('규격','36mm / 45mm'),('설치','무타공 부착'),('구성','거치대 + 본드')],[('블랙',(40,40,42)),('실버',(170,172,176))]),
'CH5995295':([('크기','36 × 13 × 15cm'),('소재','철제'),('설치','무타공 부착'),('형태','오픈형 와이어')],[('블랙',(30,30,32)),('화이트',(245,245,245))]),
'CH6008767':([('소재','EVA'),('무게','약 130g'),('여성용','240mm'),('남성용','270mm')],None),
'CH6007665':([('소재','폴리에스터 + 스펀지'),('크기','약 11 × 38cm'),('무게','약 40g'),('구성','좌우 2장 1세트')],None),
'CH6009144':([('구성','4개입'),('크기','27.5 × 4 × 5.5cm'),('소재','PP'),('무게','약 170g')],None),
}
for c,v in CFG.items():
    if c=='CH5985911': continue
    P[c]=([tuple(x) for x in v['glance']],None)
def tiles(c):
    d=f'{R}/{c}'
    if os.path.exists(f'{d}/pack.json') and not os.path.exists(f'{d}/01.jpg'):
        p=json.load(open(f'{d}/pack.json')); return [Image.open(io.BytesIO(base64.b64decode(t))).convert('RGB') for t in p['tiles']],'pack'
    fs=sorted(f for f in os.listdir(d) if f[:2].isdigit() and f.endswith('.jpg'))
    return [Image.open(f'{d}/{f}').convert('RGB') for f in fs],'nn'
os.makedirs('/tmp/go/out',exist_ok=True); res={}
for c,(f,col) in P.items():
    new=order(f)
    if new==f: print(c,'same order'); continue
    a=glance(f,col); b=glance(new,col)
    T,kind=tiles(c); full=stack(T[:6])
    A=np.asarray(a.convert('L'),dtype=np.int16); G=np.asarray(full.convert('L'),dtype=np.int16)
    best=min((np.abs(G[y:y+A.shape[0]:4,::4]-A[::4,::4]).mean(),y) for y in range(0,G.shape[0]-A.shape[0]))
    d,y=best
    if d>1.5: print(c,'NO MATCH',round(d,2)); continue
    full.paste(b.convert('RGB'),(0,y)); ch=[]
    for t in range(y//860,(y+A.shape[0]-1)//860+1):
        full.crop((0,t*860,860,(t+1)*860)).save(f'/tmp/go/out/{c}_{t+1:02d}.jpg',quality=92); ch.append(t+1)
    res[c]={'tiles':ch,'kind':kind,'n':len(T),'new':[k for k,_ in new]}
    print(c,round(d,2),ch,[k for k,_ in new])
json.dump(res,open('/tmp/go/res.json','w'),ensure_ascii=False)
