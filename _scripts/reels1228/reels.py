"""공급사 사진으로 세로 광고 영상(1080x1920, 30fps, 무음)을 만든다.
사용: python3 reels.py <사진폴더> <폰트폴더> <출력폴더> [이름 ...] [--still]
사진폴더 = 브랜치 claude/project-thread-0nvm15 의 focus5_2026-12-28
폰트 = google/fonts 의 BlackHanSans, Jua, GowunBatang-Bold (모두 OFL)"""
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30

# 장면: d=초, i=사진, a/b=카메라 시작/끝 (가운데x, 가운데y, 보이는 폭; 원본 1000px 기준), t=[(글, 색)], bg=배경, ring=동그라미(사진 좌표, 반지름)
R = {
 'shiba': dict(dir='CH5915854', font='BlackHanSans-Regular.ttf', size=132, top=600, bot=1920, bg='#FFC42E', ink='#2B1608', hi='#C8300F', s=[
  dict(d=2.4, i='d2', a=(500,500,800), b=(505,420,640), t=[('이 중 하나는','ink'),('계란이 아니에요','hi')]),
  dict(d=2.0, i='d2', a=(505,420,640), b=(508,330,470), t=[('찾으셨나요?','ink')], ring=(508,197,98), cont=True),
  dict(d=2.2, i='d3', a=(600,500,800), b=(680,470,640), t=[('계란인 척하던','ink'),('시바견입니다','hi')]),
  dict(d=2.2, i='d4', a=(500,500,1000), b=(500,500,960), t=[('한 손에 쏙','ink'),('약 6 × 4cm','hi')], bg='#EAE1D8', top=700, bot=1780),
  dict(d=2.0, i='d1', a=(500,500,810), b=(510,520,780), t=[('말랑이? 딱딱이?','ink'),('둘 중에 골라요','hi')]),
  dict(d=2.6, i='main', a=(560,520,780), b=(560,540,680), t=[('시바견 계란','ink')], cta=True)]),
 'sheep': dict(dir='CH6016349', font='Jua-Regular.ttf', size=128, top=600, bot=1840, bg='#CFE9F7', ink='#23405C', hi='#D6457A', s=[
  dict(d=2.2, i='main_white', a=(500,500,860), b=(500,480,770), t=[('2027년은','ink'),('양의 해','hi')], bg='#FFE9D2'),
  dict(d=1.3, i='main_pink', a=(500,500,860), b=(500,490,820), t=[('핑크 양','ink')], bg='#FFD9E6'),
  dict(d=1.3, i='main_blue', a=(500,500,860), b=(500,490,820), t=[('블루 양','ink')]),
  dict(d=2.2, i='main_pink', a=(560,720,520), b=(730,830,380), t=[('발바닥에는','ink'),('네잎클로버 자수','hi')], bg='#FFD9E6'),
  dict(d=2.2, i='life', a=(500,500,1000), b=(500,500,940), t=[('가방에도 열쇠에도','ink'),('달아 주세요','hi')], bg='#F6EDF7', top=640, bot=1720),
  dict(d=2.6, i='main_white', a=(500,500,800), b=(500,480,860), t=[('양띠 해 양 키링','ink')], cta=True, bg='#FFE9D2')]),
 'lantern': dict(dir='CH5989344', font='GowunBatang-Bold.ttf', size=116, top=600, bot=1920, bg='#17120F', ink='#F6EBD6', hi='#FF6B4A', s=[
  dict(d=2.4, i='d1', a=(470,500,810), b=(430,480,640), t=[('가게 분위기,','ink'),('등 하나로','hi')]),
  dict(d=2.4, i='d3', a=(560,500,810), b=(420,410,600), t=[('선반 밑에 걸면','ink'),('여기가 이자카야','hi')]),
  dict(d=2.2, i='d4', a=(500,500,810), b=(500,480,700), t=[('접힌 등을','ink'),('펼쳐서 걸어요','hi')]),
  dict(d=2.2, i='size', a=(540,500,810), b=(540,500,780), t=[('지름 약 20cm','ink'),('높이 약 35cm','hi')]),
  dict(d=2.8, i='d2', a=(570,500,810), b=(570,480,700), t=[('이자카야 홍등','ink')], cta=True, note='장식용이에요. 조명은 들어 있지 않아요.')]),
}
ease = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 4

