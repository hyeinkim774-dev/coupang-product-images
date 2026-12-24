# 공급사 상세에서 퍼슬림장갑(판매 옵션) 사진만 골라 v6 상세를 만들고 옵션 사진·업로드 경로 목록을 저장
# 준비: /tmp/w/CH6034926_0.jpg(공급사 상세), /tmp/b2/src/CH6034926/main.jpg(온채널 대표사진)
import sys,shutil,hashlib,json,glob,os
sys.path[:0]=['/tmp/b2','/tmp/v6']
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); shutil.copy(HERE+'/cfg.py','/tmp/b2/cfg.py')
C='CH6034926'; im=Image.open('/tmp/w/CH6034926_0.jpg').convert('RGB')
W=860
def wide(b): c=im.crop(b); return c.resize((W,round(c.height*W/c.width)),Image.LANCZOS)
swatch=im.crop((0,9762,W,10012))
blocks=[wide((436,250,860,833)),im.crop((0,3383,W,4335)),wide((441,4798,816,5164)),im.crop((0,5513,W,6405)),wide((440,7953,816,8329)),im.crop((0,10150,W,11070))]
g=24; H=sum(b.height+g for b in blocks); d=Image.new('RGB',(W,H),'white'); y=0
for b in blocks: d.paste(b,(0,y)); y+=b.height+g
import build as b5, direct6
class S(b5.S2):   # 색상 칸은 색상표 사진, 상세 이미지는 고른 사진 묶음
    def __init__(s,code,skip=()): s.full=d; s.m=[Image.open(f'/tmp/b2/src/{code}/main.jpg').convert('RGB')]
    def get(s,c): return swatch.crop(c[1:]) if c[0]=='f' else super().get(c)
b5.S2=S
full=direct6.make(C)
od=f'/tmp/w/repo/v6_tiles/{C}_2'; os.makedirs(od,exist_ok=True)
for n,y in enumerate(range(0,full.height,860),1): full.crop((0,y,W,y+860)).save(f'{od}/{n:02d}.jpg',quality=90)
shutil.copy(f'/tmp/b2/src/{C}/main.jpg',od+'/main.jpg')
shutil.copy(f'/tmp/b2/src/{C}/main.jpg',od+'/opt_gray.jpg')
swatch.crop((40,0,290,250)).resize((600,600),Image.LANCZOS).save(od+'/opt_black.jpg',quality=93)
swatch.crop((568,0,818,250)).resize((600,600),Image.LANCZOS).save(od+'/opt_beige.jpg',quality=93)
def vp(p): h=hashlib.sha256(open(p,'rb').read()).hexdigest(); return f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
json.dump({os.path.basename(p):vp(p) for p in sorted(glob.glob(od+'/*.jpg'))},open(HERE+'/paths.json','w'),indent=1)
print(full.size,n)
s=full.resize((300,full.height*300//860)); k=(s.height+1499)//1500; o=Image.new('RGB',(k*310,1500),'red')
for i in range(k): o.paste(s.crop((0,i*1500,300,min(s.height,(i+1)*1500))),(i*310,0))
o.save('/tmp/k/page.jpg')
