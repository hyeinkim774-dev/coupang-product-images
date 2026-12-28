# 쿠팡 등록 본문 만들기 → reg.json (vendorUserId는 등록할 때 채움)
import json,os
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json')); TEL='070-4571-8389'
def t(s): return s.split(',')
G={
'CH5916140':dict(name='양면 투명 물티슈 케이스 휴지 겸용 휴대용 PVC 파우치 캡 2개 포함',gen='양면 투명 물티슈 케이스',price=11100,mk='히든아이템 제휴사',place=25885963,co='HYUNDAI',
 opts=[(c,{'색상':c,'수량':'1개'},f'opt_{c}') for c in ('라벤더','스카이','베이지')],
 txt='구성: PVC 케이스 1개(선택한 색상), 전용 캡 2개 크기: 가로 14cm, 세로 10cm, 폭 6cm 소재: PVC, PP 외 사용 연령: 14세 이상 제조국: 중국',
 tags=t('미니물티슈케이스,여행용티슈케이스,티슈파우치,휴지케이스,물티슈파우치,물티슈캡,차량용물티슈,가방속정리,외출용품,여행용품,캠핑용품,나들이준비물,투명파우치,포켓티슈케이스,물티슈보관함,티슈커버,사무실소품,휴대용휴지,소형물티슈,피크닉용품')),
'CH5531876':dict(name='마카롱 누빔 물티슈 파우치 걸이형 패브릭 티슈커버 차량 유모차용',gen='누빔 물티슈 파우치',price=8700,mk='OEM앨리스',place=25888603,co='HANJIN',
 opts=[(n,{'색상':c,'수량':'1개'},f'opt_{c}') for n,c in (('옐로우(a)','옐로우'),('화이트(b)','화이트'),('아이보리(c)','아이보리'))],
 txt='구성: 파우치 1개(선택한 색상) 크기: 약 17 x 22cm, 손잡이 약 9~10cm 소재: 패브릭 제조국: 중국',
 tags=t('퀼팅파우치,물티슈케이스,물티슈커버,휴지케이스,티슈케이스,각티슈커버,캠핑티슈케이스,헤드레스트걸이,벽걸이티슈,물티슈가방,휴지걸이,인테리어소품,침대옆수납,감성캠핑,외출용품,나들이용품,출산선물,집들이선물,티슈주머니,핸드타올케이스')),
'CH5428980':dict(name='반투명 휴대용 물티슈 파우치 지퍼백 캡형 여행용 소분 케이스',gen='반투명 휴대용 물티슈 파우치',price=5500,mk='본사협력사',place=25864836,co='HYUNDAI',
 opts=[('단품',{'색상':'반투명','수량':'1개'},None)],
 txt='구성: 파우치 1개 크기: 24 x 13.7cm, 바닥 폭 4cm 무게: 30.3g 소재: EVA 제조국: 중국',
 tags=t('물티슈케이스,물티슈지퍼백,물티슈커버,물티슈보관함,티슈케이스,휴지파우치,물티슈리필,건티슈케이스,스트랩파우치,외출용품,캠핑용품,여행준비물,출장용품,피크닉용품,가방정리,소분용기,차량용품,유모차용품,슬라이더지퍼백,미니파우치')),
}
out=[]
for c,g in G.items():
    p=P[c]; assert len(g['tags'])==20==len(set(g['tags'])),(c,len(g['tags'])); assert len(g['name'])<=45,len(g['name'])
    cont=[dict(contentsType='IMAGE_NO_SPACE',contentDetails=[dict(content=p[k],detailType='IMAGE')]) for k in sorted(p) if k[:2].isdigit()]
    cont.append(dict(contentsType='TEXT',contentDetails=[dict(content='상품 정보 '+g['txt'],detailType='TEXT')]))
    items=[]
    for n,at,op in g['opts']:
        im=[p[op+'.jpg' if op else 'main.jpg']]+([p['main.jpg']] if op else [])+[p[f'x{i}.jpg'] for i in range(1,5)]
        items.append(dict(itemName=n,originalPrice=g['price'],salePrice=g['price'],maximumBuyCount=999,maximumBuyForPerson=0,maximumBuyForPersonPeriod=1,outboundShippingTimeDay=2,unitCount=1,
         adultOnly='EVERYONE',taxType='TAX',parallelImported='NOT_PARALLEL_IMPORTED',overseasPurchased='NOT_OVERSEAS_PURCHASED',pccNeeded=False,externalVendorSku=c,emptyBarcode=True,emptyBarcodeReason='상품확인불가_바코드없음사유',barcode='',modelNo=c,offerCondition='NEW',offerDescription='',
         images=[dict(imageOrder=i,imageType='DETAIL' if i else 'REPRESENTATION',vendorPath=q) for i,q in enumerate(im)],
         notices=[dict(noticeCategoryName='기타 재화',noticeCategoryDetailName=k,content=v) for k,v in (('품명 및 모델명',f"{g['gen']} / {c}"),('인증/허가 사항','해당사항없음'),('제조국(원산지)','중국'),('제조자(수입자)',g['mk']),('소비자상담 관련 전화번호',TEL))],
         attributes=[dict(attributeTypeName=k,attributeValueName=v) for k,v in at.items()],
         contents=cont,certifications=[dict(certificationType='NOT_REQUIRED',certificationCode='')],searchTags=g['tags']))
    out.append(dict(displayCategoryCode=76876,sellerProductName=g['name'],vendorId='A01556552',saleStartedAt='2026-12-28T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=g['name'],brand='',generalProductName=g['gen'],productGroup='',
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode=g['co'],deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=g['place'],vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items'])) for o in out])
