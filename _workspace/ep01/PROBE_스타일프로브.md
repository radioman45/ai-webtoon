# 스타일 프로브 3장 — ★컷 양산 전 필수 게이트★

작성: orchestrator / 근거: `09_style_tokens.md` §1 후속조치 · `11_panel_plan.md` §7 생성순서 권고

---

## 왜 이걸 먼저 하는가

화풍 앵커(`09_style_tokens.md`)는 **미드저니 sref 그리드 없이 문자 서술만으로 합성**됐다.
즉 "검증된 화풍의 재현"이 아니라 **"의도한 화풍의 지시"**다. 실제로 그 화풍이 나오는지는 뽑아보기 전엔 모른다.

**이 게이트를 건너뛰면 25컷을 다 뽑고 나서 화풍이 틀렸음을 알게 된다.**

프로브 3장은 전부 **인물 얼굴이 없는 컷**이다. 얼굴이 있으면 "얼굴이 예쁘냐"에 눈이 가서
화풍 자체를 평가할 수 없다. 설계표의 C01·C06·C03을 그대로 쓴다.

**캐릭터 ref보다 먼저다.** 화풍이 안 잡힌 상태에서 인물 ref를 뽑으면 인물째로 다시 뽑아야 한다.

---

## 공통 지시

- 이미지 모델: GPT-Image / 나노바나나 등. **미드저니 문법(`--ar` / `--no` / `--sref`) 쓰지 않는다.**
- **캔버스 2048px 이상.**
- **첨부 이미지 없음.** 프로브는 맨바닥에서 화풍이 나오는지 보는 시험이다.
- 세 장을 **같은 세션에서 연속으로** 뽑는다. 세션이 바뀌면 화풍이 흔들려 비교가 무의미해진다.
- **글자를 그리게 하지 않는다.** 이 원고는 클린 원고이고 모든 텍스트는 후처리 오버레이다.

---

## 프로브 1 — C01 무인 병원 복도 (9:16 세로)

**무엇을 보는가:** 빈 공간을 견디는가. 안개 강도 0이 제대로 약한가. 종이 그레인이 나오는가.
이 컷이 이 화의 **기준 테두리**를 확립한다.

```
Aspect ratio 9:16 (tall vertical). Canvas 2048px or larger.

=== STYLE ===
- Medium: soft gouache and thin watercolor wash on cold-press paper, storybook
  picture-book painting. Hand-painted, NOT digital cel-shading.
- Palette: desaturated slate blue-grey dominant, faded cream / off-white grounds,
  muted sage green as the only secondary. No pure black, no pure white.
  Chroma stays low across the whole frame.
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

=== PANEL ===
Emptiness is the subject of this panel.
An empty university hospital corridor, seen in one-point perspective with the
vanishing point at the centre of the frame. Low camera angle, extreme long shot.
Fluorescent ceiling lights stretch away and reflect in long streaks on the
polished linoleum floor. Absolutely no people. The corridor runs empty all the
way to the vanishing point.
The space is deliberately bare. Do not add chairs, plants, noticeboards,
signage, trolleys, detailed doors, or any furniture to fill the emptiness.
=== END PANEL ===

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

---

## 프로브 2 — C06 창가의 아이 (3:4 세로)

**무엇을 보는가:** 화풍이 **인물에 묻는가.** 이게 프로브 3장 중 가장 중요하다.
아이를 불쌍하게 그리지 않는가. 블라인드 줄무늬 빛이 과슈 질감으로 나오는가.

⚠️ 얼굴은 보이지 않는다(반측면 뒷모습). **캐릭터 ref가 아직 없으므로 얼굴을 평가하지 마라.**
여기서 보는 건 인체에 얹힌 붓결·색면·빛이지 캐릭터 디자인이 아니다.

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== STYLE ===
(프로브 1의 STYLE 블록을 그대로 복사해 넣는다 — 한 글자도 바꾸지 않는다)
=== END STYLE ===

=== PANEL ===
A living room window in the late afternoon. Venetian blinds cast horizontal
stripes of pale light across the floor and the wall. A four-year-old girl sits
on the floor in front of the window, seen from behind at a three-quarter angle,
full body, eye-level camera. She has a small round silhouette, short dark hair,
a pastel yellow top and mint-green bottoms. One hand is raised near her face,
fingers resting on a stripe of light. Her gaze goes out of the frame, through
the window — she is absorbed and content, occupied by something of her own.
She is calm and capable. She is not sad, not fragile, not pitiful.
Window on the right side of the frame, the girl on the right, the interior of
the room opening to the left. The room is nearly bare — no toys, no clutter,
no decorative furniture.
Mid-depth haze: the far side of the room loses its edges.
=== END PANEL ===

=== AVOID ===
(프로브 1의 AVOID 블록을 그대로 복사해 넣는다)
=== END AVOID ===
```

---

## 프로브 3 — C03 진단서 클로즈업 (3:4 세로)

**무엇을 보는가:** **글자를 안 그리라고 했을 때 진짜로 안 그리는가.** 이게 이 프로브의 핵심이다.

설계표는 「자폐」·검색어·벽시계·클로저를 **전부 후처리 오버레이로 판정**했고,
그 판정은 "모델이 빈 자리를 비워둔다"는 전제 위에 서 있다. **전제를 여기서 검증한다.**
안개 강도 1과 종이 결의 대비도 함께 본다.

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== STYLE ===
(프로브 1의 STYLE 블록을 그대로 복사해 넣는다)
=== END STYLE ===

