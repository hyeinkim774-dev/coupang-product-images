# 공급사 상세에서 배송 안내, 타사 로고, 질병·스트레스 문구만 잘라 내고 이어 붙임 → /tmp/src/<코드>.png, <코드>_main
from PIL import Image
import shutil,os
os.makedirs('/tmp/src',exist_ok=True)
# 코드: (상세 파일 번호들, 잘라낼 구간[(파일,y0,y1)])
C={'CH6001940':(['04'],[('04',13760,99999)]),
'CH6027017':(['04'],[('04',11900,99999)]),
'CH5655138':(['04'],[('04',3036,3228),('04',5004,5834),('04',9350,99999)]),
'CH6027015':(['04'],[('04',1778,1868),('04',7725,99999)]),
'CH5747726':(['03'],[]),
'CH5814832':(['04'],[('04',1462,1755),('04',11420,99999)])}
for c,(fs,cut) in C.items():
    ps=[]
    for f in fs:
        i=Image.open(f'/tmp/img/{c}/{f}').convert('RGB'); y=0
        for _,a,b in [x for x in cut if x[0]==f]+[(f,i.height,i.height)]:
            if a>y: ps.append(i.crop((0,y,i.width,min(a,i.height))))
            y=b
    W=Image.new('RGB',(ps[0].width,sum(p.height for p in ps)),'white'); y=0
    for p in ps: W.paste(p,(0,y)); y+=p.height
    W.save(f'/tmp/src/{c}.png'); shutil.copy(f'/tmp/img/{c}/00',f'/tmp/src/{c}_main'); print(c,W.size)
