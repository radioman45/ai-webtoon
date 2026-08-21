# 09_style_tokens — 시연이의 바다 화풍 앵커

작성: style-analyst / 2026-08-21 / 대상: 1화 「짙은 안개 속에서」 (앵커 자체는 시리즈 전체 공용)

---

## ⚠️ 한계 명시 — 반드시 먼저 읽을 것

**이 앵커는 미드저니 sref 그리드 없이 문자 서술에서 합성됐다.**

- 통상 경로: 참조 이미지를 비전으로 읽어 → 붓결·색면·팔레트를 토큰화 → 이미지 모델에 앵커로 주입.
  이 경로는 **이미지 모델의 평균값(= "AI 냄새")에서 벗어나게 하는 유일하게 신뢰할 만한 수단**이다.
- 이번 경로: `sources/`에 화풍 참조가 없어(가족 사진 4장뿐) **바이블 §1 톤앤매너 + §2 색 스크립트의 문자 서술만으로 토큰을 역합성**했다.
- **따라서 이 앵커는 "검증된 화풍의 재현"이 아니라 "의도한 화풍의 지시"다.**
  실제로 그 화풍이 나오는지는 **첫 컷 3~4장을 뽑아보기 전까지 알 수 없다.**

### 필수 후속 조치 (건너뛰지 말 것)

1. 컷 생성 전 **스타일 프로브** 3장을 먼저 뽑는다 — ① 안개 낀 병원 복도(무인) ② 창가의 아이 뒷모습 ③ 종이 클로즈업.
   인물 얼굴이 없는 것 위주로 뽑아야 화풍만 평가할 수 있다.
2. 프로브가 "깔끔한 디지털 웹툰체"로 나오면 → 아래 **§6 프레이밍 역전 문구**를 앵커에 추가하고 재프로브.
3. 프로브 중 가장 의도에 가까운 1장을 **`assets/style-ref/style_anchor_01.png`로 저장**하고,
   이후 모든 컷 프롬프트에 스타일 참조로 첨부한다. → 이 시점부터 경로가 "문자 합성"에서 "이미지 앵커"로 승격된다.
   승격 후에는 §5 첨부 가드 문구를 반드시 함께 넣는다.

---

## 1. 스타일 7토큰

| # | 토큰 | 값 | 바이블 근거 |
|---|------|-----|------------|
| 1 | **컬러 팔레트** | **회청색(slate blue-grey) 지배 + 바랜 크림/오프화이트 배경 + 흐린 세이지 그린 보조.** 유채색은 화면의 5% 이하, 그것도 채도를 눌러서. 순수한 검정·순수한 흰색 없음 | §2 색 스크립트 "1화 회청색·무채도". §1 "파스텔". ★유채색 5% 상한은 1화 한정 — §4 회차 변수 참조 |
| 2 | **기법** | **부드러운 과슈 + 묽은 수채 워시.** 그림책(picture-book) 회화. 안개 부분은 **드라이브러시 스컴블링**으로 문지른 결. 디지털 셀채색 아님 | §1 "파스텔, 따뜻하고 몽환적… 동화처럼 시각화" — '동화처럼'을 그림책 회화로 번역 |
| 3 | **윤곽선** | **진한 외곽선 없음.** 색면끼리 만나며 생기는 경계 + 아주 옅은 색연필 선이 부분적으로. 선 굵기 일정하지 않고 끊긴다 | §1 몽환적 톤. 진한 윤곽선은 안개와 물리적으로 양립 불가 — 선이 또렷하면 안개가 걷힌 것으로 읽힌다 |
| 4 | **색면** | **부드러운 그라데이션 우세.** 색면 안에 붓결이 남아 균일하지 않다. 플랫 컬러 금지 | §2 안개 모티프. 플랫 색면은 안개 표현을 죽인다 |
| 5 | **텍스처** | **거친 수채 종이 그레인이 화면 전체에 상시.** + 붓결 + 안료가 뭉친 자리. 스크린톤·하프톤 없음(=웹툰체 방지) | §1 아날로그 몽환. 그레인은 AI 특유의 매끈함을 깨는 1차 방어선 |
| 6 | **무드** | **고요 · 몽롱 · 부드럽게 슬픔 · 무겁지 않음.** 정적이되 죽어 있지 않다 | §1 "따뜻하고 몽환적". §6 "시연이를 불쌍하게 그리지 않는다" → 비참·음산은 금지 |
| 7 | **폰트 무드** | **손글씨.** 나레이션=가는 펜 필기체(엄마 글씨), 대사=둥근 고딕 소자간. 공책 텍스트는 **실제 손글씨 질감** 필수 | §2 "아빠 글씨체가 다르다(각지고 큼)" — 글씨체 차이가 서사 장치이므로 폰트는 손글씨 계열이어야 성립 |

