from PIL import Image
import numpy as np
def runs(im,box):  # 글자 덩어리의 x 범위
    g=np.array(im.convert('L').crop(box));c=(g<150).any(0);r=[];s=None
    for i,v in enumerate(list(c)+[False]):
        if v and s is None:s=i
        if not v and s is not None:r.append((s+box[0],i+box[0]));s=None
    return r
def rows(im,box):
    g=np.array(im.convert('L').crop(box));r=np.where((g<150).any(1))[0];return r[0]+box[1],r[-1]+1+box[1]
for f in ('03','15','16'):
    im=Image.open(f+'.jpg').convert('RGB')
    if f=='03': t=(95,280,370,332);src=(110,698,350,748);st=(100,280)
    if f=='15': t=(285,285-20,500,300);src=(285,10,450,50)
    if f=='16': t=(110,48,640,98);src=(285,330,700,440)
    print(f,rows(im,t),runs(im,t));print('  src',rows(im,src),runs(im,src))
import shutil,hashlib,json,glob
cfg={'03':((305,318),(280,332),(119,141),(700,748),360),'15':((445,454),(260,298),(372,388),(12,50),486),'16':((385,395),(50,94),(329,346),(400,440),618)}
for f in sorted(glob.glob('[01][0-9].jpg')): shutil.copy(f,'../out/'+f)
for f,((a,b),(y0,y1),(c,d),(s0,s1),end) in cfg.items():
    im=Image.open(f+'.jpg').convert('RGB')
    t=rows(im,(a,y0,b,y1)); s=rows(im,(c,s0,d,s1)); g=im.crop((c-1,s[0]-2,d+1,s[1]+2))
    dx=(d-c)-(b-a)+1
    tail=im.crop((b+2,y0,end,y1)); im.paste((255,255,255),(a-2,y0,end+dx,y1)); im.paste(tail,(b+2+dx,y0)); im.paste(g,(a-1,t[1]-(s[1]-s[0])-2))
    im.save('../out/'+f+'.jpg',quality=93); im.crop((0,y0-20,860,y1+20)).save('../o'+f+'.png')
o=Image.new('RGB',(860,280)); y=0
for f in cfg: i=Image.open('../o'+f+'.png'); o.paste(i,(0,y)); y+=i.height
o.save('../o.png')
