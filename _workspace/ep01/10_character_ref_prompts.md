# 10_character_ref_prompts — 캐릭터 레퍼런스 시트 프롬프트

작성: character-designer / 2026-08-21
대상: 「시연이의 바다 — 엄마의 노란 공책」 / 1화 기준, **ref 자체는 시리즈 전체 공용**
선행: `09_style_tokens.md` §5 (경로 판정 + 제약 8개) · `sources/스토리바이블_v1.md` §2 · `_workspace/ep01/07_script.md`

---

## ⚠️ 먼저 읽을 것

- **경로: 이미지 모델 단독 + 사진 → 화풍 번역** (`09_style_tokens.md` §5). sref 코드·그리드 없음
  → **미드저니 문법(`--ar` / `--no` / `--sref`)은 쓰지 않는다.** 아래 프롬프트는 전부 이미지 모델(GPT-Image / 나노바나나)용 자연어 프롬프트다.
- **ref는 중립 팔레트로 뽑는다** (§5-2). 아래 프롬프트의 `Palette` 줄은 1화 회청색이 아니라 중립값으로 교체돼 있다. **이 줄을 회청색으로 되돌리지 말 것** — 2~5화에서 인물만 색이 뜬다.
- **캔버스 2048px 이상**, 가로형(3:2 또는 4:3) 권장. 시트에 3면도가 들어가므로 정사각은 좁다.
- **ref에 글자를 넣지 않는다.** 프롬프트 안에 "label each view" 같은 지시를 절대 추가하지 마라 — 깨진 가짜 글자가 박히고, 그 글자가 컷에 따라 들어온다. 뷰 구분은 인물을 나란히 배치하는 것만으로 충분하다.
- **이 문서는 프롬프트만 만든다.** 이미지 생성은 사용자가 한다.

---

## 사용 순서

ref는 **의존 순서대로** 뽑는다. 앞 단계가 실패하면 뒤 단계를 뽑아도 버리게 된다.

| 순서 | 대상 | 파일명 | 사진 첨부 | 왜 이 순서인가 |
|---|---|---|---|---|
| **0** | (게이트) 스타일 프로브 3장 | `assets/style-ref/style_anchor_01.png` | 없음 | `09_style_tokens.md` §1 후속조치. **인물 ref보다 먼저.** 화풍이 안 잡힌 상태에서 인물을 뽑으면 인물째로 다시 뽑아야 한다 |
| **1** | 시연 (만 4세) | `ref_siyeon_age4.png` | 이시연-01·02 | 등장 빈도 1위. 여기서 화풍이 인물에 묻는지가 판가름난다 |
| **2** | 엄마 (정아현) | `ref_mom.png` | 정아현-엄마 | 화자. 시연 다음으로 컷이 많다 |
| **3** | 엄마 — 손 전용 | `ref_mom_hands.png` | 정아현-엄마 | **2번 통과 후에** 뽑는다. 얼굴 ref와 피부톤·소매가 어긋나면 안 된다 |
| **4** | 아빠 (이영환) — 정면/반측면 | `ref_dad.png` | 이영환-아빠 | 1화엔 정면이 거의 없지만, 뒷모습 ref의 기준 체형이 여기서 나온다 |
| **5** | 아빠 — 뒷모습 | `ref_dad_back.png` | 이영환-아빠 + **4번 결과물** | §5-8 필수. 4번을 함께 첨부해야 같은 사람이 된다 |
| **6** | 시연 (만 7세) | `ref_siyeon_age7.png` | 이시연-01·02 + **1번 결과물** | **1화에는 첨부하지 않는다.** 2화 착수 시점에 뽑아도 된다 |
| **7** | 원장님 | `ref_director.png` | 없음 (창작) | **1화 미등장** (대본 전 비트 확인 — 대사 0, 화면 0). 2화 착수 전까지만 뽑으면 된다 |

### 각 단계에서 확인할 것

1. **1번을 뽑은 직후 멈춘다.** 시연 ref 한 장으로 ① 화풍이 인물에 묻는가 ② 만 4세로 보이는가 ③ 눈이 대칭 애니메 눈으로 뭉개지지 않았는가를 판정한다. 여기서 실패하면 2번 이하를 뽑지 말고 프롬프트를 고친다.
2. **3번(손)은 2번(얼굴) 통과 후에만.** 손 ref의 피부톤·소매 색이 얼굴 ref와 다르면 컷에서 다른 사람 손이 된다.
3. **5번(아빠 뒷모습)에는 4번 결과물을 반드시 함께 첨부한다.** 사진만으로는 뒤통수 정보가 없다.
4. 전부 뽑은 뒤 **7장을 한 화면에 나란히 놓고** 문서 맨 뒤 §검수 체크리스트의 실루엣 항목을 본다.

### 1화 컷 프롬프트에 첨부할 ref — prompt-smith 인계용

**1화에서 유효한 ref는 5장이며, 첨부 서수는 아래 순서로 고정한다.**

| 서수 | 파일 | 1화 등장 비트 |
|---|---|---|
| ① | `ref_siyeon_age4.png` | 4 · 5 · 6 · 7 |
| ② | `ref_mom.png` | 3(부분) · 5 · 6 · 7 · 9 · 10 · 11 |
| ③ | `ref_mom_hands.png` | 3 · 11 · 13 |
| ④ | `ref_dad.png` | 10 |
| ⑤ | `ref_dad_back.png` | 8 · 10(반측면 혼용) |

- `ref_siyeon_age7.png` · `ref_director.png`는 **1화 컷에 첨부 금지.**
- 한 컷에 3장을 넘겨 첨부하지 않는다. 서수가 늘수록 모델이 ref를 섞기 시작한다.
- 첨부 시 `09_style_tokens.md` §5 **첨부 가드(`=== REFERENCE USE ===`)** 를 반드시 함께 넣는다. 생략하면 아래 ref의 중립 회색 배경과 정면 서 있는 포즈가 컷에 그대로 복사된다.

---

## 공통 블록 — 아래 프롬프트에 이미 삽입돼 있음 (참고용)

프롬프트를 직접 손볼 일이 있을 때를 위해 출처를 남긴다. **임의 수정 금지.**

