# 쿠팡 등록 본문 만들기 → reg.json (vendorUserId는 등록할 때 채움). PLACE_CLIP=제주4000/도서산간8000 출고지 번호
import json,os
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json')); TEL='070-4571-8389'; t=lambda s:s.split(',')
CL=t('화이트,블랙,아이보리,연핑크,연그레이,스카이,딥그레이,네온,레드,퍼플,핫핑크,옐로우,오렌지,네이비')
G={
'DG54578161_5':dict(name='매듭없는 클립 신발끈 5켤레 100cm 운동화끈 끈 10개 클립 20개',gen='클립 신발끈 5켤레',cat=68030,price=6700,unit=5,mk='중국 OEM',place=int(os.environ.get('PLACE_CLIP',25895252)),
 opts=[(f'{c} 5켤레',{'색상':c,'패션의류/잡화 사이즈':'100cm','수량':'5개'},f'opt_{c}') for c in CL],
 more={'신발끈 종류':'운동화용','신발끈 고정방식':'클립/핀형','신발끈 형태':'평끈 (납작형)'},
 x=['x1','x2'],txt='구성: 같은 색 5켤레분(끈 10개, 클립 20개) 길이: 100cm 폭: 약 0.5cm 제조국: 중국',
 tags=t('안묶는신발끈,끈없는신발끈,스니커즈끈,신발끈고정,신발끈클립,평끈,탄성신발끈,신발끈교체,운동화꾸미기,신꾸,컬러신발끈,노타이슈레이스,신발끈세트,슈레이스,신발부자재,신발용품,학생운동화,러닝화끈,캔버스화끈,부모님운동화')),
'DG53971254_4':dict(name='신발 뒤꿈치 쿠션 패드 4켤레 8개 접착식 뒤축 보강 사이즈 조절',gen='신발 뒤꿈치 쿠션 패드 4켤레',cat=68183,price=5500,unit=4,mk='리버스드림',place=25865799,
 opts=[(f'{c} {z} 4켤레',{'패션의류/잡화 사이즈':z,'색상':c,'수량':'4개'},f'opt_{c}') for c in ('베이지','블랙') for z in ('5mm','10mm')],
 more={'사용대상 구분':'남녀공용'},
 x=['x1','x2','x3'],txt='구성: 뒤꿈치 패드 8개(4켤레분, 같은 색상과 두께) 크기: 11.5x8cm 두께: 5mm 또는 10mm 소재: 면 외 제조국: 중국',
 tags=t('뒷꿈치패드,힐패드,신발패드,구두패드,운동화패드,큰신발줄이기,헐렁한신발,신발수선,셀프수선,뒤축수선,신발안감수선,힐그립,신발스티커,구두용품,신발용품,하이힐패드,로퍼패드,신발쿠션,신발안쪽패드,새신발준비')),
}
out=[]
for c,g in G.items():
    p=P[c]; assert len(g['tags'])==20==len(set(g['tags'])) and all(len(x)<=20 for x in g['tags']) and len(g['name'])<=45,(c,len(g['tags']),len(g['name']))
    assert g['place'],c
    cont=[dict(contentsType='IMAGE_NO_SPACE',contentDetails=[dict(content=p[k],detailType='IMAGE')]) for k in sorted(p) if k[:2].isdigit()]
    cont.append(dict(contentsType='TEXT',contentDetails=[dict(content='상품 정보 '+g['txt'],detailType='TEXT')]))
    at0=[dict(attributeTypeName=k,attributeValueName=v,exposed='NONE') for k,v in g['more'].items()]+[dict(attributeTypeName='패션 의류/잡화 색상계열',attributeValueName='',exposed='NONE')]
    if c.startswith('DG5397'): at0=at0[:-1]
    items=[dict(itemName=n,originalPrice=g['price'],salePrice=g['price'],maximumBuyCount=999,maximumBuyForPerson=0,maximumBuyForPersonPeriod=1,outboundShippingTimeDay=2,unitCount=g['unit'],
      adultOnly='EVERYONE',taxType='TAX',parallelImported='NOT_PARALLEL_IMPORTED',overseasPurchased='NOT_OVERSEAS_PURCHASED',pccNeeded=False,externalVendorSku=c,emptyBarcode=True,emptyBarcodeReason='상품확인불가_바코드없음사유',barcode='',modelNo=c,offerCondition='NEW',offerDescription='',
      images=[dict(imageOrder=i,imageType='DETAIL' if i else 'REPRESENTATION',vendorPath=p[k+'.jpg']) for i,k in enumerate([op,'main']+g['x'])],
      notices=[dict(noticeCategoryName='기타 재화',noticeCategoryDetailName=k,content=v) for k,v in (('품명 및 모델명',f"{g['gen']} / {c}"),('인증/허가 사항','해당사항없음'),('제조국(원산지)','중국'),('제조자(수입자)',g['mk']),('소비자상담 관련 전화번호',TEL))],
      attributes=[dict(attributeTypeName=k,attributeValueName=v) for k,v in at.items()]+at0,
      contents=cont,certifications=[dict(certificationType='NOT_REQUIRED',certificationCode='')],searchTags=g['tags']) for n,at,op in g['opts']]
    out.append(dict(displayCategoryCode=g['cat'],sellerProductName=g['name'],vendorId='A01556552',saleStartedAt='2026-12-31T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=g['name'],brand='',generalProductName=g['gen'],productGroup='',
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode='CJGLS',deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=g['place'],vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items']),o['outboundShippingPlaceCode']) for o in out])
