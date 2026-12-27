# v6: 라이브 v5 섹션 이미지를 v6 순서로 재배치 + 혜택 띠·비교표·구성/배송·FAQ 새로 그림
import sys,json,os,re; sys.path.insert(0,'/tmp/v6'); sys.path.insert(0,'/tmp/v5'); sys.path.insert(0,'/tmp/w')
import numpy as np
from PIL import Image
import v5
from v4 import F,tw,canvas,stack,W,INK,SUB,WHITE,GRAY,LINE
from v5 import head,lines,ct,gap
from data1 import D
from data2 import COMP,CMP
SEG=json.load(open('/tmp/seg/seg.json'))
def faq_q(s):
    if '전구' in s: return '전구가 들어 있나요?'
    if '색상' in s and ('랜덤' in s or '발송' in s): return '색상을 고를 수 있나요?'
    if '모니터' in s or '조명' in s: return '색상이 사진과 같나요?'
    if '소품' in s: return '사진 속 소품도 함께 오나요?'
    if '오차' in s: return '사이즈 오차가 있나요?'
    if '교환' in s or '반품' in s: return '교환·반품이 되나요?'
    if '세트' in s or '구성' in s: return '구성이 어떻게 되나요?'
    if '조립' in s: return '조립이 필요한가요?'
    if any(k in s for k in ('붙','부착','흡착','접착','벽면','설치하지')): return '어디에 붙일 수 있나요?'
    if any(k in s for k in ('중량','무거운','kg')): return '무거운 물건도 괜찮나요?'
    if any(k in s for k in ('두께','크기','확인','맞는','간격','모양')): return '구매 전에 무엇을 확인하면 되나요?'
    if '세트' in s or '구성' in s: return '구성이 어떻게 되나요?'
    return '사용할 때 주의할 점이 있나요?'
def faq_items(ns):
    od={}
    for s in ns: od.setdefault(faq_q(s),[]).append(s)
    return [(q,' '.join(a)) for q,a in od.items()]
def acc_of(A,pill_y):
    row=A[pill_y+24].astype(int); sat=np.flatnonzero((row.max(1)-row.min(1)>40)&(row.max(1)<240))
    return tuple(int(x) for x in np.median(row[sat],0))
def light(c): return tuple(int(255-(255-x)*0.1) for x in c)
def hero_photo_first(A,he):
    H=A[:he]; uni=np.array([(H[y].astype(int).max(0)-H[y].astype(int).min(0)).max()<10 and H[y,0,0]>245 for y in range(he)])
    if not uni[:30].all(): return Image.fromarray(H)   # 이미 사진이 먼저
    t0=int(np.argmin(uni)); y=t0; run=0
    while y<he:
        run=run+1 if uni[y] else 0
        if run>=55 and not uni[min(he-1,y+1)]: break
        y+=1
    yp=y+1
    blk=uni[t0:max(t0+1,yp-run)]
    if blk.mean()<0.12: return Image.fromarray(H)   # 첫 덩어리가 사진(흰 배경) → 이미 사진 먼저
    return stack([Image.fromarray(H[yp:]),Image.fromarray(H[:yp])])
