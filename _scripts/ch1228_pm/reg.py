# 쿠팡 등록 본문 만들기 → reg.json (vendorUserId는 등록할 때 채움)
import json,os,glob
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
TEL='070-4571-8389'
def t(s): return s.split(',')
G={
'CH6059433_5':dict(name='겨울 방한 털깔창 5켤레 보온 부츠 작업화 운동화 구두 신발 안창',gen='방한 털깔창 5켤레',cat=68181,price=6500,unit=5,mk='중국 OEM',
 opts=[(f'{s}({e})mm 5켤레',dict(zip(('패션의류/잡화 사이즈','색상','수량'),(f'{s}mm','옐로우','5개'))),None) for s,e in zip(range(230,275,5),range(36,45))],
 x=['x1','x2','x3','x4'],txt='구성: 방한 털깔창 5켤레(같은 사이즈, 좌우 10장) 사이즈: 230~270mm 소재: 펠트 제조국: 중국',
 tags=t('기모깔창,겨울신발깔창,털신깔창,방한화깔창,안전화깔창,장화깔창,등산화깔창,워커깔창,현장용품,작업화용품,겨울작업용품,발보온,신발용품,보온안창,퍼깔창,남자깔창,여자깔창,야외작업,겨울준비,스키장준비물')),
'CH5956274_10':dict(name='꽃무늬 복주머니 노리개 10개 술장식 걸이 새해 답례품 전통 소품',gen='꽃무늬 복주머니 노리개 10개',cat=79485,price=10800,unit=10,mk='행운성무역 협력업체',place=25865799,
 opts=[(f'{c} 10개',{'색상':f'{c} 10개'},f'opt_{c}') if c!='혼합' else ('혼합 10개',{'색상':'혼합 10개'},None) for c in ('노란색','분홍색','빨간색','보라색','혼합')],
 x=['opt_혼합'],txt='구성: 복주머니 10개(선택한 옵션) 크기: 주머니 가로 약 7.5cm, 세로 약 9cm, 전체 길이 약 30cm 소재: 폴리에스터, 레이온, 금속 합금, 플라스틱 제조국: 중국',
 tags=t('설날선물,명절소품,세뱃돈주머니,신년선물,한복소품,한복장식,돌잔치답례품,칠순답례품,행사기념품,외국인선물,한국기념품,태슬장식,벽걸이장식,개업장식,매장장식,가방장식,향주머니,액막이,행운선물,단체선물')),
'CH6059477':dict(name='니트 바라클라바 후드 넥워머 단추 여밈 케이프 방한모자 목도리',gen='니트 바라클라바 후드 넥워머',cat=81228,price=7900,unit=1,mk='중국 OEM',
 opts=[(c,{'패션의류/잡화 사이즈':'FREE','색상':c,'수량':'1개'},f'opt_{c}') for c in ('블랙','그레이','아이보리')],
 x=['x1','x2'],txt='구성: 니트 후드 넥워머 1개(선택한 색상) 크기: 길이 48cm, 폭 33cm, 얼굴 부분 25cm 소재: 폴리에스터 제조국: 중국',
 tags=t('후드워머,니트후드,겨울모자,방한용품,여성방한모,남녀공용모자,귀마개모자,니트모자,넥케이프,숄넥워머,스키모자,등산모자,출퇴근방한,겨울패션소품,보온모자,후드머플러,얼굴워머,겨울선물,코디소품,방한후드')),
'CH6059489':dict(name='극세사 안경닦이 100매 렌즈 클리너 천 휴대폰 모니터 닦이',gen='극세사 안경닦이 100매',cat=69897,price=8700,unit=100,mk='중국 OEM',
 opts=[('1세트',{'색상':'혼합 100매'},None)],x=['x1','x2','x3','x4'],txt='구성: 안경닦이 100매 1세트 크기: 10cm x 10cm 소재: 초극세사(폴리에스터, 나일론) 제조국: 중국',
 tags=t('안경천,안경수건,렌즈천,융천,안경크리너,액정클리너,카메라렌즈천,화면닦이,선글라스천,안경점용품,사무실소모품,대용량안경닦이,매장비품,단체선물,판촉물,태블릿닦이,노트북닦이,먼지닦이,지문제거천,클리닝천')),
'CH6059412':dict(name='퍼 곱창 머리끈 6종 세트 겨울 헤어 스크런치 포니테일 헤어끈',gen='퍼 곱창 머리끈 6종 세트',cat=69371,price=6100,unit=6,mk='중국 OEM',
 opts=[('1세트(6종)',{'색상':'6종 세트'},None)],x=['x1','x2','x3','x4'],txt='구성: 퍼 머리끈 6개(6가지 색 각 1개) 크기: 지름 약 8cm 소재: 퍼 소재 제조국: 중국',
 tags=t('털머리끈,밍크머리끈,머리방울,곱창밴드,헤어슈슈,겨울머리끈,여성헤어소품,헤어액세서리,파스텔머리끈,올림머리끈,똥머리끈,손목슈슈,친구선물,단체선물,미용실용품,퍼슈슈,헤어밴드,고무줄머리끈,여자머리끈,데일리헤어')),
'CH6059428':dict(name='자석 퍼 넥워머 짧은 목도리 겨울 퍼 카라 머플러 여성 방한용품',gen='자석 퍼 넥워머',cat=69349,price=9600,unit=1,mk='중국 OEM',
 opts=[(c,{'색상':c,'패션의류/잡화 사이즈':'FREE'},f'opt_{c}') for c in ('화이트','블랙','브라운')],x=['x1','x2'],
 txt='구성: 퍼 넥워머 1개(선택한 색상) 크기: 길이 55cm, 폭 9cm 무게: 약 45g 소재: 폴리에스터 제조국: 중국',
 tags=t('마그넷넥워머,털목도리,퍼목도리,쁘띠목도리,넥카라,털카라,페이크퍼,인조퍼,쁘띠머플러,겨울목도리,코트코디,출근룩소품,엄마선물,여자친구선물,겨울선물,보온넥워머,여성넥워머,미니목도리,하객룩소품,운전용목도리')),
'CH6059384':dict(name='용무늬 물고기 장식 풍경종 도어벨 현관 문종 차량 걸이 개업 소품',gen='용무늬 물고기 풍경종',cat=78398,price=8100,unit=1,mk='중국 OEM',
 opts=[('단품',{'색상':'황동색','사이즈':'17cm'},None)],x=['x1','x2','x3','x4'],txt='구성: 풍경종 1개 크기: 전체 길이 약 17cm, 종 가로 4cm, 세로 3.5cm 소재: 합금 제조국: 중국',
 tags=t('출입문종,가게문종,매장도어벨,풍경소리,현관종,물고기풍경,처마풍경,사찰풍경,윈드차임,개업선물,집들이선물,인테리어종,벽걸이종,앤틱소품,룸미러장식,행운소품,카페소품,사무실소품,황동종,방울장식')),
}
out=[]
for c,g in G.items():
    p=P[c]; b=c.split('_')[0]; assert len(g['tags'])==20==len(set(g['tags'])),(c,len(g['tags']))
    assert all(len(x)<=20 for x in g['tags']) and len(g['name'])<=45,(c,len(g['name']))
    cont=[dict(contentsType='IMAGE_NO_SPACE',contentDetails=[dict(content=p[k],detailType='IMAGE')]) for k in sorted(p) if k[:2].isdigit()]
    cont.append(dict(contentsType='TEXT',contentDetails=[dict(content='상품 정보 '+g['txt'],detailType='TEXT')]))
    items=[]
    for n,at,op in g['opts']:
        im=[p[op+'.jpg' if op else 'main.jpg']]+([p['main.jpg']] if op else [])+[p[x+'.jpg'] for x in g['x']]
        items.append(dict(itemName=n,originalPrice=g['price'],salePrice=g['price'],maximumBuyCount=999,maximumBuyForPerson=0,maximumBuyForPersonPeriod=1,outboundShippingTimeDay=2,unitCount=g['unit'],
         adultOnly='EVERYONE',taxType='TAX',parallelImported='NOT_PARALLEL_IMPORTED',overseasPurchased='NOT_OVERSEAS_PURCHASED',pccNeeded=False,externalVendorSku=c,emptyBarcode=True,emptyBarcodeReason='상품확인불가_바코드없음사유',barcode='',modelNo=b,offerCondition='NEW',offerDescription='',
         images=[dict(imageOrder=i,imageType='DETAIL' if i else 'REPRESENTATION',vendorPath=q) for i,q in enumerate(im)],
         notices=[dict(noticeCategoryName='기타 재화',noticeCategoryDetailName=k,content=v) for k,v in (('품명 및 모델명',f"{g['gen']} / {b}"),('인증/허가 사항','해당사항없음'),('제조국(원산지)','중국'),('제조자(수입자)',g['mk']),('소비자상담 관련 전화번호',TEL))],
         attributes=[dict(attributeTypeName=k,attributeValueName=v) for k,v in at.items()]+([dict(attributeTypeName='패션 의류/잡화 색상계열',attributeValueName='',exposed='NONE')] if '패션의류/잡화 사이즈' in at else []),
         contents=cont,certifications=[dict(certificationType='NOT_REQUIRED',certificationCode='')],searchTags=g['tags']))
    out.append(dict(displayCategoryCode=g['cat'],sellerProductName=g['name'],vendorId='A01556552',saleStartedAt='2026-12-28T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=g['name'],brand='',generalProductName=g['gen'],productGroup='',
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode='CJGLS',deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=g.get('place',25875608),vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items'])) for o in out])
