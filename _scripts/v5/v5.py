# v5 상세페이지: 모바일에서 읽히는 큰 글씨, 한눈에 보기 카드, 단계형 설치, 배송 안내
import sys; sys.path.insert(0,'/tmp/w')
from v4 import Src, F, fit, tw, wrap, canvas, stack, W, INK, SUB, WHITE, GRAY, LINE
from PIL import Image, ImageDraw
ACC=(30,96,140); ACC_L=(232,241,248); WARN=(200,60,50); WARN_L=(252,238,236)
def ct(d,y,t,f,fill,x0=0,w=W): d.text((x0+(w-tw(d,t,f))//2,y),t,font=f,fill=fill)
def lines(t,f,maxw):
    # 균형 줄바꿈: 줄 수는 최소로, 각 줄 길이 차이가 가장 작게, 쉼표/마침표 뒤 끊김 우대
    tmp=ImageDraw.Draw(Image.new('RGB',(5,5)))
    out=[]
    for para in t.split('\n'):
        ws=para.split(' ')
        if tw(tmp,para,f)<=maxw or len(ws)==1: out.append(para); continue
        n=len(wrap(tmp,para,f,maxw)); best=None
        import itertools
        for k in range(n,n+2):
            for cuts in itertools.combinations(range(1,len(ws)),k-1):
                b=(0,)+cuts+(len(ws),); ls=[' '.join(ws[b[i]:b[i+1]]) for i in range(k)]
                wd=[tw(tmp,l,f) for l in ls]
                if max(wd)>maxw: continue
                cost=(k-n)*10**7+sum((max(wd)-x)**2 for x in wd)
                cost-=sum(80000 for i in range(k-1) if ls[i][-1] in ',.!?')
                cost+=sum(20000 for l in ls if len(l)<=2)
                if best is None or cost<best[0]: best=(cost,ls)
            if best: break
        out+=best[1] if best else wrap(tmp,para,f,maxw)
    return out
def head(label,title,sub='',bg=WHITE,top=90):
    fL=F('Bold',22); fT=F('Bold',54); fS=F('Regular',30)
    tl=title.split('\n'); sl=lines(sub,fS,740) if sub else []
    h=top+52+len(tl)*70+(20+len(sl)*46 if sl else 0)+56
    im,d=canvas(h,bg); y=top
    w=tw(d,label,fL)+48; x=(W-w)//2; d.rounded_rectangle([x,y,x+w,y+42],21,fill=ACC); ct(d,y+8,label,fL,WHITE); y+=68
    for t in tl: ct(d,y,t,fT,INK); y+=70
    if sl:
        y+=20
        for s in sl: ct(d,y,s,fS,SUB); y+=46
    return im
def gap(h,bg=WHITE): return canvas(h,bg)[0]
def photos(S,rows,bg=WHITE,side=40,g=16,caps_f=26):
    out=[]
    for row in rows:
        n=len(row); sd=0 if (n==1 and side==0) else side; cw=(W-2*sd-g*(n-1))//n
        ims=[fit(S.get(c),cw) for c,_ in row]
        if n>1:
            hh=min(i.height for i in ims); ims=[i.crop((0,(i.height-hh)//2,cw,(i.height-hh)//2+hh)) for i in ims]
        capH=60 if any(c for _,c in row) else 0
        im,d=canvas(max(i.height for i in ims)+capH+g,bg)
        for k,(p,(_,cap)) in enumerate(zip(ims,row)):
            x=sd+k*(cw+g); im.paste(p,(x,0))
            if cap: ct(d,p.height+14,cap,F('SemiBold',caps_f),INK,x,cw)
        out.append(im)
    return stack(out,bg)
def hero(S,crop,eng,title,sub):
    fE=F('SemiBold',24); fT=F('ExtraBold',62); fS=F('Regular',30)
    tl=title.split('\n'); sl=lines(sub,fS,740)
    im,d=canvas(110+len(tl)*80+30+len(sl)*46+70,WHITE); y=90
    ct(d,y-6,eng,fE,ACC); y+=48
    for t in tl: ct(d,y,t,fT,INK); y+=80
    y+=20
    for s in sl: ct(d,y,s,fS,SUB); y+=46
    return stack([im,fit(S.get(crop),W)])
def glance(facts,colors=None,bg=GRAY):
    """한눈에 보기: 2열 카드"""
    h=head('AT A GLANCE','한눈에 보는 정보','',bg,top=80)
    rows=(len(facts)+1)//2; ch=170; g=18; cw=(W-80-g)//2
    im,d=canvas(rows*(ch+g)+(150 if colors else 0)+50,bg)
    for k,(k1,v) in enumerate(facts):
        x=40+(k%2)*(cw+g); y=(k//2)*(ch+g)
        d.rounded_rectangle([x,y,x+cw,y+ch],20,fill=WHITE)
        ct(d,y+32,k1,F('Medium',26),SUB,x,cw)
        f=F('Bold',38 if tw(d,v,F('Bold',38))<cw-30 else 30); ct(d,y+80,v,f,INK,x,cw)
    if colors:
        y=rows*(ch+g); d.rounded_rectangle([40,y,W-40,y+130],20,fill=WHITE)
        d.text((76,y+48),'색상',font=F('Medium',26),fill=SUB)
        x=200
        for name,rgb in colors:
            d.ellipse([x,y+40,x+50,y+90],fill=rgb,outline=LINE,width=2); d.text((x+62,y+46),name,font=F('Bold',30),fill=INK); x+=62+tw(d,name,F('Bold',30))+40
    return stack([h,im],bg)
def why(items,bg=WHITE):
    h=head('CHECK POINT','핵심 포인트 3가지','',bg)
    out=[h]
    for k,(a,b) in enumerate(items):
        im,d=canvas(150,bg); d.rounded_rectangle([40,0,W-40,132],24,fill=ACC_L)
        d.ellipse([70,30,142,102],fill=ACC); ct(d,46,f'{k+1}',F('Bold',36),WHITE,70,72)
        d.text((172,26),a,font=F('Bold',36),fill=INK); d.text((172,78),b,font=F('Regular',27),fill=SUB)
        out.append(im)
    out.append(gap(50,bg)); return stack(out,bg)
def recommend(ls,bg=GRAY):
    h=head('RECOMMEND','이런 분께 추천해요','',bg)
    out=[h]
    for t in ls:
        im,d=canvas(110,bg); d.rounded_rectangle([40,0,W-40,92],46,fill=WHITE)
        d.ellipse([66,20,118,72],fill=ACC); d.line([(80,46),(90,57),(106,36)],fill=WHITE,width=6)
        d.text((140,26),t,font=F('SemiBold',30),fill=INK); out.append(im)
    out.append(gap(50,bg)); return stack(out,bg)
def point(S,n,title,sub,rows,bg=WHITE):
    return stack([head(f'POINT {n}',title,sub,bg),photos(S,rows,bg),gap(60,bg)],bg)
def steps(S,title,items,bg=GRAY,verb='설치'):
    """items: [(단계명, 설명, crop)]"""
    out=[head('HOW TO',f'간단 {verb} {len(items)}단계',title,bg)]
    for k,(a,b,c) in enumerate(items):
        p=fit(S.get(c),300); hh=max(p.height,220)
        im,d=canvas(hh+40,bg); d.rounded_rectangle([40,0,W-40,hh+16],24,fill=WHITE)
        im.paste(p,(60,8+(hh-p.height)//2))
        d.rounded_rectangle([390,40,520,84],22,fill=ACC); ct(d,47,f'STEP {k+1}',F('Bold',24),WHITE,390,130)
        d.text((390,104),a,font=F('Bold',34),fill=INK)
        for j,l in enumerate(lines(b,F('Regular',27),400)): d.text((390,158+j*40),l,font=F('Regular',27),fill=SUB)
        out.append(im)
    out.append(gap(50,bg)); return stack(out,bg)
def wall(S,ok_crop,no_crop,bg=WHITE):
    return stack([head('CHECK','붙일 수 있는 벽 확인','매끄럽고 단단한 벽면에 붙여 주세요.',bg),photos(S,[[(ok_crop,None)],[(no_crop,None)]],bg),gap(50,bg)],bg)
def colors(S,tiles,bg=GRAY):
    h=head('COLOR','색상을 골라 주세요',' / '.join(n for _,n in tiles),bg)
    n=len(tiles); g=16; cw=(W-80-g*(n-1))//n
    ims=[fit(S.get(c),cw) for c,_ in tiles]; hh=min(min(i.height for i in ims),cw)
    im,d=canvas(hh+90,bg)
    for k,(p,(_,name)) in enumerate(zip(ims,tiles)):
        x=40+k*(cw+g); im.paste(p.crop((0,(p.height-hh)//2,cw,(p.height-hh)//2+hh)),(x,0))
        d.rectangle([x,hh,x+cw,hh+64],fill=(40,40,44)); ct(d,hh+14,name,F('Bold',30),WHITE,x,cw)
    return stack([h,im,gap(60,bg)],bg)
def spec(S,rows,diagram,note,bg=WHITE):
    out=[head('SIZE & INFO','사이즈 · 상품 정보','',bg),fit(S.get(diagram),W-80)]
    out[1]=(lambda p:(lambda im:(im.paste(p,(40,0)),im)[1])(canvas(p.height+40,bg)[0]))(out[1])
    im,d=canvas(len(rows)*72+20,bg); y=0
    for k,v in rows:
        d.line([(40,y),(W-40,y)],fill=LINE,width=2); d.text((60,y+20),k,font=F('Medium',27),fill=SUB); d.text((300,y+20),v,font=F('SemiBold',27),fill=INK); y+=72
    d.line([(40,y),(W-40,y)],fill=LINE,width=2); out.append(im)
    if note: n,dd=canvas(70,bg); ct(dd,14,note,F('Regular',23),SUB); out.append(n)
    out.append(gap(40,bg)); return stack(out,bg)
def ship(items,bg=GRAY):
    h=head('DELIVERY','배송 안내','',bg)
    im,d=canvas(len(items)*96+70,bg); d.rounded_rectangle([40,0,W-40,len(items)*96+20],24,fill=WHITE); y=24
    for k,v in items:
        d.text((80,y+16),k,font=F('Medium',28),fill=SUB); d.text((310,y+16),v,font=F('Bold',30),fill=INK); y+=96
    return stack([h,im],bg)
def notice(ls,bg=WHITE):
    h=head('NOTICE','구매 전 꼭 확인해 주세요','',bg)
    out=[h]
    for t in ls:
        ws=lines(t,F('Regular',28),680); im,d=canvas(len(ws)*42+26,bg)
        d.ellipse([70,16,82,28],fill=WARN)
        for j,l in enumerate(ws): d.text((100,j*42),l,font=F('Regular',28),fill=(60,60,64))
        out.append(im)
    out.append(gap(80,bg)); return stack(out,bg)