def benefit(ship,ACC):
    c,cut=ship[0],ship[1]; out=ship[2] if len(ship)>2 else '1~2일 이내 출고'
    items=[('무료배송','제주·도서산간 추가'),(out,f'{cut} 주문 마감')]
    n=len(items); cw=(W-80)//n; h=200; im,d=canvas(h+60,WHITE); d.rounded_rectangle([40,0,W-40,h],28,fill=ACC)
    for k,(a,b) in enumerate(items):
        x=40+k*cw
        if k: d.line([(x,44),(x,h-44)],fill=WHITE,width=2)
        fs=40
        while tw(d,a,F('ExtraBold',fs))>cw-24: fs-=2
        ct(d,52+(40-fs)//2,a,F('ExtraBold',fs),WHITE,x,cw); ct(d,114,b,F('Medium',28),light2(ACC),x,cw)
    return im
def light2(c): return tuple(int(255-(255-x)*0.25) for x in c)
def compare(t,left,right,rows,ACC,ACCL,bg=WHITE):
    v5.ACC=ACC; h=head('COMPARE',t,'',bg)
    lw=200; cw=(W-80-lw)//2; rh=124; top=96
    im,d=canvas(top+len(rows)*rh+70,bg); x1=40+lw; x2=x1+cw
    d.rounded_rectangle([40,0,W-40,top+len(rows)*rh+10],24,fill=GRAY if bg==WHITE else WHITE)
    d.rounded_rectangle([x2+8,8,W-48,top+len(rows)*rh+2],20,fill=ACCL,outline=(17,17,17),width=5)
    ct(d,30,left,F('Bold',32 if tw(d,left,F('Bold',32))<cw-20 else 28),SUB,x1,cw); ct(d,30,right,F('ExtraBold',34 if tw(d,right,F('ExtraBold',34))<cw-20 else 28),ACC,x2,cw)
    for i,(k,a,b) in enumerate(rows):
        y=top+i*rh; d.line([(60,y),(x2,y)],fill=LINE,width=2); ct(d,y+(rh-36)//2,k,F('Medium',30),SUB,40,lw)
        for col,txt,f,fill in ((x1,a,F('Regular',32),SUB),(x2,b,F('Bold',34),INK)):
            ls=lines(txt,f,cw-30); y0=y+(rh-len(ls)*44)//2
            for j,l in enumerate(ls): ct(d,y0+j*44,l,f,fill,col,cw)
    return stack([h,im],bg)
def box_ship(A,dsec,comp,ACC,bg=GRAY):
    v5.ACC=ACC; title='구성 · 배송 안내' if comp else '배송 안내'
    out=[head('BOX & DELIVERY',title,'',bg)]
    if comp:
        fC=F('SemiBold',34); cl=[lines(c,fC,680) for c in comp]; ch=60+sum(len(x)*50+24 for x in cl)+30
        im,d=canvas(ch+24,bg); d.rounded_rectangle([40,0,W-40,ch],24,fill=WHITE); d.text((76,30),'구성품',font=F('Bold',30),fill=ACC); y=86
        for x in cl:
            d.ellipse([80,y+14,96,y+30],fill=ACC)
            for j,l in enumerate(x): d.text((116,y+j*50),l,font=fC,fill=INK)
            y+=len(x)*50+24
        out.append(im)
    # 기존 배송 카드(이미지) 그대로
    y0=dsec['pill']+194; y=y0+20
    while y<dsec['y1'] and not (A[y].min()>=250 and np.ptp(A[y].astype(int),0).max()<6): y+=1
    card=Image.fromarray(A[y0:y]); out.append(card); out.append(gap(20,bg))
    return stack(out,bg)
def faq(qas,ACC,bg=WHITE):
    v5.ACC=ACC; out=[head('FAQ','자주 묻는 질문','',bg)]; fQ=F('Bold',36); fA=F('Regular',32)
    for q,a in qas:
        ql=lines(q,fQ,620); al=lines(a,fA,620); hh=40+len(ql)*50+16+len(al)*46+40
        im,d=canvas(hh+20,bg); d.rounded_rectangle([40,0,W-40,hh],24,fill=GRAY if bg==WHITE else WHITE)
        d.ellipse([68,34,124,90],fill=ACC); ct(d,40,'Q',F('ExtraBold',34),WHITE,68,56); y=40
        for l in ql: d.text((148,y),l,font=fQ,fill=INK); y+=50
        y+=16; d.text((86,y),'A',font=F('ExtraBold',34),fill=ACC)
        for l in al: d.text((148,y),l,font=fA,fill=SUB); y+=46
        out.append(im)
    im,d=canvas(170,bg); ct(d,40,'더 궁금한 점은',F('Regular',32),SUB); ct(d,88,"쿠팡 '상품 문의'로 남겨 주세요.",F('Bold',34),INK)
    out+= [im,gap(40,bg)]; return stack(out,bg)
MOOD={'STYLING','WHERE','USAGE'}
def build(code):
    A=np.asarray(Image.open(f'/tmp/live/{code}.jpg').convert('RGB')); sg=SEG[code]
    ss=[s for s in sg['secs'] if s['score']>=0.4]
    for i,s in enumerate(ss): s['y1']=ss[i+1]['y0'] if i+1<len(ss) else A.shape[0]
    he=ss[0]['y0']; ACC=acc_of(A,ss[0]['pill']); ACCL=light(ACC)
    sl=lambda s: Image.fromarray(A[s['y0']:s['y1']])
    by=lambda lab:[s for s in ss if s['label']==lab]
    d=D[code]; parts=[hero_photo_first(A,he),benefit(d['ship'],ACC)]
    parts+= [sl(s) for s in by('AT A GLANCE')+by('CHECK POINT')]
    if code in CMP: parts.append(compare(*CMP[code],ACC,ACCL))
    parts+= [sl(s) for s in by('RECOMMEND')]
    parts+= [sl(s) for s in ss if s['label'] in MOOD]
    used={'AT A GLANCE','CHECK POINT','RECOMMEND','SIZE & INFO','DELIVERY','NOTICE','HOW TO'}|MOOD
    parts+= [sl(s) for s in ss if s['label'] not in used]
    parts+= [sl(s) for s in by('SIZE & INFO')]
    comp=COMP.get(code); parts.append(box_ship(A,by('DELIVERY')[0],[c.strip() for c in re.split(r', ?(?![^()]*\))',comp)] if comp else None,ACC))
    parts+= [sl(s) for s in by('HOW TO')]
    parts.append(faq(faq_items(d['notice']),ACC))
    full=stack(parts)
    if full.height%860:
        p=Image.new('RGB',(W,full.height+(860-full.height%860)),WHITE); p.paste(full,(0,0)); full=p
    os.makedirs('/tmp/v6/all',exist_ok=True); full.save(f'/tmp/v6/all/{code}.jpg',quality=88)
    return full.height//860,[s['label'] for s in ss]
if __name__=='__main__':
    for c in (sys.argv[1:] or SEG): print(c,*build(c))