- `=== STYLE ===` — `09_style_tokens.md` §2 원문. **단 `Palette` 줄만** §5-2에 따라 중립값으로 교체:
  ```
  - Palette: soft neutral pastel, low chroma, warm cream ground.
    No pure black, no pure white. Chroma stays low across the whole frame.
  ```
  나머지 `Medium / Linework / Color fill / Texture / Atmosphere / Light / Mood` 7줄은 §2 그대로 복사했다.
- `=== AVOID ===` — §3 원문 전체. **한 항목도 빼지 않았다.**
- `=== PHOTO USE ===` — §5-4 지정 문구. 사진을 첨부하는 프롬프트에만 들어간다.
  원장님(사진 없음)에는 이 블록이 없다.

> **주의 — `=== REFERENCE USE ===`는 여기 없다.** 그 블록은 *컷 프롬프트에 캐릭터 ref를 첨부할 때* 쓰는 가드다(§5 첨부 가드). ref를 *만드는* 이 단계에서 첨부되는 것은 가족 사진이므로, 방향이 반대인 `=== PHOTO USE ===`가 그 자리를 대신한다. 둘을 바꿔 넣지 말 것.

---

# 1. 시연 (만 4세 — 1화)

**설계 근거**

| 출처 | 가져온 것 |
|---|---|
| **사진** (`이시연-01/02.jpg`) | 짙은 흑갈색 머리를 **뒤로 낮게 하나로 묶고, 정수리와 관자놀이에서 잔머리가 후광처럼 다발로 삐져나온 상태**. 앞머리 없이 이마를 통째로 드러냄. 둥근 계란형 얼굴에 볼살. 눈은 크지 않고 **옆으로 긴 아몬드형, 속쌍꺼풀**. 눈썹 옅고 짧음. 콧대 낮고 코끝 둥긂. 인중 짧고 입이 큼. **두 사진 모두 시선이 카메라 밖 왼쪽을 향한다** — 우연이지만 이 인물의 시각규칙과 정확히 일치하므로 그대로 살렸다 |
| **바이블 §2** | 둥근 실루엣 / 큰 눈 / 항상 손이 얼굴 근처 / 파스텔 노랑·민트 옷 / 시선이 프레임 밖 |
| **창작 (역산)** | **만 4세 신체 비율** — 사진은 만 7세다. 두신비 1:4.5, 이마가 얼굴 높이의 절반 가까이, 턱 짧음, 볼살 최대, 목이 거의 안 보임, 키 약 100cm. 사진의 갸름해진 7세 턱선을 쓰면 1화 내내 나이가 틀린다 |
| **창작 (조정)** | 바이블의 "큰 눈"과 사진의 "작고 긴 눈"이 충돌한다 → **눈매 형태는 사진(아몬드형·속쌍)을 따르고, 크기만 유아 비율로 키웠다.** 애니메식 왕눈으로 가면 §3 네거티브의 `oversized sparkling anime eyes`에 정면으로 걸린다 |

**실루엣 판별** — 어른 허리 높이의 **작고 둥근 덩어리**. 뒤통수 위쪽에 잔머리가 뿜어져 나온 **거친 후광**이 있고 그 아래에 짧은 묶음 꼬리가 하나. 이 잔머리 후광이 시연을 멀리서도 식별하게 하는 1차 신호다. 엄마(매끈하게 넘긴 묶음머리)와 실루엣 정보가 겹치지 않도록, **시연은 잔머리를 정돈하지 않는다.**

**표정 — 3종만** (1화 대본 역산)

| # | 표정 | 근거 |
|---|---|---|
| 1 | **기본값: 평온한 몰입** — 무표정에 가깝지만 죽어 있지 않다. 입이 살짝 벌어져 있고 눈이 자기 앞의 무언가에 고정 | 비트 4 "표정은 평온하다", 바이블 §6 |
| 2 | **작은 발성** — 입을 동그랗게 벌린 "아—". 눈은 여전히 옆 | 비트 4 SFX |
| 3 | **밤의 울음** — 눈을 꼭 감고 입을 벌린 울음. **비참하지 않게**: 얼굴을 일그러뜨리되 고통이 아니라 각성 상태로 | 비트 7. §6 "불쌍하게 그리지 않는다" |

웃는 표정은 뽑지 않는다. 1화에 없고, ref에 웃음이 있으면 §3 `smiling-for-the-camera`가 컷으로 샌다.

**★ 정면 충돌과 그 해법**

> 문제: ref는 정면 얼굴이 있어야 쓸모가 있는데, 시연의 시각규칙은 **"시선이 프레임 밖을 향한다 / 5화에서 처음 정면을 본다"** 이다.
>
> **해법 — 얼굴은 정면, 눈만 오프카메라.** 머리 각도는 카메라 정면으로 두어 이목구비 배치·좌우 간격 같은 식별 정보를 전부 확보하되, **눈동자만 프레임 바깥(카메라 왼쪽 위)을 향하게** 한다. 카메라와 눈이 마주치는 순간은 만들지 않는다.
>
> 이유: ref에 **아이컨택이 한 번이라도 들어가면 모든 컷에 눈맞춤이 새어 나온다.** 그러면 5화 정면 컷이 회수하는 압력이 1화에서 이미 소진된다. 반대로 정면 뷰 자체를 빼면 모델이 얼굴 좌우 대칭을 매번 새로 지어내 컷마다 다른 아이가 된다. **머리 방향과 시선 방향을 분리하는 것**이 두 요구를 동시에 만족시키는 유일한 지점이다.
>
> 5화 정면 컷은 **그때 컷 프롬프트에서 처음 눈맞춤을 지시**해 생성한다. ref는 손대지 않는다.

**★ 성장 표기 — 한 시트에 섞지 않는다**

만 4세와 만 7세를 **한 장의 시트에 나란히 넣지 않는다.** 모델은 한 시트 안의 두 나이를 평균내어 "5~6세쯤의 애매한 아이" 하나로 수렴시킨다. → **파일을 완전히 분리**하고(`_age4` / `_age7`), 회차별로 한 쪽만 첨부한다. 1화는 age4만, 2~5화는 age7만.

### 복붙 프롬프트

