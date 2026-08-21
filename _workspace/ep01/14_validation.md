# 14_validation — 1화 「짙은 안개 속에서」 프롬프트 검수 결과

검수: prompt-validator / 2026-08-21
대상: `_workspace/ep01/13_prompts.md` (2502줄 · 26컷)
대조 원본: `11_panel_plan.md` · `12_lettering.md` · `09_style_tokens.md` · `10_character_ref_prompts.md` · `08_script_final.md` · `sources/스토리바이블_v1.md` · `CLAUDE.md`

---

## 판정: **재작업 필요**

🔴 치명 **1건** · 🟡 경고 **5건** · 🟢 사소 **4건**

단 한 건의 🔴이지만 **6컷에 걸쳐 있고, 첨부될 ref 이미지와 프롬프트 텍스트가 정면으로 모순**한다.
이 상태로 뽑으면 시연이 컷마다 다른 아이가 되고, character-designer가 설계한 실루엣 1차 식별 신호가 통째로 사라진다.
나머지 항목은 대조 결과 **설계값과 정확히 일치**한다 — 특히 12_lettering §8의 15개 좌표 지시 중 13건이 수치까지 그대로 박혀 있다.

---

## 미달 목록

| # | 컷 | 항목 | 지적 | 심각도 | 어긋난 원본 | 수정 지시 |
|---|---|---|---|---|---|---|
| **1** | **C06·C08·C12·C13·C14·C17** (6컷) | E. 첨부 프로토콜 / G. 캐릭터 일관성 | 시연의 머리를 `short dark bob-cut hair`(단발)로 서술했다. 그러나 **실제로 첨부되는 `ref_siyeon_age4.png`는 단발이 아니다** — `10_character_ref_prompts.md` §1의 ref 프롬프트는 *"gathered into one low, short ponytail at the back. No fringe — the forehead is fully exposed. Many loose baby hairs escape from the crown and the temples… like a rough halo. The hair is NOT neat."* 로 확정돼 있다. 이미지 모델은 **ref 그림과 프롬프트 문장이 충돌하면 컷마다 다른 쪽으로 붙는다.** 게다가 character-designer가 *"이 잔머리 후광이 시연을 멀리서도 식별하게 하는 1차 신호"* 라고 못박은 실루엣 차별 정보가 프롬프트에서 통째로 빠졌다 | 🔴 | `10_character_ref_prompts.md` §1 「실루엣 판별」·복붙 프롬프트 THE CHILD 절 (오염원은 `11_panel_plan.md` §1 C06 「단발」 표기) | 6컷의 SIYEON 서술 블록을 **한 문장으로 통일 교체**: `SIYEON is four years old: a small round silhouette, deep brown-black hair gathered into one low short ponytail at the back with many loose baby hairs standing out from the crown and temples in a soft rough halo, no fringe and the forehead fully exposed, no glasses, a pastel yellow top and mint-green bottoms.` **동시에** 엄마 서술의 `hair gathered in a single low ponytail` 뒤에 `smoothly gathered with no flyaway hairs` 를 덧붙여 두 인물의 묶음머리를 갈라야 한다(현재는 시연을 고치면 엄마와 헤어스타일 정보가 겹친다). ★`11_panel_plan.md` §1 C06의 「단발」도 panel-director가 정정해야 재발하지 않는다 |
| **2** | **C18** | ★C. 비워둘 자리 / F. 자리 충돌 | 원본 두 개가 서로 다른 말을 하는데 프롬프트가 한쪽만 따랐다. `11_panel_plan.md` §1 = **아빠=화면 왼쪽**, `12_lettering.md` §8 #14 = **"옆얼굴 실루엣은 우측에"**(말풍선 3조각을 좌측 x3~52%에 두기 때문). 프롬프트는 아빠를 LEFT에 두고 `the lit edge of his jaw and shoulder sits near 45% to 55% width` 로 절충했으나, **말풍선 ①-b(x6~52%)·②(x6~50%)가 그 lit edge를 45~52% 구간에서 덮는다.** 이 컷에서 아빠의 유일한 시각 정보가 턱선·어깨선이다 | 🟡 | `12_lettering.md` §8 #14 · §4-2 배치 vs `11_panel_plan.md` §1 C18 | lit edge 대역을 **`from 58% to 78% of the frame width`** 로 옮기고 `the left 55% stays a flat dark low-contrast mass` 는 유지한다(아빠는 여전히 화면 왼쪽에 서되 빛만 오른쪽 턱선에 걸린다). 이것으로 두 원본을 모두 만족한다. panel-director·letterer에게 좌우 표기 불일치를 **에스컬레이션** |
| **3** | **C09** | ★C. 비워둘 자리 (수치 불일치) | `12_lettering.md` §8 #4는 **"하단 15%는 저대비 어두운 면"**, 프롬프트는 **`LOWER 18%`**. 임의 변경이다. 더 중요한 건 **둘 다 실제 텍스트 자리를 못 덮는다** — §2 표의 C09 나레이션은 **y76% / y85%** 에서 시작하므로 필요한 저대비 대역은 **하단 24%(y76~100%)** 다. 지금대로면 나레이션 첫 줄이 속눈썹·시선 궤적 위에 얹힌다 | 🟡 | `12_lettering.md` §8 #4 · §2 표(C09 y76·y85) · §5 충돌 #7 | **`Keep the LOWER 24% of the frame — below the lashes, across the cheek — as a single dark, even, low-contrast surface`** 로 고친다. letterer 문서의 15% 표기도 24%로 정정 필요(에스컬레이션) |
| **4** | **C09** | G. 인물 시각규칙 | 이 화에서 **아이컨택 0건**이 규칙인데, C09는 두 눈 익스트림 클로즈업이라 **가장 뚫리기 쉬운 컷**이다. 프롬프트는 `Her focus passes straight THROUGH the viewer` 라고만 썼다 — 모델이 "카메라를 본다"로 해석할 여지가 그대로 있다. §3 네거티브에도 아이컨택 항목이 없다 | 🟡 | `sources/스토리바이블_v1.md` §2 시각규칙(5화에서 처음 정면) · `10_character_ref_prompts.md` §1 「정면 충돌과 그 해법」 | PANEL 블록에 한 줄 추가: `She does NOT make eye contact with the viewer. Her eyes are focused far beyond the camera plane, not on it — the pupils are not aimed at the lens.` |
| **5** | **C20** | ★C. 비워둘 자리 (수치 뭉갬) | 검색 입력창의 **세로 위치가 수치로 박히지 않았다** — `sits in the upper portion of the screen` 뿐이다. `12_lettering.md` §5 #8·§2 표는 검색어 오버레이를 **컷 y30%** 에 놓는다. 화면이 컷 상단 55%를 차지하므로 모델이 입력창을 y8~20%에 그리면 오버레이가 빈 화면 위에 뜬다. C21은 `40% to 62%` 로 정확히 박혀 있는데 C20만 뭉갰다 | 🟡 | `12_lettering.md` §5 #8 · §2 표 C20 `자폐 장뇌축` y30 | `The empty search input box occupies the horizontal band from 26% to 36% of the frame height, its content LEFT-ALIGNED, with the blinking cursor at the left end of the field.` 로 교체 |
| **6** | **C14** | E. 첨부 프로토콜 (문서 자기모순) | C14 첨부 목록은 **5장**(시연·엄마·스타일·C12·C13)인데, 같은 문서 §5 사용안내는 *"C13·C14를 사슬처럼 잇지 않습니다. **둘 다 C12에 직접 붙여** 드리프트 누적을 막습니다"* 라고 쓴다. 프롬프트 본문의 `reproduce the attached previous result**s**` 는 두 장을 모두 기준으로 삼으라는 뜻이라 **C12와 C13이 미세하게 다를 경우 모델이 둘을 평균낸다** — 픽셀 매치컷의 기준이 흔들린다 | 🟡 | `13_prompts.md` §4·§5 사용안내 ↔ C14 ATTACHMENTS · `11_panel_plan.md` §7-2 매치컷 표 | C14 첨부에서 **C13을 빼고 C12만 남긴다**(4장). REFERENCE USE의 `previous results` → `previous result`, MATCH-CUT LOCK도 단수로. 안내문과도 일치한다 |
| 7 | 전 컷 | 조립 인계 | `폭%`·`정렬`이 이 문서에 없다(설계 지시대로 `11_panel_plan.md` §1을 보게 돼 있다). 의도는 맞으나 조립 담당이 파일을 오가야 해서 실수가 난다 | 🟢 | `11_panel_plan.md` §7-2 #1 | 「칸새 간격 가이드」 절 아래에 26행 `컷,비율,폭%,정렬` CSV를 **그대로 옮겨 붙인다**(설계값 변경 아님, 전사만) |
| 8 | C19 | G. 실루엣 차별 | 아빠 손 소매 `dark knit sweater` / 엄마 손 소매 `charcoal-grey knit sweater` — 무채도 니트 두 개가 한 프레임에서 만난다. 손 크기·형태로는 갈리지만 소매만 보면 구분이 약하다 | 🟢 | `09_style_tokens.md` §5-7 실루엣 차별 | 아빠 소매를 `a coarse dark navy knit with a visibly thicker rib cuff` 로 질감·색을 갈라 명시 |
| 9 | C11·C24·C25 | A. 안개 강도 | 세 컷에 `NO fog and NO haze in this panel at all` 을 넣어 **앵커의 Atmosphere 줄(모든 컷에 옅은 안개)을 국소적으로 뒤집었다.** 설계표상 이 셋은 「강도 0」이고 강도 0은 "추가 문구 없음"이 원칙이다 | 🟢 (미달 아님 — 기록만) | `09_style_tokens.md` §1-8 강도 0 정의 vs `11_panel_plan.md` §1 C11·C24·C25 노트 | **수정 불필요.** 설계 노트가 "이 회차에서 안개가 완전히 없는 컷은 C11·C24·C25뿐"이라고 못박고 이를 5화 회수 복선으로 삼았으므로 명시적 override가 오히려 정확하다. **의도적 예외로 기록** |
| 10 | — | 칸새 표 | `11_panel_plan.md` §3 칸새 분포표의 **횟수 열이 리스트와 불일치**(L2: 표기 11 / 실제 12, L3: 표기 3 / 실제 2). 13_prompts는 리스트 쪽을 정확히 따랐다 | 🟢 | `11_panel_plan.md` §3 | 프롬프트는 정상. panel-director가 §3 횟수 열만 정정 |

