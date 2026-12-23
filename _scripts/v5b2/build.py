import re,sys,os,glob,json; sys.path.insert(0,'/tmp/v5'); sys.path.insert(0,'/tmp/w')
from v5 import *
from v4 import F,fit,stack,W,WHITE,GRAY,canvas
from PIL import Image
class S2:
    def __init__(s,code,skip=()):
        ims=[Image.open(f).convert('RGB') for f in sorted(glob.glob(f'/tmp/b2/src/{code}/d*.jpg')) if os.path.basename(f)[:3] not in skip]
        ims=[fit(i,W) for i in ims if i.height>5]
        H=sum(i.height for i in ims); s.full=Image.new('RGB',(W,H),'white'); y=0
        for i in ims: s.full.paste(i,(0,y)); y+=i.height
        s.m=[Image.open(f'/tmp/b2/src/{code}/main.jpg').convert('RGB')]
    def get(s,c):
        src,*box=c
        im=s.full if src=='f' else s.m[0]
        if not box: return im
        c=im.crop(box)
        if c.height>c.width*1.05:
            sq=Image.new('RGB',(c.height,c.height),'white'); sq.paste(c,((c.height-c.width)//2,0)); return sq
        return c
f=lambda a,b,x0=0,x1=860:('f',x0,a,x1,b)
import v5 as _v5
# 디자인 변화: 큰 틀(v5 섹션 순서)은 그대로, 상품마다 포인트 색과 첫 화면 배치를 돌려 씀
THEMES=[('네이비',(30,96,140),(232,241,248)),('포레스트',(40,106,82),(230,243,236)),
        ('테라코타',(170,88,56),(250,237,229)),('브론즈',(138,106,52),(246,240,228)),('플럼',(106,66,116),(242,235,245))]
def theme_of(code): return int(re.sub(r'\D','',code))%len(THEMES)
def set_theme(code):
    n,a,l=THEMES[theme_of(code)]; _v5.ACC=a; _v5.ACC_L=l; return n
def hero_b(S,crop,eng,title,sub):
    # 사진 먼저, 아래에 왼쪽 정렬 제목 + 포인트 색 막대
    fE=F('SemiBold',28); fT=F('ExtraBold',64); fS=F('Regular',34)
    tl=title.split('\n'); sl=lines(sub,fS,740)
    im,d=canvas(80+44+len(tl)*84+24+len(sl)*52+70,WHITE); y=80
    d.rectangle([60,y+4,66,y+30],fill=_v5.ACC); d.text((80,y),eng,font=fE,fill=_v5.ACC); y+=60
    from v4 import INK,SUB
    for t in tl: d.text((60,y),t,font=fT,fill=INK); y+=84
    y+=24
    for t in sl: d.text((60,y),t,font=fS,fill=SUB); y+=52
    return stack([fit(S.get(crop),W),im])
M=('m0',)
def gallery_full(S):
    return stack([head('DETAIL','상품 상세 이미지','공급사 제공 원본 이미지예요',WHITE),S.full,gap(40,WHITE)],WHITE)
def spec2(rows,note):
    out=[head('SIZE & INFO','사이즈 · 상품 정보','',WHITE)]
    im,d=canvas(len(rows)*82+20,WHITE); y=0
    from v4 import LINE,SUB,INK
    for k,v in rows:
        d.line([(40,y),(W-40,y)],fill=LINE,width=2); d.text((60,y+22),k,font=F('Medium',30),fill=SUB); d.text((290,y+20),v,font=F('SemiBold',32),fill=INK); y+=82
    d.line([(40,y),(W-40,y)],fill=LINE,width=2); out.append(im)
    if note: n,dd=canvas(76,WHITE); ct(dd,14,note,F('Regular',28),SUB); out.append(n)
    out.append(gap(40,WHITE)); return stack(out,WHITE)
def SHIP(courier,cut,out='1~2일 이내 출고'): return ([('택배사',courier),('주문 마감',cut)] if cut else [('배송 방법',courier)])+[('출고',out),('배송비','무료 (제주·도서산간 추가)')]
NOTE_STD=['모니터에 따라 실제 색상과 다르게 보일 수 있어요.','사용했거나 포장이 훼손된 제품은 교환·반품이 어려워요.']
TOPK={'설치','구성','용도','형태','방식','조립','칸 구성','단수','거치','후크'}
SIZEK={'크기','사이즈','규격','폭','높이','길이','지름'}
def gorder(f):
    # 사용자 지시(12-19): 핵심 정보(설치·구성·용도 등) 위, 크기·무게는 아래
    r=lambda k:0 if k in TOPK else 3 if k=='무게' else 2 if k in SIZEK else 1
    return sorted([tuple(x) for x in f],key=lambda x:r(x[0]))
def build(code,c):
    S=S2(code,c.get('skip',()))
    set_theme(code); H=hero_b if (int(code[2:])//5)%2 else hero
    secs=[H(S,M,c['eng'],c['title'],c['sub']),glance(gorder(c['glance'])),why(c['why']),recommend(c['rec'])]
    if c.get('colors'): secs.append(colors(S,c['colors']))
    secs+= [gallery_full(S),spec2(c['spec'],'※ 측정 방법에 따라 약간의 오차가 있을 수 있어요.'),ship(SHIP(*c.get('ship',('롯데택배','오전 11시')))),notice(c.get('notice',[])+NOTE_STD)]
    full=stack(secs)
    if full.height%860: 
        pad=Image.new('RGB',(W,full.height+(860-full.height%860)),WHITE); pad.paste(full,(0,0)); full=pad
    od=f'/tmp/b2/out/{code}'; os.makedirs(od,exist_ok=True)
    for x in glob.glob(od+'/*'): os.remove(x)
    full.save(f'/tmp/b2/{code}_page.jpg',quality=85)
    n=0
    for y in range(0,full.height,860):
        n+=1; full.crop((0,y,860,y+860)).save(f'{od}/{n:02d}.jpg',quality=90)
    return n
if __name__=='__main__':
    from cfg import CFG
    for code in (sys.argv[1:] or CFG):
        print(code,build(code,CFG[code]))
