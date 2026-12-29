# 띠 키링: 상세 이미지에서 소재(금속합금·PE)와 다른 경면주사·황동 문구를 뺌
from PIL import Image
i=Image.open('/tmp/src/CH6027017.png').convert('RGB')
i.paste(i.getpixel((700,9200)),(489,9268,785,9306))            # 구성 그림의 '경면주사' 이름표
part=i.crop((343,11575,560,11622)); i.paste((255,255,255),(283,11575,560,11622)); i.paste(part,(283,11575))  # 상품명의 '황동 '
keep=[(350,5605),(5793,6500),(9010,11363),(11399,i.height)]
o=Image.new('RGB',(800,sum(b-a for a,b in keep))); y=0
for a,b in keep: o.paste(i.crop((0,a,800,b)),(0,y)); y+=b-a
o.save('/tmp/src/CH6027017_fix.png'); print(o.size)
