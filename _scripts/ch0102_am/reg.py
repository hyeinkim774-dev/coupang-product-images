# 쿠팡 등록 본문 만들기 → reg.json (vendorUserId는 등록할 때 채움)
import json,os,glob,sys
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
TEL='070-4571-8389'
def t(s): return s.split(',')
# opts: (옵션명, 속성, 대표사진, 판매가[, 온채널 코드])
# 카테고리는 추천 API로 확인한 뒤 cat.json에 적음
CAT=json.load(open(H+'/cat.json')) if os.path.exists(H+'/cat.json') else dict(w=0,m=0,v=0,h=0)
G={
'DG14574576':dict(name='뽀글이 귀달이 군밤모자 겨울 방한 털모자 남녀공용 트루퍼햇',gen='뽀글이 귀달이 모자',cat=69854,mk='(주)몽돌',mat='폴리에스터',size='머리둘레 58cm, 전체 길이 35cm, 앞챙 높이 17cm',col='네이비, 카키, 베이지, 블랙',hat=1,
 opts=[(f'{c} FREE',{'색상':c,'패션의류/잡화 사이즈':'FREE'},f'opt_{c}',9500) for c in ('블랙','베이지','카키','네이비')],x=['x1','x2','x3'],
 txt='구성: 모자 1개(선택한 색상) 머리둘레: 58cm 전체 길이: 35cm 앞챙 높이: 17cm 소재: 폴리에스터 제조국: 중국',
 tags=t('귀도리모자,귀마개모자,트래퍼햇,에스키모모자,양털모자,스키장모자,눈썰매장모자,캠핑모자,낚시모자,등산모자,겨울모자,남자겨울모자,여자겨울모자,커플모자,보온모자,파일럿모자,출퇴근모자,산책모자,겨울선물,바람막이모자')),
'DG3201832':dict(name='여성 뽀글이 조끼 지퍼 단추 양털 베스트 겨울 방한 실내 사무실',gen='여성 뽀글이 양털 조끼',cat=69198,mk='(주)몽돌',mat='폴리에스터',size='지퍼형 L(55-66), XL(66-77), 단추형 FREE, 상세페이지 사이즈표 참조',col='베이지',nomain=1,
 opts=[('베이지 지퍼형 L',{'색상':'베이지(지퍼형)','패션의류/잡화 사이즈':'L'},'opt_지퍼',9100),('베이지 지퍼형 XL',{'색상':'베이지(지퍼형)','패션의류/잡화 사이즈':'XL'},'opt_지퍼',9100),('베이지 단추형 FREE',{'색상':'베이지(단추형)','패션의류/잡화 사이즈':'FREE'},'opt_단추',9100)],x=['x1','x2','x3'],
 txt='구성: 조끼 1벌(선택한 옵션) 색상: 베이지 지퍼형 L(55-66) 어깨 37cm 가슴단면 50cm 총장 63cm, 지퍼형 XL(66-77) 어깨 39cm 가슴단면 52cm 총장 66cm, 단추형 FREE 어깨 38cm 가슴단면 50cm 총장 62cm 소재: 폴리에스터 제조국: 중국',
 tags=t('후리스조끼,플리스조끼,털조끼,보아털조끼,집업조끼,니트조끼코디,레이어드조끼,이너조끼,근무복조끼,엄마조끼,할머니조끼,김장조끼,엄마선물,부모님선물,캠핑조끼,촌캉스룩,데일리조끼,홈웨어조끼,보온조끼,학생조끼')),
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
        im=[p[op+'.jpg' if op else 'main.jpg']]+([p['main.jpg']] if op and not g.get('nomain') else [])+[p[x+'.jpg'] for x in g['x']]
        items.append(dict(itemName=n,originalPrice=pr,salePrice=pr,maximumBuyCount=999,maximumBuyForPerson=0,maximumBuyForPersonPeriod=1,outboundShippingTimeDay=2,unitCount=un,
         adultOnly='EVERYONE',taxType='TAX',parallelImported='NOT_PARALLEL_IMPORTED',overseasPurchased='NOT_OVERSEAS_PURCHASED',pccNeeded=False,externalVendorSku=sku,emptyBarcode=True,emptyBarcodeReason='상품확인불가_바코드없음사유',barcode='',modelNo=sku,offerCondition='NEW',offerDescription='',
         images=[dict(imageOrder=i,imageType='DETAIL' if i else 'REPRESENTATION',vendorPath=q) for i,q in enumerate(im)],
         notices=[dict(noticeCategoryName='패션잡화(모자/벨트/액세서리 등)',noticeCategoryDetailName=k,content=v) for k,v in (('종류',g['gen']),('소재',g['mat']),('치수',g['size']),('제조자(수입자)',g['mk']),('제조국','중국'),('취급시 주의사항','단독 손세탁 권장'),('품질보증기준','관련 법 및 소비자분쟁해결기준에 따름'),('A/S 책임자와 전화번호',TEL))] if g.get('hat') else [dict(noticeCategoryName='의류',noticeCategoryDetailName=k,content=v) for k,v in (('제품 소재',g['mat']),('색상',g['col']),('치수',g['size']),('제조자(수입자)',g['mk']),('제조국','중국'),('세탁방법 및 취급시 주의사항','단독 손세탁 권장'),('제조연월','상품 라벨 참조'),('품질보증기준','관련 법 및 소비자분쟁해결기준에 따름'),('A/S 책임자와 전화번호',TEL))] if not g.get('shoe') else [dict(noticeCategoryName='구두/신발',noticeCategoryDetailName=k,content=v) for k,v in (('제품의 주소재(운동화인 경우에는 겉감,안감을 구분하여 표시)',g['mat']),('색상',g['col']),('치수',g['size']),('제조자(수입자)',g['mk']),('제조국','중국'),('취급시 주의사항','물에 젖지 않게 하고 오염은 마른 천으로 닦기'),('품질보증기준','관련 법 및 소비자분쟁해결기준에 따름'),('A/S 책임자와 전화번호',TEL))],
         attributes=[dict(attributeTypeName=k,attributeValueName=v,**({'exposed':'NONE'} if k=='주얼리 소재' else {})) for k,v in at.items()]+([dict(attributeTypeName='패션 의류/잡화 색상계열',attributeValueName='',exposed='NONE')] if '패션의류/잡화 사이즈' in at else []),
         contents=cont,certifications=[dict(certificationType='NOT_REQUIRED',certificationCode='')],searchTags=g['tags']))
    out.append(dict(displayCategoryCode=g['cat'],sellerProductName=g['name'],vendorId='A01556552',saleStartedAt='2027-01-01T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=g['name'],brand='',generalProductName=g['gen'],productGroup='',
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode='CJGLS',deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=23775584,vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items'])) for o in out])