### 8번째 축 — 안개 (이 작품 고유)

7토큰 밖에 하나를 더 세운다. **안개는 소재가 아니라 렌더링 속성이다.**

컷마다 "안개 넣어줘"라고 쓰면 컷마다 강도가 달라져 모티프가 무너진다.
→ **약한 상시 안개를 앵커에 내장**하고, 강한 안개가 필요한 컷만 프롬프트에서 **강도 다이얼**로 올린다.

| 강도 | 값 | 1화 적용 컷 |
|------|-----|-----------|
| **0 (앵커 내장, 기본값)** | `faint low-lying haze in the background plane only, foreground stays readable` | 대부분의 컷. 별도 지시 없음 |
| **1 (중)** | `mid-depth volumetric haze; background objects lose their edges` | 4·5번 비트(창가·이름 부르기) |
| **2 (강)** | `dense fog occupying the frame; only one small area holds focus, everything else dissolves` | 2·3번 비트(진단서·안개를 쥐는 손), 9번(말풍선이 안개가 됨) |
| **역전** | `the fog surrounds the VIEWER's side of the frame; the distant figure is the only clear thing` | 6번 반전 컷(시연 시점 — 엄마가 안개 속에) |

> 강도 2·역전은 **1화에서 4컷을 넘기지 않는다.** 남발하면 클라이맥스 컷의 압력이 사라진다.
> 강도 다이얼은 prompt-smith가 컷별로 부여한다. 앵커에는 강도 0만 들어간다.

---

## 2. STYLE ANCHOR (고정) — 모든 컷 프롬프트 최상단에 복붙

```
=== STYLE ===
- Medium: soft gouache and thin watercolor wash on cold-press paper, storybook
  picture-book painting. Hand-painted, NOT digital cel-shading.
- Palette: desaturated slate blue-grey dominant, faded cream / off-white grounds,
  muted sage green as the only secondary. No pure black, no pure white.
  Chroma stays low across the whole frame. {{EP_COLOR}}
- Linework: no hard outlines. Shapes are defined by soft color edges, with a few
  broken, faint colored-pencil strokes. Line weight is uneven and interrupted.
- Color fill: soft gradients with visible brush direction inside each shape.
  Never flat vector fills.
- Texture: rough watercolor paper grain over the entire image at all times,
  visible bristle marks, small pigment pools at wash edges.
  No halftone dots, no screentone, no gloss.
- Atmosphere: a faint low-lying haze sits in the background plane of every panel;
  the foreground subject stays readable. Distant edges soften and dissolve.
- Light: overcast diffuse light, no direct sun, no rim light, no lens flare.
  Shadows are colored (blue-grey), never grey-black.
- Mood: quiet, dreamlike, gently sad but not grim or bleak.
=== END STYLE ===
```

> **길이 주의.** 이 블록은 이미 컷 프롬프트 하나에 넣을 수 있는 스타일 지시의 상한에 가깝다.
> 여기에 더 붙이지 말 것 — 스타일 지시가 길어질수록 연출·구도 지시가 밀려난다.
> 추가가 필요하면 §6 역전 문구를 쓰되, **효과를 확인한 뒤 다시 뺀다.**

---

## 3. 네거티브 프롬프트 (고정) — 이 화풍에서 AI 티가 나는 지점

```
=== AVOID ===
glossy plastic skin, airbrushed poreless faces, wet-looking highlights on lips
and eyes, perfectly symmetrical eyes, identical mirrored irises with matching
catchlights, oversized sparkling anime eyes, heavy black outlines, flat vector
fills, cel-shaded webtoon rendering, screentone, halftone dots, HDR contrast,
crisp digital sharpness, oversaturated colors, teal-and-orange grading,
3D render, CGI, photorealism, stock-photo lighting,
cluttered invented background detail, decorative objects that serve no purpose,
extra furniture and props filling empty space, busy patterned wallpaper,
floating particles and bokeh sparkles, generic hospital signage with fake text,
watermark, signature, text artifacts, garbled lettering,
smiling-for-the-camera expressions, posed model stances,
pitiful or suffering depiction of the child
=== END AVOID ===
```

### 각 조항이 막는 것

