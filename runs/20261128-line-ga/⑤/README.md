# 가 선 ⑤ 다시 녹음 (2026-11-29)

- 대상: `rerecord.json` 104곳(①~④ 55곳 + 녹음 직전 글 넣기 49곳) · 31과. 유주 12과(new-gr-35 · 37~47)는 녹음하지 않음.
- 녹음 직전 글 넣기: `/mnt/project-files/gpt_packages/_결과/녹음때_넣을글_50.jsonl`(G01 43줄 — tts_before 가 지금 tts 와 모두 같아 건너뛴 줄 0 · G04 7줄 덧붙임). 도구 `apply_text.py`. new-gr-36 #6 화면 글 끝을 #2 · #5 대로 채움(오징어) · 15寸 · 14寸 · 13寸) — 낭독 글도 14촌 · 13촌 한 문장을 더함(GPT 안은 15촌에서 끊김).
- 방법: 마스터노트 5-1절과 같은 프롬프트(감수 → Kore → 번호 사이 3초 무음 → WAV 하나)를 여러 과 묶음(12묶음 · 7~11정거장)으로 Gemini 태스크에 보냄(Claude in Chrome · 사용자 Mac). `mkbatch.py` → `prompts/Bxx.prompt.txt` · `map.json`, 받은 WAV 는 `ingest_batch.py`(ingest.py 와 같은 자르기 −45dB · 2.6초 · 48kbps 모노 · 같은 이름이면 `_vN`) → sketchy-audio 사본 · manifest records · pending_review 에서 지움.
- 결과: 104/104 records 로 · pending_review 0 · 합계 59분. 정거장별 길이 · 글자 수 · 초당 글자 `prompts/Bxx.ingest.json`(4.1~5.8자/초 — 구간 어긋남 없음으로 봄). 이름이 겹친 1곳은 `yyox-14__s5__…_v2.mp3`(글이 그대로라 같은 해시).
- **사람이 들어 본 것 없음**(`listening_checked` false). 자동 확인은 구간 수 = 무음 수 + 1 과 초당 글자 수뿐.
- 흠: B11(new-gr-34) 보낼 때 같은 계정 다른 창의 글(그림 수정 요청)이 입력칸 앞에 섞여 들어갔다 — Gemini 가 그 부분을 따로 거절하고 대본 7개만 녹음함. 이후 보내기는 입력칸을 비우고 대본과 글자가 같을 때만 보냄. 중간에 CAPTCHA 1번(사용자가 풂).
- 못 한 것: `qa/hub_p1_test.js` — 이 작업 공간에서 로컬 서버 실행이 막혀 못 돌림(5절 8과 같음). `qa/site_check.py` 통과.
- 올리기: sketchy-audio 를 먼저 병합해야 새 mp3 주소가 산다(Pages).
