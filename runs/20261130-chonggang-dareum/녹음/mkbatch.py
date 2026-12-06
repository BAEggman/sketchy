# 사용: python3 mkbatch.py B01 → B01.prompt.txt · B01.map.json (여러 과의 다시 녹음 정거장을 한 프롬프트로)
import json,sys
from pathlib import Path
D=Path(__file__).parent; b=sys.argv[1]
lids=json.loads((D/'batches.json').read_text())[b]
rr=json.loads(Path('runs/20261130-chonggang-dareum/rerecord.json').read_text())['stations']
notes={}
for k in 'ABC': notes.update(json.load(open(f'runs/20261122-narr-audit/reading_notes_{k}.json')))
body=[];nl=[];mp=[]
for lid in lids:
    sel={x['정거장'] for x in rr if x['과']==lid}
    L=json.load(open(f'src/lessons/l/{lid}.json'))
    for i,s in enumerate(L['stations']):
        if s['n'] not in sel: continue
        k=len(body)+1
        for x in notes.get(f'{lid}#{i}',[]): nl.append(f'[{k}번] {x}')
        body.append(f'[{k}번]\n{s["tts"]}'); mp.append([lid,s['n']])
N=len(body)
p=("여기서 gemini TTS 를 사용해 아래 대본 %d개를 읽어 줄 수는 없니? 읽기 전에 먼저 대본을 감수해 줘: 한국어 화자가 소리 내어 읽을 때 잘못 읽히거나 다른 말로 들릴 곳(인명·책 이름·약 이름·한자 훈음, 숫자, 연음)을 찾아서 어떻게 읽을지 정해. 단어·순서·내용은 바꾸지 말고 읽는 방법만 정해. 그다음 반드시 Gemini TTS의 Kore 목소리(여성) 한 명으로만, 차분하고 또렷한 한국어 강의체로 녹음하고(다른 목소리로 바꾸지 마), 만든 음성을 다시 재생해서 발음을 확인한 뒤 틀린 곳이 있으면 다시 녹음해 줘. 번호 표시([1번] 등)는 읽지 말고, 각 번호 사이에 약 3초씩 완전한 무음을 넣어서 하나의 WAV 파일(%s.wav)로 만들어 줘. 마지막에 실제로 쓴 목소리 이름, 감수에서 정한 읽기 방법과 재확인 결과를 짧게 적고, 다운로드할 수 있는 WAV 파일로 첨부해 줘. "% (N,b))
if nl: p+="참고할 읽기 메모: "+" / ".join(nl)+" "
p+="대본은 다음과 같아\n\n"+"\n\n".join(body)
(D/f'prompts/{b}.prompt.txt').parent.mkdir(exist_ok=True)
(D/f'prompts/{b}.prompt.txt').write_text(p); (D/f'prompts/{b}.map.json').write_text(json.dumps(mp))
print(b,N,len(p))
