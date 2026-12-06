# 사용: python3 runs/20261204-first-record/add_batches.py 출처설명 과1 과2 ... → 녹음 안 된 정거장으로 새 묶음(N다음번호~) 추가
import json,hashlib,sys
D='runs/20261204-first-record'; src=sys.argv[1]; ready=sys.argv[2:]
m=json.load(open('audio/narration/manifest.json'))
INSTR=json.load(open(f'{D}/prompts/N001.js.json')).split('대본은 다음과 같아 ')[0]+'대본은 다음과 같아 '
idx=json.load(open(f'{D}/batches.json'));sh=json.load(open(f'{D}/prompts/sha1.json'))
queued={(l,n) for k in idx for l,n in json.load(open(f'{D}/prompts/{k}.map.json'))}
st=[]
for lid in sorted(ready):
    L=json.load(open(f'src/lessons/l/{lid}.json'))
    for s in L['stations']:
        if f'{lid}#{s["n"]}' in m['records'] or (lid,s['n']) in queued: continue
        st.append((lid,s['n'],' '.join(s['tts'].split())))
batches=[];cur=[];n=0
for x in st:
    if cur and n+len(x[2])>1500: batches.append(cur);cur=[];n=0
    cur.append(x);n+=len(x[2])
if cur: batches.append(cur)
i0=len(idx)
for i,b in enumerate(batches,i0+1):
    name=f'N{i:03d}';mp=[[l,n] for l,n,_ in b]
    p=INSTR.replace('대본 5개',f'대본 {len(b)}개').replace('N001.wav',f'{name}.wav')+' '.join(f'[{k}번] {t}' for k,(_,_,t) in enumerate(b,1))
    open(f'{D}/prompts/{name}.map.json','w').write(json.dumps(mp));open(f'{D}/prompts/{name}.js.json','w').write(json.dumps(p,ensure_ascii=False));open(f'{D}/prompts/{name}.txt','w').write(p)
    sh[name]=hashlib.sha1(p.encode()).hexdigest()[:10];idx[name]={'n':len(b),'chars':len(p),'lessons':sorted({l for l,_ in mp}),'from':src}
json.dump(idx,open(f'{D}/batches.json','w'),ensure_ascii=False,indent=1);json.dump(sh,open(f'{D}/prompts/sha1.json','w'),indent=0)
print(len(st),'곳',f'N{i0+1:03d}~N{i0+len(batches):03d}')
