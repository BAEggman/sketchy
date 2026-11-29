# ⑤ 녹음 직전 글 넣기: 녹음때_넣을글_50.jsonl (G01 tts 바꿈 · G04 덧붙임) → 녹음 기록은 pending_review 로, rerecord.json 에 더함
import json,sys,hashlib,datetime
from pathlib import Path
R=Path('.'); SRC=Path(sys.argv[1])
rows=[json.loads(l) for l in SRC.open()]
m=json.loads((R/'audio/narration/manifest.json').read_text())
rr=json.loads((R/'runs/20261128-line-ga/rerecord.json').read_text())
have={f"{x['과']}#{x['정거장']}" for x in rr['stations']}
now='2026-11-29'; log=[]; touched=set()
for r in rows:
    lid,n=r['key'].split('#'); n=int(n)
    p=R/f'src/lessons/l/{lid}.json'; L=json.loads(p.read_text())
    st=[s for s in L['stations'] if s['n']==n][0]
    if r['from']=='G01':
        if st['tts']!=r['tts_before']: log.append((r['key'],'G01 건너뜀: tts_before 다름')); continue
        st['tts']=r['tts_after']; why='G01 낭독 대본 기호 정리'
    else:
        st['say']=st['say'].rstrip()+' '+r['say_add']
        if r['tts_add']: st['tts']=st['tts'].rstrip().rstrip('.')+'. '+r['tts_add']+'.'
        why='G04 갈림 나란히 문장('+r['verdict']+')'
    if r['key']=='new-gr-36#6':
        st['say']=st['say'].replace('5寸 오징 /','5寸 오징어) /')
        if st['say'].endswith('슬개골하연~내과첨'): st['say']+=' 15寸 · 둔구~오금 14寸 · 내측과하연~내과첨 13寸.'
        if not st['tts'].endswith('13촌이다.'): st['tts']+=' 둔구에서 오금까지는 14촌, 내측과하연에서 내과첨까지는 13촌이다.'
    p.write_text(json.dumps(L,ensure_ascii=False,indent=1)+'\n')
    k=r['key']
    if k in m['records']:
        rec=m['records'].pop(k); rec['pending_since']=now; rec['pending_reason']='가 선 ⑤ 녹음 직전 글 넣기: '+why
        m['pending_review'][k]=rec
    elif k in m['pending_review']:
        m['pending_review'][k]['pending_reason']+=' + '+why
    if k not in have:
        rr['stations'].append({'과':lid,'정거장':n,'까닭':'가 선 ⑤ 녹음 직전 글 넣기: '+why}); have.add(k)
    log.append((k,why))
(R/'audio/narration/manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
(R/'runs/20261128-line-ga/rerecord.json').write_text(json.dumps(rr,ensure_ascii=False,indent=1)+'\n')
for x in log: print(*x)
print('rerecord',len(rr['stations']),'pending',len(m['pending_review']))
