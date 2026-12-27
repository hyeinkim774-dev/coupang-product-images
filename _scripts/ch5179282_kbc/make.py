# 공급사 상세를 그대로 넣어 v6 상세를 만들고 업로드 경로 목록을 저장
# 준비: /tmp/src/<코드>.png(공급사 상세를 이어 붙인 것), /tmp/src/<코드>_main(온채널 대표사진 원본)
import sys,shutil,hashlib,json,glob,os
sys.path[:0]=['/tmp/b2','/tmp/v5','/tmp/v6']
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); shutil.copy(HERE+'/cfg.py','/tmp/b2/cfg.py')
import build as b5, direct6
class S(b5.S2):
    def __init__(s,code,skip=()):
        i=Image.open(f'/tmp/src/{code}.png').convert('RGB'); s.src=i
        s.full=i if i.width==860 else i.resize((860,round(i.height*860/i.width)),Image.LANCZOS)
        s.m=[Image.open(f'/tmp/src/{code}_main').convert('RGB')]
b5.S2=S
def vp(p): h=hashlib.sha256(open(p,'rb').read()).hexdigest(); return f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
paths={}
for C in sys.argv[1:] or ('CH5179282','CH4861272','CH4959125','CH5372952'):
    full=direct6.make(C); od=os.path.abspath(f'{HERE}/../../v6_tiles/{C}'); os.makedirs(od,exist_ok=True)
    for n,y in enumerate(range(0,full.height,860),1): full.crop((0,y,860,y+860)).save(f'{od}/{n:02d}.jpg',quality=90)
    Image.open(f'/tmp/src/{C}_main').convert('RGB').save(f'{od}/main.jpg',quality=95)
    paths[C]={os.path.basename(p):vp(p) for p in sorted(glob.glob(od+'/*.jpg'))}; print(C,full.size,n)
json.dump(paths,open(HERE+'/paths.json','w'),indent=1)
