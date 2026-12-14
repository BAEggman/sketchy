#!/usr/bin/env python3
"""묶음 1 새 그림 다섯 과를 덱에 넣는다: 과 JSON(say → tts 독음) · 그림 webp.
쓰기: python3 build_lessons.py <sketchy 저장소> <그림 폴더(Y1/full.png …)>"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import lessons_a, lessons_b
from PIL import Image

REPO, IMG = Path(sys.argv[1]), Path(sys.argv[2])
L = {**lessons_a.L, **lessons_b.L}

MULTI = dict([p.split('=') for p in '''四肢皆稟氣於胃=사지개품기어위 不得獨主於時=부득독주어시 各十八日寄治=각십팔일기치 犯賊風虛邪者=범적풍허사자
陰陽應象大論=음양응상대론 上行極而下=상행극이하 下行極而上=하행극이상 六節藏象論=육절장상론 壯火之氣衰=장화지기쇠 太陰陽明論=태음양명론
少火之氣壯=소화지기장 淸陽出上竅=청양출상규 淸陽實四肢=청양실사지 淸陽發腠理=청양발주리 濁陰出下竅=탁음출하규 濁陰歸六腑=탁음귀육부
濁陰走五臟=탁음주오장 生氣通天論=생기통천론 耳目不聰明=이목불총명 金匱眞言論=금궤진언론 陰中之少陰=음중지소음 陰味出下竅=음미출하규
陽中之太陰=양중지태음 陽中之太陽=양중지태양 陽中之少陽=양중지소양 陽氣出上竅=양기출상규 䐜滿閉塞=진만폐색 上先受之=상선수지
上爲喘呼=상위천호 上逆而咳=상역이해 下先受之=하선수지 下虛上實=하허상실 不得至經=부득지경 九竅不利=구규불리 五藏生成=오장생성
倉廩之本=창름지본 傷於濕者=상어습자 傷於風者=상어풍자 冬生咳嗽=동생해수 壯火散氣=장화산기 壯火食氣=장화식기 夏生飧泄=하생손설
大骨氣勞=대골기로 少火生氣=소화생기 心氣喘滿=심기천만 必因於脾=필인어비 氣食少火=기식소화 涕泣俱出=체읍구출 筋脈沮弛=근맥저이
精神乃央=정신내앙 肝氣以津=간기이진 胃氣乃厚=위기내후 脾氣不濡=비기불유 脾氣乃絶=비기내절 腎氣不衡=신기불형 起居不時=기거불시
陰中之陽=음중지양 陽先受之=양선수지 食飮不節=식음부절 不時臥=불시와 乃得稟=내득품 味過於=미과어 心氣抑=심기억 新校正=신교정
氣之本=기지본 氣大衰=기대쇠 營之居=영지거 生之本=생지본 神之變=신지변 精之處=정지처 陰受之=음수지 陰病者=음병자 陰道實=음도실
陰道虛=음도허 陽受之=양수지 陽病者=양병자 陽道實=양도실 陽道虛=양도허 魂之居=혼지거 魄之處=백지처 三焦=삼초 上竅=상규 下竅=하규
不濡=불유 中央=중앙 五味=오미 五穀=오곡 五臟=오장 六腑=육부 前陰=전음 四肢=사지 壯火=장화 多食=다식 大腸=대장 大豆=대두 太陰=태음
太陽=태양 寄治=기치 小腸=소장 少火=소화 少陰=소음 少陽=소양 後陰=후음 水穀=수곡 洞泄=동설 津液=진액 淸陽=청양 濁陰=탁음 痿厥=위궐
短肌=단기 秔米=갱미 腠理=주리 腸澼=장벽 膀胱=방광 臟器=장기 自半=자반 至陰=지음 色黑=색흑 表裏=표리 賊風=적풍 起居=기거 身熱=신열
通天=통천 邪氣=사기 鍼經=침경 陰中=음중 陰氣=음기 陰痿=음위 陰陽=음양 陽中=양중 陽明=양명 陽氣=양기 靈樞=영추 飧泄=손설 體重=체중
黃黍=황서'''.split()])
SINGLE = dict([p.split('=') for p in '''六=육 半=반 厥=궐 土=토 寄=기 實=실 居=거 弛=이 彘=체 心=심 木=목 本=본 歸=귀 氣=기 水=수 津=진 濕=습 火=화
營=영 牛=우 犬=견 甘=감 生=생 痿=위 發=발 神=신 稷=직 稻=도 筋=근 節=절 粟=속 精=정 絶=절 經=경 羊=양 肝=간 肺=폐 胃=위 脈=맥 脾=비
腎=신 腑=부 臟=장 苦=고 處=처 變=변 豆=두 豬=저 賊=적 走=주 辛=신 酸=산 金=금 陰=음 陽=양 雞=계 風=풍 馬=마 魂=혼 魄=백 鹹=함 麥=맥
麻=마 黍=서'''.split()])
HAN = re.compile(r'[㐀-鿿豈-﫿]+')


def batchim(ch):
    c = ord(ch) - 0xAC00
    return 0 <= c <= 11171 and c % 28 != 0


def rieul(ch):
    c = ord(ch) - 0xAC00
    return 0 <= c <= 11171 and c % 28 == 8


def read(run):
    out, i = '', 0
    while i < len(run):
        for n in range(min(7, len(run) - i), 0, -1):
            w = run[i:i + n]
            if n > 1 and w in MULTI:
                out += MULTI[w]; i += n; break
            if n == 1:
                if w not in SINGLE:
                    raise KeyError(f'독음 모름: {w} ({run})')
                out += SINGLE[w]; i += 1
    return out


def to_tts(say, tag, problems):
    def sub(m):
        r = read(m.group())
        rest = say[m.end():m.end() + 2]
        b = batchim(r[-1])
        bad = None
        if b:
            if re.match(r'(다[.\s,]|가 |는 |를 |와 )', rest + ' '): bad = rest
            if rest.startswith('로') and not rieul(r[-1]): bad = rest
        else:
            if re.match(r'(은 |이 |을 |과 |으로)', rest + ' '): bad = rest
        if bad:
            problems.append(f'{tag}: 조사 어긋남 「{m.group()}({r}){rest}」')
        return r
    t = HAN.sub(sub, say)
    t = re.sub(r'[「」『』]', '', t).replace(' — ', ', ').replace(' · ', ', ')
    return t


problems = []
for lid, d in L.items():
    im = Image.open(IMG / d['src'] / 'full.png').convert('RGB')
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
        for k in ('gaeron', 'chonggang'):
            if s.get(k): st[k] = s[k]
        if HAN.search(st['tts']): problems.append(f'{tag}: tts 에 한자')
        bs = [] if s['box'] is None else ([s['box']] if isinstance(s['box'][0], int) else s['box'])
        for x, y, w, h in bs:
            if x < 0 or y < 0 or x + w > W or y + h > H: problems.append(f'{tag}: 상자 {[x, y, w, h]} 가 그림 밖')
        if not s.get('kind') and not bs: problems.append(f'{tag}: 상자 없음')
        if not s.get('kind') and len(s['fact']) > 60: problems.append(f'{tag}: 사실 {len(s["fact"])}자')
        sts.append(st)
    doc = {'id': lid, 'title': d['title'], 'place': d['place'], 'image': f'images/lessons/{lid}.webp', 'w': W, 'h': H, 'stations': sts}
    (REPO / 'src/lessons/l' / f'{lid}.json').write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(lid, W, H, len(sts), '정거장', out_img.stat().st_size // 1024, 'KB')
print('\n'.join(problems) if problems else '문제 없음')
