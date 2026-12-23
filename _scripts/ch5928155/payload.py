import hashlib,json,os
D='/home/user/coupang-product-images/v6_tiles/CH5928155/'
def vp(f):
    h=hashlib.sha256(open(D+f,'rb').read()).hexdigest();return f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
name='여행용 이중 지퍼 압축파우치 6종 세트'
tags=['캐리어정리','짐싸기','옷정리가방','여행준비물','패킹큐브','트래블백','신발주머니','속옷파우치','해외여행','출장용품','수학여행','신혼여행','배낭여행','의류수납','가방속정리','여행가방정리','캐리어파우치','옷압축백','겨울여행','기내용정리']
print(len(tags),len(set(tags)),[t for t in tags if len(t)>20])
info='상품 정보\n구성: 압축파우치 대형 1개, 중형 1개, 보조파우치 대형 1개, 중형 2개, 신발주머니 1개\n크기: 압축 대형 30x40x10cm, 압축 중형 26x34x10cm, 보조 대형 32x22x10cm, 보조 중형 24x18x10cm, 신발주머니 22x40cm\n소재: 폴리에스테르\n제조국: 중국'
P=dict(name=name,tags=tags,opts={o:vp(f) for o,f in [('크림 아이보리','opt_ivory.jpg'),('어반 그레이','opt_gray.jpg'),('미드나잇 블랙','opt_black.jpg')]},tiles=[vp(f'{i:02d}.jpg') for i in range(1,43)],info=info,price=12900,out=25865798,ret=1002801966,code='CH5928155')
json.dump(P,open('/tmp/w/p.json','w'),ensure_ascii=False)
json.dump(P,open('/home/user/coupang-product-images/_scripts/ch5928155/listing.json','w'),ensure_ascii=False,indent=1)
