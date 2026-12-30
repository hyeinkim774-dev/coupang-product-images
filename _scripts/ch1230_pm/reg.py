# 쿠팡 등록 본문 만들기 → reg.json (vendorUserId는 등록할 때 채움)
import json,os,glob,sys
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
TEL='070-4571-8389'
def t(s): return s.split(',')
# opts: (옵션명, 속성, 대표사진, 판매가[, 온채널 코드])
PZ=int(os.environ.get('PZ',15100)); PS=int(os.environ.get('PS',10800))
G={
'DG11501122':dict(name='남자 양털 안감 패딩바지 겨울 방한 작업복 조거 일자 밴딩 팬츠',gen='양털 안감 패딩바지',cat=69523,mk='(주)몽돌',mat='폴리에스터',size='3XL(30~32인치), 5XL(33~34인치), 상세페이지 사이즈표 참조',col='블랙, 그레이',
 opts=[(f"{c.split()[1]}({c.split()[0]}) {z}",{'색상':f"{c.split()[1]}({c.split()[0]})",'패션의류/잡화 사이즈':z},f'opt_{c}',10100) for c in ('조거형 블랙','조거형 그레이','일자형 블랙','일자형 그레이') for z in ('3XL','5XL')],
 x=['x1','x2','x3'],txt='구성: 바지 1벌(선택한 옵션) 사이즈: 3XL(30~32인치) 허리단면 37cm 엉덩이 54cm 총길이 98cm, 5XL(33~34인치) 허리단면 39cm 엉덩이 58cm 총길이 100cm 소재: 폴리에스터 제조국: 중국',
 tags=t('방한바지,솜바지,융털바지,기모바지,누빔바지,털바지,겨울작업바지,배달바지,등산바지,낚시바지,캠핑바지,현장작업복,남성조거팬츠,밴딩바지,아빠선물,빅사이즈바지,방풍바지,겨울팬츠,보온바지,야외작업복')),
'DG4203348':dict(name='여성 극세사 골지 수면잠옷 상하세트 겨울 파자마 홈웨어 실내복',gen='골지 수면잠옷 세트',cat=69281,mk='(주)몽돌',mat='폴리에스터',size='FREE, 상세페이지 사이즈표 참조',col='그레이, 퍼플, 블루, 핫핑크, 모카, 베어, 핑크, 화이트, 라벤더블루, 리본',
 opts=[(f'{c} FREE',{'색상':c,'패션의류/잡화 사이즈':'FREE'},f'opt_{c}',10200) for c in ('그레이','퍼플','블루','핫핑크','모카','베어','핑크','화이트','라벤더블루','리본')],
 x=['x1','x2','x3'],txt='구성: 긴팔 상의 1벌, 긴바지 1벌(선택한 색상) 사이즈: FREE, 상의 가슴단면 57cm 소매 53cm 총장 65cm, 바지 허리단면 32cm 엉덩이 53cm 총장 92cm 소재: 폴리에스터 제조국: 중국',
 tags=t('잠옷세트,극세사잠옷,겨울잠옷,여자잠옷,밍크잠옷,수면바지,털잠옷,기모잠옷,긴팔잠옷,커플잠옷,엄마잠옷,친구생일선물,집들이선물,기숙사잠옷,여성홈웨어,곰돌이잠옷,리본잠옷,복숭아잠옷,따뜻한잠옷,라운지웨어')),
'DG15036923':dict(name='보아털 플리스 집업 자켓 여성 겨울 점퍼 후리스 양털 아우터',gen='보아털 플리스 집업',cat=69210,mk='(주)몽돌',mat='폴리에스터',size='L, XL, 상세페이지 사이즈표 참조',col='베이지, 핑크, 스카이, 화이트, 그레이, 블랙',
 opts=[(f'{c} {z}',{'색상':c,'패션의류/잡화 사이즈':z},f'opt_{c}',13600) for c in ('베이지','핑크','스카이','화이트','그레이','블랙') for z in ('L','XL')],
 x=['x1','x2','x3'],txt='구성: 집업 1벌(선택한 옵션) 사이즈: L 어깨 48cm 가슴단면 65cm 총장 65cm, XL 어깨 50cm 가슴단면 67cm 총장 70cm 소재: 폴리에스터 제조국: 중국',
 tags=t('뽀글이집업,뽀글이자켓,양털집업,털집업,후리스자켓,플리스자켓,겨울집업,여자후리스,여성점퍼,하이넥집업,데일리자켓,오버핏집업,실내자켓,사무실가디건,간절기아우터,방한집업,따뜻한겉옷,커플후리스,캠핑룩,엄마선물')),
'DG62483350':dict(name='남성 양면 플리스 집업 자켓 겨울 방한 작업복 등산 점퍼',gen='남성 플리스 집업',cat=69532,mk='(주)몽돌',mat='폴리에스터',size='3XL(100), 4XL(105), 5XL(110), 상세페이지 사이즈표 참조',col='네이비, 그레이, 블랙',
 opts=[(f'{c} {z}',{'색상':c,'패션의류/잡화 사이즈':z},f'opt_{c}',PZ) for c in ('네이비','그레이','블랙') for z in ('3XL','4XL','5XL')],
 x=['x1','x2','x3'],txt='구성: 자켓 1벌(선택한 옵션) 사이즈: 3XL(100) 어깨 47cm 가슴단면 56cm 총장 70cm, 4XL(105) 어깨 51cm 가슴단면 58cm 총장 72cm, 5XL(110) 어깨 53cm 가슴단면 63cm 총장 75cm 소재: 폴리에스터 제조국: 중국',
 tags=t('후리스집업,양털집업,남자후리스,털안감자켓,겨울집업,남자겨울점퍼,작업점퍼,현장작업복,아빠선물,중년남성자켓,등산자켓,낚시점퍼,캠핑자켓,하이넥집업,기모집업,보온자켓,뽀글이자켓,빅사이즈점퍼,단체작업복,방한점퍼')),
'DG11467393':dict(name='겨울 방한 털슬리퍼 사무실 털실내화 거실화 4cm 통굽 남녀공용',gen='방한 털슬리퍼',cat=42108,shoe=1,mk='(주)몽돌',mat='스웨이드 느낌 합성소재, 털 안감, TPR 밑창',size='235~270mm, 상세페이지 사이즈표 참조',col='베이지, 브라운, 그레이, 블랙',
 opts=[(f'{c} {z}',{'색상':c,'신발사이즈':z},f'opt_{c}',PS) for c in ('베이지','브라운','그레이','블랙') for z in ('240','250','265')],
 x=['x2','x3'],txt='구성: 슬리퍼 1켤레(선택한 옵션) 사이즈: 235-245mm(38-39호), 245-255mm(40-41호), 260-270mm(42-43호) 굽 높이 약 4cm 제조국: 중국',
 tags=t('털신발,겨울슬리퍼,방한화,털안감슬리퍼,퍼슬리퍼,뮬슬리퍼,실내슬리퍼,회사슬리퍼,여자털슬리퍼,남자털슬리퍼,커플슬리퍼,키높이슬리퍼,따뜻한실내화,보온슬리퍼,겨울실내화,학생실내화,집들이선물,겨울선물,홈슬리퍼,스웨이드슬리퍼')),
}
out=[]
for c,g in G.items():
    if c not in sys.argv[1:]: continue
    p=P[c]; b=c.split('_')[0]; assert len(g['tags'])==20==len(set(g['tags'])),(c,len(g['tags']))
    assert all(len(x)<=20 for x in g['tags']) and len(g['name'])<=45,(c,len(g['name']))
    cont=[dict(contentsType='IMAGE_NO_SPACE',contentDetails=[dict(content=p[k],detailType='IMAGE')]) for k in sorted(p) if k[:2].isdigit()]
    cont.append(dict(contentsType='TEXT',contentDetails=[dict(content='상품 정보 '+g['txt'],detailType='TEXT')]))
    items=[]
    for n,at,op,pr,*cc in g['opts']:
        sku=cc[0] if cc else c
        im=[p[op+'.jpg' if op else 'main.jpg']]+([p['main.jpg']] if op else [])+[p[x+'.jpg'] for x in g['x']]
        items.append(dict(itemName=n,originalPrice=pr,salePrice=pr,maximumBuyCount=999,maximumBuyForPerson=0,maximumBuyForPersonPeriod=1,outboundShippingTimeDay=2,unitCount=g.get('unit',1),
         adultOnly='EVERYONE',taxType='TAX',parallelImported='NOT_PARALLEL_IMPORTED',overseasPurchased='NOT_OVERSEAS_PURCHASED',pccNeeded=False,externalVendorSku=sku,emptyBarcode=True,emptyBarcodeReason='상품확인불가_바코드없음사유',barcode='',modelNo=sku,offerCondition='NEW',offerDescription='',
         images=[dict(imageOrder=i,imageType='DETAIL' if i else 'REPRESENTATION',vendorPath=q) for i,q in enumerate(im)],
         notices=[dict(noticeCategoryName='의류',noticeCategoryDetailName=k,content=v) for k,v in (('제품 소재',g['mat']),('색상',g['col']),('치수',g['size']),('제조자(수입자)',g['mk']),('제조국','중국'),('세탁방법 및 취급시 주의사항','단독 손세탁 권장'),('제조연월','상품 라벨 참조'),('품질보증기준','관련 법 및 소비자분쟁해결기준에 따름'),('A/S 책임자와 전화번호',TEL))] if not g.get('shoe') else [dict(noticeCategoryName='구두/신발',noticeCategoryDetailName=k,content=v) for k,v in (('제품의 주소재(운동화인 경우에는 겉감,안감을 구분하여 표시)',g['mat']),('색상',g['col']),('치수',g['size']),('제조자(수입자)',g['mk']),('제조국','중국'),('취급시 주의사항','물에 젖지 않게 하고 오염은 마른 천으로 닦기'),('품질보증기준','관련 법 및 소비자분쟁해결기준에 따름'),('A/S 책임자와 전화번호',TEL))],
         attributes=[dict(attributeTypeName=k,attributeValueName=v,**({'exposed':'NONE'} if k=='주얼리 소재' else {})) for k,v in at.items()]+([dict(attributeTypeName='패션 의류/잡화 색상계열',attributeValueName='',exposed='NONE')] if '패션의류/잡화 사이즈' in at else []),
         contents=cont,certifications=[dict(certificationType='NOT_REQUIRED',certificationCode='')],searchTags=g['tags']))
    out.append(dict(displayCategoryCode=g['cat'],sellerProductName=g['name'],vendorId='A01556552',saleStartedAt='2026-12-30T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=g['name'],brand='',generalProductName=g['gen'],productGroup='',
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode='CJGLS',deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=23775584,vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items'])) for o in out])
