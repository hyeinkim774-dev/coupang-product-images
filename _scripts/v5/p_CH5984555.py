import sys; sys.path.insert(0,'/tmp/v5a'); from v5a import *; import v5a,v5
c='CH5984555'; v5a.G.pop(c,None); S=Src(c); f=lambda a,b,x0=0,x1=860:('f',x0,a,x1,b)
v5a.GL[c]=[('구성','6.5m × 2롤'),('폭','25mm'),('소재','PTM / 양면테이프'),('제조국','대한민국')]
def howto(items):
    out=[head('HOW TO',f'간단 부착 {len(items)}단계','',GRAY)]
    for k,t in enumerate(items):
        im,d=canvas(130,GRAY); d.rounded_rectangle([40,0,W-40,112],24,fill=WHITE)
        d.rounded_rectangle([66,34,196,78],22,fill=ACC); ct(d,41,f'STEP {k+1}',F('Bold',24),WHITE,66,130)
        d.text((222,36),t,font=F('SemiBold',30),fill=INK); out.append(im)
    out.append(gap(50,GRAY)); return stack(out,GRAY)
secs=[
 hero(S,'WINTER DRAFT STOPPER','문틈 찬바람,\n투명 5중날로\n겹겹이 막아요','5겹 날개가 문 아래 틈을 여러 번 막아 주는 투명 문풍지. 6.5m x 2롤 구성이에요.',('m0',0,0.035,1,0.83)),
 checkpoint([('5중 날개','틈새를 겹겹이 차단'),('투명 소재','문 디자인 그대로'),('국내 제조','6.5m x 2롤')]),
 recommend(['문 아래로 찬바람이 솔솔 드는 집','난방비가 걱정되는 겨울','눈에 띄지 않는 문풍지를 찾는 분']),
 point(S,'POINT 1','다섯 겹 날개가 틈을 막아요','부드러운 날개 5겹이 바닥에 닿으며 문 아래 틈을 겹겹이 메워요.',[[(f(800,1285),None)]]),
 point(S,'POINT 2','투명해서 티 나지 않아요','어떤 색 문에 붙여도 눈에 띄지 않아 인테리어를 해치지 않아요.',[[(f(282,780,24,834),None)]],bg=GRAY),
 point(S,'DETAIL','가까이 본 디테일','',[[(f(1435,1705,24,284),None),(f(1435,1705,299,559),None),(f(1435,1705,574,834),None)]]),
 point(S,'POINT 3','한 롤로 방문 여러 개','넉넉한 6.5m 길이라 집 안 여러 곳에 나눠 붙일 수 있어요.',[[(f(1981,2297,410,805),None)]],bg=GRAY),
 howto(['붙일 곳의 먼지와 물기를 닦아 주세요','필요한 길이만큼 가위로 잘라요','이형지를 조금씩 떼며 눌러 붙여요','마른 걸레로 한 번 더 꾹 눌러 고정']),
 spec([('상품명','5중날 투명 문풍지'),('구성','문풍지 6.5m x 2롤'),('규격','폭 25mm x 길이 6.5m'),('소재','PTM / 양면테이프'),('용도','창호·문 틈막이용'),('제조국','대한민국')],note='※ 붙이는 면의 상태에 따라 접착력이 달라질 수 있어요.'),
 notice(['기온이 낮으면 접착력이 약해질 수 있으니 실내 온도에서 붙여 주세요.','한 번 붙였다 떼면 접착력이 떨어져요. 위치를 먼저 확인해 주세요.','문 아래 틈이 너무 좁으면 문이 뻑뻑하게 닫힐 수 있어요.']),
]
print(save(c,secs))