```
A character reference sheet for a single Korean girl, age 4. Three views of the
SAME child stand side by side on one plain surface, evenly spaced, all at the
same scale and the same eye level: full-body front view, full-body three-quarter
view, full-body back view. To the right of them, one head-and-shoulders study of
the same face, slightly larger. Neutral empty background, soft warm cream, no
floor line, no furniture, no props, no text, no labels, no borders.

THE CHILD:
- Age 4. Toddler proportions: head is large relative to the body, roughly one to
  four and a half. Forehead is tall and takes up nearly half the face height.
  Chin is short and soft, cheeks are full and round, the neck barely shows.
  Height reads as roughly waist-high to an adult. She is small, round and sturdy.
- Hair: deep warm brown-black, gathered into one low, short ponytail at the back.
  No fringe — the forehead is fully exposed. Many loose baby hairs escape from
  the crown and the temples and stand out in soft uneven tufts, like a rough
  halo. The hair is NOT neat.
- Eyes: almond-shaped and set slightly wide, with a faint inner double eyelid.
  Large for her small face because she is a toddler, but NOT large anime eyes.
  Irises are deep warm brown. The two eyes are drawn by hand and are NOT
  identical to each other.
- Eyebrows are pale, short and sparse. The nose bridge is low and the tip is
  round and small. The philtrum is short and the mouth is wide.
- Clothing, the same in every view: a pale butter-yellow long-sleeved cotton top
  and soft mint-green loose trousers, plain, no pattern, no logo. Bare feet.
- Posture: relaxed and neutral, arms hanging or one hand resting near her own
  cheek. She holds NOTHING. Her hands are empty in every view.

GAZE — this is the most important instruction on this sheet:
In the front view and in the head study, her head faces the camera squarely, but
her eyes look AWAY, off past the left edge of the frame, at something we cannot
see. She never makes eye contact with the viewer. Do not draw her looking into
the camera in any view. She is calm and absorbed in her own world, content, not
sad and not pitiful.

EXPRESSIONS — draw exactly three small head studies in a row, nothing more:
1. Calm absorption: nearly neutral, lips slightly parted, eyes fixed off-frame.
2. A small vocalisation: mouth rounded into a soft open "ah", eyes still off-frame.
3. Night crying: eyes squeezed shut, mouth open. She looks awake and overwhelmed,
   NOT suffering or pathetic.
No smile. No pose for the camera.

=== PHOTO USE ===
Use the attached photos ONLY for hairstyle, face shape and overall impression.
Do NOT reproduce photographic likeness, skin texture or lighting. The attached
photos show the child at age 7 — draw her YOUNGER, at age 4: rounder face, fuller
cheeks, shorter chin, larger head-to-body ratio.
=== END PHOTO USE ===

=== STYLE ===
- Medium: soft gouache and thin watercolor wash on cold-press paper, storybook
  picture-book painting. Hand-painted, NOT digital cel-shading.
- Palette: soft neutral pastel, low chroma, warm cream ground.
  No pure black, no pure white. Chroma stays low across the whole frame.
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

**첨부할 사진:** `sources/이시연-01.jpg`, `sources/이시연-02.jpg` (2장 모두)
**저장 경로:** `assets/character-ref/ref_siyeon_age4.png`

---

# 2. 시연 (만 7세 — 2~5화)

**설계 근거** — 1번과 동일 인물. **1번 결과물을 함께 첨부해 성장분만 얹는다.** 사진의 실제 나이가 만 7세이므로 이쪽이 오히려 사진에 가깝다. 바뀌는 것은 비율·얼굴 살·키뿐이고, **머리모양·눈매·옷 색은 전혀 바뀌지 않는다.**

**실루엣 판별** — 여전히 잔머리 후광 + 낮은 묶음. 달라지는 것은 **높이와 목**: 어른 가슴 높이까지 오고, 목이 보이기 시작하며, 팔다리가 길어져 덩어리감이 줄어든다.

> **1화 컷에 이 ref를 첨부하면 안 된다.** 2화 착수 시점에 뽑아도 늦지 않으므로, 1화 작업 중이라면 이 항목을 건너뛰어도 된다.

### 복붙 프롬프트

```
A character reference sheet for the SAME Korean girl shown in the attached
character reference, now age 7. Three views side by side at the same scale and
eye level: full-body front, full-body three-quarter, full-body back. To the right,
one head-and-shoulders study. Neutral empty background, soft warm cream, no floor
line, no furniture, no props, no text, no labels, no borders.

WHAT CHANGES from the attached reference — only these:
- Proportions: head-to-body is now about one to five and a half. The face has
  lengthened slightly, the cheeks have lost some of their baby fullness, the chin
  is a little more defined, the neck is now visible. Arms and legs are longer.
  She now reads as roughly chest-high to an adult.

WHAT MUST NOT CHANGE — copy these exactly from the attached reference:
- The same low short ponytail in deep warm brown-black, no fringe, forehead fully
  exposed, with the same rough halo of loose baby hairs escaping at the crown and
  temples. The hair stays untidy.
- The same almond eyes set slightly wide with a faint inner double eyelid, deep
  warm brown irises, the two eyes not identical to each other. Not anime eyes.
- The same pale eyebrows, low nose bridge with a small round tip, short philtrum,
  wide mouth.
- The same pale butter-yellow long-sleeved top and soft mint-green loose trousers.
  Plain, no pattern, no logo. Bare feet.
- Her hands are empty in every view. She holds nothing.

GAZE: her head faces the camera squarely in the front view and the head study,
but her eyes look AWAY, off past the left edge of the frame. She does not make
eye contact with the viewer in any view. Calm, absorbed, content.

EXPRESSIONS — exactly three small head studies in a row:
1. Calm absorption, nearly neutral, lips slightly parted, eyes off-frame.
2. A small rounded open "ah" vocalisation, eyes off-frame.
3. Quiet concentration: eyes narrowed a little, mouth closed, still looking away.
No smile. No pose for the camera.

=== PHOTO USE ===
Use the attached photos ONLY for hairstyle, face shape and overall impression.
Do NOT reproduce photographic likeness, skin texture or lighting.
The attached character reference sheet defines her identity — match it.
=== END PHOTO USE ===

=== STYLE ===
- Medium: soft gouache and thin watercolor wash on cold-press paper, storybook
  picture-book painting. Hand-painted, NOT digital cel-shading.
- Palette: soft neutral pastel, low chroma, warm cream ground.
  No pure black, no pure white. Chroma stays low across the whole frame.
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

