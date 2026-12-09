# 사용: python3 ingest_batch.py B01 <wav>  — ingest.py(5-1절)와 같은 자르기(silencedetect −45dB · 2.6초) · 48kbps 모노 · 같은 이름이면 _vN
# 여러 과 묶음을 한 번에 받아 정거장마다 mp3 → 음성 사본 폴더, manifest records 에 넣고 pending_review 의 같은 키를 지운다.
import json,sys,re,subprocess,hashlib,os
from pathlib import Path
R=Path('.'); D=Path(__file__).parent; b=sys.argv[1]; wav=Path(sys.argv[2])
A=Path(os.environ.get('SKETCHY_AUDIO_DIR','../sketchy-audio')); BASE='https://baeggman.github.io/sketchy-audio/'
mp=json.loads((D/f'prompts/{b}.map.json').read_text()); N=len(mp)
sha=lambda x:hashlib.sha256(x).hexdigest()
out=subprocess.run(['ffmpeg','-hide_banner','-i',str(wav),'-af','silencedetect=noise=-45dB:d=2.6','-f','null','-'],capture_output=True,text=True).stderr
h,mi,s=re.search(r'Duration: (\d+):(\d+):([\d.]+)',out).groups(); dur=int(h)*3600+int(mi)*60+float(s)
ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
if ss and ss[0]<0.05: ss,se=ss[1:],se[1:]   # 맨 앞 무음
if len(se)<len(ss): ss=ss[:len(se)]          # 맨 끝 무음(끝이 없음)
if len(ss)==N and ss[-1]>dur-3.5: ss,se=ss[:-1],se[:-1]
if len(ss)!=N-1: sys.exit(f'FAIL gaps {len(ss)} != {N-1}  starts={ss}')
bounds=[];a=0.0
for i in range(N):
    e=ss[i] if i<N-1 else dur; bounds.append((a,e))
    if i<N-1: a=se[i]
m=json.loads((R/'audio/narration/manifest.json').read_text())
head=subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True).stdout.strip()
tree=set(subprocess.run(['git','-C',str(A),'ls-tree','--name-only','HEAD'],capture_output=True,text=True).stdout.split())
full=sha(wav.read_bytes()); res=[]
for (lid,n),(a,e) in zip(mp,bounds):
    L=json.loads((R/f'src/lessons/l/{lid}.json').read_text()); st=[x for x in L['stations'] if x['n']==n][0]
    text=st['tts']; th=sha(text.encode()); base=f'{lid}__s{n}__{th[:12]}'; name=base+'.mp3'; v=1
    used={r['src'].rsplit('/',1)[-1] for r in list(m['records'].values())+list(m['pending_review'].values())}|tree
    while (A/name).exists() or name in used: v+=1; name=f'{base}_v{v}.mp3'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{max(a-0.1,0):.3f}','-to',f'{e+0.25:.3f}','-i',str(wav),'-ac','1','-b:a','48k',str(A/name)],check=True)
    m['records'][f'{lid}#{n}']={'src':BASE+name,'text':text,'text_sha256':th,'audio_sha256':sha((A/name).read_bytes()),'image_sha256':sha((R/L['image']).read_bytes()),'source_commit':head,
      'station_sha256':sha(json.dumps(st,ensure_ascii=False,sort_keys=True).encode()),'original_wav_sha256':full,'original_wav_filename':wav.name,'listening_checked':False,'recorded':os.environ.get('RECORDED_LABEL','2026-12-04 첫 녹음')+' '+b}
    m['pending_review'].pop(f'{lid}#{n}',None)
    res.append((lid,n,round(e-a,1),len(text),round(len(text)/max(e-a,.1),1),name)); print(*res[-1])
(R/'audio/narration/manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
(D/f'prompts/{b}.ingest.json').write_text(json.dumps(res,ensure_ascii=False))
