# 공급사 상세 사진에서 글자 없는 부분을 정사각형으로 잘라 추가 이미지로 저장 (색·모양은 바꾸지 않음)
import sys,os
from PIL import Image
import numpy as np
W='/tmp/w/';A=W+'a/v6_tiles/';O=W+'out/'
def full(c): return Image.open(f'{W}{c}_full.png').convert('RGB')
def sq(im,bg=None,size=1000):
    w,h=im.size
    if w!=h:
        s=max(w,h); c=bg or im.getpixel((3,3)); b=Image.new('RGB',(s,s),c); b.paste(im,((s-w)//2,(s-h)//2)); im=b
    return im.resize((size,size),Image.LANCZOS)
def save(im,c,n): os.makedirs(O+c,exist_ok=True); im.save(f'{O}{c}/{n}.jpg',quality=94)
WH=(255,255,255)
c='CH6016349';F=full(c);y=5160
save(sq(F.crop((0,y+2110,860,y+3160)),WH),c,'life')
for n,a,b in [('back_white',y+2580+1742,y+2580+2304),('back_blue',y+5160+838,y+5160+1358),('back_pink',y+5160+2386,y+7740+304)]: save(sq(F.crop((0,a,860,b)),WH),c,n)
c='CH5989344';F=full(c);y=4300;B=y+2580;C=y+5160
save(sq(F.crop((56,y+540,804,y+1288))),c,'d1'); save(sq(F.crop((56,B+1248,804,B+1996))),c,'d2'); save(sq(F.crop((56,B+380,804,B+1128))),c,'d3'); save(sq(F.crop((56,C+1780,804,C+2528))),c,'d4'); save(sq(F.crop((0,y+7740+262,860,y+7740+930)),WH),c,'size')
c='CH5915854';F=full(c)
save(sq(F.crop((0,y+1460,860,y+2316))),c,'d1'); save(sq(F.crop((150,B+304,706,B+860))),c,'d2'); save(sq(F.crop((130,B+960,660,B+1490))),c,'d3'); save(sq(F.crop((0,C+838,860,C+1410))),c,'d4')
m=Image.open(A+c+'/main.jpg'); save(sq(m.crop((90,90,910,910))),c,'main')
c='CH5747722_5';F=full(c)
save(sq(F.crop((0,C+1450,860,C+2180)),WH),c,'d1'); save(sq(F.crop((0,y+2430,860,y+2580+640)),WH),c,'d2'); save(sq(F.crop((0,B+960,860,B+1820))),c,'d3'); save(sq(F.crop((0,C+443,860,C+1225))),c,'size')
c='DG70756990';F=full(c);y=5160
save(sq(F.crop((0,y+255,860,y+1115))),c,'d1'); save(sq(F.crop((40,y+2580+735,720,y+2580+1415))),c,'d2'); save(sq(F.crop((158,y+2580+1445,834,y+2580+2121))),c,'d3'); save(sq(F.crop((90,y+12900+475,765,y+12900+1150))),c,'d4'); save(sq(F.crop((80,y+7740+40,750,y+7740+710))),c,'d5')
m=Image.open(A+c+'/main.jpg').convert('RGB');a=np.asarray(m).min(2)<246;ys,xs=np.where(a);print('hum bbox',xs.min(),ys.min(),xs.max(),ys.max())
x0,y0,x1,y1=xs.min(),ys.min(),xs.max(),ys.max();h=int((y1-y0)/0.93);cx=(x0+x1)//2;cy=(y0+y1)//2
save(sq(m.crop((cx-h//2,cy-h//2,cx+h//2,cy+h//2))),c,'main')
# 양 키링: 실제 사진을 조금 밝게
c='CH6016349'
for n in ('white','blue','pink'):
    im=Image.open(f'{A}{c}/opt_{n}.jpg').convert('RGB').resize((1000,1000),Image.LANCZOS)
    save(im.point([min(255,round(255*(v/232)**.92)) for v in range(256)]*3),c,'main_'+n)
