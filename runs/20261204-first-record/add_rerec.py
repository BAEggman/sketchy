# 사용: python3 runs/20261204-first-record/add_rerec.py 의심.md → 그 줄의 정거장(이미 녹음됨)을 다시 녹음할 새 묶음(N다음번호~)으로 추가
import json,hashlib,sys,re
D='runs/20261204-first-record'
INSTR=json.load(open(f'{D}/prompts/N001.js.json')).split('대본은 다음과 같아 ')[0]+'대본은 다음과 같아 '
idx=json.load(open(f'{D}/batches.json'));sh=json.load(open(f'{D}/prompts/sha1.json'))
st=[]
for line in open(sys.argv[1]):
    mm=re.match(r'- N\d+ (\S+)#(\d+) ',line)
    if not mm: continue
    lid,n=mm.group(1),int(mm.group(2))
    s=[x for x in json.load(open(f'src/lessons/l/{lid}.json'))['stations'] if x['n']==n][0]
    st.append((lid,n,' '.join(s['tts'].split())))
batches=[];cur=[];c=0
for x in st:
    if cur and (c+len(x[2])>1200 or len(cur)>=8): batches.append(cur);cur=[];c=0
    cur.append(x);c+=len(x[2])
if cur: batches.append(cur)
i0=len(idx)
for i,b in enumerate(batches,i0+1):
    name=f'N{i:03d}';mp=[[l,n] for l,n,_ in b]
    p=INSTR.replace('대본 5개',f'대본 {len(b)}개').replace('N001.wav',f'{name}.wav')+' '.join(f'[{k}번] {t}' for k,(_,_,t) in enumerate(b,1))
    open(f'{D}/prompts/{name}.map.json','w').write(json.dumps(mp));open(f'{D}/prompts/{name}.js.json','w').write(json.dumps(p,ensure_ascii=False));open(f'{D}/prompts/{name}.txt','w').write(p)
    sh[name]=hashlib.sha1(p.encode()).hexdigest()[:10];idx[name]={'n':len(b),'chars':len(p),'lessons':sorted({l for l,_ in mp}),'from':'의심 구간 다시 녹음'}
json.dump(idx,open(f'{D}/batches.json','w'),ensure_ascii=False,indent=1);json.dump(sh,open(f'{D}/prompts/sha1.json','w'),indent=0)
print(len(st),'곳',f'N{i0+1:03d}~N{i0+len(batches):03d}')