---

## 체크리스트 A~I 전 항목 판정

### A. 설계값 정합 (기계적 대조)

| 항목 | 판정 | 근거 |
|---|---|---|
| 26컷 전량(T0 + C01~C25) | ✅ 통과 | 섹션 파싱 결과 정확히 26개, 각 섹션에 완결 코드블록 1개 |
| 컷별 **비율** = 설계표 `컷 비율` | ✅ 통과 | 26/26 일치. 3:4(9) · 4:3(6) · 9:16(6) · 1:1(4) · 3:1(1). C04 `3:1 (extreme wide horizontal)` 포함 |
| 컷별 **앵글/거리** | ✅ 통과 | C01 로우·익스트림롱 / C02 앙각·클로즈 / C03 하이앵글·클로즈 / C04 아이레벨·익스클로즈 / C05 하이앵글·클로즈 / C06 아이레벨·풀샷 / C07 하이앵글·클로즈 / C08 아이레벨·미디엄롱 / C09 아이레벨·익스클로즈 / C10 로우·미디엄롱·1인칭POV / C11 아이레벨·익스클로즈 / C12~14 아이레벨·미디엄롱·카메라 고정 / C15 아이레벨·미디엄롱(뒤에서) / C16 아이레벨·미디엄 / C17 버즈아이·롱 / C18 아이레벨·미디엄클로즈 / C19 하이앵글·클로즈 / C20 오버더숄더·미디엄 / C21 아이레벨·익스클로즈·정면수직 / C22 로우·미디엄클로즈 / C23 아이레벨·익스클로즈 / C24 하이앵글·미디엄클로즈 / C25 버즈아이·클로즈 — **26/26 설계표와 동일** |
| **안개 강도** = §4 배분표 | ✅ 통과 | 다이얼 문구 자동 대조: 강도1 = C03·C06·C07·C08·C09·C16·C18·C19·C23 (9컷) / 강도2 = C04·C05·C17 (3컷) / 역전 = C10 (1컷) / T0 = 강도2 룩(본편 카운트 제외). 배분표와 완전 일치 |
| 강도 2+역전 = **본편 4컷** | ✅ 통과 | C04·C05·C17·C10 = 4컷. §4 상한 정확히 준수 |
| 강도 0 컷의 안개 문구 중복 | ✅ 통과 | C01·C02·C12·C13·C14·C15·C20·C21·C22 = 다이얼 문구 **0회**. C11·C24·C25는 "안개 완전 부재" override(미달 목록 #9, 의도적) |
| **칸 모양** 컷별 명시 | ✅ 통과 | 26/26 `PANEL FRAME:` 문장 존재. 직사각14·확장형5·무경계6·타이틀 무경계1. C01 "가장 두꺼운 기준 테두리" / C11 "가장 얇고 또렷" / C25 "유일하게 완전히 선명"의 3개 극점이 서술로 구분됨 |
| 칸새 레벨 25구간 | ✅ 통과 | `--jang-levels` 25값 + 구간표 25행이 §3 리스트와 완전 일치. 17번째(C16→C17) 겹침 예외 주석 있음 |

### B. 고정 블록 무결성

| 항목 | 판정 | 근거 |
|---|---|---|
| STYLE 26컷 **글자 단위 동일** | ✅ 통과 | MD5 대조: 26개 블록 전부 단일 해시(`07167eae`) |
| STYLE = `09_style_tokens.md` §2 원문 | ✅ 통과 | 플레이스홀더 제거 후 **문자열 완전 일치**(diff 0줄) |
| AVOID 26컷 동일 + §3 원문 | ✅ 통과 | 단일 해시(`61a52afc`), §3과 **완전 일치**. 한 항목도 빠지지 않음 |
| `{{EP_COLOR}}` 잔존 | ✅ 통과 | 파일 전체 **0회**. 1화 Palette 줄이 확정값으로 치환됨 |
| NO LETTERING 블록 | ✅ 통과 | 26/26 단일 해시(`8db60a98`) |

### C. ★"비워둘 자리" 지시 (이 검수의 핵심)

`12_lettering.md` §8 인계 15건 + §5 해소안 좌표 전수 대조.

| # | 컷 | 원본 지시 | 프롬프트 실제 | 판정 |
|---|---|---|---|---|
| 1 | 전 컷 | 어떤 텍스트·말풍선 윤곽도 금지 | `=== NO LETTERING ===` 26/26 | ✅ |
| 2 | C03 | 문서 **상단 20%** 빈 여백 | `The TOP 20% of the sheet is empty margin` | ✅ 수치 일치 |
| 3 | C04 | 중앙 **35%** 빈 초점 + 좌측 **30%** 저대비 안개면 | `roughly 35% of the frame width … centred vertically` + `The LEFT 30% of the frame is a low-contrast field of soft fog` + `The RIGHT 32% is likewise left empty` | ✅ 수치 일치 (우측 32% = §5 #2 "x68~100% 비운 채 남긴다"까지 이행) |
| 4 | C09 | 하단 **15%** 저대비 | `LOWER 18%` — 임의 변경 + 실제 텍스트 y76% 미커버 | ❌ **미달 #3** |
| 5 | C12·C13·C14 | 벽시계 **우상단 y6~16%** / 좌상단 **y20~40%** 무늬 없는 벽면 | `UPPER RIGHT … from 6% to 16% of the frame height` + `The UPPER LEFT of the frame, from 20% to 40% height, is a plain unbroken dark wall` — **3컷 모두 동일 문장** | ✅ 수치 일치 |
| 6 | C15 | 창은 세로 **25~65%**, 좌상 **0~22%**, 좌하 **70~100%** | `ONLY the vertical band from 25% to 65%` + `LEFT UPPER area from 0% to 22% height` + `LEFT LOWER area from 70% to 100% height` | ✅ 수치 일치 |
| 7 | C17 | 아이 머리 위 **y12~30%** 빈 바닥면 / 몸통 **y40~75%** | `place the child's body between 40% and 75%` + `strip directly above the child's head, from 12% to 30% height … as EMPTY bare floor` + 좌측 12~30% 안개면 | ✅ 수치 일치 |
| 8 | C20 | 화면 **상단 55%** / 입력창 좌측정렬 / 어깨 무늬 없는 실루엣 | 상단 55% ✅ · 좌측정렬 ✅ · 실루엣 ✅ / **입력창 세로 위치 수치 없음** | ⚠ **미달 #5** |
| 9 | C21 | 입력창 **40~62%**, 상단 **25%**·하단 **25%** 여백 | `ONLY the horizontal band from 40% to 62%` + `The TOP 25% … and the BOTTOM 25%` | ✅ 수치 일치 |
| 10 | C22 | 얼굴 **y30~85%**, 상단 **25%** 형태 없는 어둠 | `her face occupies the band from 30% to 85%` + `The TOP 25% of the frame is formless darkness` | ✅ 수치 일치 |
| 11 | C25 | 가로줄 **9% 간격**, 첫 줄 **y22%**, **8~10줄** | `evenly spaced at roughly 9% of the image height apart, the first line sits at about 22% … between 8 and 10 lines` | ✅ 수치 일치 |
| 12 | C16 | 좌 **x2~46%** / 우 **x54~98%** / 중앙 **x46~54%는 비우지 않음** | 세 자리 좌표 + `The central vertical band from 46% to 54% width is NOT emptied - that is where her bowed head sits` | ✅ §4-3 확정 매핑(상단=1행 y5 · 좌=2행 y21 · 우=3행 y30)의 y좌표와도 정합 |
| 13 | C08 | 우측 절반 **x48~100%** 상단 비움 | `from 48% width to the right edge, from the top down to 55% height - completely clear` | ✅ 수치 일치 |
| 14 | C18 | 좌측 **55%** 어두운 저대비 면 / **옆얼굴은 우측** | 좌측 55% ✅ / 아빠를 **좌측**에 배치(원본 간 충돌) + lit edge 45~55%가 말풍선과 겹침 | ❌ **미달 #2** |
| 15 | C07 | 우상단 **y10~30%** 어두운 면 | `from 55% width to the right edge, from 8% to 34% height - as a dark surface that the light does not reach` | ✅ 지시 대역 포괄 |
| 추가 | T0 | letterer 좌표 y34·43·56% | `Keep the vertical band from 28% to 64% … no tonal detail` | ✅ 3행 전체 포괄 |
| 추가 | C05·C19 | §5 #13 나레이션 **상단 y6~26%**, 매치컷이므로 위치 동일 | 양쪽 모두 `from the top down to 28% height`, C19는 `matching the empty upper band of the earlier hand panel` 명시 | ✅ 대구까지 이행 |
| 추가 | C06 | 좌측 컬럼 4줄(x6~62%, y7~46%) | `from the left edge to 62% width, from the top down to 46% height` | ✅ 수치 일치 |
| 추가 | C10 | 나레이션 x56~96%, y10~ | `from 54% width to the right edge, from the top down to 34% height` | ✅ |
| 추가 | C11 | 나레이션 y78~ | `LOWER 24%` — §8 미지정 구간을 prompt-smith가 자발적으로 보강 | ✅ 가점 |

**소계: 20건 중 18건 통과 · 2건 미달(C09·C20) · 1건 원본 충돌(C18).**
"대략 중앙에" 식으로 뭉갠 곳은 **C20 한 곳뿐**이고, 나머지는 원본 수치가 그대로 박혀 있다.

### D. 텍스트 금지

| 항목 | 판정 | 근거 |
|---|---|---|
| 26컷 전부 "글자를 그리지 마라" | ✅ 통과 | `=== NO LETTERING ===` 26/26 (말풍선 윤곽·나레이션 박스·SFX 글자·간판·숫자·로고까지 열거) |
| 프롬프트 코드블록 내 한글 혼입 | ✅ 통과 | 26개 코드블록 정규식 스캔 결과 **한글 0자** (한국어는 전부 블록 밖 해설) |
| 검색어를 그리라는 지시 | ✅ 통과 | C20·C21 모두 `CRITICAL - NO LEGIBLE TEXT ANYWHERE` + `EMPTY input box with a single blinking text cursor` + `Not one character anywhere on the screen`. C21은 지운 흔적조차 `NO letterforms … must not resemble writing of any kind` 로 막음 |
| 「자폐」를 그리라는 지시 | ✅ 통과 | C04 `Nothing is printed, drawn, smudged or written inside this patch. It is bare paper.` |
| 벽시계 숫자 | ✅ 통과 | C12·C13·C14 `display panel is COMPLETELY BLANK … no digits, no colon, no segments, no numerals` — 3컷 동일 문장 |
| 클로저 4행 | ✅ 통과 | C25 `Draw ONLY faint horizontal ruled lines … No writing, no letters, no numerals` |
| 기타 글자 위험 | ✅ 통과 | C01 병원 간판 금지 · C03 `Not a single readable letter, number, logo or stamp` · C17 달력 `no numerals, no grid, no printing` · C22 노트북 `no icons with glyphs` |

### E. 첨부 프로토콜

| 항목 | 판정 | 근거 |
|---|---|---|
| ref 첨부 컷의 `=== REFERENCE USE ===` 가드 | ✅ 통과 | **26/26 전 컷 존재.** 인물 없는 9컷은 스타일 전용 변형, 인물 컷은 캐릭터 가드 + 스타일 가드 2문단, 매치컷 컷(C13·C14·C19·C24)은 첨부 목적까지 명시한 3문단 |
| 가드 문구 = §5 원문 | ✅ 통과 | `09_style_tokens.md` §5 첨부 가드가 **부분 문자열로 완전 포함**. 스타일 앵커 추가 1줄도 §1 후속조치 3 지시대로 |
| 서수 = `10_character_ref_prompts.md` ①~⑤ 표 | ✅ 통과 | 상대 순서(시연→엄마→엄마손→아빠→아빠뒷모습→스타일→직전결과) 26컷 전부 준수. 비트 배정도 일치 — C05·C24(③) · C06·C07·C09(①) · C08·C12·C17(①②) · C10·C16·C20·C22(②) · C15(⑤) · C18(④) · C19(③④) |
| 한 컷 캐릭터 ref 3장 초과 | ✅ 통과 | 최대 2장(C08·C12·C13·C14·C17·C19) |
| `ref_siyeon_age7` · `ref_director` 오첨부 | ✅ 통과 | 26컷 ATTACHMENTS 블록에 **0회**. 금지 경고는 헤더·사용안내 2곳에 명시 |
| 첨부 경고 배너 위치 | ✅ 통과 | 문서 9행 — 제목 직후, 컷 프롬프트보다 앞 |
| 첨부 수 = 인물 ref 수 + 2 (직전결과 컷) | ✅ 통과 | C13(2+2=4) · C19(2+2=4) · C24(1+2=3) |
| 직전 결과 첨부 자기모순 | ❌ | **미달 #6** (C14, 5장) |

### F. ★CLAUDE.md 변경이력 재발 검사 (16건)

| 이력 항목 | 판정 | 근거 |
|---|---|---|
| **글자 배율 40%** (대사 컷 폭 하한) | ✅ 통과 | C08 4:3 → 하한 84% / 채택 88%(실 42%) · C18 3:4 → 하한 63% / 채택 84%(실 53%). **프롬프트가 폭을 건드리지 않으므로 하한이 유지된다** |
| **컷 안 텍스트 규칙**(15자·폭70%) | ✅ 통과 | 이 회차는 컷 안 텍스트 전량 오버레이 → 규칙 비대상. **새 위반 신설 없음** — 프롬프트 어디에도 "화면에 글자를 그리라"는 지시가 없다 |
| **전폭 상한 40%** | ✅ 통과 | 프롬프트에 `폭%`가 없어 설계값(본편 24.0% / 타이틀 포함 26.9%)을 변경할 수단 자체가 없다. 「칸새 가이드」도 *"폭%·정렬은 CSV 인자, §1 표를 그대로 쓴다"* 로 못박음 |
| **말풍선·SFX 자리 충돌**(ep01 C19 실패) | ⚠ 부분 | §5 13건 중 **12건 반영**. C18(#14 좌우 반대) 미해소 → **미달 #2**. C09(#7)는 대역 수치가 실제 텍스트를 못 덮음 → **미달 #3** |
| **칸 모양 열 누락**(ep01 30컷 무지정) | ✅ 통과 | 26/26 `PANEL FRAME:` 명시. 실패 대처표에 *"테두리가 전부 직사각으로 회귀 → PANEL FRAME 문장을 첫 문장으로"* 재발 대응까지 수록 |
| **컷 폭 전폭 회귀**(30컷 중 28컷 전폭) | ✅ 통과 | 설계 폭 46~100% 변주 유지 |
| **칸새 절대 픽셀 → 배수** | ✅ 통과 | 전 구간 L0~L4 **레벨**로 지정, 절대 픽셀 0건. `plan_gutters.py` 명령까지 완성형 제공 |
| **여백 예산 30~40%** | ✅ 통과 | 39.5% + 오프패널 5블록 재검산 경고 명시 |
| **빈 띠 규칙** | ✅ 통과(비대상) | 개별 생성 트랙이므로 요구하지 않음 — 요구했다면 오히려 오답 |
| **2패스 SFX 보존 지시 충돌** | ✅ 통과 | SFX 전량 오버레이 판정, 2패스 없음 |
| 나머지 조립 스크립트 이력 6건 | ✅ 통과(비대상) | 프롬프트 단계와 무관 |

### G. 연출·일관성

| 항목 | 판정 | 근거 |
|---|---|---|
| **좌우 일관성**(C06 앵커) | ✅ 통과 | C06 `LEFT/RIGHT LOCK - this panel sets the geography for the whole episode: the window is on the RIGHT, the girl is on the RIGHT, the interior opens to the LEFT` → C08 `mother LEFT, window and child RIGHT. Do not mirror` → C10 `mother LEFT. Do not mirror` → C17 `mother LEFT (in the fog), child RIGHT (outside it)` → C19 `father's hand LEFT, mother's hand RIGHT`. **5컷 전부 명시적 LOCK 문구** |
| **C12=C13=C14 매치컷** | ✅ 통과 | 자동 diff 결과 차이는 **3곳뿐**: ⓐ아이 각성 상태 문단 ⓑMATCH-CUT MASTER↔LOCK 문장 ⓒC14의 어깨선 한 줄. ⓑ는 마스터/추종 역할 분리라 필수, ⓒ는 설계표 C14 *"엄마의 어깨선만 조금 더 내려갔다"* 의 이행이다. **인물·시계·조명·방·테두리·광원 서술은 세 컷 문자열이 완전히 동일** |
| **C05↔C19 매치컷** | ✅ 통과 | 양쪽 `high-angle close shot … hands at the centre … seen from above`. C19에 `Same camera angle and same hand scale as the earlier panel` + C05 결과 첨부 + 전용 REFERENCE USE(`match them so the two panels read as a matched pair. Do not copy its fog density or its borderless treatment`) |
| **C10↔C11 세 레버 반전** | ✅ 통과 | 폭 100↔66(설계) · C10 무테 확장형 ↔ C11 `THINNEST and CRISPEST border in the sequence` · 역전 ↔ `NO fog and NO haze … not even in the background plane`. 사용안내 §5가 *"서로 첨부하지 않는다"* 까지 지시 |
| **C24 손 연속성** | ✅ 통과 | C19 결과 첨부 + `same skin tone, same knuckles, same charcoal-grey knit cuffs. Do not copy its composition` |
| 시연 **시선 프레임 밖** | ⚠ 부분 | C06·C08 `Her gaze always leaves the frame - she never meets the camera` ✅ / C09 방지문 부족 → **미달 #4** |
| 아빠 **정면 클로즈업 없음** | ✅ 통과 | C15 `strictly FROM BEHIND … no profile, no three-quarter turn, no reflection of his face anywhere` · C18 `THREE-QUARTER PROFILE ONLY … no pair of eyes facing the viewer`. 실패 대처표에도 재생성 지시 |
| 엄마 **온전한 정면 얼굴 1회(C17)** | ✅ 통과 | C08·C12·C13·C14 `do not show a full frontal face` · C16 `Do not render a clear, readable frontal face` · C20 `Her face is not visible at all` · C10 `Do not draw eyes, nose, mouth or any facial feature`. C22는 얼굴 컷이나 `everything above eye level falls away into darkness` 로 "온전한 정면"을 회피 — 설계 의도와 정합. C17만 `This is the one panel of the episode where her face is visible at all` 로 명시 |
| 엄마 **손 대표샷** | ✅ 통과 | C05·C19·C24 손 전용 서술 3회, 세 컷 소매·손 특징 문자열 동일 |
| **원장님 미등장** | ✅ 통과 | 26컷 어디에도 등장·첨부 없음 |
| 캐릭터 색 매 컷 반복 | ✅ 통과 | 시연 `pastel yellow top and mint-green bottoms` 6회 + C07 `pastel yellow cuff` / 엄마 `charcoal-grey knit sweater` 전 등장 컷 / 아빠 `dark knit sweater` 2컷 |
| 캐릭터 **머리 서술** | ❌ | **미달 #1** (시연 단발 ↔ ref 묶음머리) |
| 실루엣 차별(엄마↔시연 / 엄마↔아빠) | ⚠ 부분 | 현재는 bob↔ponytail로 갈리나 **ref와 어긋난 잘못된 차별**. 수정 시 엄마 쪽에 `no flyaway hairs` 보강 필요(미달 #1). C19 소매 겹침은 미달 #8 |

### H. 가드레일 (바이블 §6)

| 항목 | 판정 | 근거 |
|---|---|---|
| 아이를 불쌍하게 그리는 지시 | ✅ 통과 | **C12** `this is a child who cannot find sleep, not a machine for weeping` — tension-editor 검수 #3의 "소진 곡선" 판정을 문장으로 이행. **C13** `not asleep, only quiet` + 불쌍 금지. **C14** `simply open, quiet and unfocused` + 불쌍 금지. **C17** `She is peaceful and well; she is not pitiful, not fragile, not a victim`. 밤·울음 3컷과 클라이맥스 컷 모두 방어됨. C06·C07·C09에도 `not sad, not fragile, not pitiful` / `never distressed` |
| 아이의 유능함 유지 | ✅ 통과 | C06·C08 `She is calm and capable, absorbed in something of her own` · C07 `unhurried, curious and self-possessed` — 바이블 §6 "자기 세계에서 유능한 아이" 이행 |
| 어른의 감정 과장 | ✅ 통과 | C15 `not slumped, not theatrical` · C22 `worn but attentive, not despairing` — 신파 방향 차단 |
| 약품명·제품명 노출 | ✅ 통과 | 0건. C24 공책 `no marking`, 노트북 `no logos` |
| 실명 의료진·병원명 | ✅ 통과 | C01 `university hospital corridor` 일반명 + `no signage`. 의료진 인물 등장 0 |
| 진단서 판독 가능 정보 | ✅ 통과 | C03 `no readable letter, number, logo or stamp` |

### I. 대본 조건부 통과 조건 2건

| 조건 | 판정 | 근거 |
|---|---|---|
| **1. C25 클로저 4행 강제 개행이 조립에서 유지되도록 가로줄 간격 지시** | ✅ 통과 | `RULING LOCK: evenly spaced at roughly 9% of the image height apart, the first line sits at about 22% of the image height, and there are between 8 and 10 lines in total`. 조판 행간(30px × 1.70 = 51px ≈ 컷 높이의 9%)과 **수치가 맞물린다** — 4행이 가로줄 위에 정확히 앉는다 |
| **2-a. C12~C14 SFX 크기 점감(大→中→小)** | ✅ 통과(프롬프트 소관 부분) | 점감 자체는 오버레이(72/52/36px, 좌상단 앵커 고정)로 letterer가 결정론적으로 보장. **프롬프트의 책임은 자리 확보**이며 `The UPPER LEFT of the frame, from 20% to 40% height, is a plain unbroken dark wall` 이 3컷 동일 문장으로 박혔다 → 大(72px, 3자 216px)가 들어가도 배경 간섭 없음 |
| **2-b. C17 안개 밖 잠든 아이** | ✅ 통과 | `She is OUTSIDE the fog entirely - her body, her hair and the floor beneath her stay clear, warm and precisely rendered` + `LEFT/RIGHT LOCK: mother LEFT (in the fog), child RIGHT (outside it)` + 몸통 y40~75% 고정. **자책은 엄마의 것**이라는 대본 판정이 구도로 이행됨 |

---

## 재작업 대상 컷

| 심각도 | 컷 | 무엇을 |
|---|---|---|
| 🔴 | **C06 · C08 · C12 · C13 · C14 · C17** | 시연 머리 서술 6컷 일괄 교체 + 엄마 머리 서술에 `no flyaway hairs` 보강 (미달 #1) |
| 🟡 | **C18** | lit edge 대역을 58~78% width로 이동 (미달 #2) |
| 🟡 | **C09** | 하단 대역 18% → 24% + 아이컨택 방지문 1줄 추가 (미달 #3·#4) |
| 🟡 | **C20** | 입력창 세로 대역 26~36% 명시 (미달 #5) |
| 🟡 | **C14** | 첨부에서 C13 제거(5장 → 4장), `results` → `result` (미달 #6) |
| 🟢 | 문서 말미 | 폭%·정렬 CSV 전사 (미달 #7) |
| 🟢 | **C19** | 아빠 소매 질감·색 분리 (미달 #8) |

**재작업 컷 번호: C06 · C08 · C09 · C12 · C13 · C14 · C17 · C18 · C19 · C20 (10컷)**
나머지 16컷(T0 · C01 · C02 · C03 · C04 · C05 · C07 · C10 · C11 · C15 · C16 · C21 · C22 · C23 · C24 · C25)은 **수정 없이 통과.**

---

## 상위 설계 에스컬레이션 (panel-director · letterer)

프롬프트 수정만으로 닫히지 않는 **원본 문서 간 모순**이다. 고치지 않으면 2화에서 그대로 재발한다.

| # | 대상 | 내용 |
|---|---|---|
| 1 | `11_panel_plan.md` §1 C06 | 시연 「**단발**」 표기가 `10_character_ref_prompts.md` §1(낮은 묶음 + 잔머리 후광)과 충돌. **10번 문서가 ref 이미지의 진실원천**이므로 설계표를 정정해야 한다 |
| 2 | `12_lettering.md` §8 #14 ↔ `11_panel_plan.md` §1 C18 | 아빠의 좌우가 반대다(설계=왼쪽 / 레터링=오른쪽). 어느 쪽이 확정인지 정한 뒤 말풍선 x대역을 다시 계산해야 한다 |
| 3 | `12_lettering.md` §8 #4 ↔ §2 표 C09 | 저대비 대역을 "하단 15%"로 지시했으나 자기 문서의 텍스트 좌표가 y76%다. **15% ≠ 24%** — 지시값이 자기 좌표를 못 덮는다 |
| 4 | `11_panel_plan.md` §3 칸새 분포표 | 횟수 열 오기(L2: 11 → 12, L3: 3 → 2). 리스트는 정확하므로 표기만 정정 |


---

# 2차 검수 (v2) · 검수자 A

> 이 회차 2차 검수는 **서로 맥락을 공유하지 않는 검수자 2명**이 병렬로 수행했다. 아래 A · 그다음 B, 두 결과를 합친 결론은 문서 맨 끝 「2차 검수 합본 결론」에 있다.

검수: prompt-validator / 2026-08-21 · **2왕복째**
대상: `13_prompts.md` v2 (2580줄 · 26컷) · 수정 이력 절 대조
범위: 1차 미달 8건의 반영 여부 + 회귀 검사. A(설계값)·B(고정블록)는 1차 통과 + 팀리드 재확인분이므로 **표본 재확인만** 수행.

## 2차 판정: **조건부 통과**

**8건 전부 반영 ✅ · 회귀 0건 ✅ · 신규 지적 1건(🟡) + 1건(🟢).**

🔴은 완전히 닫혔다. 남은 것은 **#2 수정이 만든 문장 구조상의 자기모순 하나**다 — 값은 지시대로 `58% to 78%`로 들어갔으나, 그 값이 *"좌측 55% 안"* 을 설명하는 문장 안에 끼워져 **한 문장이 스스로를 부정한다.** 한 문장 재배열이면 끝나고 다른 컷에 파급이 없으므로 **재작업 요청이 아니라 조건부**로 낸다.

> **출고 조건: C18 `LIGHTING LOCK` 문장 1개 재배열. 그 외 25컷은 지금 그대로 생성 착수 가능.**

---

## ① 8건 반영 판정표 (문자열 단위 대조)

| # | 심각도 | 컷 | 지시값 | v2 실측 | 판정 |
|---|---|---|---|---|---|
| **1** | 🔴 | C06·C08·C12·C13·C14·C17 | SIYEON 문장 6컷 통일 교체 | 정규식 추출 결과 **변형 1종, 대상 정확히 6컷**. 문장: `SIYEON is four years old: a small round silhouette, deep brown-black hair gathered into one low short ponytail at the back with many loose baby hairs standing out from the crown and temples in a soft rough halo, no fringe and the forehead fully exposed, no glasses, a pastel yellow top and mint-green bottoms.` `bob-cut` **파일 전체 0회** | ✅ **완전 반영** |
| **1-정합** | 🔴 | 동상 | ref 확정값과 모순 없는가 | `10_character_ref_prompts.md` §1 4요소 전수 대조 — ⓐ낮은 짧은 묶음(`one low short ponytail at the back`) ⓑ잔머리 후광(`many loose baby hairs … from the crown and temples in a soft rough halo`) ⓒ앞머리 없음·이마 노출(`no fringe and the forehead fully exposed`) ⓓ짙은 갈흑색(`deep brown-black`). **4/4 일치, 모순 0** | ✅ |
| **1b** | 🔴 동반 | 9컷 | 엄마에 `smoothly gathered with no flyaway hairs` | **9컷 전부 확인** — C08(773) · C10(955) · C12(1126) · C13(1231) · C14(1335) · C16(1542) · C17(1634) · C20(1926) · C22(2100). ★**시연·엄마 동시 등장 4컷(C08·C12·C13·C14)과 클라이맥스 C17에 빠짐없이 들어갔다** — 두 인물이 한 프레임에 있을 때 「잔머리 후광 ↔ 잔머리 없음」으로 실루엣이 갈린다. 손 전용 컷(C05·C19·C24)에는 엄마 식별 블록 자체가 없으므로 대상 외 | ✅ **누락 0** |
| **2** | 🟡 | C18 | lit edge `58% to 78%` | 값은 **`from 58% to 78% of the frame width`** 로 정확히 들어갔다. `45% to 55%` 소멸 확인. 말풍선 3조각(x3~52%)과의 **좌표 겹침은 해소** — 58% > 52%, 여유 6%p | ✅ 값 반영 / ⚠ **문장 구조 결함 — 신규 #A** |
| **3** | 🟡 | C09 | `LOWER 24%` | `Keep the LOWER 24% of the frame - below the lashes, across the cheek -`. 하단 24% = **y76~100%** → `12_lettering.md` §2 표 C09 나레이션 시작점 **y76%** 를 정확히 덮는다(둘째 줄 y85%도 포함). 상류 문서도 15%→24%로 정정됨을 확인 | ✅ **완전 반영** |
| **4** | 🟡 | C09 | 아이컨택 차단문 | `She does NOT make eye contact with the viewer. Her eyes are focused far beyond the camera plane, not on it - the pupils are not aimed at the lens.` 지시 문장과 동일. 기존 `focus passes straight THROUGH the viewer` 와 같은 방향이라 충돌 없음 | ✅ **완전 반영** |
| **5** | 🟡 | C20 | 입력창 `26% to 36%` | `The empty search input box occupies the horizontal band from 26% to 36% of the frame height, its content LEFT-ALIGNED, with the blinking cursor at the left end of the field.` 검색어 오버레이 y30%가 이 대역의 정중앙에 앉는다. 화면 `UPPER 55%` 는 유지되어 §8 #8과도 정합 | ✅ **완전 반영** |
| **6** | 🟡 | C14 | 첨부 5→4, 단수화 | ATTACHMENTS `Image 1~4`, C13 제거 확인(**att=4**). REFERENCE USE `The attached previous panel result defines…` **단수**. MATCH-CUT LOCK `reproduce the attached previous result` **단수**. §4 사용안내 3)도 `C13이 아니라 **C12 결과만** 첨부한다` 로 갱신 — **문서 자기모순 소멸** | ✅ **완전 반영** |
| **7** | 🟢 | 전 컷 | 폭%·정렬 CSV 전사 | 「조립 인계 CSV」 절 신설, **26행 전량**. `11_panel_plan.md` §1과 전수 대조 결과 폭%·정렬 **26/26 일치, 변경값 0** (전폭 6컷/25 = 24.0% 유지 → 상한 40% 그대로) | ✅ **완전 반영** |
| **8** | 🟢 | C19 | 아빠 소매 분리 | `the cuff of a coarse dark navy knit with a visibly thicker rib cuff`. 엄마 `charcoal-grey knit sweater` 와 색(네이비↔차콜)·질감(coarse rib↔plain)으로 갈림 | ✅ 반영 / 🟢 **표현 중복 — 신규 #B** |
| 9 | 🟢 | C11·C24·C25 | 수정 없음(승인) | 안개 override 3컷 유지 확인 | ✅ 판정대로 |
| 10 | 🟢 | — | 상류 정정 | `11_panel_plan.md` §3 횟수 열 L2 11→12 · L3 3→2 정정 확인 | ✅ 상류 반영 |

**반영률 8/8 (100%). 미반영 0건.**

### 상류 문서 정정 확인

| 문서 | 정정 | 확인 |
|---|---|---|
| `11_panel_plan.md` §1 C06 · §7 인계메모4 | 「단발」 → 「낮은 묶음머리 + 잔머리 후광(앞머리 없음·이마 노출)」 | ✅ §10 정정 이력에 사유·오염 경로까지 기록. **"외형의 단일 진실원천은 `10_character_ref_prompts.md`"** 원칙 명문화 — 2화 재발 방지 장치로 유효 |
| `11_panel_plan.md` §3 | 칸새 횟수 열 L2 11→12 · L3 3→2 | ✅ |
| `12_lettering.md` §5 #7 · §8 지시4 | C09 하단 15% → 24% | ✅ §10 정정 이력 기록. 자기모순(§8 지시 ↔ §2 좌표) 해소 |

---

## ② 회귀 검사

| 검사 | 방법 | 결과 |
|---|---|---|
| **C12·C13·C14 매치컷 동일성** | 세 PANEL 블록 자동 diff(n=0) | **차이 3곳뿐 — v1과 동일한 3곳이며 전부 설계 지정 사항이다.** ⓐ아이 각성 상태 문단 ⓑMATCH-CUT MASTER(C12) ↔ LOCK(C13·C14) ⓒC14의 어깨선 한 줄(설계표 C14 「엄마의 어깨선만 조금 더 내려갔다」). ★**새로 넣은 SIYEON 6줄과 MOTHER 3줄이 세 컷에서 문자열 완전 동일** — diff에 단 한 줄도 뜨지 않았다. 시계 대역(6~16%)·좌상단 벽(20~40%)·광원·방·테두리 서술도 전부 동일. **매치컷 파손 0** |
| C13↔C14 단수/복수 | 동상 diff | v1의 `results`(복수) 잔재 없음 — 두 컷 모두 `previous result`. diff에 해당 줄이 뜨지 않음 = 동일 ✅ |
| **비율 26컷** | 첫 줄 자동 추출 | 26/26 v1과 동일, 설계표 일치. 변경 0 |
| **안개 강도 26컷** | 다이얼 문구 카운트 | 26/26 v1과 동일. 강도1 = 9컷 / 강도2 = C04·C05·C17 / 역전 = C10 / nofog override = C11·C24·C25. **강도2+역전 본편 4컷 유지** |
| **칸 모양** | `PANEL FRAME:` 존재 | 25/25(T0는 v1과 같이 `No panel border at all` 서술형). 변경 0 |
| **앵글/거리** | 각 PANEL 첫 문장 | 26/26 v1과 동일. 변경 0 |
| **letterer 확정 좌표 (#2·#3·#5 외)** | 전 컷 `\d+%` 전수 추출 후 v1 대조 | **변동 3컷뿐이며 전부 지시된 것.** C09 `18%`→`24%` · C18 `45,55`→`58,78` · C20 `26,36` 신규. 나머지 23컷의 퍼센트 값 **완전 동일** — T0(28·64) · C01(25) · C02(30) · C03(20·35) · C04(35·30·32) · C05(28) · C06(62·46) · C07(55·8·34) · C08(48·55) · C10(54·34) · C11(24) · C12~C14(6·16·20·40) · C15(25·65·0·22·70·100) · C16(2·46·18·34·54·98·27·43·20·80·2·18·46·54) · C17(40·75·12·30) · C19(28) · C21(40·62·25) · C22(30·85·25) · C23(3) · C25(9·22) |
| **첨부 서수·장수** | ATTACHMENTS 자동 카운트 | C14만 5→4. **나머지 25컷 v1과 동일.** 캐릭터 ref 최대 2장 유지, `ref_siyeon_age7`·`ref_director` 첨부 **0회** |
| **REFERENCE USE 가드** | 블록 존재 | 26/26 유지 |
| **NO LETTERING** | 블록 존재 | 26/26 유지 |
| 가드레일 문장 | 불쌍 금지문 | C12 `not a machine for weeping` · C13 · C14 · C17 `not pitiful, not fragile, not a victim` 전부 잔존. SIYEON 문장 교체 과정에서 **삭제된 가드레일 0건** |
| 조립 CSV 신설로 인한 설계값 변경 | §1 전수 대조 | **변경 0** — 순수 전사 |

**회귀 0건.** 지시되지 않은 변경은 발견되지 않았다.

---

## ③ 신규 지적 (2건)

| # | 컷 | 심각도 | 지적 | 수정 지시 |
|---|---|---|---|---|
| **A** | **C18** | 🟡 | **#2 수정이 한 문장 안에서 자기모순을 만들었다.** v2 현재 문장: *"the left 55% of the frame is a very dark, flat, low-contrast area — his silhouette reads there as an almost tonally uniform dark mass, **with only the faint lit edge of his jaw and shoulder marking him out**, and that lit edge sits **from 58% to 78%** of the frame width. No highlights … anywhere in that left 55%."* → **"좌측 55% 안에서 그를 드러내는 유일한 것이 lit edge인데, 그 lit edge는 58~78%(= 좌측 55% 바깥)에 있다"** 로 읽힌다. 값 자체는 옳지만 **소속 절이 틀렸다.** 모델이 이 문장을 좌측 55% 안 어딘가에 lit edge를 그리라는 뜻으로 되돌리면 #2를 고친 의미가 사라진다 | 문장을 **두 문장으로 분리**해 소속을 끊는다: `LIGHTING LOCK: the LEFT 55% of the frame — from the left edge to 55% width — is a very dark, flat, low-contrast area with no highlights, no patterned background and no props; his body reads there as an almost tonally uniform dark mass.` / `The ONLY lit edge anywhere in this panel is the line of his jaw and shoulder, and it sits between 58% and 78% of the frame width.` (수치·좌우·설계값 변경 없음, 문장 재배열만) |
| **B** | C19 · 엄마 9컷 | 🟢 | 표현 중복 2건. ⓐC19 `the cuff of a coarse dark navy knit with a visibly thicker rib cuff` — `cuff … rib cuff` 로 같은 말이 두 번. ⓑ엄마 `hair gathered in a single low ponytail, smoothly gathered with no flyaway hairs` — `gathered` 두 번. **의미 손상은 없고 모델도 오해하지 않는다.** 다듬으면 지시 밀도가 올라간다 | ⓐ→ `at the wrist, a coarse dark navy knit with a visibly thick ribbed cuff` / ⓑ→ `hair pulled back into a single low ponytail, smooth and tidy with no flyaway hairs` (9컷 동일 교체 — 문자열 통일 유지 필수) |

> **B는 출고 차단 사유가 아니다.** A만 고치면 26컷 전량 생성 착수 가능하다.

---

## 최종 판정: **조건부 통과**

| 항목 | 값 |
|---|---|
| 1차 미달 반영 | **8 / 8 (100%)** |
| 미반영 | **0건** |
| 회귀 | **0건** |
| 신규 지적 | 🟡 1건(C18) · 🟢 1건(C19 + 엄마 9컷 표현) |
| 🔴 잔여 | **0건** |
| **출고 조건** | **C18 `LIGHTING LOCK` 문장 재배열 1건.** 완료 시 별도 검수 없이 출고 가능(수치 변경이 아니라 절 분리이므로 회귀 위험 없음) |
| **즉시 생성 착수 가능 컷** | **25컷** — T0 · C01~C17 · C19~C25 |
| 재작업 컷 | **C18 1컷** |

### 2왕복 총평

1차에서 잡은 🔴 한 건이 **6컷 프롬프트 + 상류 설계표 2곳**을 동시에 오염시키고 있었고, v2는 그것을 프롬프트뿐 아니라 **오염원인 `11_panel_plan.md` §1까지 거슬러 올라가 닫았다.** 「외형의 단일 진실원천은 `10_character_ref_prompts.md`」라는 원칙이 §10에 명문화된 것이 이번 왕복의 실질 성과다 — 2화에서 같은 실패가 재발하지 않는다.

동시에 이번 왕복은 **"한 차원을 고치다 다른 차원이 무너지는"** 이 파이프라인의 대표 실패 모드가 실제로 발생하지 않았음을 확인했다. 6컷에 9줄짜리 문장을 새로 심고도 C12·C13·C14 매치컷의 diff는 v1과 **글자 하나까지 같은 3곳**에 머물렀고, 23컷의 letterer 좌표는 단 하나도 흔들리지 않았다.

신규 지적 A는 그 예외다 — 수치는 맞게 넣었으나 **넣은 자리가 틀렸다.** 값만 보는 검수였다면 통과시켰을 유형이므로, 3왕복째에는 **"값이 들어갔는가"가 아니라 "그 값이 옳은 절에 속했는가"** 까지 보는 것이 맞다.

**왕복 2회 종료. 3왕복 상한(3회)까지 여유 1회.**

---

# 2차 검수 (v2) · 검수자 B (독립 투입 · ③④ 판정 포함)

검수: prompt-validator (독립 투입) / 2026-08-21 · 2왕복째
대상: `13_prompts.md` (2580줄 · 26컷 · v2)
범위: ① 1차 8건 반영 여부 ② 회귀 ③ C14 어깨 문장 판정 ④ 에스컬레이션 #2 절충 판정
(1차에서 전 항목 통과한 A·B·H·I는 재검수 대상 아님. 단 A의 비율·안개·칸 모양은 회귀 검사로 전량 재대조했다)

## 판정: **조건부 통과**

**1차 8건 = 8건 전부 반영 확인(미반영 0).**
그러나 **수정 과정에서 새로 생긴 미달 3건**이 있다. 전부 한 줄 교체로 닫히고 설계값 변경이 없다.
**3건을 고치기 전에는 26장 생성에 착수하지 마라.** 고친 뒤에는 재검수 없이 문자열 대조만으로 통과다.

🔴 0건 · 🟡 **3건** · 🟢 2건

---

## ① 8건 반영 판정표

| # | 심각도 | 지시 문자열 | v2 실제 | 위치 | 판정 |
|---|---|---|---|---|---|
| **1** | 🔴 | 시연 서술 6컷 통일 교체 | `SIYEON is four years old: … one low short ponytail at the back with many loose baby hairs … soft rough halo, no fringe and the forehead fully exposed …` | 600·778·1131·1236·1340·1641 (6건, 고유 문자열 1종) | ✅ **반영** |
| **1b** | 🔴 동반 | 엄마에 `no flyaway hairs` 보강 | `smoothly gathered with no flyaway hairs` | 774·956·1127·1232·1336·1543·1635·1927·2101 (엄마 전신 서술 9컷 = C08·C10·C12·C13·C14·C16·C17·C20·C22 **전량**) | ✅ **반영** |
| **2** | 🟡 | C18 lit edge → `58% to 78%` | `that lit edge sits from 58% to 78% of the frame width` | 1743 | ⚠ **수치는 반영, 문장 구성이 깨졌다 → 신규 #A** |
| **3** | 🟡 | C09 하단 `18%` → `24%` | `Keep the LOWER 24% of the frame - below the lashes, across the cheek -` | 880 | ✅ **반영** (지시 문자열과 완전 일치) |
| **4** | 🟡 | C09 아이컨택 차단문 | `She does NOT make eye contact with the viewer. Her eyes are focused far beyond the camera plane, not on it - the pupils are not aimed at the lens.` | 873~874 | ✅ **반영** |
| **5** | 🟡 | C20 입력창 `26% to 36%` | `The empty search input box occupies the horizontal band from 26% to 36% of the frame height, its content LEFT-ALIGNED, with the blinking cursor at the left end of the field.` | 1939~1941 | ✅ **반영** (지시 문자열 전문 일치) |
| **6** | 🟡 | C14 첨부 5→4장, `results`→`result` | 헤더 `**첨부 (4장):**` · ATTACHMENTS Image 1~4(C13 없음) · `reproduce the attached previous result with pixel-identical framing` | 1293·1295~1300·1402 | ✅ **반영**. §4 사용안내 3) 「C13이 아니라 C12 결과만 첨부한다」도 일치 |
| **7** | 🟢 | 폭%·정렬 CSV 26행 전사 | `### 조립 인계 CSV` + 26행 csv 블록 | 2455~2487 | ✅ **반영 · 전사 정확도 26/26 검증** (`11_panel_plan.md` §1 폭%·정렬 열과 전량 일치, 변경값 0) |
| **8** | 🟢 | C19 아빠 소매 분리 | `the cuff of a coarse dark navy knit with a visibly thicker rib cuff` | 1828 | ⚠ **반영됐으나 ref 이미지와 충돌 → 신규 #B** |
| 9 | 🟢 | 안개 override 유지 | 수정 없음 | — | ✅ 의도적 예외 승인대로 |
| 10 | 🟢 | 칸새 표 — 프롬프트 무수정 | 수정 없음 | — | ✅ (상류 `11_panel_plan.md` §3 정정 완료 확인) |

**소계: 지시 8건 중 미반영 0건.** 단 #2·#8은 반영 방식에 결함이 남았다(아래 ②).

---

## ② 회귀 검사

### 통과 (v1 상태 보존 확인)

| 검사 축 | 방법 | 결과 |
|---|---|---|
| **컷 비율 26/26** | 헤더 `**비율:**` 26행 전수 추출 → `11_panel_plan.md` §1 `컷 비율` 열 대조 | ✅ **변경 0건** (3:4×9 · 4:3×6 · 9:16×6 · 1:1×4 · 3:1×1) |
| **칸 모양 26/26** | 헤더 `칸 모양` 열 + 본문 `PANEL FRAME:` | ✅ **전 컷 비어 있지 않음.** 문구 변경 0건 |
| **안개 강도 26/26** | 헤더 `안개:` 값 대조 | ✅ 강도1 = C03·C06·C07·C08·C09·C16·C18·C19·C23 / 강도2 = C04·C05·C17 / 역전 = C10. **1차 판정과 동일, 본편 상한 4컷 유지** |
| **letterer 확정 좌표 20건** | 1차 C절 통과 좌표 전수 재grep | ✅ **지시 외 컷에서 변경 0건.** C03 20% · C04 35/30/32% · C05·C19 28% · C06 62/46% · C07 8~34% · C08 48/55% · C10 54/34% · C11 하단24% · C12~14 6~16%·20~40% · C15 25~65/0~22/70~100% · C16 2~46/54~98/46~54% · C17 12~30/40~75% · C21 40~62/25/25% · C22 30~85/25% · C25 9%·22%·8~10줄 · T0 28~64% — **전부 원값** |
| **고정 블록 3종** | (팀리드 기계 검증 결과 인용) | ✅ 26컷 단일 해시 유지 |
| **좌우 LOCK 5컷** | C06·C08·C10·C17·C19 | ✅ 전부 유지. C19 `father's hand LEFT, mother's hand RIGHT` 유지 |
| **매치컷 3쌍** | C12=C13=C14 / C05↔C19 / C10↔C11 | ✅ 절차·첨부 규칙 유지. C14 첨부 축소가 §4 안내와 정합 |
| **전폭(100%) 비율** | 신규 CSV 기준 재계산 | ✅ T0·C03·C04·C10·C16·C17 = 6/26 = **23.1%** (상한 40% 이내) |
| **글자 배율 하한** | 대사 컷 C08(88%)·C18(84%) | ✅ CSV 전사값이 설계값과 동일 → 하한 유지 |

### 신규 미달 (v2 수정이 만든 것)

| # | 컷 | 심각도 | 지적 | 위치 | 수정 지시 |
|---|---|---|---|---|---|
| **A** | **C18** | 🟡 | **LIGHTING LOCK 문장이 자기모순이 됐다.** 현재 문장은 `the left 55% of the frame is a very dark, flat, low-contrast area - his silhouette reads **there** as an almost tonally uniform dark mass, **with only the faint lit edge of his jaw and shoulder marking him out**, and that lit edge sits from 58% to 78% of the frame width.` — 58~78%를 **「좌측 55%」를 서술하는 절 안에** 끼워 넣었다. 좌측 55% 안에서 그를 드러내는 것이 lit edge라고 해놓고, 그 lit edge가 좌측 55% 밖에 있다고 한다. 게다가 바로 다음 문장이 `No highlights … anywhere in that left 55%`다. **모델은 이 충돌을 둘 중 하나로 해소한다** — lit edge를 55% 안으로 되돌리면(더 짧은 경로) 1차 #2가 그대로 부활해 말풍선 3조각(x3~52%)이 아빠의 유일한 시각 정보를 덮는다. 수치만 갈아끼우고 문장 구조를 손보지 않은 결과다 | 1740~1745 | LIGHTING LOCK을 **두 문장으로 분리**한다: `LIGHTING LOCK: the left 55% of the frame is a very dark, flat, low-contrast area with no highlights, no patterned background and no props - his back and body mass read there as an almost tonally uniform dark shape.` / `His head is turned to the right, so the ONLY lit contour in the panel - the edge of his jaw and his near shoulder - falls between 58% and 78% of the frame width. Nothing else in the panel catches light.` 덧붙여 `He occupies the LEFT side of the frame.` 를 `His body mass and back fill the LEFT side of the frame, while his head and jaw sit in the right half.` 로 고쳐 **몸=왼쪽 / 얼굴 정보=오른쪽**을 모델이 오해할 수 없게 한다 |
| **B** | **C19** | 🟡 | **1차 🔴#1과 똑같은 실패 클래스가 재발했다 — 프롬프트 문장이 첨부될 ref 이미지와 충돌한다.** v2는 아빠 소매를 `a coarse dark **navy** knit` 로 바꿨는데, 실제 첨부되는 `ref_dad.png`의 확정 의상은 **`a dark slate grey round-neck knit sweater and deep navy cotton trousers`** (`10_character_ref_prompts.md` L534~535·L628)다. **네이비는 아빠의 바지 색이지 니트 색이 아니다.** 게다가 같은 문서 L825 체크리스트는 아빠 뒷모습의 동일인 판정 기준을 **「니트 색」**으로 못박았다 — 여기서 색이 갈리면 C15·C18(슬레이트 그레이 계열)과 C19가 다른 옷이 된다. 실루엣 차별이라는 목적은 **질감(coarse·thicker rib)만으로 이미 달성**되므로 색까지 바꿀 필요가 없었다 | 1828 | `the cuff of a coarse dark slate-grey knit with a visibly thicker ribbed cuff` 로 교체(색은 ref로 되돌리고 질감 분리만 남긴다). 엄마 소매는 `charcoal-grey knit sweater`(매끈·얇은 커프)로 그대로 두면 **거친 짜임 + 두꺼운 골지 커프 vs 매끈한 차콜 니트**로 갈린다 |
| **C** | **본문 1395행** | 🟡 | **🔴#1의 오염원이 이 문서 안에 그대로 남아 있다.** 「배치 2 종료 체크포인트」의 인물 상태 줄이 여전히 `시연 - 만 4세, 파스텔 노랑 상의·민트 하의, **단발**, 안경 없음` 이다. 코드블록 밖이라 이미지 모델에는 안 가지만, 이 블록은 **2화·continuity-keeper가 읽는 인계 기록**이고 1차에서 6컷을 오염시킨 것이 바로 이 표기다. 상류 `11_panel_plan.md` §1 C06은 정정됐는데 이 문서만 남았다. 퍼블릭 공개 시 정정된 설계표와 정면으로 어긋난 기록이 함께 나간다 | 1395 | `단발` → `낮은 묶음머리 + 잔머리 후광(앞머리 없음·이마 노출)` 로 교체. 같은 줄의 엄마 `하나 묶음`에도 `잔머리 없이 매끈하게` 를 덧붙여 실루엣 차별을 인계 기록에 남긴다 |

### 🟢 (수정 권고 · 차단 아님)

| # | 대상 | 내용 |
|---|---|---|
| D | C14 | 어깨 드롭이 **수치로 한정돼 있지 않다**(`a little lower`). 픽셀 매치컷 트리오에서 유일하게 허용된 변화이므로 폭을 묶어두는 편이 안전하다 — `dropped a little lower … - no more than about 2% of the frame height, with her head position, her scale and her feet unchanged` 정도. LOCK 문장이 이미 범위를 열거해 막고 있어 차단 사유는 아니다 |
| E | C15·C18 | 아빠 의상이 `a dark knit sweater`로 뭉개져 있다. #B를 고치는 김에 두 컷도 `a dark slate-grey knit sweater`로 ref와 맞춰두면 세 컷이 한 벌이 된다 |

---

## ③ ★C14 어깨 문장 판정

> `The mother's shoulder line has dropped a little lower than in the previous panels - this is the only change in the adult.` (1343~1344행)

### 판정: **수용 — 유지한다. 삭제하지 않는다.**

**「설계에 없던 변화」라는 전제가 사실과 다르다.** 이 문장은 설계표에 **명시돼 있다.**

| 근거 | 원문 |
|---|---|
| **`11_panel_plan.md` L147 — §1 컷 설계표 C14 행 (장면 열)** | *"**완전히 동일한 구도.** 아이는 이미 지쳐 눈만 뜨고 있다. **엄마의 어깨선만 조금 더 내려갔다.** 벽시계 `05:10`"* |

C14 행은 「어깨선**만** 조금 더」라고 **범위 한정 조사까지 붙여** 이 변화를 지정했다. prompt-smith는 설계를 이행한 것이고, 문장 말미의 `this is the only change in the adult` 는 설계표의 「만」을 그대로 옮긴 것이다.

**기각 논거로 인용된 두 문장은 C14의 근거가 아니다.**

1. **「변하는 것: 시계 숫자 · 아이의 각성 상태만」은 `11_panel_plan.md` L146 — C13 행의 인물 열**이다. C14 행(L147)의 인물 열은 그냥 「동일」이고, 변화 서술은 장면 열에 따로 적혀 있다. **C13에 걸린 제약을 C14에 적용한 것이 착오다.**
2. **`12_lettering.md` L372의 인용문**은 letterer가 C13 행 문구를 트리오 전체로 **일반화해 부연한 것**이고, 그 단락의 논지는 어깨선이 아니라 **「2패스 SFX 재생성을 세 번 돌리면 세 컷이 각각 다르게 미세 재생성된다」**는 공정 위험이다. letterer는 컷 구도의 확정 권한자가 아니다 — 에스컬레이션 #2에서 좌우 확정 권한을 `11_panel_plan.md`에 준 것과 **같은 기준**을 여기에도 적용해야 일관된다.

**「매치컷이 흔들린다」는 위험은 v2가 이미 닫아 놓았다.** 이 문장은 열린 재량이 아니라 **명시적 화이트리스트**로 묶여 있다.

```
MATCH-CUT LOCK: reproduce the attached previous result with pixel-identical
framing - same camera position, same figure position and scale, same clock
position, same light, same room. The ONLY things that change are the child's
state and the small drop in the mother's shoulder line described above. Do not
re-stage, re-crop, re-light or redraw anything else.
```

허용 목록이 2개로 **닫혀 있고**, 그 뒤에 `Do not re-stage, re-crop, re-light or redraw anything else` 가 붙는다. 어깨선 하강은 **프레이밍이 아니라 잠긴 프레임 안의 포즈 미세 변화**이므로 `same figure position and scale` 과도 충돌하지 않는다. 「이 컷은 다시 연출해도 된다」로 읽힐 여지는 이 문장 구조에서 나오지 않는다.

**연출적으로도 이쪽이 옳다.** 벽시계 숫자는 오버레이라 **그림에 그려지지 않는다**(세 컷 모두 `display panel is COMPLETELY BLANK`). 즉 이미지만 놓고 보면 트리오의 시간 경과를 이미지 안에서 나르는 것은 아이의 각성 상태 하나뿐이고, 아이는 「울다 → 그침 → 지쳐 눈만 뜸」으로 이미 **잦아드는 방향**이다. 어른 쪽에 아무 변화가 없으면 세 컷은 「아이가 조용해졌다」로 읽혀 나레이션 〈일주일에 닷새〉의 **누적**이 그림에서 사라진다. 어깨선 2%가 그 누적을 진다.

### 설계 문서 반영: **불필요.** 이미 `11_panel_plan.md` L147에 있다.

다만 **문서 간 국소 충돌은 정리해야 한다** → 아래 에스컬레이션 #5(🟢).
그리고 **#D(수치 한정)**를 반영하면 「정지된 반복 위의 통제된 1변수」가 되어 위험이 실질적으로 0이 된다.

---

## ④ 에스컬레이션 #2 절충 판정 (C18 좌우 모순)

### 판정: **절충안 자체는 유효하다 — 두 원본을 모두 만족한다. 단 현재 문장 구성으로는 성립하지 않는다(신규 #A).**

| 원본 | 요구 | 절충안이 만족하는가 |
|---|---|---|
| `11_panel_plan.md` §1 C18 | **아빠=화면 왼쪽** (반측면, 정면 금지) | ✅ 몸통·등이 좌측을 채우고 좌측 55%가 그의 어두운 덩어리로 읽힌다. 좌우 배치의 실체가 바뀌지 않는다 |
| `12_lettering.md` §8 #14 | **옆얼굴 실루엣은 우측에** — 말풍선 3조각(x3~52%)이 가리지 않게 | ✅ 이 지시의 **목적은 「읽을 수 있는 인물 정보가 말풍선에 안 덮이는 것」**이다. C18에서 그 정보는 오직 lit jaw·shoulder edge이고(설계표 자신이 *"어둠 속, 어깨선과 턱선만"*이라 썼다), 그것이 58~78%로 가면 목적이 달성된다 |

**절충안이 두 원본보다 나은 지점도 있다.** `12_lettering.md` §4-2는 말풍선 ①-b·②에 **꼬리를 아빠 입 쪽으로** 붙인다. 아빠가 온전히 좌측(x~20%)에 있으면 꼬리가 말풍선 자신의 뒤쪽·좌측을 향해 꺾여 어색해진다. 머리·턱이 x58~78%에 있으면 꼬리가 x49→65로 자연스럽게 오른쪽을 향한다. **꼬리 지오메트리까지 절충안이 해소한다.**

**단 하나의 조건:** 현재 프롬프트 문장은 lit edge를 「좌측 55%」 서술 절 안에 넣어 자기모순을 만들었다(#A). **#A를 고치기 전까지 이 절충은 종이 위에서만 유효하고 모델에게는 전달되지 않는다.**

→ **#A 수정 후 에스컬레이션 #2를 종결 처리한다.** 상류 문서 정정은 불필요하되, 재발 방지를 위해 아래 #6을 남긴다.

---

## 재작업 대상 (3건 · 전부 한 줄)

| 심각도 | 위치 | 무엇을 |
|---|---|---|
| 🟡 | **C18** (1740~1745) | LIGHTING LOCK 2문장 분리 + `He occupies the LEFT side` 문장 정밀화 (#A) |
| 🟡 | **C19** (1828) | `dark navy knit` → `dark slate-grey knit` (ref 복귀, 질감 분리는 유지) (#B) |
| 🟡 | **본문 1395행** | 체크포인트 인물 상태 `단발` → `낮은 묶음머리 + 잔머리 후광` (#C) |
| 🟢 | C14 (1343) | 어깨 드롭에 수치 한정 1구 추가 (#D) |
| 🟢 | C15·C18 | 아빠 니트를 `dark slate-grey`로 통일 (#E) |

**나머지 23컷은 수정 없이 통과.** 고정 블록·좌표·설계값은 손대지 말 것.

---

## 상위 설계 에스컬레이션 (추가 2건)

1차 에스컬레이션 4건 중 #1·#3·#4는 정정 완료를 확인했다. #2는 위 ④로 **프롬프트 수준 종결**(문서 정정 불요).

| # | 대상 | 내용 |
|---|---|---|
| **5** (신규 🟢) | `11_panel_plan.md` §1 C13 행(L146) ↔ C14 행(L147) | C13 행이 *"변하는 것: 시계 숫자 · 아이의 각성 상태만"* 이라 쓰는데, C14 행은 *"엄마의 어깨선만 조금 더 내려갔다"* 를 추가한다. **두 행 모두 옳지만, C13 행의 문구가 트리오 전체 규칙처럼 읽혀 실제로 2차 검수에서 오독을 유발했다.** C13 행을 *"변하는 것: 시계 숫자 · 아이의 각성 상태 (C14에서 여기에 엄마 어깨선 1건이 추가된다)"* 로 정정해 트리오의 허용 변수 목록을 한 곳에 모을 것. 2화 이후 매치컷에서 같은 오독이 재발한다 |
| **6** (신규 🟢) | `12_lettering.md` §8 #14 | C18 지시를 *"옆얼굴 실루엣은 우측에"* → *"**빛 받는 턱선·어깨선(인물의 유일한 판독 정보)은 x58~78%**. 인물의 몸통 덩어리는 좌측(설계표 확정)"* 로 정정. 현재 표기를 그대로 두면 2화에서 같은 좌우 충돌이 다시 올라온다 |

---

# 2차 검수 합본 결론 (검수자 A + B)

두 검수자는 맥락을 공유하지 않고 병렬로 v2를 대조했다.

## 일치한 것

| 항목 | A | B |
|---|---|---|
| 1차 8건 반영 | 8/8 · 미반영 0 | 8/8 · 미반영 0 |
| 설계값(비율·앵글·안개·칸 모양) 회귀 | 0건 | 0건 |
| letterer 좌표 회귀 | 지시 3컷 외 변동 0 | 지시 3컷 외 변동 0 |
| 고정 블록 3종 | 유지 | 유지 |
| **C18 LIGHTING LOCK 문장 자기모순** | 🟡 신규 A | 🟡 신규 A |

**C18 지적은 두 검수자가 독립적으로 같은 결론에 도달했다.** 재작업 확정.

## 갈린 것 — B만 발견 (2건, 둘 다 채택)

| # | 내용 | A의 처리 | 판정 |
|---|---|---|---|
| **B-#B** | C19 아빠 소매 `dark navy knit` ↔ `ref_dad.png` 확정값 `dark slate grey knit sweater` (`10_character_ref_prompts.md` L534·L628). 네이비는 **바지** 색이다 | A는 이를 「엄마 차콜과 색으로 갈린다 ✅」로 통과시키고, 어법 중복만 🟢으로 지적했다 — **ref 이미지와의 대조를 하지 않았다** | **B 채택.** 1차 🔴#1과 동일한 「프롬프트 문장 ↔ 첨부 ref 충돌」 클래스이고, 같은 문서 L825가 아빠 동일인 판정 기준을 「니트 색」으로 못박고 있다. 🟡 |
| **B-#C** | 본문 1395행 「배치 2 종료 체크포인트」에 `단발` 잔존 — 🔴#1의 오염원이 이 문서 안에 남아 있다 | 미발견 (코드블록만 스캔) | **B 채택.** 상류 `11_panel_plan.md`는 정정됐는데 이 문서만 어긋난 채 퍼블릭 공개된다. 2화 인계 기록이므로 재발원. 🟡 |

> A의 🟢 지적(어법 중복 `cuff … rib cuff` / `gathered` 2회)은 유효하다. **B-#B를 반영하면서 같이 다듬으면 한 번에 닫힌다.**

## ③ C14 어깨 문장 · ④ 에스컬레이션 #2 절충

A는 이 두 판정을 수행하지 않았다(범위 밖). **B의 판정을 확정으로 채택한다.**

- **③ 어깨 문장: 수용 — 유지.** 근거는 `11_panel_plan.md` **L147 C14 행**에 「엄마의 어깨선만 조금 더 내려갔다」가 명시돼 있다는 것. 기각 논거로 인용된 「변하는 것: 시계 숫자·아이의 각성 상태만」은 **L146 C13 행**의 문구이지 C14의 제약이 아니다. 설계 문서 반영 불요. → 상세는 B §③
- **④ C18 절충: 유효.** 두 원본의 요구를 실질적으로 모두 만족하며, 말풍선 꼬리 지오메트리까지 해소한다. **단 신규 #A를 고쳐야 모델에게 전달된다.** → 상세는 B §④

## 최종 판정: **조건부 통과**

| 항목 | 값 |
|---|---|
| 1차 미달 반영 | **8 / 8 (100%)** · 미반영 **0건** |
| 설계값·좌표 회귀 | **0건** |
| 🔴 잔여 | **0건** |
| 🟡 신규 | **3건** — #A(C18 문장 분리) · #B(C19 니트 색 ref 복귀) · #C(1395행 「단발」) |
| 🟢 권고 | 2건 — #D(C14 어깨 드롭 수치 한정) · #E(C15·C18 니트 색 통일) + A의 어법 다듬기 |
| **출고 조건** | 🟡 **3건 수정.** 전부 한 줄 교체이며 설계값·좌표·고정 블록에 파급 없음 |
| **재작업 대상** | **C18 · C19 · 본문 1395행** |
| **수정 없이 생성 착수 가능** | **24컷** (T0 · C01~C17 · C20~C25) |

수정 후 별도 3왕복 검수는 불필요하다 — **지정된 3개 문자열이 들어갔는지 확인하는 것으로 종결한다.**

**왕복 2회 종료. 상한 3회까지 여유 1회.**

## panel-director · letterer 에스컬레이션 (누계)

1차 4건 중 #1·#3·#4 정정 완료 확인. #2는 프롬프트 수준 종결(위 ④).
신규 2건은 **2화 재발 방지용**이며 1화 출고를 막지 않는다 — B §「상위 설계 에스컬레이션」의 #5(`11_panel_plan.md` C13 행 문구 범위 명확화) · #6(`12_lettering.md` §8 #14 C18 지시 재작성).
