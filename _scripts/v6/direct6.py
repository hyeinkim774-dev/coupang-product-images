# 신상품용 v6: 이미지에서 섹션을 잘라내지 않고 v5b2 cfg로 섹션을 바로 그려 v6 순서로 쌓기
# 사용: python3 direct6.py CH코드  (cfg.py=/tmp/b2, data1.py·data2.py에 항목 필요) → /tmp/v6/all/CH코드.jpg
import sys,re,os; sys.path.insert(0,'/tmp/b2')
sys.modules.setdefault('json',__import__('json')); os.makedirs('/tmp/seg',exist_ok=True)
if not os.path.exists('/tmp/seg/seg.json'): open('/tmp/seg/seg.json','w').write('{}')
import numpy as np
from PIL import Image
import build6 as b6
import build as b5
import v5
from cfg import CFG
def make(code):
    c=CFG[code]; S=b5.S2(code,c.get('skip',())); b5.set_theme(code); ACC,ACCL=v5.ACC,v5.ACC_L; b6.v5.ACC=ACC
    d=b6.D[code]; comp=b6.COMP.get(code)
    parts=[b5.hero_b(S,b5.M,c['eng'],c['title'],c['sub']),b6.benefit(d['ship'],ACC),v5.gap(30),v5.glance(b5.gorder(c['glance'])),v5.why(c['why'])]
    if code in b6.CMP: parts.append(b6.compare(*b6.CMP[code],ACC,ACCL))
    parts.append(v5.recommend(c['rec']))
    if c.get('colors'): parts.append(v5.colors(S,c['colors']))
    parts+= [b5.gallery_full(S),b5.spec2(c['spec'],'※ 측정 방법에 따라 약간의 오차가 있을 수 있어요.')]
    sh=np.asarray(v5.ship(b5.SHIP(*d['ship'][:2])).convert('RGB'))
    parts.append(b6.box_ship(sh,dict(pill=90,y1=sh.shape[0]),[x.strip() for x in re.split(r', ?(?![^()]*\))',comp)] if comp else None,ACC))
    parts.append(b6.faq(b6.faq_items(d['notice']),ACC))
    full=b6.stack(parts)
    if full.height%860:
        p=Image.new('RGB',(860,full.height+860-full.height%860),'white'); p.paste(full,(0,0)); full=p
    os.makedirs('/tmp/v6/all',exist_ok=True); full.save(f'/tmp/v6/all/{code}.jpg',quality=92); return full
if __name__=='__main__':
    for code in sys.argv[1:]:
        full=make(code); od=f'/home/user/coupang-product-images/v6_tiles/{code}'; os.makedirs(od,exist_ok=True)
        for n,y in enumerate(range(0,full.height,860),1): full.crop((0,y,860,y+860)).save(f'{od}/{n:02d}.jpg',quality=90)
        m=Image.open(f'/tmp/b2/src/{code}/main.jpg').convert('RGB')
        if m.width>1000: m=m.resize((1000,round(m.height*1000/m.width)))
        m.save(f'{od}/main.jpg',quality=92); print(code,n)
