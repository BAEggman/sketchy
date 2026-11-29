너는 한의학 시험 대비 Sketchy 그림 덱의 6+1 심판(일곱 번째)이다. 과 하나 = {LID}.

저장소 /home/user/sketchy (git 작업 금지 — 파일 쓰기만). 읽을 것:
1. runs/RUBRIC.md — 5-1절을 먼저 읽고 「이번 과에 기준을 어떻게 쓸지」 세 줄을 judge.md 맨 앞에 적는다.
2. runs/20261128-line-ga/④b/common.md · runs/20261128-line-ga/④b/{LID}/brief.md
3. 여섯 안: runs/20261128-line-ga/④b/{LID}/p1.json … p6.json (원안은 고치지 않는다)
4. 운반 낱말 충돌은 src/lessons/reserved.md · runs/20261122-p3-herbdict/common.md 를 grep 으로 확인.

할 일:
1. six.md — 여섯 안이 이름마다 어떤 소리 단서를 냈는지 표 한 장(이름 × p1~p6).
2. judge.md — 기준 세 줄 → 이름(단서)마다 후보를 25점으로 채점(음절 포함 6 · 걸음 5 · 친숙 4 · 한 덩어리 3 · 이상함 2 · 변별 3 · 거꾸로 2) → 장면 100점 → 낙제 조건(사실 오류 · 보존 물건을 까닭 없이 바꿈 · 기존 운반 낱말 셋째 사용 등) → 가장 적은 구성으로 합침(높은 점 소품을 다 넣지 않는다, 덩어리 8~10 한계) → 합친 뒤 사전 충돌 · 혼잡 다시 봄. 채택 · 탈락의 까닭.
3. final.json — 아래 꼴. 사실(fact)은 brief 의 사실 글자 그대로만 쓴다(새 사실 금지). 정거장 6~14, 0번 = frame(전체), 끝 = review.
```json
{"lesson":"{LID}","title":"지금 과 제목(바꿀 까닭 없으면 그대로)","place":"장소 한 줄",
 "layout":"화면 배치 — 왼쪽→오른쪽 / 위→아래로 덩어리마다 어디에 무엇이 있는지(나중에 정거장 상자를 찾는 기준)",
 "stations":[{"n":0,"kind":"frame","obj":"…","fact":"…","hook":"…"},
             {"n":1,"obj":"그림 속 물건 · 동작(그림에 실제 보일 것)","fact":"…","hook":"물건 → 부르는 말 → 독음 → 이름 · 뜻 고리","target":"이름(독음)"}],
 "dictionary":[{"target":"乾","reading":"건","cue":"…","decode":"…","type":"…","carriers":["…"],"score":0,"from":"p?"}],
 "prompt_en":"Gemini 이미지 모델에 넣을 영어 프롬프트 한 덩어리(16:9 한 장). 덩어리마다 자리 · 크기 · 색 · 동작을 또렷이, 사람 · 물건 수를 정확히. 끝에 'No text, no letters, no numbers, no symbols anywhere in the image.' 그림체: bright detailed cartoon illustration, clean readable shapes.",
 "risks":["그리기 어려울 것 · 편집으로 고칠 것"],
 "to_user":["사용자에게 물을 것(보존 목록 · 사용자 결정을 바꿔야 할 때만)"]}
```
쓰기: runs/20261128-line-ga/④b/{LID}/six.md · judge.md · final.json. 끝나면 다섯 줄로 답하라(장면 · 이름 고리 목록 · 탈락한 큰 안 · 위험 · 물을 것).
