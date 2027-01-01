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
            f.append((f'{c} FREE {n}세트',{'색상':c if n==1 else f'{c}+{c}','패션의류/잡화 사이즈':'FREE'},f'opt_{c}',p,'DG5584200' if n==1 else 'DG5584200_2',n))
    return f
G={
'DG68958751':dict(name='꽃무늬 융털 반팔 자켓 여성 겨울 브이넥 누빔 김장 캠핑 홈웨어',gen='꽃무늬 융털 반팔자켓',cat=CAT['j'],mk='(주)몽돌',mat='폴리에스터',size='FREE, 상세페이지 사이즈표 참조',col='네이비플라워, 모브플라워, 애쉬플라워',
 opts=[(f'{c} FREE',{'색상':c,'패션의류/잡화 사이즈':'FREE'},f'opt_{c}',9100) for c in ('네이비플라워','모브플라워','애쉬플라워')],x=['x1','x2','x3'],txt='구성: 자켓 1벌(선택한 색상) 사이즈: FREE, 어깨단면 36cm 가슴단면 53cm 소매길이 23cm 총장 64cm 소재: 폴리에스터 제조국: 중국',
 tags=t('김장조끼,할머니조끼,꽃무늬잠바,누빔자켓,기모자켓,방한조끼,엄마잠바,시골잠바,반소매점퍼,커플조끼,빅사이즈점퍼,레트로자켓,실내복,집콕룩,엠티단체복,엄마선물,할머니선물,농사조끼,보온조끼,플리스안감')),
'DG62767964':dict(name='강아지 꽃무늬 융털 조끼 겨울 누빔 소형견 옷 S~2XL',gen='강아지 꽃무늬 융털조끼',cat=CAT['p'],mk='(주)몽돌',mat='폴리에스터',size='S~2XL, 상세페이지 사이즈표 참조',col='옐로우, 블루, 핑크',pet=1,
 opts=[(f'{c} {z}',{'색상':c,'사이즈':z,'수량':'1개'},f'opt_{c}',7100) for c in ('옐로우','블루','핑크') for z in ('S','M','L','XL','2XL')],x=['x1','x2','x3'],
 txt='구성: 강아지 조끼 1벌(선택한 옵션) 사이즈: S 등길이 21cm 가슴둘레 32cm, M 26cm 37cm, L 31cm 42cm, XL 36cm 47cm, 2XL 41cm 52cm 소재: 폴리에스터 제조국: 중국',
 tags=t('애견옷,강아지조끼,강아지겨울옷,반려견의류,말티즈옷,푸들옷,포메옷,비숑옷,애견조끼,강아지패딩,누빔애견복,김장조끼,할머니조끼,꽃조끼,강아지외출복,산책옷,강아지실내복,댕댕이옷,설날강아지옷,하네스조끼')),
'DG9021233':dict(name='퍼 테두리 꽃무늬 융털조끼 여성 겨울 누빔 털조끼 김장 홈웨어',gen='퍼 테두리 꽃무늬 융털조끼',cat=CAT['v'],mk='(주)몽돌',mat='폴리에스터',size='3XL(55-66), 5XL(66-77), 상세페이지 사이즈표 참조',col='핑크, 딥레드, 네이비, 클래식, 브라운',
 opts=[(f'{c} {z}',{'색상':c,'패션의류/잡화 사이즈':z},f'opt_{c}',8800) for c in ('핑크','딥레드','네이비','클래식','브라운') for z in ('3XL','5XL')],x=['x1','x2','x3'],
 txt='구성: 조끼 1벌(선택한 옵션) 사이즈: 3XL(55-66) 어깨 39cm 가슴단면 50cm 총장 58cm, 5XL(66-77) 어깨 40cm 가슴단면 55cm 총장 59cm 소재: 폴리에스터 제조국: 중국',
 tags=t('김장조끼,할머니조끼,꽃조끼,뽀글이조끼,기모조끼,방한조끼,엄마조끼,시골조끼,패밀리룩조끼,커플조끼,빅사이즈조끼,레트로조끼,실내조끼,집콕룩,엠티단체복,엄마선물,할머니선물,체크조끼,농사조끼,보온조끼')),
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
    out.append(dict(displayCategoryCode=g['cat'],sellerProductName=g['name'],vendorId='A01556552',saleStartedAt='2027-01-01T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=g['name'],brand='',generalProductName=g['gen'],productGroup='',
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode='CJGLS',deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=23775584,vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items'])) for o in out])
