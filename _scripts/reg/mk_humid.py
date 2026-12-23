import hashlib,json,glob
def p(f):
    h=hashlib.sha256(open(f,'rb').read()).hexdigest(); return f'vendor_inventory/{h[:4]}/{h[4:]}.jpg'
N='가정용 전기제품(냉장고/세탁기/식기세척기/전자레인지 등)'
K=['품명 및 모델명','KC 인증정보','정격전압, 소비전력','에너지소비효율등급','출시년월','제조자(수입자)','제조국','크기,용량,형태','추가설치비용','품질보증기준','A/S 책임자와 전화번호']
Q='제품 이상 시 공정거래위원회 고시 소비자분쟁해결기준에 의거 보상합니다.'
TC=['겨울가전','계절가전','데스크소품','사무실소품','원룸가전','자취방꾸미기','집들이선물','생일선물','침실조명','협탁소품','동료선물','책상꾸미기','선없는가전','C타입충전','저소음가전']
P={
'DG70756990':dict(name='컴우드 비치 듀얼 무선 가습기 480ml 미니 탁상용 차량용 CWH-W2000',brand='컴우드',man='컴우드',price=21900,model='CWH-W2000',kc='R-R-YHY-CAPSULE',imgs=[],
 n=['VICI(비치) 듀얼무선가습기 / CWH-W2000','적합등록 R-R-YHY-CAPSULE, 안전인증 YU10903-18001A','5V, 1A','해당없음','상세페이지 참조 (KC 적합등록 2021년 9월)','컴우드(COMWOOD)','중국','80 x 80 x 150mm, 480ml, 108g, 탁상형','없음',Q,None],
 a={'용량':'480ml'},tags=TC+['화이트소품','차안소품','캠핑소품','취침등','두개분무구'],
 t='상품 정보: 컴우드 비치 듀얼 무선 가습기 CWH-W2000 / 용량 480ml / 크기 80 x 80 x 150mm / 무게 108g / 정격 5V 1A / 배터리 3.7V 2000mAh / 재질 ABS / 색상 화이트 / KC R-R-YHY-CAPSULE / 제조국 중국'),
'CH4816192':dict(name='지니큐 듀얼 무선 미니 가습기 300ml 탁상용 사무실 LED 무드등 ZQ-HM300D',brand='지니큐',man='(주)서진네트웍스',price=22900,model='ZQ-HM300D',kc='R-R-Sjn-UPE073',imgs=['main2','main3','main4'],
 n=['무선 듀얼 미니 가습기 / ZQ-HM300D','적합성평가 R-R-Sjn-UPE073, 전기안전인증 XU101423-18002B','DC 5V 1A, 최대 3W~5W','해당없음','2023년 8월','(주)서진네트웍스','중국','77 x 171mm, 300ml, 210g, 탁상형','없음','1년','(주)서진네트웍스 1588-2713'],
 a={'용량':'300ml','가습기 방식':'초음파','가전제품 자동전원차단 기능':'자동 전원 끄기 사용 가능 (Auto Power Off Available)','분무량조절':'조절 가능'},tags=TC+['화이트소품','차안소품','은은한조명','밝기조절조명','초음파분무'],
 t='상품 정보: 지니큐 듀얼 무선 가습기 ZQ-HM300D / 용량 300ml / 크기 77 x 171mm / 무게 210g / 정격 DC 5V 1A / 배터리 1200mAh / 재질 ABS, PC / KC R-R-Sjn-UPE073 / 구성 본체, 필터, C타입 충전 케이블, 설명서 / 제조국 중국'),
'OCWAA74B5':dict(name='루아즈 휴대용 무선 듀얼 가습기 400ml USB 미니 탁상용 차량용 LED 무드등',brand='루아즈',man='루아즈',price=28900,model='OCWAA74B5',kc='R-R-DLn-DUAL048',imgs=['main2'],
 n=['휴대용 USB 미니 무선 듀얼 가습기 (화이트)','적합등록 R-R-DLn-DUAL048, 배터리 XU101648-18001A','5V 1A, 2.5W','해당없음','상세페이지 참조 (KC 적합등록 2022년 5월)','루아즈','중국','약 70 x 70 x 150mm, 400ml, 약 225g, 탁상형','없음',Q,None],
 a={'용량':'400ml','가전제품 자동전원차단 기능':'자동 전원 끄기 사용 가능 (Auto Power Off Available)','출력/소비전력':'2.5W'},tags=TC+['화이트소품','차안소품','은은한조명','캠핑소품','자동꺼짐'],
 t='상품 정보: 루아즈 휴대용 USB 미니 무선 듀얼 가습기 / 색상 화이트 / 용량 400ml / 크기 약 70 x 70 x 150mm / 무게 약 225g / 정격 5V 1A / 배터리 1200mAh / 재질 ABS, PC, PP / KC R-R-DLn-DUAL048 / 구성 본체, C타입 케이블, 설명서 / 제조국 중국')}
C={'분무구':'2개','가습기 미스트 유형':'듀얼 미스트','USB전원 기능':'USB전원 있음','작동방식':'버튼식','가습기 조명 여부':'무드등','가전 색상계열':'화이트'}
o={}
for c,x in P.items():
    d=f'v6_tiles/{c}/'
    im=[dict(imageOrder=0,imageType='REPRESENTATION',vendorPath=p(d+'main.jpg'))]+[dict(imageOrder=i+1,imageType='DETAIL',vendorPath=p(d+m+'.jpg')) for i,m in enumerate(x['imgs'])]
    ct=[dict(contentsType='IMAGE_NO_SPACE',contentDetails=[dict(content=p(f),detailType='IMAGE')]) for f in sorted(glob.glob(d+'[0-9][0-9].jpg'))]+[dict(contentsType='TEXT',contentDetails=[dict(content='<p>'+x['t']+'</p>',detailType='TEXT')])]
    at=[dict(attributeTypeName=k,attributeValueName=v) for k,v in ({'모델명/품번':x['model'],'색상':'화이트'}|C|x['a']).items()]
    assert len(set(x['tags']))==20
    o[c]=dict(name=x['name'],brand=x['brand'],man=x['man'],item=dict(itemName='화이트 '+x['model'] if c[0]!='O' else '화이트',originalPrice=x['price'],salePrice=x['price'],externalVendorSku=c,modelNo=x['model'],images=im,contents=ct,attributes=at,searchTags=x['tags'],
      certifications=[dict(certificationType='COMMUNICATION_EQUIPMENT',certificationCode=x['kc'])],
      notices=[dict(noticeCategoryName=N,noticeCategoryDetailName=k,content=v) for k,v in zip(K,x['n'])]))
    print(c,len(x['name']),len(ct))
json.dump(o,open('_scripts/reg/humid.json','w'),ensure_ascii=False,indent=0)
