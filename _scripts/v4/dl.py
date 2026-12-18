import json,subprocess,os
U=json.load(open('/tmp/src/urls.json'))
for c,v in U.items():
    os.makedirs(f'/tmp/src/{c}',exist_ok=True)
    for i,u in enumerate(v['main']):
        subprocess.run(['curl','-sfL','-m','60','-o',f'/tmp/src/{c}/main{i}.jpg',u])
    for i,u in enumerate(v['det']):
        ext=u.rsplit('.',1)[1][:4]
        r=subprocess.run(['curl','-sfL','-m','60','-o',f'/tmp/src/{c}/d{i:02d}.{ext}',u])
        if r.returncode: print('FAIL',c,u)
