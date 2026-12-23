# 옵션 사진(공급사 상세 사진에서 그 색 부분만 잘라 씀)과 WING 업로드 경로 목록
import sys,hashlib,json,glob,os
sys.path.insert(0,'/tmp/b2')
from cfg import CFG
from PIL import Image
od='/home/user/coupang-product-images/v6_tiles/CH6035247/'
f=Image.open('/tmp/b2/src/CH6035247/d01.jpg').convert('RGB')
for (c,n),k in zip(CFG['CH6035247']['colors'],('white','black','pink')): f.crop(c[1:]).resize((1000,1000),Image.LANCZOS).save(od+f'opt_{k}.jpg',quality=93)
def vp(p): h=hashlib.sha256(open(p,'rb').read()).hexdigest(); return f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
m={os.path.basename(p):vp(p) for p in sorted(glob.glob(od+'*.jpg'))}
json.dump(m,open(os.path.dirname(__file__)+'/paths.json','w'),indent=1); print(len(m))
