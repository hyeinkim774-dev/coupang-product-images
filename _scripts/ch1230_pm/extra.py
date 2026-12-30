# 추가 사진용 정사각형 자르기 → v6_tiles/<코드>/x*.jpg, paths.json에 추가
import json,os,hashlib
from PIL import Image
X={'DG11501122':[(0,4495,860,5070),(0,7090,860,7600),(430,6490,860,6980)],
'DG4203348':[(0,6595,860,7490),(0,9330,860,10150),(0,12095,860,12950)],
'DG15036923':[(0,10480,860,11755),(0,13040,860,14285),(0,5570,860,6990)],
'DG62483350':[(0,5745,860,6605),(0,2400,860,3300),(0,9805,860,10665)],
'DG11467393':[(0,3355,860,4215),(0,5930,860,6785),(172,6910,860,7595)]}
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
def add(c,k,im):
    p=f'{H}/../../v6_tiles/{c}/{k}.jpg'; im.save(p,quality=93)
    h=hashlib.sha256(open(p,'rb').read()).hexdigest(); P[c][f'{k}.jpg']=f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
def sq(i):
    n=max(i.size); q=Image.new('RGB',(n,n),'white'); q.paste(i,((n-i.width)//2,(n-i.height)//2)); return q.resize((1000,1000),Image.LANCZOS)
import sys
for c,bs in X.items():
    if c not in sys.argv[1:]: continue
    s=Image.open(f'/tmp/src/{c}.png').convert('RGB')
    for k,b in enumerate(bs,1): add(c,f'x{k}',sq(s.crop(b)))
json.dump(P,open(H+'/paths.json','w'),indent=1,ensure_ascii=False)