**첨부할 사진:** `sources/이시연-01.jpg`, `sources/이시연-02.jpg` + **`assets/character-ref/ref_siyeon_age4.png`**
**저장 경로:** `assets/character-ref/ref_siyeon_age7.png`

---

# 3. 엄마 (정아현)

**설계 근거**

| 출처 | 가져온 것 |
|---|---|
| **사진** (`정아현-엄마.jpg`) | 어깨선 길이의 짙은 흑갈색 머리, **가운데 가르마**, 모발 끝이 바깥으로 말려 뻗침(C컬). 둥근 계란형에 광대는 부드럽고 턱이 좁다. 눈은 크고 **쌍꺼풀이 뚜렷**, 눈꼬리가 약간 처져 순한 인상. 눈썹은 진하고 거의 일자로 다듬음. 입술 도톰. 전체 인상 — **차분하고 단정, 표정을 크게 쓰지 않는 사람** |
| **바이블 §2** | 머리 하나 묶음 / 손 클로즈업이 대표샷 / 늘 무언가를 쥐고 있다(→ ref에서는 제외, 아래 참조) |
| **창작 (절충)** | 사진은 단발, 바이블은 하나 묶음이다. **바이블을 따르되 사진을 버리지 않는 절충**: 어깨 길이 머리를 목덜미에서 낮게 하나로 묶고, 짧아서 다 안 묶인 옆머리가 귀 앞으로 흘러내리게 한다. 사진의 C컬 뻗침은 **묶고 남은 짧은 꼬리 끝의 뻗침**으로 번역했다. 이렇게 하면 실루엣은 바이블의 "묶음머리"로 갈리고 얼굴 인상은 사진이 유지된다 |
| **창작** | 의상 — 차콜 그레이 라운드넥 니트 + 오프화이트 이너, 다크 그레이 바지. 사진의 검정 니트에서 왔으나 §2 `No pure black`에 따라 차콜로 눌렀다. 무채색이므로 회차 팔레트를 타지 않는다 |

**실루엣 판별** — 중간 키의 **가는 어깨**. 뒤통수 아래에 **작고 낮은 묶음 돌기** 하나. 시연(작고 둥근 덩어리 + 잔머리 후광), 아빠(넓고 두꺼운 상체 + 매끈한 뒤통수)와 세 방향으로 갈린다. 원장님과는 성별·착의(가운)로 갈린다.

**표정 — 2종만** (1화 대본 역산)

| # | 표정 | 근거 |
|---|---|---|
| 1 | **기본값: 눌러 견딤** — 무표정에 가깝고 시선이 살짝 아래. 입은 다물려 있으나 힘이 들어가 있지 않다 | 비트 1·3·5·8·11 전반 |
| 2 | **참는 울음** — 눈물을 흘리지 않는다. 눈가와 코끝만 붉고 아래 눈꺼풀에 물기가 고여 있다. 입술은 다물고 아래턱이 미세하게 굳는다 | 비트 9 자책 |

웃는 표정은 1화에 없다. 뽑지 않는다.

**★ 소품 — ref에 넣지 않는다**

바이블 §2는 이 인물을 "늘 무언가를 쥐고 있다(펜·스푼·체온계)"로 규정하지만, **그것은 컷의 몫이다**(`09_style_tokens.md` §5-6). ref에 펜을 박으면 병원 복도에서도 부엌에서도 펜을 든 엄마가 나온다. → ref의 손은 **비어 있다.**

### 복붙 프롬프트

```
A character reference sheet for a single Korean woman in her mid-thirties. Three
views of the SAME woman side by side on one plain surface, evenly spaced, at the
same scale and the same eye level: full-body front view, full-body three-quarter
view, full-body back view. To the right, one head-and-shoulders study of the same
face, slightly larger. Neutral empty background, soft warm cream, no floor line,
no furniture, no props, no text, no labels, no borders.

THE WOMAN:
- Mid-thirties, average height, slender with narrow shoulders and a thin neck.
  She stands quietly, weight even, shoulders slightly lowered. Not posed.
- Hair: deep warm brown-black, shoulder length, parted in the middle, gathered
  into one LOW small ponytail at the nape. The hair is only just long enough to
  tie, so the short tail is stubby and its ends flick outward. Shorter side
  strands slip loose in front of both ears and fall along her cheeks. Neat but
  not styled — this is hair tied quickly and left alone.
- Face: soft oval, gentle cheekbones, a narrow chin. Eyes are large with a clear
  double eyelid and outer corners that tilt slightly downward, giving a mild,
  patient look. Irises deep warm brown. The two eyes are hand-drawn and are NOT
  identical to each other. Eyebrows are dark, nearly straight, softly groomed.
  Full lips. Faint shadow under the eyes — she is tired, but not ill.
- Clothing, the same in every view: a charcoal grey round-neck knit sweater over
  an off-white top, and dark grey trousers. Plain, no pattern, no logo, no
  jewellery. Simple flat shoes.
- Her hands are EMPTY in every view. She holds nothing at all. One hand may rest
  loosely against her opposite forearm.

GAZE: in the front view and the head study she faces the camera with a level,
quiet gaze. She is composed and does not perform for the viewer — no smile, no
posed stance.

EXPRESSIONS — draw exactly two small head studies in a row, nothing more:
1. Held composure: nearly neutral, eyes lowered a little, mouth closed without
   tension. Enduring, not blank.
2. Suppressed weeping: NO tears fall. Only the rims of her eyes and the tip of
   her nose are flushed, with moisture gathering along the lower lids. Lips
   pressed together, the jaw slightly set.

=== PHOTO USE ===
Use the attached photo ONLY for hairstyle, face shape and overall impression.
Do NOT reproduce photographic likeness, skin texture or lighting. In the photo
her hair hangs loose — here it is tied into the low short ponytail described above.
=== END PHOTO USE ===

=== STYLE ===
- Medium: soft gouache and thin watercolor wash on cold-press paper, storybook
  picture-book painting. Hand-painted, NOT digital cel-shading.
- Palette: soft neutral pastel, low chroma, warm cream ground.
  No pure black, no pure white. Chroma stays low across the whole frame.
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

**첨부할 사진:** `sources/정아현-엄마.jpg`
**저장 경로:** `assets/character-ref/ref_mom.png`

---

# 4. 엄마 — 손 전용 ref

**★ 판정: 손 전용 ref는 필요하다.**

> 바이블 §2는 이 인물의 **대표샷을 얼굴이 아니라 손**으로 규정한다. 1화만 봐도 손이 주인공인 컷이 비트 3(안개를 쥔 손)·11(키보드)·13(공책 첫 페이지)로 최소 3개, 시리즈로 가면 매 화의 클로저가 전부 공책 위의 손이다.
>
> 전신 ref만 있으면 손은 전신도에서 2cm 크기로 그려진 뭉개진 형태뿐이다. 모델은 클로즈업 때마다 손을 새로 지어내고, **회차가 갈수록 다른 사람 손**이 된다. 얼굴이 컷마다 바뀌면 안 되는 것과 똑같은 이유로, 이 작품에서는 손도 고정 자산이어야 한다.
>
> **단, §5-6은 그대로 지킨다 — 손은 비어 있다.** 펜·스푼·체온계는 절대 넣지 않는다. 이 ref에 펜이 한 번 들어가면 안개를 쥐는 비트 3에도 펜이 따라온다. 이 시트가 고정하는 것은 *쥐는 물건*이 아니라 **손 그 자체의 형태**다.

**설계 근거** — 사진에서 손은 보이지 않는다. 얼굴 ref에서 이어지는 것(피부톤·니트 소매 색·손목 굵기)과, 인물 설정에서 역산한 것(짧게 깎은 손톱, 마디가 도드라진 가는 손가락, 관리하지 않은 손)의 결합이다. 매니큐어·반지는 넣지 않는다 — 시선을 뺏고, 컷마다 색이 흔들린다.

**실루엣 판별** — 이 시트에는 인물이 없으므로 실루엣 판별 대상이 아니다. 대신 **얼굴 ref와의 정합**이 판별 기준이다: 피부톤과 소매(차콜 니트) 색이 `ref_mom.png`와 같아야 한다.

### 복붙 프롬프트

```
A hand study reference sheet. Four separate close-up studies of the SAME pair of
adult female hands, arranged in a row on one plain surface at the same scale.
No figure, no face, no body — hands and forearms only, cropped just below the
elbow. Neutral empty background, soft warm cream, no table, no surface detail,
no props, no text, no labels, no borders.

