import sys; sys.path.insert(0,'/tmp/w')
from v4 import F,tw
from PIL import Image,ImageDraw
ACC=(30,96,140); ACC_L=(232,241,248); INK=(28,28,30); SUB=(112,112,118); GRAY=(244,245,247); NEW=(214,72,52)
OUT='/mnt/project-files/쿠팡위탁판매/상세시안_v6/'
def ct(d,y,t,f,fill,x0,w): d.text((x0+(w-tw(d,t,f))//2,y),t,font=f,fill=fill)
# 1) 첫 화면 비교 (휴대폰 한 화면 = 860x1860)
W=1080; col=500; g=40; vh=1860; sh=round(vh*col/860)
P=[('CH5986509','무타공 욕실 틈새 선반'),('CH5993297','벽걸이 수납 포켓')]
H=200+len(P)*(sh+170)+40
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
ct(d,50,'첫 화면 비교',F('ExtraBold',56),INK,0,W); ct(d,128,'휴대폰에서 상세를 열면 처음 보이는 한 화면',F('Regular',32),SUB,0,W)
y=200
for c,name in P:
    d.text((40,y+10),name,font=F('Bold',36),fill=INK); y+=70
    for k,(lab,path,clr) in enumerate([('지금 (v5)',f'/mnt/project-files/쿠팡위탁판매/상세_v5/{c}_v5.jpg',SUB),('시안 (v6)',f'/tmp/v6/out/{c}_v6.jpg',ACC)]):
        x=40+k*(col+g)
        d.rounded_rectangle([x,y,x+col,y+50],25,fill=clr); ct(d,y+8,lab,F('Bold',30),(255,255,255),x,col)
        a=Image.open(path).crop((0,0,860,vh)).resize((col,sh),Image.LANCZOS)
        im.paste(a,(x,y+64)); d.rectangle([x-1,y+63,x+col,y+64+sh],outline=(210,210,214),width=2)
    y+=64+sh+36
im.save(OUT+'전후비교_첫화면.jpg',quality=88)
# 2) 칸 순서 비교
v5=['제목 (글만)','대표 사진','한눈에 보는 정보','핵심 포인트 3가지','이런 분께 추천','POINT 1 · 2 · 3','이렇게 쓰고 있어요','사이즈 · 상품 정보','배송 안내','구매 전 확인']
v6=[('대표 사진 먼저 + 제목','후킹',0),('혜택 띠: 무료배송·당일 발송','구매 혜택',1),('한눈에 보는 정보 + 핵심 포인트','제품 소개',0),('비교표: 다른 방식과 차이','비교',1),('이런 분께 추천','공감',0),('이렇게 쓰고 있어요','무드 컷',0),('디테일 사진 + 사이즈 표','디테일·스펙',0),('구성품 + 배송 한 칸에','구성·배송',2),('사용법 (설치·거는 법)','사용법',2),('자주 묻는 질문 + 문의 안내','FAQ',1)]
rh=104; top=250; H=top+len(v6)*rh+330
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
ct(d,50,'칸 순서 비교',F('ExtraBold',56),INK,0,W); ct(d,128,'공급사 사진·상품 정보는 그대로, 순서와 칸만 바꿨어요',F('Regular',32),SUB,0,W)
L=40; lw=360; R=L+lw+40; rw=W-R-40
ct(d,196,'지금 (v5)',F('Bold',32),SUB,L,lw); ct(d,196,'시안 (v6)',F('Bold',32),ACC,R,rw)
for i,t in enumerate(v5):
    y=top+i*rh; d.rounded_rectangle([L,y,L+lw,y+rh-16],18,fill=GRAY); d.text((L+24,y+26),f'{i+1}  {t}',font=F('Medium',30),fill=INK)
for i,(t,tag,st) in enumerate(v6):
    y=top+i*rh; d.rounded_rectangle([R,y,R+rw,y+rh-16],18,fill=ACC_L)
    d.text((R+22,y+10),f'{i+1}  {t}',font=F('Bold',30),fill=INK); d.text((R+60,y+50),tag,font=F('Medium',24),fill=ACC)
    if st:
        b='새 칸' if st==1 else '자리 이동'; bw=tw(d,b,F('Bold',24))+28
        d.rounded_rectangle([R+rw-bw-16,y+50,R+rw-16,y+84],17,fill=NEW if st==1 else (90,90,96)); d.text((R+rw-bw-2,y+53),b,font=F('Bold',24),fill=(255,255,255))
y=top+len(v6)*rh+20
d.rounded_rectangle([40,y,W-40,y+270],22,fill=(253,241,238))
d.text((70,y+28),'영상 순서 중 뺀 칸',font=F('Bold',32),fill=NEW)
for j,t in enumerate(['후기·만족: 우리 상품 후기가 아직 없어 지어내지 않았어요','성분·근거: 공급사 자료에 없는 내용이라 넣지 않았어요','구매 전 확인 내용은 FAQ 답변 안에 그대로 옮겼어요']):
    d.text((70,y+86+j*56),'· '+t,font=F('Regular',29),fill=INK)
im.save(OUT+'전후비교_칸순서.jpg',quality=88)
