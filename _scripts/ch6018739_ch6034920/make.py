# 공급사 상세를 그대로 넣어 v6 상세를 만들고 옵션 사진·업로드 경로 목록을 저장
# 준비: /tmp/w/<코드>/00.img(공급사 상세), /tmp/b2/src/<코드>/main.jpg(온채널 대표사진)
import sys,shutil,hashlib,json,glob,os
sys.path[:0]=['/tmp/b2','/tmp/v6']
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); shutil.copy(HERE+'/cfg.py','/tmp/b2/cfg.py')
import build as b5, direct6
src=lambda c: Image.open(f'/tmp/w/{c}/00.img').convert('RGB')
class S(b5.S2):   # 색상 칸은 공급사 상세의 색상별 사진, 상세 이미지는 공급사 상세 전체
    def __init__(s,code,skip=()):
        s.src=src(code); s.full=s.src if s.src.width==860 else s.src.resize((860,round(s.src.height*860/s.src.width)),Image.LANCZOS)
        s.m=[Image.open(f'/tmp/b2/src/{code}/main.jpg').convert('RGB')]
    def get(s,c):   # 잘리지 않게 흰 여백으로 정사각형을 만듦
        if c[0]!='f': return super().get(c)
        k=s.src.crop(c[1:]); n=round(max(k.size)*1.06); o=Image.new('RGB',(n,n),'white'); o.paste(k,((n-k.width)//2,(n-k.height)//2)); return o
b5.S2=S
OPT={'CH6018739':dict(pink='main',yellow=(0,7490,780,8263),purple=(0,8293,780,9067),red=(0,9097,780,9870)),
 'CH6034920':dict(gray=(100,3727,760,4388),beige=(84,1831,776,2521),pink=(0,330,860,1187))}
def vp(p): h=hashlib.sha256(open(p,'rb').read()).hexdigest(); return f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
paths={}
for C in OPT:
    full=direct6.make(C); od=os.path.abspath(f'{HERE}/../../v6_tiles/{C}'); os.makedirs(od,exist_ok=True)
    for n,y in enumerate(range(0,full.height,860),1): full.crop((0,y,860,y+860)).save(f'{od}/{n:02d}.jpg',quality=90)
    main=f'/tmp/b2/src/{C}/main.jpg'; shutil.copy(main,od+'/main.jpg')
    for k,b in OPT[C].items():
        c=Image.open(main).convert('RGB') if b=='main' else src(C).crop(b)
        s=max(c.size); o=Image.new('RGB',(s,s),'white'); o.paste(c,((s-c.width)//2,(s-c.height)//2))
        o.resize((800,800),Image.LANCZOS).save(f'{od}/opt_{k}.jpg',quality=93)
    paths[C]={os.path.basename(p):vp(p) for p in sorted(glob.glob(od+'/*.jpg'))}; print(C,full.size,n)
json.dump(paths,open(HERE+'/paths.json','w'),indent=1)
