# 추가 사진용 정사각형 자르기 → v6_tiles/<코드>/x*.jpg, paths.json에 추가
import json,os,hashlib
from PIL import Image
X={'CH6001940':[(0,600,800,1400),(0,1660,800,2460),(0,8060,800,8860)],
'CH6027017':[(0,1430,800,2580),(57,5795,742,6480),(0,10470,800,11270)],
'CH5655138':[(0,250,800,1050),(0,4806,792,5598),(0,5600,800,6400),(130,7260,580,7710)],
'CH6027015':[(60,330,740,1010),(60,1960,730,2630),(100,4690,666,5256)],
'CH5814832':[(25,3135,770,3880),(60,3910,735,4585),(120,4612,670,5162)],
'CH5747726':[(100,527,723,1150),(40,2800,645,3405),(150,4365,655,4870),(0,5205,805,6010),(131,7000,860,7729)]}
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
def add(c,k,im):
    p=f'{H}/../../v6_tiles/{c}/{k}.jpg'; im.save(p,quality=93)
    h=hashlib.sha256(open(p,'rb').read()).hexdigest(); P[c][f'{k}.jpg']=f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
def sq(i):
    n=max(i.size); q=Image.new('RGB',(n,n),i.getpixel((2,2))); q.paste(i,((n-i.width)//2,(n-i.height)//2)); return q.resize((1000,1000),Image.LANCZOS)
for c,bs in X.items():
    s=Image.open(f'/tmp/src/{c}.png')
    for k,b in enumerate(bs,1): add(c,f'x{k}',sq(s.crop(b)))
add('CH5747726','opt_구름',Image.open('/tmp/img/CH5747725/00').convert('RGB'))
json.dump(P,open(H+'/paths.json','w'),indent=1,ensure_ascii=False)
