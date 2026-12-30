# 공급사 상세에서 브랜드 닮은 신발·가짜 후기 숫자·폭이 다른 문구·상처 사진을 뺀 원본과 옵션·추가 사진 만들기
import os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); S=860/300
def cut(f,segs,o):
    i=Image.open(f).convert('RGB'); s=Image.new('RGB',(860,sum(b-a for a,b in segs)),'white'); y=0
    for a,b in segs: s.paste(i.crop((0,a,860,b)),(0,y)); y+=b-a
    s.save(o); return s
def sq(i,bg='white'):
    n=max(i.size); q=Image.new('RGB',(n,n),bg); q.paste(i,((n-i.width)//2,(n-i.height)//2)); return q.resize((1000,1000),Image.LANCZOS)
a5=Image.open('/tmp/src/a5.jpg'); pd=Image.open('/tmp/src/pd.jpg').convert('RGB')
A=cut('/tmp/src/a5.jpg',[(1675,3800),(5020,5945),(6120,7425),(8787,20000)],'/tmp/src/DG54578161_5.png')
cut('/tmp/src/pd.jpg',[(1370,5830),(6400,9040),(9400,10490),(11030,16100)],'/tmp/src/DG53971254_4.png')
def od(c): p=f'{H}/../../v6_tiles/{c}'; os.makedirs(p,exist_ok=True); return p
def box(i,x0,y0,x1,y1): return i.crop(tuple(round(v*S) for v in (x0,y0,x1,y1)))
o=od('DG54578161_5')
for n,y in dict(화이트=2364,아이보리=2549,연그레이=2730,딥그레이=2917,블랙=3103,연핑크=3287,스카이=3471,네온=3657,레드=3843,핫핑크=4032,오렌지=4217,퍼플=4403,옐로우=4588,네이비=4777).items():
    c=box(A,38,y+3,263,y+153); x=round(181*S); [c.paste(c.getpixel((x-6,y)),(x,y,c.width,y+1)) for y in range(round(126*S),c.height)]; sq(c,c.getpixel((3,3))).save(f'{o}/opt_{n}.jpg',quality=95)
sq(box(A,12,1212,288,1300+178)).save(o+'/x1.jpg',quality=93); sq(box(A,20,1300+282,280,1300+615)).save(o+'/x2.jpg',quality=93)
o=od('DG53971254_4')
sq(pd.crop((77,2981,410,3311))).save(o+'/opt_베이지.jpg',quality=95); sq(pd.crop((450,2981,782,3311))).save(o+'/opt_블랙.jpg',quality=95)
for k,(y0,y1) in enumerate([(4805,5553),(6458,7206),(8027+1500-0,8027+2219)],1): sq(pd.crop((43,y0,817,y1))).save(f'{o}/x{k}.jpg',quality=93)
