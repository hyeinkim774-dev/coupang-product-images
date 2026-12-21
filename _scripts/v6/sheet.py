import sys,json; sys.path.insert(0,'/tmp/v6'); sys.path.insert(0,'/tmp/w')
from PIL import Image,ImageDraw
from v4 import F
seg=json.load(open('/tmp/seg/seg.json'))
def secs(code): return [s for s in seg[code]['secs'] if s['score']>=0.4]
def body(im,s,skip=250): return im.crop((0,s['pill']+skip-90,860,s['y1']))
codes=list(seg)
rows=[]
for code in codes:
    im=Image.open(f'/tmp/live/{code}.jpg'); ss=secs(code)
    parts=[]
    for lab in ('CHECK POINT','DELIVERY','NOTICE'):
        s=[x for x in ss if x['label']==lab]
        parts.append(body(im,s[0]) if s else Image.new('RGB',(860,100),'white'))
    h=max(p.height for p in parts); r=Image.new('RGB',(860*3+40,h+50),'white'); d=ImageDraw.Draw(r)
    d.text((10,5),code,font=F('Bold',36),fill=(200,0,0))
    for k,p in enumerate(parts): r.paste(p,(k*880,50))
    rows.append(r.resize((r.width*2//5,r.height*2//5)))
# pack into sheets of ~2400px
sheet=[];cur=[];hh=0
for r in rows:
    if hh+r.height>2600 and cur: sheet.append(cur);cur=[];hh=0
    cur.append(r);hh+=r.height
sheet.append(cur)
for i,c in enumerate(sheet):
    S=Image.new('RGB',(c[0].width,sum(x.height for x in c)),'white');y=0
    for x in c: S.paste(x,(0,y));y+=x.height
    S.save(f'/tmp/seg/sheet{i}.jpg',quality=82)
print(len(sheet))
