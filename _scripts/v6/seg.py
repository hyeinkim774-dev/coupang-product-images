# v5 라이브 상세를 섹션별로 자르기 (섹션 라벨 알약 위치·글자 인식)
import sys,json,os; sys.path.insert(0,'/tmp/w')
import numpy as np
from PIL import Image,ImageDraw
from v4 import F,tw
W=860
LABELS=['AT A GLANCE','CHECK POINT','RECOMMEND','HOW TO','COLOR','PHOTO','DETAIL','SIZE & INFO','DELIVERY','NOTICE','OPTION','STYLING','WHERE','CHECK','USAGE','INFO','SIZE','SET']+[f'POINT {i}' for i in range(1,10)]+[f'0{i}' for i in range(1,10)]+[f'POINT 0{i}' for i in range(1,10)]
fL=F('Bold',26)
def mask_of(t):
    w=tw(ImageDraw.Draw(Image.new('L',(5,5))),t,fL)+52
    im=Image.new('L',(w,48),0); d=ImageDraw.Draw(im); d.text(((w-tw(d,t,fL))//2,9),t,font=fL,fill=255)
    return np.asarray(im)>128
TM={t:mask_of(t) for t in LABELS}
def neutral(p): return abs(int(p[0])-int(p[1]))<12 and abs(int(p[1])-int(p[2]))<12 and min(p)>185
def find_pills(A):
    Ai=A.astype(int); H=A.shape[0]
    sat=(Ai.max(2)-Ai.min(2)>40)&(Ai.max(2)<240)
    ok=np.zeros(H,bool)
    for y in range(H):
        xs=np.flatnonzero(sat[y])
        if len(xs)<60: continue
        l,r=xs[0],xs[-1]
        if not (abs((l+r)-859)<16 and 90<r-l<540): continue
        if not (neutral(A[y,max(0,l-10)]) and neutral(A[y,min(W-1,r+10)]) and neutral(A[y,5])): continue
        cols=Ai[y,xs]; med=np.median(cols,0)
        if (np.abs(cols-med).sum(1)<50).mean()<0.6: continue
        ok[y]=True
    pills=[]; y=0
    while y<H:
        if ok[y]:
            y0=y
            while y<H and (ok[y] or ok[min(H-1,y+1)] or ok[min(H-1,y+2)] or ok[min(H-1,y+3)]): y+=1
            if 34<=y-y0<=56:
                m=(y0+y)//2; xs=np.flatnonzero(sat[m]); pills.append((y0-(48-(y-y0))//2,48,xs[0],xs[-1]))
        else: y+=1
    return pills
def label(A,p):
    y0,h,l,r=p; crop=A[y0:y0+h,l:r+1].astype(int)
    m=(crop.min(2)>215)
    best=(-1,None)
    for t,tm in TM.items():
        if abs(tm.shape[1]-(r-l+1))>14: continue
        hh=min(tm.shape[0],m.shape[0]); ww=min(tm.shape[1],m.shape[1])
        a=m[:hh,:ww]; b=tm[:hh,:ww]
        # allow 2px shifts
        sc=max(((np.roll(np.roll(a,dy,0),dx,1)&b).sum()/max(1,(np.roll(np.roll(a,dy,0),dx,1)|b).sum())) for dy in (-2,-1,0,1,2) for dx in (-3,-2,-1,0,1,2,3))
        if sc>best[0]: best=(sc,t)
    return best
def uniform(A,y): r=A[y].astype(int); return (r.max(0)-r.min(0)).max()<8
def segment(path):
    im=Image.open(path).convert('RGB'); A=np.asarray(im)
    pills=find_pills(A); secs=[]
    starts=[]
    for p in pills:
        y=p[0]-1
        while y>0 and uniform(A,y) and (A[y,0]==A[p[0]-2,0]).all(): y-=1
        starts.append(max(y+1,p[0]-90))
    for i,p in enumerate(pills):
        s=starts[i]; e=starts[i+1] if i+1<len(pills) else A.shape[0]
        sc,t=label(A,p); secs.append(dict(label=t,score=round(float(sc),2),y0=int(s),y1=int(e),pill=int(p[0])))
    hero_end=starts[0] if starts else A.shape[0]
    return im,hero_end,secs
if __name__=='__main__':
    meta=json.load(open('/tmp/live/meta.json')); out={}
    for code in meta:
        im,he,secs=segment(f'/tmp/live/{code}.jpg')
        out[code]=dict(hero_end=he,secs=secs)
        print(code,he,' | '.join(f"{s['label']}({s['score']})" for s in secs))
    json.dump(out,open('/tmp/seg/seg.json','w'),ensure_ascii=False,indent=0)
