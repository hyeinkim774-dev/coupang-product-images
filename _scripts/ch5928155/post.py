from PIL import Image
D='/tmp/b2/src/CH5928155/';od='/home/user/coupang-product-images/v6_tiles/CH5928155/'
g=Image.open(D+'g7.jpg').convert('RGB')
g.crop((75,2850+1055,450,2850+1430)).resize((1000,1000),Image.LANCZOS).save(od+'opt_black.jpg',quality=92)
Image.open(D+'m2.jpg').convert('RGB').save(od+'opt_ivory.jpg',quality=95);Image.open(D+'m1.jpg').convert('RGB').save(od+'opt_gray.jpg',quality=95)
im=Image.open('/tmp/v6/all/CH5928155.jpg');print(im.size)
s=im.resize((300,im.height*300//860));n=(s.height+1799)//1800
o=Image.new('RGB',(n*310,1800),'red')
for i in range(n):o.paste(s.crop((0,i*1800,300,min(s.height,(i+1)*1800))),(i*310,0))
o.save('/tmp/k/page.jpg')