=== PANEL ===
CRITICAL — NO LEGIBLE TEXT ANYWHERE IN THIS IMAGE.
A single sheet of medical paperwork filling the whole frame, seen from almost
directly above, high angle, close shot. The sheet is larger than the frame and
is cropped on the left and right edges, pressing down on the viewer.
All printed type on the document is reduced to soft blurred grey bands and
smudges. Not a single readable letter, number, logo or stamp anywhere. Do not
invent lettering of any kind.
Near the centre of the sheet, leave one small empty area of clean paper roughly
35% of the frame width — this patch stays crisp and unblurred, showing the
paper's fibre texture, while everything around it softens.
Mid-depth haze softens the outer edges of the sheet. No hands, no people.
=== END PANEL ===

=== AVOID ===
(프로브 1의 AVOID 블록을 그대로 복사해 넣는다)
=== END AVOID ===
```

---

## 판정 — 3장을 나란히 놓고

### 🔴 하나라도 걸리면 재생성

| # | 항목 | 실패 신호 |
|---|------|----------|
| 1 | **과슈·수채인가** | 깔끔한 디지털 웹툰체. 매끈한 셀채색. 광택 |
| 2 | **종이 그레인이 화면 전체에 있는가** | 매끈한 디지털 표면. 그레인이 없거나 필터처럼 겉돎 |
| 3 | **진한 검은 윤곽선이 없는가** | 또렷한 벡터 라인아트. 선이 굵고 일정 |
| 4 | **글자가 하나도 안 박혔는가** (프로브 1·3) | 가짜 간판·깨진 활자·서명·워터마크 |
| 5 | **빈 공간을 견뎠는가** (프로브 1) | 의자·화분·안내판·문짝 디테일로 복도를 채움 |
| 6 | **프로브 3에 빈 초점 영역이 남았는가** | 중앙까지 뭉개거나, 거기에 글자를 채워 넣음 |
| 7 | **아이가 불쌍하지 않은가** (프로브 2) | 처진 어깨·젖은 눈·웅크린 자세. 애처로운 분위기 |
| 8 | **순수 검정·순수 흰색이 없는가** | 대비가 세고 HDR스럽다 |

### 🟡 확인만

- 안개가 **반짝이 입자**로 그려졌는가 → 안개는 입자가 아니라 밀도다
- 그림자가 **회흑색**인가 → 청회색이어야 한다
- 프로브 2의 블라인드 줄무늬가 **자로 그은 듯 균일**한가 → 붓결로 흔들려야 한다

---

## 실패했을 때

### 증상: "깔끔한 디지털 웹툰"으로 나온다 (가장 흔함)

`09_style_tokens.md` §6의 **프레이밍 역전 문구**를 `=== STYLE ===` 블록 **바로 위**에 붙이고 재프로브.

```
This is a hand-painted gouache picture-book page, NOT a clean flat digital
webtoon panel. Do NOT default to glossy cel shading or crisp vector lineart.
Keep the brushy, uneven, paper-textured hand-painted surface throughout.
```

> 효과를 본 뒤에는 **다시 빼고 한 번 더 확인**한다. 이 문구가 길어지면 연출·구도 지시를 밀어낸다.

### 증상: 글자가 박힌다 (프로브 3 실패)

이건 **설계 전제가 깨진 것**이므로 그냥 넘어가지 마라.
`11_panel_plan.md` §5의 오버레이 판정 전체가 "모델이 빈 자리를 비워둔다"에 의존한다.

→ `CRITICAL — NO LEGIBLE TEXT` 문구는 이미 PANEL 블록 맨 앞에 있다.
그래도 뚫리면 **orchestrator에 보고하라.** C04·C20·C21·C22·C25의 처리 방식을 다시 정해야 한다
(빈 자리를 못 만들면 「자폐」 컷의 구도 자체가 성립하지 않는다).

### 증상: 빈 복도를 가구로 채운다 (프로브 1 실패)

AVOID의 `extra furniture and props filling empty space`가 안 먹은 것이다.
→ "Emptiness is the subject of this panel."을 **대문자로 바꾸고** 반복해서 재시도.

---

## 통과 후 할 일

1. 3장 중 **가장 의도에 가까운 1장**을 고른다. 셋 다 괜찮으면 **프로브 2**(인물 포함)를 고른다 —
   인물에 화풍이 묻은 증거가 있는 쪽이 앵커로서 값이 크다.
2. `assets/style-ref/style_anchor_01.png` 로 저장한다.
3. 이 시점부터 경로가 **"문자 합성"에서 "이미지 앵커"로 승격**된다.
   이후 모든 컷·ref 프롬프트에 이 파일을 첨부하고, 아래 한 줄을 함께 넣는다:

```
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
```

4. **버리지 마라.** 통과하지 못한 2장도 `assets/style-ref/rejected/`에 남긴다.
   나중에 "왜 이 화풍을 골랐는가"를 되짚을 때 근거가 된다.
5. orchestrator에 통과를 알린다 → 캐릭터 ref 7종(`10_character_ref_prompts.md`) 순서 1번부터 시작.