THE HANDS:
- Belonging to a Korean woman in her mid-thirties. Slim hands, slightly long
  fingers with visible knuckles, narrow wrists, faint tendons on the back of the
  hand. Fingernails cut short and plain, unpolished, no ring, no bracelet, no
  watch, no nail art. Working hands, cared for by no one.
- Skin is warm and pale with cool undertones in the shadows. There is a faint dry
  roughness across the knuckles.
- Each study shows the charcoal grey knit sweater cuff ending at the wrist, the
  same charcoal grey as her sweater. An off-white sleeve edge shows just beneath it.

THE FOUR STUDIES — all hands are EMPTY. They hold nothing whatsoever:
1. One open hand seen from the back, fingers relaxed and slightly apart.
2. One open hand seen from the palm side, fingers gently curled, palm upward.
3. One hand loosely closed — the fingers curl in but there is NOTHING inside the
   fist. The hollow is visible.
4. Both hands folded over each other, resting, fingers interlaced loosely.

Do NOT place any object in or near these hands: no pen, no pencil, no paper, no
notebook, no spoon, no thermometer, no cup, no phone. Nothing.

=== STYLE ===
- Medium: soft gouache and thin watercolor wash on cold-press paper, storybook
  picture-book painting. Hand-painted, NOT digital cel-shading.
- Palette: soft neutral pastel, low chroma, warm cream ground.
  No pure black, no pure white. Chroma stays low across the whole frame.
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

**첨부할 사진:** 없음. 대신 **`assets/character-ref/ref_mom.png`(3번 결과물)을 첨부**해 피부톤과 소매 색을 잇는다.
**저장 경로:** `assets/character-ref/ref_mom_hands.png`

---

# 5. 아빠 (이영환) — 정면 / 반측면

**설계 근거**

| 출처 | 가져온 것 |
|---|---|
| **사진** (`이영환-아빠.png`) | 짧게 친 검은 머리, **넓은 이마와 M자 기미의 헤어라인**, 옆·뒤가 짧고 윗머리만 조금 남은 형태. 얼굴이 **넓고 각진 사각형**, 턱이 두껍고 **목이 굵다**. 눈은 작고 약간 처졌으며 눈두덩이 두툼해 무거운 인상. 눈썹은 짧고 진하다. 입술은 얇고 다물려 있다. 어깨가 넓고 상체가 두껍다. 전체 인상 — **말이 없고 감정을 드러내지 않는 사람** |
| **바이블 §2** | 큰 실루엣 / 말이 적다 / 대부분 뒷모습·실루엣 / **4화에서 처음 정면 클로즈업** |
| **창작** | 의상 — 다크 슬레이트 그레이 라운드넥 니트 + 짙은 남색 면바지. 사진의 검정 니트에서 왔으나 `No pure black`에 따라 눌렀다 |

**실루엣 판별** — 세 인물 중 **압도적으로 넓고 두꺼운 상체**. 짧은 머리 때문에 **뒤통수가 매끈한 한 덩어리 곡선**이고 목이 굵어 어깨와 머리 사이가 거의 끊기지 않는다. 엄마(가는 어깨 + 묶음 돌기)와 정확히 반대 실루엣이다. 원장님과도 반대 방향으로 설계했다 — **아빠는 넓고 두껍게, 원장님은 좁고 얇게.**

**표정 — 2종만**

| # | 표정 | 근거 |
|---|---|---|
| 1 | **기본값: 무표정** — 감정이 없는 게 아니라 밖으로 내보내지 않는 얼굴. 시선이 정면보다 살짝 아래 | 비트 8 |
| 2 | **눌러 삼킴** — 변화가 아주 작다. 눈이 반쯤 감기고 아래턱이 굳고 입꼬리가 미세하게 내려간다. **울지 않는다** | 비트 10 |

> 1화에서 아빠 정면은 실제로 쓰이지 않는다(비트 10도 옆모습·반측면까지만). 그래도 이 시트를 먼저 뽑는 이유는 **6번 뒷모습 ref의 체형·머리 기준이 여기서 나오기 때문**이다. 4화 정면 클로즈업 때 이 시트를 다시 쓴다.

