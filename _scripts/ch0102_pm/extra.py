# 추가 사진용 정사각형 자르기 → v6_tiles/<코드>/x*.jpg, paths.json에 추가
import json,os,hashlib
from PIL import Image
X={'DG60862199':('DG60862199',[(0,1420,860,2030),(0,3300,860,3800),(0,4800,838,5170),(0,5290,860,5590)])}
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
def add(c,k,im):
    p=f'{H}/../../v6_tiles/{c}/{k}.jpg'; im.save(p,quality=93)
    h=hashlib.sha256(open(p,'rb').read()).hexdigest(); P[c][f'{k}.jpg']=f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
def sq(i):
    n=max(i.size); q=Image.new('RGB',(n,n),'white'); q.paste(i,((n-i.width)//2,(n-i.height)//2)); return q.resize((1000,1000),Image.LANCZOS)
import sys
for c,(f,bs) in X.items():
    if c not in sys.argv[1:]: continue
    s=Image.open(f'/tmp/src/{f}.png').convert('RGB')
    for k,b in enumerate(bs,1): add(c,f'x{k}',sq(s.crop(b)))
json.dump(P,open(H+'/paths.json','w'),indent=1,ensure_ascii=False)
