from PIL import Image
def o(f):return Image.open('/tmp/src/'+f).convert('RGB')
def comp(out,parts):
  ims=[]
  for f,a,b in parts:
    i=o(f); ims.append(i.crop((0,a,860,min(b,i.height))))
  s=Image.new('RGB',(860,sum(i.height for i in ims)),'white');y=0
  for i in ims: s.paste(i,(0,y)); print(out,y,i.height); y+=i.height
  s.save('/tmp/src/'+out+'.png')
comp('DG5584200',[('a.jpg',1800,3130),('a.jpg',6810,7920),('a.jpg',9230,15680),('a.jpg',16680,17740),('a.jpg',18560,19250),('a.jpg',19660,21150),('a.jpg',21150,21520)])
comp('DG9541992',[('vest1.jpg',0,6470),('vest1.jpg',8400,17794),('vest2.jpg',3700,7180),('vest2.jpg',9130,11874)])
comp('DG62202169',[('hood.jpg',0,99999)])
comp('DG32752549',[('grip.jpg',0,99999)])
i=o('DG5584200.png')
for a,b in ((1335,1450),(2445,2548)): i.paste(i.getpixel((845,a+30)),(0,a,250,b))
i.save('/tmp/src/DG5584200.png')
def cut(out,rs):
  s=Image.new('RGB',(860,sum(b-a for a,b in rs)),'white');y=0
  for a,b in rs: s.paste(i.crop((0,a,860,b)),(0,y)); y+=b-a
  s.save(f'/tmp/src/{out}.png'); print(out,s.size)
E=i.height
cut('DG5584200w',[(0,7985),(9950,11325),(E-370,E)])
cut('DG5584200m',[(1330,4860),(7985,10640),(11325,E)])
