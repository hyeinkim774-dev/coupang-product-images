# 쿠팡 등록 본문 만들기 → reg.json (vendorUserId는 등록할 때 채움)
import json,os,glob,sys
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
TEL='070-4571-8389'
def t(s): return s.split(',')
# opts: (옵션명, 속성, 대표사진, 판매가[, 온채널 코드])
G={
'OCWFGJOLG':dict(name='PU 가죽 데스크매트 생활방수 키보드 마우스 장패드 80x40 사무용',gen='PU 가죽 데스크매트',cat=63017,mk='중국 OEM',
 opts=[(f'{c} 1개',{'색상':c,'수량':'1개'},f'opt_{c}',9000) for c in ('블랙','라이트 그레이','스카이블루','핑크','퍼플','올리브그린')],
 x=['x1','x2','x3','x4','x5','x6'],txt='구성: 데스크매트 1장(선택한 색상) 크기: 약 80 x 40cm 무게: 약 194g 소재: PU(겉면), 스웨이드(밑면) 제조국: 중국',
 tags=t('책상매트,책상패드,대형마우스패드,와이드마우스패드,긴마우스패드,롱패드,데스크패드,책상깔개,데스크테리어,사무실소품,재택근무용품,컴퓨터용품,노트북패드,책상보호매트,공부방책상,직장인선물,신학기준비물,무지마우스패드,게이밍패드,사무실책상')),
}
out=[]
for c,g in G.items():
    if c not in sys.argv[1:]: continue
    p=P[c]; b=c; assert len(g['tags'])==20==len(set(g['tags'])),(c,len(g['tags']))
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
    out.append(dict(displayCategoryCode=g['cat'],sellerProductName=g['name'],vendorId='A01556552',saleStartedAt='2026-12-30T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=g['name'],brand='',generalProductName=g['gen'],productGroup='',
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode='HANJIN',deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=25893125,vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
CF={'블랙':'블랙계열','라이트 그레이':'그레이계열','스카이블루':'블루계열','핑크':'핑크계열','퍼플':'바이올렛/보라계열','올리브그린':'그린계열'}
for o in out:
    for i in o['items']:
        c0=i['attributes'][0]['attributeValueName']
        i['attributes']+=[dict(attributeTypeName=k,attributeValueName=v,exposed='NONE') for k,v in (('마우스패드 종류','게이밍용(장패드)'),('색상계열',CF[c0]),('특별한 기능','미끄럼 방지 바닥'),('품목 모양','확장(긴 직사각형)'),('상품 재질','인조 가죽'),('사이즈','80x40cm'))]
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items'])) for o in out])
