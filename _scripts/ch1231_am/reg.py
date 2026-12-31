# 쿠팡 등록 본문 만들기 → reg.json (vendorUserId는 등록할 때 채움)
import json,os,glob,sys
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
TEL='070-4571-8389'
def t(s): return s.split(',')
# opts: (옵션명, 속성, 대표사진, 판매가[, 온채널 코드])
# 카테고리는 추천 API로 확인한 뒤 cat.json에 적음
CAT=json.load(open(H+'/cat.json')) if os.path.exists(H+'/cat.json') else dict(w=0,m=0,v=0,h=0)
def inner(sex,cols,p1,p2,cat):
    f=[]
    for c in cols:
        for n,p in ((1,p1),(2,p2)):
            f.append((f'{c} FREE {n}세트',{'색상':c if n==1 else f'{c}({n}세트)','패션의류/잡화 사이즈':'FREE'},f'opt_{c}',p,'DG5584200' if n==1 else 'DG5584200_2',n))
    return f
G={
'DG5584200w':dict(name='여성 경량 내의세트 얇은 긴팔 라운드넥 겨울 내복 상하의',gen='여성 경량 내의세트',cat=CAT['w'],mk='(주)몽돌',mat='폴리에스터 95%, 스판덱스 5%',size='FREE(44~88), 상세페이지 사이즈표 참조',col='스킨, 블랙',
 opts=inner('여',('스킨','블랙'),7600,11400,0),x=['x1','x2'],txt='구성: 선택한 세트 수만큼, 1세트는 긴팔 상의 1벌과 긴바지 1벌 사이즈: FREE(44~88), 상의 가슴 31cm 소매 54cm 총길이 54cm, 하의 허리 24cm 허벅지 14cm 총길이 87cm 소재: 폴리에스터 95%, 스판덱스 5% 제조국: 중국',
 tags=t('여자내복,여성내복세트,이너웨어,얇은내복,겨울내의,보온내의,스판내의,엄마내복,레이어드이너,긴팔이너,여성이너,속내의,빅사이즈내복,출근룩이너,코트이너,부모님선물,겨울속옷,슬림내의,잠옷겸용,심플이너')),
'DG5584200m':dict(name='남성 경량 내의세트 얇은 긴팔 라운드넥 겨울 내복 상하의',gen='남성 경량 내의세트',cat=CAT['m'],mk='(주)몽돌',mat='폴리에스터 95%, 스판덱스 5%',size='FREE(S~2XL), 상세페이지 사이즈표 참조',col='블랙, 그레이',
 opts=inner('남',('블랙','그레이'),8100,12200,0),x=['x1'],txt='구성: 선택한 세트 수만큼, 1세트는 긴팔 상의 1벌과 긴바지 1벌 사이즈: FREE(S~2XL), 상의 가슴 34.5cm 소매 56.5cm 총길이 58.5cm, 하의 허리 24cm 허벅지 16.5cm 총길이 87cm 소재: 폴리에스터 95%, 스판덱스 5% 제조국: 중국',
 tags=t('남자내복,남성내복세트,이너웨어,얇은내복,겨울내의,보온내의,스판내의,아빠내복,레이어드이너,긴팔이너,남성이너,속내의,작업복이너,출근룩이너,셔츠이너,부모님선물,겨울속옷,슬림내의,등산이너,심플이너')),
'DG9541992':dict(name='꽃무늬 누빔 융털조끼 겨울 여성 털조끼 김장 캠핑 홈웨어',gen='꽃무늬 누빔 융털조끼',cat=CAT['v'],mk='(주)몽돌',mat='폴리에스터',size='XL(55-66), 3XL(66-77), 5XL(77-88), 상세페이지 사이즈표 참조',col='블루, 레드, 카키, 핑크, 머스타드, 체크그레이, 체크오렌지, 인디핑크',
 opts=[(f'{c} {z}',{'색상':c,'패션의류/잡화 사이즈':z},f'opt_{c}',8500) for c in ('블루','레드','카키','핑크','머스타드','체크그레이','체크오렌지','인디핑크') for z in ('XL','3XL','5XL') if (c,z)!=('인디핑크','5XL')],
 x=['x1','x2','x3'],txt='구성: 조끼 1벌(선택한 옵션) 사이즈: XL(55-66) 어깨 41cm 가슴단면 52cm 총장 58cm, 3XL(66-77) 어깨 44cm 가슴단면 56cm 총장 61cm, 5XL(77-88) 어깨 46cm 가슴단면 59cm 총장 63cm 소재: 폴리에스터 제조국: 중국',
 tags=t('김장조끼,할머니조끼,꽃조끼,누빔조끼,기모조끼,방한조끼,엄마조끼,시골조끼,패밀리룩조끼,커플조끼,빅사이즈조끼,레트로조끼,실내조끼,집콕룩,엠티단체복,엄마선물,할머니선물,체크조끼,농사조끼,보온조끼')),
'DG62202169':dict(name='남성 경량 후드 패딩 점퍼 겨울 숏패딩 웰딩 누빔 자켓',gen='남성 경량 후드패딩',cat=CAT['h'],mk='(주)몽돌',mat='폴리에스터',size='3XL(100), 4XL(105), 5XL(110), 상세페이지 사이즈표 참조',col='블랙, 아이보리, 그레이',
 opts=[(f'{c} {z}',{'색상':c,'패션의류/잡화 사이즈':z},f'opt_{c}',16300) for c in ('블랙','아이보리','그레이') for z in ('3XL','4XL','5XL')],
 x=['x1','x2'],txt='구성: 점퍼 1벌(선택한 옵션) 사이즈: 3XL(100) 어깨 47cm 가슴단면 56cm 총장 67cm, 4XL(105) 어깨 49cm 가슴단면 58cm 총장 71cm, 5XL(110) 어깨 51cm 가슴단면 60cm 총장 73cm 소재: 폴리에스터 제조국: 중국',
 tags=t('남자패딩,경량패딩,남자숏패딩,후드점퍼,겨울점퍼,남자겨울잠바,가벼운패딩,데일리패딩,출퇴근패딩,캠핑점퍼,방한점퍼,남편선물,아빠선물,학생패딩,빅사이즈패딩,퀼팅점퍼,남성아우터,모자달린패딩,중년남성점퍼,간절기패딩')),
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
        sku=cc[0] if cc else c; un=cc[1] if len(cc)>1 else 1
        im=[p[op+'.jpg' if op else 'main.jpg']]+([p['main.jpg']] if op else [])+[p[x+'.jpg'] for x in g['x']]
        items.append(dict(itemName=n,originalPrice=pr,salePrice=pr,maximumBuyCount=999,maximumBuyForPerson=0,maximumBuyForPersonPeriod=1,outboundShippingTimeDay=2,unitCount=un,
         adultOnly='EVERYONE',taxType='TAX',parallelImported='NOT_PARALLEL_IMPORTED',overseasPurchased='NOT_OVERSEAS_PURCHASED',pccNeeded=False,externalVendorSku=sku,emptyBarcode=True,emptyBarcodeReason='상품확인불가_바코드없음사유',barcode='',modelNo=sku,offerCondition='NEW',offerDescription='',
         images=[dict(imageOrder=i,imageType='DETAIL' if i else 'REPRESENTATION',vendorPath=q) for i,q in enumerate(im)],
         notices=[dict(noticeCategoryName='의류',noticeCategoryDetailName=k,content=v) for k,v in (('제품 소재',g['mat']),('색상',g['col']),('치수',g['size']),('제조자(수입자)',g['mk']),('제조국','중국'),('세탁방법 및 취급시 주의사항','단독 손세탁 권장'),('제조연월','상품 라벨 참조'),('품질보증기준','관련 법 및 소비자분쟁해결기준에 따름'),('A/S 책임자와 전화번호',TEL))] if not g.get('shoe') else [dict(noticeCategoryName='구두/신발',noticeCategoryDetailName=k,content=v) for k,v in (('제품의 주소재(운동화인 경우에는 겉감,안감을 구분하여 표시)',g['mat']),('색상',g['col']),('치수',g['size']),('제조자(수입자)',g['mk']),('제조국','중국'),('취급시 주의사항','물에 젖지 않게 하고 오염은 마른 천으로 닦기'),('품질보증기준','관련 법 및 소비자분쟁해결기준에 따름'),('A/S 책임자와 전화번호',TEL))],
         attributes=[dict(attributeTypeName=k,attributeValueName=v,**({'exposed':'NONE'} if k=='주얼리 소재' else {})) for k,v in at.items()]+([dict(attributeTypeName='패션 의류/잡화 색상계열',attributeValueName='',exposed='NONE')] if '패션의류/잡화 사이즈' in at else []),
         contents=cont,certifications=[dict(certificationType='NOT_REQUIRED',certificationCode='')],searchTags=g['tags']))
    out.append(dict(displayCategoryCode=g['cat'],sellerProductName=g['name'],vendorId='A01556552',saleStartedAt='2026-12-31T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=g['name'],brand='',generalProductName=g['gen'],productGroup='',
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode='CJGLS',deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=23775584,vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items'])) for o in out])
