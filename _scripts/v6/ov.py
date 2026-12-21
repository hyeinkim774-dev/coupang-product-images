import sys
from PIL import Image
src,dst,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
a=Image.open(src); h=a.height; seg=-(-h//n); W=860
out=Image.new('RGB',(W*n+30*(n-1),seg),(200,200,200))
for i in range(n): out.paste(a.crop((0,i*seg,W,min(h,(i+1)*seg))),(i*(W+30),0))
out.resize((out.width//3,out.height//3)).save(dst,quality=80)
