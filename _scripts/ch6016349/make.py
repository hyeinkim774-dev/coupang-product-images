# 공급사 상세의 사진만 모아 v6 상세를 만들고 옵션 사진·업로드 경로 목록을 저장
# 준비: /tmp/w/CH6016349_0.jpg(공급사 상세), /tmp/b2/src/CH6016349/main.jpg(온채널 대표사진)
import sys,shutil,hashlib,json,glob,os
sys.path[:0]=['/tmp/b2','/tmp/v6']
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); shutil.copy(HERE+'/cfg.py','/tmp/b2/cfg.py')
C='CH6016349'; im=Image.open('/tmp/w/CH6016349_0.jpg').convert('RGB')
W=860; g=24
def fit(c,w): return c.resize((w,round(c.height*w/c.width)),Image.LANCZOS)
def wide(b): return fit(im.crop(b),W)
def pair(p,q):   # 두 사진을 비율 그대로 같은 높이로 나란히
    p,q=im.crop(p),im.crop(q); h=round((W-g)/(p.width/p.height+q.width/q.height)); o=Image.new('RGB',(W,h),'white')
    w=round(p.width*h/p.height); o.paste(p.resize((w,h),Image.LANCZOS),(0,0)); o.paste(q.resize((W-g-w,h),Image.LANCZOS),(w+g,0)); return o
swatch=im.crop((0,118,892,535))
blocks=[wide((0,118,892,535)),wide((432,540,892,1015)),wide((0,1060,892,1655)),
 pair((0,1671,227,1941),(234,1671,452,1941)),pair((456,1671,674,1941),(678,1671,892,1941)),
 wide((0,2014,605,2794)),pair((609,2014,892,2394),(608,2404,892,2794)),
 wide((0,2846,599,3584)),pair((602,2846,892,3242),(602,3246,892,3584)),
 wide((0,3641,607,4329)),pair((611,3641,892,4020),(612,4026,892,4329))]
d=Image.new('RGB',(W,sum(b.height+g for b in blocks)),'white'); y=0
for b in blocks: d.paste(b,(0,y)); y+=b.height+g
import build as b5, direct6
class S(b5.S2):   # 색상 칸은 세 색상 사진, 상세 이미지는 고른 사진 묶음
    def __init__(s,code,skip=()): s.full=d; s.m=[Image.open(f'/tmp/b2/src/{code}/main.jpg').convert('RGB')]
    def get(s,c): return swatch.crop(c[1:]) if c[0]=='f' else super().get(c)
b5.S2=S
full=direct6.make(C)
od=os.path.abspath(f'{HERE}/../../v6_tiles/{C}'); os.makedirs(od,exist_ok=True)
for n,y in enumerate(range(0,full.height,W),1): full.crop((0,y,W,y+W)).save(f'{od}/{n:02d}.jpg',quality=90)
shutil.copy(f'/tmp/b2/src/{C}/main.jpg',od+'/main.jpg')
for k,b in dict(white=(0,2100,605,2740),blue=(0,2890,599,3570),pink=(0,3650,607,4310)).items():
    c=im.crop(b); s=max(c.size); o=Image.new('RGB',(s,s),'white'); o.paste(c,((s-c.width)//2,(s-c.height)//2))
    o.resize((800,800),Image.LANCZOS).save(f'{od}/opt_{k}.jpg',quality=93)
def vp(p): h=hashlib.sha256(open(p,'rb').read()).hexdigest(); return f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
json.dump({os.path.basename(p):vp(p) for p in sorted(glob.glob(od+'/*.jpg'))},open(HERE+'/paths.json','w'),indent=1)
print(full.size,n)
s=full.resize((300,full.height*300//860)); k=(s.height+1499)//1500; o=Image.new('RGB',(k*310,1500),'red')
for i in range(k): o.paste(s.crop((0,i*1500,300,min(s.height,(i+1)*1500))),(i*310,0))
o.save('/tmp/k/page.jpg')
