# v6 상세페이지: 잘 팔리는 상세 50개 분석 순서(후킹→혜택→소개→비교→공감→무드→디테일·스펙→구성·배송→사용법→FAQ) 적용
# 공급사 사진·정보는 그대로, 후기·성분근거처럼 없는 자료 칸은 만들지 않음
import sys,os; sys.path.insert(0,'/tmp/v5a'); sys.path.insert(0,'/tmp/v5'); sys.path.insert(0,'/tmp/w')
import v5,v5a
from v5 import head,lines,ct,gap
from v4 import Src,F,fit,tw,canvas,stack,W,INK,SUB,WHITE,GRAY,LINE
ACC=v5.ACC; ACC_L=v5.ACC_L
def hero(S,crop,eng,title,sub):
    # 첫 화면: 사진 먼저 → 왼쪽 정렬 큰 제목 (스크롤 없이 상품이 바로 보이게)
    fE=F('SemiBold',28); fT=F('ExtraBold',64); fS=F('Regular',34)
    tl=title.split('\n'); sl=lines(sub,fS,740)
    im,d=canvas(70+48+len(tl)*84+24+len(sl)*52+60,WHITE); y=70
    d.rectangle([60,y+4,66,y+30],fill=ACC); d.text((80,y),eng,font=fE,fill=ACC); y+=60
    for t in tl: d.text((60,y),t,font=fT,fill=INK); y+=84
    y+=24
    for t in sl: d.text((60,y),t,font=fS,fill=SUB); y+=52
    return stack([fit(S.get(crop),W),im])
def benefit(items):
    # 구매 혜택 띠: 실제 배송 조건만 (배송비·마감·택배사)
    n=len(items); cw=(W-80)//n; h=200
    im,d=canvas(h+60,WHITE); d.rounded_rectangle([40,0,W-40,h],28,fill=ACC)
    for k,(a,b) in enumerate(items):
        x=40+k*cw
        if k: d.line([(x,44),(x,h-44)],fill=(255,255,255),width=2)
        ct(d,52,a,F('ExtraBold',40),WHITE,x,cw); ct(d,114,b,F('Medium',28),(214,228,240),x,cw)
    return im
def intro(glance_rows,why_items):
    return stack([v5.glance(glance_rows),v5.why(why_items)])
def compare(title,left,right,rows,bg=GRAY):
    # 비교: 상품 정보에 있는 차이만 (설치 방식·공간 등)
    h=head('COMPARE',title,'',bg)
    lw=200; cw=(W-80-lw)//2; rh=124; top=96
    im,d=canvas(top+len(rows)*rh+70,bg)
    x1=40+lw; x2=x1+cw
    d.rounded_rectangle([40,0,W-40,top+len(rows)*rh+10],24,fill=WHITE if bg==GRAY else GRAY)
    d.rounded_rectangle([x2+8,8,W-48,top+len(rows)*rh+2],20,fill=ACC_L)
    ct(d,30,left,F('Bold',32),SUB,x1,cw); ct(d,30,right,F('ExtraBold',34),ACC,x2,cw)
    for i,(k,a,b) in enumerate(rows):
        y=top+i*rh
        d.line([(60,y),(x2,y)],fill=LINE,width=2)
        ct(d,y+(rh-36)//2,k,F('Medium',30),SUB,40,lw)
        for col,txt,f,fill in ((x1,a,F('Regular',32),SUB),(x2,b,F('Bold',34),INK)):
            ls=lines(txt,f,cw-30); y0=y+(rh-len(ls)*44)//2
            for j,l in enumerate(ls): ct(d,y0+j*44,l,f,fill,col,cw)
    return stack([h,im],bg)
def section(S,label,title,sub,rows,bg=WHITE):
    return v5a.point(S,label,title,sub,rows,bg)
def box_ship(comp,ship,bg=GRAY):
    # 구성 + 배송을 한 칸에
    h=head('BOX & DELIVERY','구성 · 배송 안내','',bg)
    fC=F('SemiBold',34); cl=[lines(c,fC,680) for c in comp]
    ch=60+sum(len(x)*50+24 for x in cl)+30
    im,d=canvas(ch+30,bg); d.rounded_rectangle([40,0,W-40,ch],24,fill=WHITE)
    d.text((76,30),'구성품',font=F('Bold',30),fill=ACC); y=86
    for x in cl:
        d.ellipse([80,y+14,96,y+30],fill=ACC)
        for j,l in enumerate(x): d.text((116,y+j*50),l,font=fC,fill=INK)
        y+=len(x)*50+24
    sh=len(ship)*96+90
    im2,d2=canvas(sh+60,bg); d2.rounded_rectangle([40,0,W-40,sh],24,fill=WHITE)
    d2.text((76,30),'배송',font=F('Bold',30),fill=ACC); y=86
    for k,v in ship:
        d2.text((76,y+14),k,font=F('Medium',32),fill=SUB); d2.text((290,y+12),v,font=F('Bold',34),fill=INK); y+=96
    return stack([h,im,im2],bg)
def faq(qas,bg=WHITE):
    out=[head('FAQ','자주 묻는 질문','',bg)]
    fQ=F('Bold',36); fA=F('Regular',32)
    for q,a in qas:
        ql=lines(q,fQ,620); al=lines(a,fA,620)
        hh=40+len(ql)*50+16+len(al)*46+40
        im,d=canvas(hh+20,bg); d.rounded_rectangle([40,0,W-40,hh],24,fill=WHITE if bg==GRAY else GRAY)
        d.ellipse([68,34,124,90],fill=ACC); ct(d,40,'Q',F('ExtraBold',34),WHITE,68,56)
        y=40
        for l in ql: d.text((148,y),l,font=fQ,fill=INK); y+=50
        y+=16; d.text((86,y),'A',font=F('ExtraBold',34),fill=ACC)
        for l in al: d.text((148,y),l,font=fA,fill=SUB); y+=46
        out.append(im)
    im,d=canvas(170,bg); ct(d,40,'더 궁금한 점은',F('Regular',32),SUB); ct(d,88,"쿠팡 '상품 문의'로 남겨 주세요.",F('Bold',34),INK)
    out.append(im); out.append(gap(40,bg)); return stack(out,bg)
def save(code,secs,od='/tmp/v6/out'):
    os.makedirs(od,exist_ok=True); full=stack(secs); full.save(f'{od}/{code}_v6.jpg',quality=88); return full
