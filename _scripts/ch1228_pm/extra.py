# 추가 사진(쿠팡 DETAIL 이미지)용 정사각형 자르기 → v6_tiles/<코드>/x*.jpg, paths.json에 추가
import json,os,hashlib
from PIL import Image
X={'CH6059433_5':[(0,150,860,1010),(80,2700,770,3390),(80,3880,770,4570),(20,7500,800,8280)],
'CH6059489':[(60,2770,800,3510),(60,3990,800,4730),(60,5150,800,5890),(60,7260,800,8000)],
'CH6059412':[(0,1115,860,1975),(0,2430,860,3290),(0,3640,860,4500),(0,5220,860,6080)],
'CH6059384':[(0,490,860,1350),(40,1510,820,2290),(10,2640,850,3480),(10,3730,840,4560)],
'CH6059477':[(0,3640,860,4500),(0,5200,860,6060)],'CH6059428':[(60,400,800,1140),(60,4370,800,5110)]}
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
for c,bs in X.items():
    s=Image.open(f'/tmp/src/{c}.png')
    for k,b in enumerate(bs,1):
        p=f'{H}/../../v6_tiles/{c}/x{k}.jpg'; s.crop(b).resize((1000,1000),Image.LANCZOS).save(p,quality=93)
        h=hashlib.sha256(open(p,'rb').read()).hexdigest(); P[c][f'x{k}.jpg']=f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
json.dump(P,open(H+'/paths.json','w'),indent=1,ensure_ascii=False)
