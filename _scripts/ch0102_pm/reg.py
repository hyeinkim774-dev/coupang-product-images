# 쿠팡 등록 본문 → reg.json. 비어 있는 값: displayCategoryCode(추천 API), vendorUserId, outboundShippingPlaceCode(CJ 제주4000/도서7000, 새로 만들어야 함)
import json,os
H=os.path.dirname(os.path.abspath(__file__)); C='DG60862199'; p=json.load(open(H+'/paths.json'))[C]; TEL='070-4571-8389'; PR=6300
N='차량용 앞유리 성에방지 커버 자동차 눈덮개 겨울 서리 158x94cm'
T='성에커버,서리방지커버,앞유리커버,눈커버,유리덮개,윈드실드커버,앞창덮개,겨울차량용품,자동차용품,차량용품,성에제거,눈치우기,제설용품,폭설대비,한파대비,야외주차,출근준비,실버커버,초보운전자선물,방한커버'.split(',')
assert len(set(T))==20 and len(N)<=45
cont=[dict(contentsType='IMAGE_NO_SPACE',contentDetails=[dict(content=p[k],detailType='IMAGE')]) for k in sorted(p) if k[:2].isdigit()]
cont.append(dict(contentsType='TEXT',contentDetails=[dict(content='상품 정보 구성: 성에방지 커버 1개 크기: 가로 158cm 세로 94cm 재질: 알루미늄 필름, 면 고정: 양쪽 날개, 와이퍼 제조국: 중국',detailType='TEXT')]))
im=[p[k+'.jpg'] for k in ('main','x1','x2','x3','x4')]
it=dict(itemName='1개',originalPrice=PR,salePrice=PR,maximumBuyCount=50,maximumBuyForPerson=0,maximumBuyForPersonPeriod=1,outboundShippingTimeDay=2,unitCount=1,adultOnly='EVERYONE',taxType='TAX',parallelImported='NOT_PARALLEL_IMPORTED',overseasPurchased='NOT_OVERSEAS_PURCHASED',pccNeeded=False,externalVendorSku=C,emptyBarcode=True,emptyBarcodeReason='상품확인불가_바코드없음사유',barcode='',modelNo=C,offerCondition='NEW',offerDescription='',
 images=[dict(imageOrder=i,imageType='DETAIL' if i else 'REPRESENTATION',vendorPath=q) for i,q in enumerate(im)],
 notices=[dict(noticeCategoryName='기타 재화',noticeCategoryDetailName=k,content=v) for k,v in (('품명 및 모델명','차량용 성에방지 커버 '+C),('인증/허가 사항','해당사항 없음'),('제조국(원산지)','중국'),('제조자(수입자)','상세페이지 참조'),('소비자상담 관련 전화번호',TEL))],
 attributes=[dict(attributeTypeName='수량',attributeValueName='1개')],contents=cont,certifications=[dict(certificationType='NOT_REQUIRED',certificationCode='')],searchTags=T)
json.dump([dict(displayCategoryCode=0,sellerProductName=N,vendorId='A01556552',saleStartedAt='2027-01-01T00:00:00',saleEndedAt='2099-01-01T23:59:59',displayProductName=N,brand='',generalProductName='차량용 성에방지 커버',productGroup='',deliveryMethod='SEQUENCIAL',deliveryCompanyCode='CJGLS',deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,outboundShippingPlaceCode=0,vendorUserId='',requested=False,items=[it],requiredDocuments=[],extraInfoMessage='',manufacture='')],open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print(len(N),len(cont))
