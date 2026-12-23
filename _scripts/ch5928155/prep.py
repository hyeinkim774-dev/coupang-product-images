from PIL import Image
D='/tmp/b2/src/CH5928155/'
import glob,os
for f in glob.glob(D+'d*.jpg'):os.remove(f)
Image.open(D+'m1.jpg').convert('RGB').save(D+'main.jpg',quality=95)
def fr(g,k):
    im=Image.open(D+g+'.gif');im.seek(k);return im.convert('RGB')
Image.open(D+'g1.jpg').convert('RGB').save(D+'d01.jpg',quality=95)
fr('g2',22).save(D+'d02.jpg',quality=95)
Image.open(D+'g3.jpg').convert('RGB').save(D+'d03.jpg',quality=95)
a=fr('g4',0);b=fr('g4',3);o=Image.new('RGB',(860,a.height*2),'white');o.paste(a,(0,0));o.paste(b,(0,a.height));o.save(D+'d04.jpg',quality=95)
Image.open(D+'g5.jpg').convert('RGB').save(D+'d05.jpg',quality=95)
fr('g6',19).save(D+'d06.jpg',quality=95)
g=Image.open(D+'g7.jpg').convert('RGB');g.save(D+'d07.jpg',quality=95)
g.crop((0,2850,860,4350)).save('/tmp/k/c.jpg')