### 복붙 프롬프트

```
A character reference sheet for a single Korean man in his late thirties. Three
views of the SAME man side by side on one plain surface, evenly spaced, at the
same scale and the same eye level: full-body front view, full-body three-quarter
view, full-body profile view from the side. To the right, one head-and-shoulders
study of the same face, slightly larger. Neutral empty background, soft warm
cream, no floor line, no furniture, no props, no text, no labels, no borders.

THE MAN:
- Late thirties. Physically large: broad shoulders, a thick chest and a thick
  neck, solid rather than muscular. He is noticeably the biggest figure in this
  story. He stands still, arms at his sides, taking up space without meaning to.
- Hair: black, cut short, close at the sides and back with a little length left
  on top. The forehead is broad and the hairline has receded slightly at the
  temples. The back of the head reads as one smooth continuous curve.
- Face: wide and squarish with a heavy jaw. Eyes are small with slightly drooping
  outer corners and thick upper lids, giving a weighted, unreadable look. Irises
  dark brown. The two eyes are hand-drawn and are NOT identical to each other.
  Eyebrows are short and dark. Lips are thin and closed. Faint stubble shadow.
- Clothing, the same in every view: a dark slate grey round-neck knit sweater and
  deep navy cotton trousers. Plain, no pattern, no logo. Dark simple shoes.
- His hands are empty in every view. He holds nothing.

GAZE: in the front view and the head study he faces the camera, but his eyes rest
slightly below the lens rather than meeting it. He does not perform — no smile,
no posed stance. He looks like a man who has said very little today.

EXPRESSIONS — draw exactly two small head studies in a row, nothing more:
1. Neutral: closed, level, giving nothing away. Not cold, not empty — withheld.
2. Swallowing it down: the change is very small. Eyes half-lowered, the jaw set,
   the corners of the mouth dropping a fraction. He does NOT cry.

=== PHOTO USE ===
Use the attached photo ONLY for hairstyle, face shape and overall impression.
Do NOT reproduce photographic likeness, skin texture or lighting.
=== END PHOTO USE ===

=== STYLE ===
- Medium: soft gouache and thin watercolor wash on cold-press paper, storybook
  picture-book painting. Hand-painted, NOT digital cel-shading.
- Palette: soft neutral pastel, low chroma, warm cream ground.
  No pure black, no pure white. Chroma stays low across the whole frame.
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

**첨부할 사진:** `sources/이영환-아빠.png`
**저장 경로:** `assets/character-ref/ref_dad.png`

---

# 6. 아빠 — 뒷모습 전용 ref ★필수★

**왜 별도로 필요한가** (`09_style_tokens.md` §5-8)

> 1화에서 아빠는 **비트 8이 통째로 뒷모습**이고 비트 10도 반측면까지만이다. 정면 클로즈업은 4화가 처음이다. 즉 **이 인물은 1화 내내 뒤통수와 등으로만 존재한다.**
>
> 정면 ref만 있으면 모델은 뒤통수를 매번 새로 지어낸다. 헤어라인의 높이, 목과 어깨가 만나는 각도, 등의 넓이 — 이것들이 컷마다 달라지면 **비트 8의 아빠와 비트 10의 아빠가 다른 사람**이 되고, 정면이 없으니 독자가 그걸 대조할 방법도 없다. 뒷모습이 이 인물의 얼굴이다.

**설계 근거** — 5번 결과물에서 체형·머리·의상을 그대로 잇고, 사진에서는 뒤통수 정보를 얻을 수 없으므로 **정면 헤어라인과 두상 폭에서 역산**했다. 5번을 반드시 함께 첨부해야 한다.

**실루엣 판별** — 이 시트 자체가 실루엣 자산이다. 판별 지표는 세 가지: ① 목이 굵어 **머리와 어깨 사이에 잘록한 구간이 없다** ② 짧은 머리 때문에 **뒤통수가 끊김 없는 매끈한 곡선** ③ 등이 넓고 두껍다. 엄마 뒷모습(가는 어깨 + 낮은 묶음 돌기)과 겹칠 여지가 없다.

### 복붙 프롬프트

```
A back-view reference sheet for the SAME Korean man shown in the attached
character reference. Three views of him from behind, side by side on one plain
surface at the same scale and the same eye level:
1. Full-body straight back view, standing, arms at his sides.
2. Full-body three-quarter rear view, turned slightly so a sliver of his cheek and
   the line of his jaw are just visible — but NOT his eyes and NOT his expression.
3. Back view of his head and shoulders only, closer in, so the hairline at the
   nape, the shape of the skull and the slope of the shoulders read clearly.
Neutral empty background, soft warm cream, no floor line, no furniture, no props,
no text, no labels, no borders.

His face must not be visible in any of these views. Do not turn him around.

WHAT TO CARRY OVER from the attached reference, unchanged:
- The same large build: broad shoulders, thick chest, thick neck. Solid, not
  muscular. He is the biggest figure in this story.
- The same black hair, cut short and close at the sides and back with a little
  length on top. From behind, the back of the skull is one smooth continuous
  curve and the neck is thick enough that there is almost no narrowing between
  head and shoulders. The hairline at the nape is a soft, slightly uneven edge,
  not a razored line.
- The same dark slate grey round-neck knit sweater and deep navy trousers. Plain,
  no pattern, no logo. The sweater hangs with soft folds across the upper back
  and at the elbows.
- His hands are empty. He holds nothing.

Posture: still and unremarkable. Shoulders level or a fraction dropped. He is not
slumped, not dramatic, not grieving. He is simply a large quiet man standing with
his back to us.

=== PHOTO USE ===
Use the attached photo ONLY for hairstyle, head shape and overall build.
Do NOT reproduce photographic likeness, skin texture or lighting.
The attached character reference sheet defines his identity — match it exactly.
=== END PHOTO USE ===

=== STYLE ===
- Medium: soft gouache and thin watercolor wash on cold-press paper, storybook
  picture-book painting. Hand-painted, NOT digital cel-shading.
- Palette: soft neutral pastel, low chroma, warm cream ground.
  No pure black, no pure white. Chroma stays low across the whole frame.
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

