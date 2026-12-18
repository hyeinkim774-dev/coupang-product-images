import json,base64,io,glob,sys,os
sys.path.insert(0,'/tmp/b2')
from PIL import Image
from build import S2
from cfg import CFG
def b64(im,q=90):
    b=io.BytesIO(); im.convert('RGB').save(b,'JPEG',quality=q); return base64.b64encode(b.getvalue()).decode()
for code in (sys.argv[1:] or CFG):
    c=CFG[code]; m=Image.open(f'/tmp/b2/src/{code}/main.jpg').convert('RGB')
    if m.width!=m.height:
        s=max(m.size); sq=Image.new('RGB',(s,s),'white'); sq.paste(m,((s-m.width)//2,(s-m.height)//2)); m=sq
    if m.width>1000: m=m.resize((1000,1000))
    if m.width<500: m=m.resize((800,800))
    opt=[]
    if c.get('colors'):
        S=S2(code,c.get('skip',()))
        for crop,name in c['colors']:
            im=S.get(crop); s=max(im.size); sq=Image.new('RGB',(s,s),'white'); sq.paste(im,((s-im.width)//2,(s-im.height)//2))
            opt.append(b64(sq.resize((800,800))))
    tiles=[base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(f'/tmp/b2/out/{code}/*.jpg'))]
    od=f'/home/user/repo/v5_tiles/{code}'; os.makedirs(od,exist_ok=True)
    json.dump({'main':b64(m),'opt':opt,'tiles':tiles},open(f'{od}/pack.json','w'))
    print(code,len(opt),len(tiles),os.path.getsize(f'{od}/pack.json')//1024,'KB')
