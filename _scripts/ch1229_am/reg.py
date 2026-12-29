# 쿠팡 등록 본문 만들기 → reg.json (vendorUserId는 등록할 때 채움)
import json,os,glob,sys
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
TEL='070-4571-8389'
def t(s): return s.split(',')
Z='쥐띠 소띠 호랑이띠 토끼띠 용띠 뱀띠 말띠 양띠 원숭이띠 닭띠 개띠 돼지띠'.split()
EP=23775584  # 우체국 도서산간비 상한이 400원이라 400/400 출고지 사용, 판매가 +500
# opts: (옵션명, 속성, 대표사진, 판매가[, 온채널 코드])
G={
'CH6001940':dict(name='오복재신 팔찌 경면주사 구슬 비휴 염주 8mm 10mm 새해 선물',gen='오복재신 팔찌',cat=71680,mk='럭스링크 협력업체',
 opts=[(f'{k}/{m}',{'색상':k,'주얼리 사이즈':m,'주얼리 소재':'구슬'},f'opt_{k}_{m}',p) for k,m,p in (('오복재신','8mm',7500),('오복재신','10mm',8200),('비휴오복재신','8mm',9000),('비휴오복재신','10mm',9700))],
 x=['x1','x2','x3'],txt='구성: 팔찌 1개(선택한 옵션) 구슬 크기: 8mm, 10mm 손둘레: 8mm 약 13~15cm, 10mm 최대 약 17cm 소재: 경면주사, 합성마노 제조국: 중국',
 tags=t('원석팔찌,단주,행운팔찌,재물팔찌,부모님선물,남자팔찌,여자팔찌,커플팔찌,불교팔찌,붉은팔찌,비즈팔찌,구슬팔찌,개업선물,신년선물,손목염주,스판팔찌,패션팔찌,동양풍소품,액막이소품,설날선물')),
'CH6027017':dict(name='12간지 띠별 조롱박 엽전 키링 앤틱 열쇠고리 가방 차키 새해 선물',gen='12간지 띠별 조롱박 엽전 키링',cat=64687,mk='럭스링크 협력업체',
 opts=[(z,{'색상':z,'수량':'1개'},f'opt_{z}',6700) for z in Z],
 x=['x1','x2','x3'],txt='구성: 키링 1개(선택한 띠) 크기: 띠 펜던트 3.8 x 2.5cm, 고리 3cm 무게: 약 31g 소재: 금속합금, PE 제조국: 중국',
 tags=t('12지신,띠키링,십이지신,호리병키링,행운키링,자동차키링,차량용소품,룸미러장식,가방고리,신년선물,부모님선물,개업선물,답례품,외국인선물,액막이소품,동전키링,금속키링,생일선물,가족선물,설날선물')),
'CH5655138':dict(name='조롱박 엽전 비휴 황동 키링 붉은 매듭 열쇠고리 가방 차키 장식',gen='조롱박 엽전 비휴 황동 키링',cat=64687,mk='럭스링크 협력업체',
 opts=[('단품',{'색상':'골드색','수량':'1개'},None,6400)],
 x=['x1','x2','x3','x4'],txt='구성: 키링 1개 크기: 전체 길이 약 9cm, 고리 약 3cm 소재: 황동 제조국: 중국',
 tags=t('호리병키링,행운키링,자동차키링,차량용소품,룸미러장식,가방고리,새차선물,신년선물,부모님선물,개업선물,집들이선물,답례품,외국인선물,액막이소품,동전키링,금속키링,노리개키링,앤틱소품,전통소품,설날선물')),
'CH6027015':dict(name='물고기 커플 팔찌 2개 세트 두줄 구슬 비즈 인조 흑요석 캐츠아이',gen='물고기 커플 팔찌 2개',cat=71680,unit=2,mk='럭스링크 협력업체',
 opts=[(k,{'색상':k,'주얼리 사이즈':'17~18cm','주얼리 소재':'구슬'},f'opt_{k}',int(os.environ.get('FISH',10000))) for k in ('블랙블랙','화이트화이트','화이트블랙')],
 x=['x1','x2','x3'],txt='구성: 팔찌 2개(선택한 조합) 둘레: 17~18cm 구슬: 0.5cm, 0.8cm 소재: 인조흑요석, 인조캐츠아이 제조국: 중국',
 tags=t('우정팔찌,연인팔찌,기념일선물,100일선물,여자친구선물,남자친구선물,친구선물,원석팔찌,행운팔찌,남자팔찌,여자팔찌,블랙팔찌,화이트팔찌,스판팔찌,손목염주,생일선물,레이어드팔찌,패션팔찌,신년선물,손목액세서리')),
'CH5814832':dict(name='경면주사 비휴 팔찌 쌍비휴 염주 6mm 8mm 10mm 여성 새해 선물',gen='경면주사 비휴 팔찌',cat=71680,mk='럭스링크 협력업체',
 opts=[(f'{k}/{m}',{'색상':k,'주얼리 사이즈':m,'주얼리 소재':'구슬'},f'opt_{k}_{m}',p) for k,m,p in (('비휴','6mm',8200),('비휴','8mm',9000),('비휴','10mm',9700),('쌍비휴','6mm',9700),('쌍비휴','8mm',10500),('쌍비휴','10mm',11200))],
 x=['x1','x2','x3'],txt='구성: 팔찌 1개(선택한 옵션) 구슬 크기: 6mm, 8mm, 10mm 손둘레: 최대 약 15cm 소재: 경면주사, 자금사, 나일론 스판줄 제조국: 중국',
 tags=t('원석팔찌,단주,행운팔찌,재물팔찌,부모님선물,여자팔찌,커플팔찌,불교팔찌,붉은팔찌,비즈팔찌,구슬팔찌,개업선물,신년선물,손목염주,스판팔찌,패션팔찌,동양풍소품,액막이소품,설날선물,자금사팔찌')),
'CH5747726':dict(name='주사석 평안고리 키링 복 구름 장식 끈 열쇠고리 가방 참 새해 선물',gen='주사석 평안고리 키링',cat=64687,mk='제이문',place=int(os.environ.get('CJ',0)),dc='CJGLS',
 opts=[('복키링',{'색상':'복','수량':'1개'},None,7000,'CH5747726'),('구름키링',{'색상':'구름','수량':'1개'},'opt_구름',7000,'CH5747725')],
 x=['x1','x2','x3','x4','x5'],txt='구성: 키링 1개(선택한 모양) 소재: 주사석 색상: 붉은색 제조국: 중국',
 tags=t('경면주사키링,행운키링,자동차키링,가방고리,가방장식,휴대폰줄,부모님선물,개업선물,답례품,외국인선물,액막이소품,매듭키링,전통소품,신년선물,집들이선물,친구선물,생일선물,붉은키링,원석키링,설날선물')),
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
         notices=[dict(noticeCategoryName='기타 재화',noticeCategoryDetailName=k,content=v) for k,v in (('품명 및 모델명',f"{g['gen']} / {sku}"),('인증/허가 사항','해당사항없음'),('제조국(원산지)','중국'),('제조자(수입자)',g['mk']),('소비자상담 관련 전화번호',TEL))],
         attributes=[dict(attributeTypeName=k,attributeValueName=v,**({'exposed':'NONE'} if k=='주얼리 소재' else {})) for k,v in at.items()]+([dict(attributeTypeName='패션 의류/잡화 색상계열',attributeValueName='',exposed='NONE')] if '패션의류/잡화 사이즈' in at else []),
         contents=cont,certifications=[dict(certificationType='NOT_REQUIRED',certificationCode='')],searchTags=g['tags']))
    out.append(dict(displayCategoryCode=g['cat'],sellerProductName=g['name'],vendorId='A01556552',saleStartedAt='2026-12-29T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=g['name'],brand='',generalProductName=g['gen'],productGroup='',
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode=g.get('dc','EPOST'),deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=g.get('place',EP),vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items'])) for o in out])
