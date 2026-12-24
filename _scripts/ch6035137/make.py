# 공급사 상세의 사진만 모아 v6 상세를 만들고 옵션 사진·업로드 경로 목록을 저장
# 준비: /tmp/w/CH6035137_0.jpg(공급사 상세), /tmp/b2/src/CH6035137/main.jpg(온채널 대표사진)
import sys,shutil,hashlib,json,glob,os
sys.path[:0]=['/tmp/b2','/tmp/v6']
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); shutil.copy(HERE+'/cfg.py','/tmp/b2/cfg.py')
C='CH6035137'; im=Image.open('/tmp/w/CH6035137_0.jpg').convert('RGB')
W=860; g=24
def fit(c,w): return c.resize((w,round(c.height*w/c.width)),Image.LANCZOS)
def wide(b): return fit(im.crop(b),W)
def pair(p,q):   # 두 사진을 비율 그대로 같은 높이로 나란히
    p,q=im.crop(p),im.crop(q); h=round((W-g)/(p.width/p.height+q.width/q.height)); o=Image.new('RGB',(W,h),'white')
    w=round(p.width*h/p.height); o.paste(p.resize((w,h),Image.LANCZOS),(0,0)); o.paste(q.resize((W-g-w,h),Image.LANCZOS),(w+g,0)); return o
swatch=im.crop((0,8780,W,9200))
blocks=[wide((53,310,808,1065)),wide((53,1753,808,2508)),wide((196,3639,705,4267)),wide((187,4712,673,5272)),wide((152,5735,709,6376)),
 pair((52,6544,412,6901),(449,6496,809,6949)),pair((53,7936,416,8299),(443,7936,808,8299)),pair((48,9745,419,10116),(440,9745,813,10116))]
d=Image.new('RGB',(W,sum(b.height+g for b in blocks)),'white'); y=0
for b in blocks: d.paste(b,(0,y)); y+=b.height+g
import build as b5, direct6
class S(b5.S2):   # 색상 칸은 색상표 사진, 상세 이미지는 고른 사진 묶음
    def __init__(s,code,skip=()): s.full=d; s.m=[Image.open(f'/tmp/b2/src/{code}/main.jpg').convert('RGB')]
    def get(s,c): return swatch.crop(c[1:]) if c[0]=='f' else super().get(c)
b5.S2=S
full=direct6.make(C)
od=os.path.abspath(f'{HERE}/../../v6_tiles/{C}'); os.makedirs(od,exist_ok=True)
for n,y in enumerate(range(0,full.height,W),1): full.crop((0,y,W,y+W)).save(f'{od}/{n:02d}.jpg',quality=90)
shutil.copy(f'/tmp/b2/src/{C}/main.jpg',od+'/main.jpg')
shutil.copy(f'/tmp/b2/src/{C}/main.jpg',od+'/opt_gray.jpg')
im.crop((440,9745,811,10116)).resize((600,600),Image.LANCZOS).save(od+'/opt_ivory.jpg',quality=93)
def vp(p): h=hashlib.sha256(open(p,'rb').read()).hexdigest(); return f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
json.dump({os.path.basename(p):vp(p) for p in sorted(glob.glob(od+'/*.jpg'))},open(HERE+'/paths.json','w'),indent=1)
print(full.size,n)
s=full.resize((300,full.height*300//860)); k=(s.height+1499)//1500; o=Image.new('RGB',(k*310,1500),'red')
for i in range(k): o.paste(s.crop((0,i*1500,300,min(s.height,(i+1)*1500))),(i*310,0))
o.save('/tmp/k/page.jpg')
