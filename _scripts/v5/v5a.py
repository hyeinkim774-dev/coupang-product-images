# v4 스크립트(p_CH*.py)를 그대로 v5 디자인으로 그리는 어댑터
import sys,os; sys.path.insert(0,'/tmp/v5'); sys.path.insert(0,'/tmp/w')
import v5
from v5 import head,lines,ct,gap,ACC,ACC_L
from v4 import Src,F,fit,tw,canvas,stack,W,INK,SUB,WHITE,GRAY,LINE
SKIP={'상품명','원산지','제조국','제조사','구성','옵션'}
G={}
exec(open('/tmp/aud/gal.py').read().split("c=sys.argv")[0].split("import v4\n",1)[1])
SHIP={
'CH6003074':[('택배사','롯데택배'),('주문 마감','오후 2시'),('출고','2~3일 이내'),('배송비','무료 (제주·도서산간 추가)')],
'CH5998176':[('택배사','롯데택배'),('주문 마감','오후 2시'),('출고','당일 발송'),('배송비','무료 (제주·도서산간 추가)')],
'CH5985050':[('택배사','롯데택배'),('주문 마감','오후 4시'),('출고','당일 발송'),('배송비','무료 (제주·도서산간 추가)')],
'CH6002538':[('택배사','롯데택배'),('주문 마감','오후 2시'),('출고','본사 발송'),('배송비','무료 (제주·도서산간 추가)')],
'CH5984555':[('택배사','CJ대한통운'),('주문 마감','오후 12시'),('출고','2~3일 이내'),('배송비','무료 (제주·도서산간 추가)')],
}
DEF=[('택배사','롯데택배'),('주문 마감','오전 11시'),('출고','당일 발송'),('배송비','무료 (제주·도서산간 추가)')]
def hero(S,eng,title,sub,crop): return v5.hero(S,crop,eng,title,sub)
def checkpoint(items,bg=WHITE,title=None):
    n=len(items); h=head('CHECK POINT',f'핵심 포인트 {n}가지','',WHITE); out=[h]
    for k,(a,b) in enumerate(items):
        ls=lines(b.replace('\n',' '),F('Regular',27),560); hh=max(132,78+len(ls)*38+20)
        im,d=canvas(hh+18,WHITE); d.rounded_rectangle([40,0,W-40,hh],24,fill=ACC_L)
        d.ellipse([70,hh//2-36,142,hh//2+36],fill=ACC); ct(d,hh//2-20,f'{k+1}',F('Bold',36),WHITE,70,72)
        d.text((172,26),a,font=F('Bold',36),fill=INK)
        for j,l in enumerate(ls): d.text((172,78+j*38),l,font=F('Regular',27),fill=SUB)
        out.append(im)
    out.append(gap(50)); return stack(out)
def recommend(ls,bg=GRAY):
    out=[head('RECOMMEND','이런 분께 추천해요','',GRAY)]
    for t in ls:
        wl=lines(t,F('SemiBold',30),620); hh=max(92,len(wl)*42+50)
        im,d=canvas(hh+18,GRAY); d.rounded_rectangle([40,0,W-40,hh],46,fill=WHITE)
        d.ellipse([66,hh//2-26,118,hh//2+26],fill=ACC); y=hh//2; d.line([(80,y),(90,y+11),(106,y-10)],fill=WHITE,width=6)
        for j,l in enumerate(wl): d.text((140,(hh-len(wl)*42)//2+j*42),l,font=F('SemiBold',30),fill=INK)
        out.append(im)
    out.append(gap(50,GRAY)); return stack(out,GRAY)
def _side(c,pad):
    w=c[3]-c[1] if c[0]=='f' else 9999
    return max(pad,(W-w*1.15)//2) if w<600 else pad
def _rows(S,rows,bg,pad):
    return stack([v5.photos(S,[r],bg,side=(int(_side(r[0][0],pad)) if len(r)==1 else 40)) for r in rows],bg)
_pc=[0]
def point(S,label,title,sub,rows,bg=WHITE,pill=True,note=None,pad=0):
    parts=[head(label,title,sub,bg),_rows(S,rows,bg,pad)]
    if note: im,d=canvas(70,bg); ct(d,14,note,F('Regular',24),SUB); parts.append(im)
    parts.append(gap(60,bg)); return stack(parts,bg)
def colors(S,sub,tiles,bg=GRAY,title='색상을 골라 주세요'):
    out=[head('COLOR',title,sub,bg)]; n=len(tiles); per=min(n,3)
    for i in range(0,n,per):
        row=tiles[i:i+per]; g=16; cw=(W-80-g*(per-1))//per
        ims=[fit(S.get(c),cw) for c,_ in row]; hh=min(min(x.height for x in ims),cw)
        im,d=canvas(hh+64+g,bg); x0=(W-(len(row)*cw+(len(row)-1)*g))//2
        for k,(p,(_,name)) in enumerate(zip(ims,row)):
            x=x0+k*(cw+g); im.paste(p.crop((0,(p.height-hh)//2,cw,(p.height-hh)//2+hh)),(x,0))
            d.rectangle([x,hh,x+cw,hh+64],fill=(40,40,44))
            f=F('Bold',30 if tw(d,name,F('Bold',30))<cw-16 else 24); ct(d,hh+14,name,f,WHITE,x,cw)
        out.append(im)
    out.append(gap(60,bg)); return stack(out,bg)
def spec(rows,note=None,bg=WHITE,S=None,diagram=None):
    out=[head('SIZE & INFO','사이즈 · 상품 정보','',WHITE)]
    if diagram:
        for dg in (diagram if isinstance(diagram,list) else [diagram]): out.append(v5.photos(S,[[(dg,None)]],WHITE,side=40))
    fv=F('SemiBold',27); wl=[sum((lines(p,fv,500) for p in v.split('\n')),[]) for _,v in rows]
    im,d=canvas(sum(len(w)*40+34 for w in wl)+20,WHITE); y=0
    for (k,_),w in zip(rows,wl):
        h=len(w)*40+34; d.line([(40,y),(W-40,y)],fill=LINE,width=2)
        kl=lines(k,F('Medium',27),200)
        for j,l in enumerate(kl): d.text((60,y+18+j*36),l,font=F('Medium',27),fill=SUB)
        for j,l in enumerate(w): d.text((290,y+18+j*40),l,font=fv,fill=INK)
        y+=max(h,len(kl)*36+34)
    d.line([(40,y),(W-40,y)],fill=LINE,width=2); im=im.crop((0,0,W,y+4)); out.append(im)
    if note:
        for l in lines(note,F('Regular',23),780): n,dd=canvas(40,WHITE); ct(dd,6,l,F('Regular',23),SUB); out.append(n)
    out.append(gap(50)); r=stack(out); r.spec_rows=rows; return r
def notice(ls,bg=WHITE): return v5.notice(ls)
GL={}
def glance(rows,code=None):
    if code in GL: return v5.glance(GL[code])
    f=[]
    for k,v in rows:
        if k in SKIP or '\n' in v: continue
        if tw(canvas(5,WHITE)[1],v,F('Bold',30))>340: continue
        f.append((k,v))
    return v5.glance(f[:4]) if len(f)>=2 else None
def gallery(S,code):
    if code not in G: return None
    rows=[[(('f',0,a,860,b),None) for a,b in r] for r in G[code]]
    return stack([head('PHOTO','사진으로 더 보기','',GRAY),_rows(S,rows,GRAY,0),gap(50,GRAY)],GRAY)
def save(code,sections):
    S=Src(code); out=[]
    for s in sections:
        if hasattr(s,'spec_rows'):
            g=gallery(S,code)
            if g: out.append(g)
            out.append(s); out.append(v5.ship(SHIP.get(code,DEF)))
        else: out.append(s)
        if len(out)==1:
            gl=next((glance(x.spec_rows,code) for x in sections if hasattr(x,'spec_rows')),None)
            if gl: out.append(gl)
    od=f'/tmp/v5a/out/{code}'; os.makedirs(od,exist_ok=True)
    for f in os.listdir(od): os.remove(os.path.join(od,f))
    for k,s in enumerate(out): s.save(f'{od}/{k+1:02d}.jpg',quality=90)
    full=stack(out); full.save(f'/tmp/v5a/{code}_full.jpg',quality=85); return len(out),full.height
def sheet(code): pass
