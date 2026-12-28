# 추가 사진(쿠팡 DETAIL 이미지)용 정사각형 자르기 → v6_tiles/<코드>/x*.jpg, paths.json에 추가
import json,os,hashlib
from PIL import Image
X={'CH5916140':[(0,560,860,1420),(0,3340,860,4200),(0,6540,860,7400),(0,10060,860,10920)],'CH5531876':[(0,200,860,1060),(110,2520,740,3150),(0,5670,860,6530),(90,8960,770,9640)],'CH5428980':[(0,870,860,1730),(0,3240,860,4100),(150,6860,710,7420),(0,15700,860,16560)]}
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
for c,bs in X.items():
    s=Image.open(f'/tmp/src/{c}.png')
    for k,b in enumerate(bs,1):
        p=f'{H}/../../v6_tiles/{c}/x{k}.jpg'; s.crop(b).resize((1000,1000),Image.LANCZOS).save(p,quality=93)
        h=hashlib.sha256(open(p,'rb').read()).hexdigest(); P[c][f'x{k}.jpg']=f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
json.dump(P,open(H+'/paths.json','w'),indent=1,ensure_ascii=False)