**첨부할 사진:** `sources/이영환-아빠.png` + **`assets/character-ref/ref_dad.png`(5번 결과물)**
**저장 경로:** `assets/character-ref/ref_dad_back.png`

---

# 7. 원장님 (익명 통합 1인)

> **1화에는 등장하지 않는다.** 대본 전 13개 비트를 확인했고 대사 0개, 화면 0컷이다(집필 노트 "원장님 0"). **1화 컷 프롬프트에 이 ref를 첨부하지 마라.** 2화 비트 3(진료실)이 첫 등장이므로 2화 착수 전까지만 뽑으면 된다.

**설계 근거**

| 출처 | 가져온 것 |
|---|---|
| **사진** | **없음.** 이 인물은 실존 의료진 2인을 통합한 익명 캐릭터다(바이블 §6). 어느 쪽과도 닮게 그리지 않는 것이 설계 요구사항이다 |
| **바이블 §2 시각규칙** | 안경 / 중년 / **표정을 크게 쓰지 않음** / **항상 책상 너머** |
| **창작 (확정)** | **성별을 남성으로 확정한다.** 바이블은 성별을 명시하지 않으나 `09_style_tokens.md` §5-7이 "여성/남성 미지정 위험"을 지적한다. 미지정으로 두면 회차마다 성별이 흔들린다. 남성으로 고정하면 엄마와 실루엣이 자동으로 갈린다 |
| **창작 (실루엣)** | **아빠와 정반대 체형** — 마르고 어깨가 좁고 세로로 길다. 아빠(넓고 두꺼움)와 같은 화면에 서는 일은 드물지만, 둘 다 중년 남성이므로 체형을 갈라두지 않으면 뒷모습에서 섞인다 |
| **창작 (착의)** | 은테 얇은 안경 + 오프화이트 가운 + 옅은 회색 셔츠. 반백의 짧은 머리. 넥타이 없음(캐주얼한 개원의 인상) |

**실루엣 판별** — **좁고 얇고 세로로 긴 실루엣 + 안경.** 아빠와의 대비가 핵심 장치다. 여기에 착의(가운)와 **거의 항상 앉아 있는 자세**가 더해진다. 엄마와는 성별·가운으로 갈린다.

**표정 — 1종만**

| # | 표정 | 근거 |
|---|---|---|
| 1 | **중립적 경청** — 표정을 크게 쓰지 않는다. 눈이 안경 너머에서 상대를 정확히 보고 있고, 입은 다물려 있다. 위로하지도 단정하지도 않는 얼굴 | 바이블 §2 "표정을 크게 쓰지 않음", "확답하지 않는 전문가" |

**★ "항상 책상 너머"를 ref에 넣을 것인가**

넣지 않는다. 그것은 **컷의 카메라 규칙**이지 인물의 외형이 아니다. ref에 책상을 그려 넣으면 §5-6 위반이 되고, 이 인물이 나오는 모든 컷에 같은 책상이 복사된다. 대신 **앉은 자세 뷰를 시트에 포함**해 "이 사람은 대개 앉아 있다"는 정보만 남긴다 — 책상 없이.

### 복붙 프롬프트

