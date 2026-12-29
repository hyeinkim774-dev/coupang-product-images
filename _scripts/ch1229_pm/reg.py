# 쿠팡 등록 본문 만들기 → reg.json (vendorUserId는 등록할 때 채움)
import json,os,glob,sys
H=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(H+'/paths.json'))
TEL='070-4571-8389'
def t(s): return s.split(',')
# opts: (옵션명, 속성, 대표사진, 판매가[, 온채널 코드])
G={
'CH6059436':dict(name='도톰한 골지 니트 비니 남녀공용 겨울 방한모자 무지 숏비니',gen='골지 니트 비니',cat=69846,mk='중국 OEM',
 opts=[(f'{c} 1개',{'색상':c,'패션의류/잡화 사이즈':'FREE'},f'opt_{c}',7200) for c in ('블랙','네이비','그레이')],
 x=['x1','x2','x3','x4'],txt='구성: 비니 1개(선택한 색상) 사이즈: FREE, 남녀공용 크기: 폭 약 20cm, 높이 약 22.5cm 소재: 폴리에스터 제조국: 중국',
 tags=t('털모자,니트모자,남자비니,여자비니,와치캡,기본비니,커플모자,겨울모자,등산모자,스키장모자,낚시모자,출퇴근모자,보온모자,골지모자,검정비니,회색비니,겨울선물,러닝모자,캠핑모자,방한용품')),
'CH6059402':dict(name='여성 뽀글이 조끼 브이넥 양털 베스트 빅사이즈 겨울 방한 엄마옷',gen='여성 뽀글이 조끼',cat=69198,mk='중국 OEM',
 opts=[(f'{c} {z}({k})',{'색상':c,'패션의류/잡화 사이즈':f'{z}({k})'},f'opt_{c}',13000) for c in ('와인레드','다크브라운','아이보리') for z,k in (('3XL',100),('4XL',105),('5XL',110))],
 x=['x1','x2','x3','x4'],txt='구성: 조끼 1벌(선택한 옵션) 사이즈: 3XL(100) 가슴둘레 108cm 총장 64cm, 4XL(105) 가슴둘레 112cm 총장 66cm, 5XL(110) 가슴둘레 116cm 총장 68cm 소재: 폴리에스터 제조국: 중국',
 tags=t('털조끼,플리스조끼,후리스조끼,보아털조끼,중년여성조끼,할머니조끼,어머니선물,김장조끼,실내조끼,사무실조끼,큰사이즈조끼,단추조끼,방한조끼,겨울조끼,집업무복,홈웨어조끼,레이어드조끼,주머니조끼,부모님선물,설날선물')),
'CH6059448':dict(name='고양이 강아지 마우스 손목 받침대 말랑한 키보드 팜레스트 사무용',gen='동물 손목 받침대',cat=63018,mk='중국 OEM',
 opts=[(f'{c} 1개',{'색상':c,'수량':'1개'},f'opt_{c}',7800) for c in ('고양이','강아지')],
 x=['x1','x2','x3'],txt='구성: 손목 받침대 1개(선택한 모양) 크기: 약 125mm x 60mm 소재: PU 제조국: 중국',
 tags=t('손목쿠션,마우스받침대,손목패드,키보드받침대,책상소품,사무실소품,데스크테리어,귀여운사무용품,직장인선물,동료선물,친구선물,시바견소품,고양이소품,재택근무용품,컴퓨터용품,말랑이쿠션,노트북소품,생일선물,신년선물,회사선물')),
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
     deliveryMethod='SEQUENCIAL',deliveryCompanyCode='CJGLS',deliveryChargeType='FREE',deliveryCharge=0,freeShipOverAmount=0,deliveryChargeOnReturn=3000,remoteAreaDeliverable='Y',unionDeliveryType='NOT_UNION_DELIVERY',
     returnCenterCode='1002801966',returnChargeName='하음 반품지',companyContactNumber=TEL,returnZipCode='06218',returnAddress='서울특별시 강남구 선릉로69길 5-8',returnAddressDetail='빛탑 1층',returnCharge=3000,
     outboundShippingPlaceCode=25875608,vendorUserId='',requested=False,items=items,requiredDocuments=[],extraInfoMessage='',manufacture=g['mk']))
json.dump(out,open(H+'/reg.json','w'),ensure_ascii=False,indent=1); print([(o['sellerProductName'],len(o['sellerProductName']),len(o['items'])) for o in out])
