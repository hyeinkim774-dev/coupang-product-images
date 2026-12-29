# 추가 사진용 정사각형 자르기 → v6_tiles/<코드>/x*.jpg, paths.json에 추가
import json,os,hashlib
from PIL import Image
X={'OCWFGJOLG':[(0,2972,860,3832),(0,4424,860,5132),(0,5689,860,6455),(0,6954,860,7521),(0,9105,860,9544),(0,12096,860,12567)]}
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
def add(c,k,im):
    p=f'{H}/../../v6_tiles/{c}/{k}.jpg'; im.save(p,quality=93)
    h=hashlib.sha256(open(p,'rb').read()).hexdigest(); P[c][f'{k}.jpg']=f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
def sq(i):
    n=max(i.size); q=Image.new('RGB',(n,n),'white'); q.paste(i,((n-i.width)//2,(n-i.height)//2)); return q.resize((1000,1000),Image.LANCZOS)
for c,bs in X.items():
    s=Image.open(f'/tmp/src/{c}.png').convert('RGB')
    for k,b in enumerate(bs,1): add(c,f'x{k}',sq(s.crop(b)))
json.dump(P,open(H+'/paths.json','w'),indent=1,ensure_ascii=False)