```
A character reference sheet for a single fictional Korean man in his fifties, a
doctor. Three views of the SAME man side by side on one plain surface, evenly
spaced, at the same scale and the same eye level: full-body front view standing,
full-body three-quarter view standing, and a seated view — seated upright on a
plain chair with NO desk, NO table and NO objects in front of him. To the right,
one head-and-shoulders study of the same face, slightly larger. Neutral empty
background, soft warm cream, no floor line, no furniture beyond the plain chair,
no props, no text, no labels, no borders.

THE MAN:
- Fifties. Lean and narrow: slim shoulders, a slight frame, tall and vertical in
  silhouette. He is physically the opposite of a large heavy man — noticeably
  slender.
- Hair: short, dark grey going white at the temples, combed back plainly.
- Glasses: thin silver wire-frame, rectangular lenses, sitting level on the nose.
  The glasses are the first thing you notice about him.
- Face: long, with a narrow jaw and slight hollows under the cheekbones. Eyes are
  calm and steady behind the lenses, with fine lines at the outer corners. The
  two eyes are hand-drawn and are NOT identical to each other. Eyebrows are grey
  and thin. Mouth closed, neither kind nor stern.
- Clothing, the same in every view: an off-white doctor's coat, open, over a pale
  grey shirt and dark grey trousers. No tie. No stethoscope, no name badge, no
  clipboard, no pen — nothing in the pockets and nothing in his hands.
- His hands are empty in every view. In the seated view they rest loosely on his
  own knees.

GAZE: he looks straight ahead, level and attentive. He is listening, not
speaking. No smile, no reassurance, no authority display — this is a man who
does not overstate what he knows.

EXPRESSION — draw exactly one small head study, nothing more:
1. Neutral attentiveness: the face barely moves. His eyes are precisely on the
   person in front of him, mouth closed. He is neither comforting nor concluding.

This is an invented, anonymous character. Do not base him on any real person.

=== STYLE ===
- Medium: soft gouache and thin watercolor wash on cold-press paper, storybook
  picture-book painting. Hand-painted, NOT digital cel-shading.
- Palette: soft neutral pastel, low chroma, warm cream ground.
  No pure black, no pure white. Chroma stays low across the whole frame.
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

**첨부할 사진:** 없음 (창작 캐릭터. 실존 의료진과 닮게 그리지 않는 것이 요구사항이다)
**저장 경로:** `assets/character-ref/ref_director.png`

---

# 검수 체크리스트 — 뽑은 ref가 합격인가

각 ref를 저장하기 **전에** 통과시킨다. 한 항목이라도 🔴면 저장하지 말고 다시 뽑는다.

## A. 화풍 (전 인물 공통) — 여기서 뚫리면 전 컷이 오염된다

| # | 판정 기준 | 실패 시 |
|---|---|---|
| A1 | 🔴 **종이 그레인이 화면 전체에 보이는가.** 확대하지 않고도 거친 결이 보여야 한다 | 매끈하면 `09_style_tokens.md` §6 프레이밍 역전 문구를 `=== STYLE ===` 바로 위에 붙이고 재생성 |
| A2 | 🔴 **피부가 매끈한 플라스틱인가.** 볼·이마에 광택 하이라이트가 있으면 실패 | 위와 동일 |
| A3 | 🔴 **좌우 눈이 완전히 똑같은가.** 홍채·캐치라이트가 복사-붙여넣기처럼 대칭이면 실패 | 손그림이면 미세하게 어긋난다. `AVOID`가 무시된 것이므로 재생성 |
| A4 | 🟡 진한 검은 윤곽선이 있는가 | 있으면 웹툰체로 회귀한 것 — 재생성 |
| A5 | 🟡 색면이 플랫한가(붓결이 안 보이는가) | 재생성 |
| A6 | 🟡 순수한 검정 또는 순수한 흰색이 쓰였는가 | 옷·머리에서 자주 뚫린다. 재생성 |
| A7 | 🔴 **배경이 회청색인가.** ref는 중립 크림이어야 한다 | 1화 팔레트가 새어들어온 것 — §5-2 위반. 재생성 |
| A8 | 🟡 시트에 글자·라벨·테두리가 그려졌는가 | 깨진 가짜 글자는 컷으로 전염된다. 재생성 |
| A9 | 🟡 배경에 지어낸 가구·소품·무늬가 들어갔는가 | 재생성 |

## B. 중립 기본형 — 재사용성이 여기서 결정된다

| # | 판정 기준 |
|---|---|
| B1 | 🔴 **손에 무언가를 쥐고 있는가.** 펜·종이·컵·청진기 무엇이든 있으면 실패. 전 인물 전 뷰가 빈손이어야 한다 |
| B2 | 🔴 특정 장면의 감정 연기(오열·분노·환희)가 시트 기본 포즈에 들어갔는가 |
| B3 | 🟡 표정 스터디 개수가 지정 수와 같은가 (시연 3 / 엄마 2 / 아빠 2 / 원장 1). 모델이 임의로 12종 표정 차트를 만들면 재생성 |
| B4 | 🟡 3개 뷰의 인물이 **같은 사람**인가. 얼굴이 뷰마다 다르면 실패 |
| B5 | 🟡 3개 뷰의 스케일과 눈높이가 같은가 |

## C. 인물별 고유 게이트

| 인물 | 판정 기준 |
|---|---|
| **시연 age4** | 🔴 **카메라와 눈이 마주치는 뷰가 하나라도 있는가** → 있으면 반드시 재생성. 5화 정면 컷의 압력을 미리 소진한다<br>🔴 **만 4세로 보이는가.** 두신비, 볼살, 턱 길이로 판정. 7세로 보이면 재생성<br>🔴 **불쌍하게 그려졌는가.** 처진 눈썹·젖은 눈·움츠린 어깨 = 실패. 아이는 자기 세계에서 유능해야 한다<br>🟡 잔머리가 후광처럼 삐져나왔는가 (실루엣 판별 신호)<br>🟡 눈이 애니메 왕눈이 되지 않았는가 |
| **시연 age7** | 🔴 age4와 **같은 아이로 읽히는가.** 나란히 놓고 본다<br>🔴 카메라 아이컨택 없음<br>🟡 머리모양·옷 색이 age4와 동일한가 |
| **엄마** | 🔴 **머리가 하나로 묶여 있는가.** 사진처럼 풀린 단발이면 실루엣 장치가 무너진다 — 재생성<br>🟡 손이 비어 있는가 (B1과 중복 확인. 이 인물에서 가장 자주 뚫린다)<br>🟡 눈물이 흐르고 있는가 → 표정 2는 흘리지 않는다. 흐르면 재생성 |
| **엄마 손** | 🔴 **소매의 차콜 그레이가 `ref_mom.png`와 같은 색인가**<br>🔴 **피부톤이 `ref_mom.png`와 같은가**<br>🔴 네 개 스터디 전부 빈손인가. 주먹 안이 비어 보이는가<br>🟡 반지·매니큐어·시계가 없는가 |
| **아빠** | 🟡 세 인물 중 가장 크고 두꺼운가<br>🟡 표정 2가 우는 얼굴이 되지 않았는가 |
| **아빠 뒷모습** | 🔴 **얼굴이 보이는 뷰가 있는가** → 있으면 재생성<br>🔴 **`ref_dad.png`와 같은 사람인가.** 머리 길이·어깨 폭·니트 색으로 판정<br>🟡 목과 어깨 사이가 잘록해지지 않았는가 (굵은 목이 이 인물의 뒷모습 식별자다)<br>🟡 자세가 극적이지 않은가 (어깨를 축 늘어뜨린 비탄 포즈면 재생성) |
| **원장님** | 🔴 **책상·서류·청진기가 그려졌는가** → 있으면 재생성 (§5-6)<br>🔴 **아빠와 체형이 구분되는가.** 나란히 놓고 실루엣만 봐서 섞이면 재생성<br>🟡 안경이 세 뷰 모두 같은 형태인가<br>🟡 표정이 과한가 (미소·근엄 모두 실패. "표정을 크게 쓰지 않음") |

## D. 최종 — 7장을 한 화면에 놓고

| # | 판정 기준 |
|---|---|
| D1 | 🔴 **7장의 화풍이 서로 같은가.** 한 장만 매끄럽거나 한 장만 채도가 높으면 그 장만 재생성 |
| D2 | 🔴 **인물 4인의 실루엣을 검은 덩어리로 만들었다고 상상했을 때 전부 구분되는가.** 특히 ① 아빠 vs 원장님 ② 엄마 뒷모습 vs 시연 뒷모습 |
| D3 | 🟡 썸네일 크기(200px)로 줄여도 누가 누구인지 구분되는가 |
| D4 | 🟡 7장 모두 배경이 같은 중립 크림인가 |

## E. 통과 후 할 일

1. `assets/character-ref/`에 지정 파일명으로 저장한다. **기존 4장(캐릭터명 "지안")은 폐기**(`00_setup.md`).
2. `continuity-keeper`에게 파일명 7개를 등록한다.
3. `prompt-smith`에게 **1화 첨부 서수 5장(①~⑤)** 을 인계한다. 이 문서 §사용 순서의 표를 그대로 쓴다.
4. **2화 이후 ref를 다시 뽑지 않는다.** 회차 팔레트가 바뀌어도 ref는 그대로 두고, 컷 프롬프트에서 `rendered in this episode's palette` 문구로 종속시킨다(`09_style_tokens.md` §4).