def text_img(s, font, col):
    x0, y0, x1, y1 = font.getbbox(s)
    im = Image.new('RGBA', (x1 - x0 + 8, y1 - y0 + 8))
    ImageDraw.Draw(im).text((4 - x0, 4 - y0), s, font=font, fill=col)
    return im

def build(name, src, fonts, out, still):
    r = R[name]; imgs = {}
    F = lambda z, f=r['font']: ImageFont.truetype(f'{fonts}/{f}', z)
    for s in r['s']:
        imgs.setdefault(s['i'], Image.open(f"{src}/{r['dir']}/{s['i']}.jpg").convert('RGB'))
        s['lines'] = [text_img(t, F(r['size']), r[c]) for t, c in s['t']]
        assert all(l.width <= 960 for l in s['lines']), (name, s['t'])
        s['small'] = []
        if s.get('cta'):
            s['small'].append(text_img('프로필 링크에서 보기', F(68), r['hi']))
            if s.get('note'): s['small'].append(text_img(s['note'], F(44), r['ink']))

    def photo(s, k):
        top, bot = s.get('top', r['top']), s.get('bot', r['bot'])
        cx, cy, w = (a + (b - a) * k for a, b in zip(s['a'], s['b']))
        z = w / W; h = (bot - top) * z
        assert h <= 1000.5, (name, s['i'], h)
        x = min(max(cx - w / 2, 0), 1000 - w); y = min(max(cy - h / 2, 0), 1000 - h)
        im = imgs[s['i']].transform((W, bot - top), Image.AFFINE, (z, 0, x, 0, z, y), Image.BICUBIC)
        return im, top, x, y, z

    def scene(n, t):
        s = r['s'][n]; f = Image.new('RGB', (W, H), s.get('bg', r['bg']))
        im, top, x, y, z = photo(s, t / s['d'])
        if s.get('ring'):
            gx, gy, gr = s['ring']; g = ease((t - .25) / .35)
            if g > 0:
                big = Image.new('L', (W, im.height)); q = gr / z * (1.5 - .5 * g)
                px, py = (gx - x) / z, (gy - y) / z
                ImageDraw.Draw(big).ellipse((px - q, py - q, px + q, py + q), outline=int(255 * g), width=16)
                im.paste(Image.new('RGB', im.size, r['hi']), mask=big)
        f.paste(im, (0, top))
        items = [(l, r['size'] * 1.22) for l in s['lines']] + [(l, 92) for l in s['small']]
        yy = 230 if len(items) > 1 else 330
        for k, (l, adv) in enumerate(items):
            g = 1 if n == 0 else ease((t - .08 - .1 * k) / .4)   # 첫 화면은 표지로 쓰이므로 처음부터 글이 보이게
            vis = int(l.height * g)
            if vis > 0:
                c = l.crop((0, 0, l.width, vis)); f.paste(c, ((W - l.width) // 2, int(yy + l.height - vis)), c)
            yy += adv
        return f

    starts = [sum(s['d'] for s in r['s'][:n]) for n in range(len(r['s']))]
    total = starts[-1] + r['s'][-1]['d']
    def frame(t):
        n = max(k for k, a in enumerate(starts) if a <= t + 1e-6); lt = t - starts[n]
        cur = scene(n, lt); T = .3
        if n and lt < T and not r['s'][n].get('cont'):
            prev = scene(n - 1, r['s'][n - 1]['d']); g = ease(lt / T)
            prev.paste(cur, (0, int(H * (1 - g)))); return prev
        return cur
    if still:
        ts = [a + s['d'] * .6 for a, s in zip(starts, r['s'])] + [0, starts[2] + .06]
        sh = Image.new('RGB', (len(ts) * 370, 640), 'white')
        for k, t in enumerate(ts): sh.paste(frame(t).resize((360, 640)), (k * 370, 0))
        sh.save(f'{out}/{name}_still.jpg', quality=88); return
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{out}/{name}.mp4'], stdin=subprocess.PIPE)
    for k in range(round(total * FPS)): p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    print(name, total)

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--still']
    for n in a[3:] or R: build(n, *a[:3], '--still' in sys.argv)
