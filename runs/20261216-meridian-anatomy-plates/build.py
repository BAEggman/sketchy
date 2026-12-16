#!/usr/bin/env python3
"""경락 어려운 주제 · 자리 정확한 판 다섯을 덱에 넣는다: 과 JSON(say → tts 독음) · 그림 webp.
쓰기: python3 build.py <sketchy 저장소> <그림 폴더(chest.png …)>"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import lessons_k, story
from PIL import Image

REPO, IMG = Path(sys.argv[1]), Path(sys.argv[2])
L = lessons_k.L
R = dict(p.split('=') for p in '''會=회 四十五難=사십오난 小腸經=소장경 足竅陰=족규음 大腸經=대장경 陽陵泉=양릉천 三焦經=삼초경 膀胱經=방광경
目銳眥=목예자 八會穴=팔회혈 四十五=사십오 絲竹空=사죽공 背兪穴=배수혈 瞳子髎=동자료 心包經=심포경 目內眥=목내자 中衝=중충 少衝=소충
睛明=정명 心包=심포 流注=유주 承泣=승읍 任脈=임맥 章門=장문 商陽=상양 膻中=전중 厲兌=여태 氣會=기회 至陰=지음 陰經=음경 膀胱=방광
膈兪=격수 絶骨=절골 筋會=근회 關衝=관충 心經=심경 肺中=폐중 膽經=담경 血海=혈해 髓會=수회 脾經=비경 大敦=대돈 湧泉=용천 六腑=육부
心中=심중 血會=혈회 少商=소상 肺經=폐경 難經=난경 懸鍾=현종 迎香=영향 三焦=삼초 叢毛=총모 表裏=표리 大杼=대저 交接=교접 骨會=골회
陽經=양경 期門=기문 胃經=위경 腑會=부회 胸中=흉중 脈會=맥회 少澤=소택 大腸=대장 中脘=중완 大椎=대추 隱白=은백 中府=중부 小腸=소장
募穴=모혈 肝經=간경 天池=천지 臟會=장회 大包=대포 腎經=신경 極泉=극천 兪府=수부 太淵=태연 聽宮=청궁 髓=수 太=태 膈=격 肝=간 腎=신
兪=수 湧=용 臟=장 骨=골 筋=근 脈=맥 宮=궁 淵=연 杼=저 藏=장 鍾=종 胃=위 聽=청 泉=천 絲=사 竹=죽 脾=비 肺=폐 竅=규 空=공 心=심 懸=현
經=경 難=난 腑=부 血=혈 膽=담 氣=기'''.split())
HAN = re.compile(r'[㐀-鿿豈-﫿]+')


def batchim(ch):
    c = ord(ch) - 0xAC00
    return 0 <= c <= 11171 and c % 28 != 0


def rieul(ch):
    c = ord(ch) - 0xAC00
    return 0 <= c <= 11171 and c % 28 == 8


def to_tts(say, tag, problems):
    def sub(m):
        w = m.group()
        if w not in R:
            raise KeyError(f'독음 모름: {w}')
        r = R[w]
        rest = say[m.end():m.end() + 2]
        b = batchim(r[-1]); bad = None
        if b:
            if re.match(r'(다[.\s,]|가 |는 |를 |와 |로 )', rest + ' ') and not (rest.startswith('로') and rieul(r[-1])): bad = rest
        else:
            if re.match(r'(은 |이 |을 |과 |으로)', rest + ' '): bad = rest
        if bad: problems.append(f'{tag}: 조사 어긋남 「{w}({r}){rest}」')
        return r
    t = HAN.sub(sub, say)
    t = re.sub(r'[「」『』]', '', t).replace(' — ', ', ').replace(' · ', ', ')
    return t


problems = []
for lid, d in L.items():
    im = Image.open(IMG / f"{d['src']}.png").convert('RGB')
    W, H = im.size
    out_img = REPO / 'images/lessons' / f'{lid}.webp'
    im.save(out_img, 'WEBP', quality=84, method=6)
    sts = []
    for n, s in enumerate(d['stations']):
        tag = f'{lid}#{n}'
        st = {'n': n}
        if s.get('kind'): st['kind'] = s['kind']
        st.update(obj=s['obj'], fact=s['fact'], hook=s['hook'], say=s['say'])
        st['tts'] = to_tts(s['say'], tag, problems)
        st['box'] = s['box']
        st['src'] = []
        if s.get('gaeron'): st['gaeron'] = s['gaeron']
        if HAN.search(st['tts']): problems.append(f'{tag}: tts 에 한자')
        if s['box']:
            x, y, w, h = s['box']
            if x < 0 or y < 0 or x + w > W or y + h > H: problems.append(f'{tag}: 상자 밖')
        elif not s.get('kind'): problems.append(f'{tag}: 상자 없음')
        if not s.get('kind') and len(s['fact']) > 60: problems.append(f'{tag}: 사실 {len(s["fact"])}자')
        sts.append(st)
    doc = {'id': lid, 'title': d['title'], 'place': d['place'], 'image': f'images/lessons/{lid}.webp', 'w': W, 'h': H, 'stations': sts}
    (REPO / 'src/lessons/l' / f'{lid}.json').write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(lid, W, H, len(sts), '정거장', out_img.stat().st_size // 1024, 'KB')
print('\n'.join(problems) if problems else '문제 없음')
