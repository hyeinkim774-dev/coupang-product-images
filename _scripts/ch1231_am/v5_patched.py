# v5 상세페이지: 모바일에서 읽히는 큰 글씨, 한눈에 보기 카드, 단계형 설치, 배송 안내
import sys; sys.path.insert(0,'/tmp/w')
from v4 import Src, F, fit, tw, wrap, canvas, stack, W, INK, SUB, WHITE, GRAY, LINE
from PIL import Image, ImageDraw
ACC=(30,96,140); ACC_L=(232,241,248); WARN=(200,60,50); WARN_L=(252,238,236)
def ct(d,y,t,f,fill,x0=0,w=W): d.text((x0+(w-tw(d,t,f))//2,y),t,font=f,fill=fill)
_TW={}
def _twc(d,t,f):
    k=(t,f.path,f.size)
    if k not in _TW: _TW[k]=tw(d,t,f)
    return _TW[k]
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
                wd=[_twc(tmp,l,f) for l in ls]
                if max(wd)>maxw: continue
                cost=(k-n)*10**7+sum((max(wd)-x)**2 for x in wd)
                cost-=sum(80000 for i in range(k-1) if ls[i][-1] in ',.!?')
                cost+=sum(20000 for l in ls if len(l)<=2)
                if best is None or cost<best[0]: best=(cost,ls)
            if best: break
        out+=best[1] if best else wrap(tmp,para,f,maxw)
    return out
def head(label,title,sub='',bg=WHITE,top=90):
    fL=F('Bold',26); fT=F('Bold',60); fS=F('Regular',36)
    tl=title.split('\n'); sl=lines(sub,fS,760) if sub else []
    h=top+60+len(tl)*78+(20+len(sl)*54 if sl else 0)+56
    im,d=canvas(h,bg); y=top
    w=tw(d,label,fL)+52; x=(W-w)//2; d.rounded_rectangle([x,y,x+w,y+48],24,fill=ACC); ct(d,y+9,label,fL,WHITE); y+=76
    for t in tl: ct(d,y,t,fT,INK); y+=78
    if sl:
        y+=20
        for s in sl: ct(d,y,s,fS,SUB); y+=54
    return im
def gap(h,bg=WHITE): return canvas(h,bg)[0]
def photos(S,rows,bg=WHITE,side=40,g=16,caps_f=30):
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
    fE=F('SemiBold',28); fT=F('ExtraBold',66); fS=F('Regular',36)
    tl=title.split('\n'); sl=lines(sub,fS,760)
    im,d=canvas(120+len(tl)*86+30+len(sl)*54+70,WHITE); y=90
    ct(d,y-6,eng,fE,ACC); y+=54
    for t in tl: ct(d,y,t,fT,INK); y+=86
    y+=20
    for s in sl: ct(d,y,s,fS,SUB); y+=54
    return stack([im,fit(S.get(crop),W)])
def glance(facts,colors=None,bg=GRAY):
    """한눈에 보기: 2열 카드"""
    h=head('AT A GLANCE','한눈에 보는 정보','',bg,top=80)
    rows=(len(facts)+1)//2; ch=190; g=18; cw=(W-80-g)//2
    im,d=canvas(rows*(ch+g)+(150 if colors else 0)+50,bg)
    for k,(k1,v) in enumerate(facts):
        x=40+(k%2)*(cw+g); y=(k//2)*(ch+g)
        d.rounded_rectangle([x,y,x+cw,y+ch],20,fill=WHITE)
        ct(d,y+34,k1,F('Medium',30),SUB,x,cw)
        f=F('Bold',42 if tw(d,v,F('Bold',42))<cw-30 else 34); ct(d,y+88,v,f,INK,x,cw)
    if colors:
        y=rows*(ch+g); d.rounded_rectangle([40,y,W-40,y+130],20,fill=WHITE)
        d.text((76,y+46),'색상',font=F('Medium',30),fill=SUB)
        x=200
        for name,rgb in colors:
            d.ellipse([x,y+40,x+50,y+90],fill=rgb,outline=LINE,width=2); d.text((x+62,y+44),name,font=F('Bold',34),fill=INK); x+=62+tw(d,name,F('Bold',34))+36
    return stack([h,im],bg)
def why(items,bg=WHITE):
    h=head('CHECK POINT',f'핵심 포인트 {len(items)}가지','',bg); out=[h]; fb=F('Regular',34)
    for k,(a,b) in enumerate(items):
        ls=lines(b.replace('\n',' '),fb,560); hh=max(150,84+len(ls)*46+24)
        im,d=canvas(hh+18,bg); d.rounded_rectangle([40,0,W-40,hh],24,fill=ACC_L)
        d.ellipse([66,hh//2-40,146,hh//2+40],fill=ACC); ct(d,hh//2-24,f'{k+1}',F('Bold',40),WHITE,66,80)
        d.text((176,26),a,font=F('Bold',40),fill=INK)
        for j,l in enumerate(ls): d.text((176,84+j*46),l,font=fb,fill=SUB)
        out.append(im)
    out.append(gap(50,bg)); return stack(out,bg)
def recommend(ls,bg=GRAY):
    out=[head('RECOMMEND','이런 분께 추천해요','',bg)]; f=F('SemiBold',34)
    for t in ls:
        wl=lines(t,f,620); hh=max(100,len(wl)*48+52)
        im,d=canvas(hh+18,bg); d.rounded_rectangle([40,0,W-40,hh],50,fill=WHITE)
        d.ellipse([64,hh//2-28,120,hh//2+28],fill=ACC); y=hh//2; d.line([(79,y),(89,y+11),(106,y-10)],fill=WHITE,width=6)
        for j,l in enumerate(wl): d.text((142,(hh-len(wl)*48)//2+j*48),l,font=f,fill=INK)
        out.append(im)
    out.append(gap(50,bg)); return stack(out,bg)
def point(S,n,title,sub,rows,bg=WHITE):
    return stack([head(f'POINT {n}',title,sub,bg),photos(S,rows,bg),gap(60,bg)],bg)
def steps(S,title,items,bg=GRAY,verb='설치'):
    """items: [(단계명, 설명, crop)]"""
    out=[head('HOW TO',f'간단 {verb} {len(items)}단계',title,bg)]
    for k,(a,b,c) in enumerate(items):
        p=fit(S.get(c),300); hh=max(p.height,170+len(lines(b,F('Regular',32),410))*44+20)
        im,d=canvas(hh+40,bg); d.rounded_rectangle([40,0,W-40,hh+16],24,fill=WHITE)
        im.paste(p,(60,8+(hh-p.height)//2))
        d.rounded_rectangle([390,40,520,84],22,fill=ACC); ct(d,47,f'STEP {k+1}',F('Bold',24),WHITE,390,130)
        d.text((390,100),a,font=F('Bold',38),fill=INK)
        for j,l in enumerate(lines(b,F('Regular',32),410)): d.text((390,160+j*44),l,font=F('Regular',32),fill=SUB)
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
        d.rectangle([x,hh,x+cw,hh+64],fill=(40,40,44)); ct(d,hh+12,name,F('Bold',34),WHITE,x,cw)
    return stack([h,im,gap(60,bg)],bg)
def spec(S,rows,diagram,note,bg=WHITE):
    out=[head('SIZE & INFO','사이즈 · 상품 정보','',bg),fit(S.get(diagram),W-80)]
    out[1]=(lambda p:(lambda im:(im.paste(p,(40,0)),im)[1])(canvas(p.height+40,bg)[0]))(out[1])
    im,d=canvas(len(rows)*82+20,bg); y=0
    for k,v in rows:
        d.line([(40,y),(W-40,y)],fill=LINE,width=2); d.text((60,y+22),k,font=F('Medium',30),fill=SUB); d.text((290,y+20),v,font=F('SemiBold',32),fill=INK); y+=82
    d.line([(40,y),(W-40,y)],fill=LINE,width=2); out.append(im)
    if note: n,dd=canvas(76,bg); ct(dd,14,note,F('Regular',28),SUB); out.append(n)
    out.append(gap(40,bg)); return stack(out,bg)
def ship(items,bg=GRAY):
    h=head('DELIVERY','배송 안내','',bg)
    im,d=canvas(len(items)*104+70,bg); d.rounded_rectangle([40,0,W-40,len(items)*104+20],24,fill=WHITE); y=24
    for k,v in items:
        d.text((76,y+18),k,font=F('Medium',32),fill=SUB); d.text((290,y+16),v,font=F('Bold',34),fill=INK); y+=104
    return stack([h,im],bg)
def notice(ls,bg=WHITE):
    h=head('NOTICE','구매 전 꼭 확인해 주세요','',bg)
    out=[h]
    for t in ls:
        ws=lines(t,F('Regular',34),700); im,d=canvas(len(ws)*50+28,bg)
        d.ellipse([66,18,80,32],fill=WARN)
        for j,l in enumerate(ws): d.text((98,j*50),l,font=F('Regular',34),fill=(60,60,64))
        out.append(im)
    out.append(gap(80,bg)); return stack(out,bg)