| 네거티브 | 막는 AI 티 |
|---------|-----------|
| glossy / airbrushed / wet highlights | 이미지 모델 기본 인물 렌더의 **플라스틱 피부**. 과슈 화풍과 정면 충돌하는 1순위 오염원 |
| symmetrical / mirrored irises / catchlights | **대칭 눈.** 손그림이면 좌우가 미세하게 어긋나야 한다 |
| flat vector / cel-shaded / screentone | "webtoon"이라는 단어가 불러오는 **기본 웹툰체 회귀**. 토큰 3·4·5를 통째로 무효화한다 |
| cluttered invented background detail 이하 4개 | **무의미한 배경 디테일.** 1화 1번 비트는 "인물 없이 형광등과 리놀륨 바닥만"이다. 모델은 빈 공간을 견디지 못하고 가구·소품으로 채운다 — 이 작품은 여백이 연출이므로 치명적 |
| floating particles / bokeh sparkles | 안개를 **반짝이 입자**로 오해해 그리는 실패 모드. 안개는 입자가 아니라 밀도다 |
| generic signage with fake text | 병원 복도·검색창에 **깨진 가짜 글자**가 박히는 문제. 실제 글자는 전부 후처리 오버레이로 처리 |
| smiling-for-the-camera / posed | 인물이 카메라를 의식하는 **스톡 사진 연기**. 시연의 시선은 프레임 밖을 향해야 한다(§2 시각규칙) |
| pitiful depiction | §6 가드레일. 모델은 "자폐"·"진단" 맥락에서 아이를 자동으로 불쌍하게 렌더한다 — **명시적으로 막지 않으면 반드시 뚫린다** |

---

## 4. 회차 변수 — 무엇이 바뀌고 무엇이 고정인가

### 고정 (시리즈 내내 손대지 않음)

토큰 2(기법) · 3(윤곽선) · 4(색면) · 5(텍스처) · 7(폰트 무드), 그리고 **§3 네거티브 블록 전체**.
→ 앵커에서 `Medium / Linework / Color fill / Texture / Light` 5줄은 **글자 하나 바꾸지 않는다.**

### 교체 — 앵커의 `{{EP_COLOR}}` 슬롯 한 곳뿐

`Palette` 줄 끝의 `{{EP_COLOR}}` 자리에 회차값을 넣는다. **Palette 줄의 앞부분(slate blue-grey…)도 회차에 따라 교체 대상**이므로, 2화부터는 아래 표의 값으로 `Palette:` 줄 전체를 갈아끼운다.

| 화 | 바이블 색 스크립트 | 교체할 Palette 줄 | Atmosphere 줄 조정 |
|---|---|---|---|
| **1** | 회청색 · 무채도 (안개) | `desaturated slate blue-grey dominant, faded cream grounds, muted sage green secondary. No pure black or white. Chroma stays low.` | 원문 유지 (faint low-lying haze) |
| **2** | 베이지 + 노랑 포인트 | `warm beige and oatmeal dominant, soft butter-yellow as the single accent (notebook only), dusty blue receding. Chroma rises slightly from ep.1.` | haze 유지하되 `background plane only, thinner than before` |
| **3** | 탁한 자주 + 붉은 기 | `muted mulberry and dull plum dominant, brick-red undertone in shadows, desaturated. Dark but never harsh or threatening.` | ★역전★ `haze now sits on the near plane, closest to the viewer` (안개가 부모 쪽으로 옮겨오는 §2 모티프) |
| **4** | 흰빛 과다노출 → 정상 채도 | `blown-out warm white and pale cream, detail lost in the highlights; recovering toward normal chroma over the sequence.` | `haze replaced by light bloom / overexposure veil` |
| **5** | 청록 + 햇살 | `soft teal and seafoam dominant, warm sunlight cream, gentle coral accent. Highest chroma of the series, still pastel.` | `thin haze remains, but sunlight passes through it` (§2 회수) |

> **3화·5화의 Atmosphere 줄 변경은 색 변수가 아니라 서사 장치다.** 임의로 되돌리지 말 것.
> 3화의 안개 근경 이동은 "안개 속에 있는 건 우리였다"는 3화 11번 비트의 시각적 근거이고,
> 5화의 "햇살이 통과하는 안개"는 1화 안개의 회수다 — **1화와 같은 브러시, 다른 빛**(바이블 §4-5화-10).

### 회차별 색 교체 시 반드시 함께 할 것

색만 바꾸고 캐릭터 ref를 그대로 쓰면 인물만 이전 화 팔레트로 떠 보인다.
→ **ref를 다시 뽑지는 않되**(드리프트 방지), 컷 프롬프트에 인물 색을 명시할 때
`her pastel yellow top, rendered in this episode's palette` 식으로 **회차 팔레트에 종속시키는 문구**를 붙인다.

---

## 5. 캐릭터 생성 경로 판정

| 항목 | 판정 |
|------|------|
| sref 코드 | **없음** |
| sref 그리드 이미지 | **없음** |
| **경로** | **이미지 모델 단독** (webtoon-style §sref판정 3행) |
| **하위 변형** | **사진 → 화풍 번역** (`00_setup.md` 캐릭터 ref 경로) |
| 컷 생성 | 이미지 모델 (경로 무관 고정) |

### character-designer에게 넘기는 제약

