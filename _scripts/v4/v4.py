# v4 상세페이지 렌더러 (흰/회색 배경, 큰 굵은 제목, CHECK POINT·추천·POINT·색상·사이즈·주의사항)
import os
from PIL import Image, ImageDraw, ImageFont
FD='/tmp/fonts/package/dist/public/static/'
def F(w,s): return ImageFont.truetype(FD+f'Pretendard-{w}.otf',s)
W=860; ACC=(44,108,148); INK=(28,28,30); SUB=(112,112,118); GRAY=(244,245,247); PILL=(235,240,244); WHITE=(255,255,255); LINE=(222,224,228)

class Src:
    def __init__(s,code):
        s.code=code; d=f'/tmp/w/{code}_full.jpg'; s.full=Image.open(d).convert('RGB')
        s.m=[Image.open(f'/tmp/src/{code}/{f}').convert('RGB') for f in sorted(os.listdir(f'/tmp/src/{code}')) if f.startswith('main')]
    def get(s,c):
        src,*box=c
        im=s.full if src=='f' else s.m[int(src[1:])]
        if src!='f' and box and max(box)<=1.0: # fractional box on main image
            w,h=im.size; box=[int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)]
        return im.crop(box) if box else im
def fit(im,w): return im.resize((w,max(1,round(im.height*w/im.width))),Image.LANCZOS)
def tw(d,t,f): b=d.textbbox((0,0),t,font=f); return b[2]-b[0]
def ctext(d,y,t,f,fill,x0=0,w=W):
    d.text((x0+(w-tw(d,t,f))//2,y),t,font=f,fill=fill)
def wrap(d,t,f,maxw):
    out=[]
    for para in t.split('\n'):
        cur=''
        for word in para.split(' '):
            tst=(cur+' '+word).strip()
            if tw(d,tst,f)<=maxw: cur=tst
            else: out.append(cur); cur=word
        out.append(cur)
    return out
def canvas(h,bg): im=Image.new('RGB',(W,h),bg); return im,ImageDraw.Draw(im)

def header(label,title,sub,bg,pill=False,top=70):
    """라벨(pill 또는 텍스트)+큰 제목+부제. 높이 자동"""
    tmp=ImageDraw.Draw(Image.new('RGB',(10,10)))
    fT=F('Bold',40); fS=F('Regular',19)
    tl=title.split('\n'); sl=wrap(tmp,sub,fS,720) if sub else []
    h=top+(46 if pill else 34)+len(tl)*54+ (14+len(sl)*30 if sl else 0)+50
    im,d=canvas(h,bg); y=top
    if pill:
        f=F('Bold',17); w=tw(d,label,f)+44; x=(W-w)//2
        d.rounded_rectangle([x,y,x+w,y+36],18,fill=ACC); ctext(d,y+7,label,f,WHITE); y+=58
    else:
        ctext(d,y,label,F('SemiBold',15),ACC); y+=34
    for t in tl: ctext(d,y,t,fT,INK); y+=54
    if sl:
        y+=14
        for s in sl: ctext(d,y,s,fS,SUB); y+=30
    return im

def stack(ims,bg=WHITE):
    h=sum(i.height for i in ims); out=Image.new('RGB',(W,h),bg); y=0
    for i in ims: out.paste(i,(0,y)); y+=i.height
    return out

def photo_rows(S,rows,bg,pad=0,gap=14):
    """rows: [[(crop,caption),...],...]; 1개짜리 행은 전체폭(pad 여백)"""
    out=[]
    for row in rows:
        n=len(row); side=pad if n==1 else 40
        cw=(W-2*side-gap*(n-1))//n
        ims=[fit(S.get(c),cw) for c,_ in row]
        if n>1:  # 같은 높이로 맞춤(가운데 기준 크롭)
            hh=min(i.height for i in ims)
            ims=[i.crop((0,(i.height-hh)//2,cw,(i.height-hh)//2+hh)) for i in ims]
        caps=[c for _,c in row]; capH=44 if any(caps) else 0
        H=max(i.height for i in ims)+capH+gap
        im,d=canvas(H,bg)
        for k,(p,cap) in enumerate(zip(ims,caps)):
            x=side+k*(cw+gap); im.paste(p,(x,0))
            if cap: ctext(d,p.height+12,cap,F('Medium',15),INK,x,cw)
        out.append(im)
    return stack(out,bg)

def hero(S,eng,title,sub,crop):
    h=header(eng,title,sub,WHITE,top=80)
    return stack([h,fit(S.get(crop),W)])

def checkpoint(items,bg=GRAY,title='이래서 골라요'):
    h=header('CHECK POINT',title,'',bg)
    im,d=canvas(250,bg); n=len(items); cw=W//n
    for k,(a,b) in enumerate(items):
        cx=k*cw+cw//2; d.ellipse([cx-36,0,cx+36,72],fill=ACC); ctext(d,20,f'{k+1:02d}',F('Bold',24),WHITE,k*cw,cw)
        ctext(d,96,a,F('Bold',19),INK,k*cw,cw)
        for j,line in enumerate(b.split('\n')): ctext(d,128+j*24,line,F('Regular',14),SUB,k*cw,cw)
    return stack([h,im],bg)

def recommend(lines,bg=WHITE):
    h=header('RECOMMEND','이런 분께 추천해요','',bg)
    im,d=canvas(len(lines)*78+60,bg); y=0
    for t in lines:
        d.rounded_rectangle([88,y,772,y+64],32,fill=PILL); d.ellipse([106,y+14,142,y+50],fill=ACC)
        d.line([(115,y+32),(122,y+40),(134,y+24)],fill=WHITE,width=4)
        d.text((160,y+19),t,font=F('SemiBold',19),fill=INK); y+=78
    return stack([h,im],bg)

def point(S,label,title,sub,rows,bg=WHITE,pill=True,note=None,pad=0):
    parts=[header(label,title,sub,bg,pill=pill),photo_rows(S,rows,bg,pad=pad)]
    if note:
        im,d=canvas(60,bg); ctext(d,14,note,F('Regular',14),SUB); parts.append(im)
    parts.append(canvas(60,bg)[0])
    return stack(parts,bg)

def colors(S,sub,tiles,bg=GRAY,title='색상을 골라 주세요'):
    h=header('COLOR',title,sub,bg)
    n=len(tiles); per=min(n,3); rows=[tiles[i:i+per] for i in range(0,n,per)]; out=[h]
    for row in rows:
        gap=16; cw=(W-80-gap*(per-1))//per
        ims=[fit(S.get(c),cw) for c,_ in row]; hh=min(min(i.height for i in ims),cw)
        ims=[i.crop((0,(i.height-hh)//2,cw,(i.height-hh)//2+hh)) for i in ims]
        im,d=canvas(hh+52+gap,bg)
        x0=(W-(len(row)*cw+(len(row)-1)*gap))//2
        for k,(p,(c,name)) in enumerate(zip(ims,row)):
            x=x0+k*(cw+gap); im.paste(p,(x,0)); d.rectangle([x,hh,x+cw,hh+52],fill=(52,52,56))
            ctext(d,hh+13,name,F('Bold',20),WHITE,x,cw)
        out.append(im)
    out.append(canvas(60,bg)[0])
    return stack(out,bg)

def spec(rows,note=None,bg=WHITE,S=None,diagram=None):
    parts=[header('SIZE & INFO','사이즈 · 상품 정보','',bg)]
    if diagram:
        for dg in (diagram if isinstance(diagram,list) else [diagram]): parts.append(photo_rows(S,[[(dg,None)]],bg,pad=60))
    tmp=ImageDraw.Draw(Image.new('RGB',(10,10))); fv=F('Regular',16)
    hs=[max(1,len(wrap(tmp,v,fv,500)))*26+26 for _,v in rows]
    im,d=canvas(sum(hs)+4+(50 if note else 0)+60,bg)
    y=0; d.line([(60,y),(800,y)],fill=INK,width=2); y+=2
    for (k,v),h in zip(rows,hs):
        d.rectangle([60,y,230,y+h],fill=(248,248,250)); d.text((80,y+13),k,font=F('SemiBold',16),fill=INK)
        for j,l in enumerate(wrap(tmp,v,fv,500)): d.text((256,y+13+j*26),l,font=fv,fill=(60,60,64))
        y+=h; d.line([(60,y),(800,y)],fill=LINE,width=1)
    if note: d.text((60,y+18),note,font=F('Regular',13),fill=SUB)
    parts.append(im); return stack(parts,bg)

def notice(lines,bg=GRAY):
    h=header('NOTICE','구매 전 꼭 확인해 주세요','',bg)
    tmp=ImageDraw.Draw(Image.new('RGB',(10,10))); f=F('Regular',16)
    wl=[wrap(tmp,t,f,660) for t in lines]
    im,d=canvas(sum(len(w)*26+16 for w in wl)+80,bg); y=0
    for w in wl:
        d.ellipse([92,y+10,98,y+16],fill=SUB)
        for j,l in enumerate(w): d.text((112,y+j*26),l,font=f,fill=(70,70,74))
        y+=len(w)*26+16
    return stack([h,im],bg)

def save(code,sections):
    od=f'/home/user/repo/{code}/v4'; os.makedirs(od,exist_ok=True)
    for f in os.listdir(od): os.remove(os.path.join(od,f))
    for k,s in enumerate(sections): s.save(f'{od}/{k+1:02d}.jpg',quality=88)
    allim=stack(sections); p=fit(allim,300) if allim.height<20000 else fit(allim,200)
    p.save(f'/tmp/w/{code}_preview.jpg',quality=80)
    return len(sections), allim.height

def sheet(code,colw=290,colh=1950):
    import glob
    ims=[Image.open(f) for f in sorted(glob.glob(f'/home/user/repo/{code}/v4/*.jpg'))]
    allim=stack(ims); s=colw/W; seg=int(colh/s); n=(allim.height+seg-1)//seg
    out=Image.new('RGB',(n*(colw+12),colh),'red')
    for k in range(n):
        p=allim.crop((0,k*seg,W,min(allim.height,(k+1)*seg))); p=p.resize((colw,int(p.height*s))); out.paste(p,(k*(colw+12),0))
    out.save(f'/tmp/w/{code}_sheet_out.jpg',quality=85)
