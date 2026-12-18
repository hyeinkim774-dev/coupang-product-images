import sys,glob
from PIL import Image,ImageDraw,ImageFont
c=sys.argv[1]; colw=int(sys.argv[2]) if len(sys.argv)>2 else 300; colh=int(sys.argv[3]) if len(sys.argv)>3 else 1900
fs=sorted(glob.glob(f'/tmp/src/{c}/d*'))
# stack all detail images vertically at common width 860
strips=[];
for f in fs:
    im=Image.open(f).convert('RGB'); k=860/im.width; im=im.resize((860,int(im.height*k)))
    strips.append((f.split('/')[-1],im))
H=sum(i.height for _,i in strips); full=Image.new('RGB',(860,H),'white'); y=0; marks=[]
for n,i in strips: full.paste(i,(0,y)); marks.append((n,y)); y+=i.height
full.save(f'/tmp/w/{c}_full.jpg',quality=90)
s=colw/860; seg=int(colh/s); ncol=(H+seg-1)//seg
out=Image.new('RGB',(ncol*(colw+40),colh),'white'); d=ImageDraw.Draw(out); f=ImageFont.load_default()
for k in range(ncol):
    part=full.crop((0,k*seg,860,min(H,(k+1)*seg))).resize((colw,int(min(seg,H-k*seg)*s)))
    out.paste(part,(k*(colw+40)+40,0))
    for yy in range(0,seg,500):
        d.text((k*(colw+40)+2,int(yy*s)),str(k*seg+yy),fill='red',font=f)
out.save(f'/tmp/w/{c}_sheet.jpg',quality=85); print(H,ncol,out.size,marks)