1. **스타일 앵커 블록(§2)을 캐릭터 ref 프롬프트에도 그대로 넣는다.**
   ref를 다른 화풍으로 뽑으면 컷에 첨부했을 때 컷 화풍이 ref 쪽으로 끌려간다. ref가 곧 화풍의 실질적 앵커가 된다.
2. **ref는 1화 팔레트(회청색)로 뽑지 말고, 중립 팔레트로 뽑는다.**
   ref를 1화 색으로 고정하면 2~5화에서 인물만 색이 안 맞는다.
   → ref 프롬프트에서는 `Palette` 줄을 `soft neutral pastel, low chroma, cream ground`로 대체할 것.
   나머지 5줄(Medium/Linework/Color fill/Texture/Light)은 §2 그대로.
3. **§3 네거티브 블록 전체를 ref 프롬프트에도 적용한다.**
   특히 `symmetrical eyes` / `glossy skin` / `pitiful depiction` — ref에서 뚫리면 전 컷이 오염된다.
4. **사진은 인상의 핵심만 — 머리모양·얼굴형·전체 분위기.**
   고육도 재현을 요구하면 모델이 사진 쪽으로 붙으면서 **화풍이 반사실적으로 무너진다.**
   프롬프트에 `use the attached photo ONLY for hairstyle, face shape and overall impression; do NOT reproduce photographic likeness, skin texture or lighting` 를 명시할 것.
5. **시연은 만 4세로 역산.** 사진은 만 7세다(`00_setup.md`).
6. **중립 기본형 원칙** — 소품 금지. 특히 엄마의 펜·스푼·체온계는 §2에서 서사 소품이므로
   **ref에 박으면 전 컷에 따라붙는다.** 손 클로즈업은 대표샷이지만 그건 컷 프롬프트의 몫이다.
7. **실루엣 차별** — 엄마와 원장님은 둘 다 중년 여성/남성 미지정 위험이 있다.
   원장님은 안경 + 항상 책상 너머(§2)로, 엄마는 머리 하나 묶음으로 실루엣을 갈라 뽑을 것.
8. **아빠 ref는 정면과 뒷모습 둘 다 필요하다.** 1화에서 아빠는 대부분 뒷모습·실루엣이고
   정면 클로즈업은 4화가 처음이다(§2). 뒷모습 ref가 없으면 8번 비트가 매 컷 다른 사람이 된다.

### ★ 첨부 가드 — 이 프로젝트 고유

통상 앵커의 `IGNORE its subject matter` 가드는 **sref 그리드를 첨부할 때** 쓰는 문구다.
이 프로젝트에서 컷 프롬프트에 첨부되는 이미지는 **캐릭터 ref**이므로 가드의 방향이 반대다.
캐릭터 ref를 첨부하는 모든 컷 프롬프트에 아래를 넣는다 — **생략하면 ref의 중립 배경·정면 포즈가 컷에 복사된다.**

```
=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
=== END REFERENCE USE ===
```

§1 후속 조치 3에 따라 `style_anchor_01.png`를 함께 첨부하게 되면, 위 블록에 한 줄을 더한다:

```
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
```

---

## 6. 프레이밍 역전 문구 — **화풍이 약할 때만** 추가

프로브 결과가 "깔끔한 디지털 웹툰"으로 나오면 `=== STYLE ===` 블록 바로 위에 붙인다.

```
This is a hand-painted gouache picture-book page, NOT a clean flat digital
webtoon panel. Do NOT default to glossy cel shading or crisp vector lineart.
Keep the brushy, uneven, paper-textured hand-painted surface throughout.
```

> **잘 묻으면 넣지 않는다.** "webtoon"·"comic"이라는 단어 자체가 기본 웹툰체를 부르는 관성이 있어
> 이 문구는 그 관성을 되받는 용도다. 화풍이 이미 나오는데도 넣으면 연출·구도 지시를 밀어낸다.
> 넣었다가 효과를 본 뒤에는 **다시 빼고 한 번 더 확인**할 것.

---

## 7. 인계

| 대상 | 내용 |
|------|------|
| `character-designer` | §5 판정 + 제약 8개 + 첨부 가드. ref는 중립 팔레트로 |
| `prompt-smith` | §2 앵커(고정) + §3 네거티브(고정) + §1-8 안개 강도 다이얼(컷별 부여) + §5 첨부 가드 |
| `continuity-keeper` | §4 회차 변수 표 — 2화 이후 Palette/Atmosphere 줄 교체만 하고 나머지 5줄은 동결 |
| `team-lead` | §1 후속 조치 — **컷 양산 전 스타일 프로브 3장 게이트**. 이걸 건너뛰면 22~28컷을 뽑고 나서 화풍이 틀렸음을 알게 된다 |
