# 13_prompts — 1화 「짙은 안개 속에서」 컷별 복붙 프롬프트 (총 26장)

작성: prompt-smith / 2026-08-21
입력: `11_panel_plan.md`(설계 확정) · `12_lettering.md`(좌표 확정) · `09_style_tokens.md`(앵커 고정) · `10_character_ref_prompts.md`(ref 서수) · `08_script_final.md`
대상 모델: GPT-Image / 나노바나나 등 이미지 모델. **미드저니 문법(`--ar` / `--no` / `--sref`)은 쓰지 않는다.**

---

# ⚠️ 첨부 필수 — 이걸 빠뜨리면 26장 전부 틀어집니다

**이 프롬프트들은 이미지를 함께 첨부해야만 작동합니다.** 프롬프트만 붙여넣으면
화풍 앵커가 없는 채로 모델의 기본 웹툰체가 나오고, 캐릭터 ref가 없으면 컷마다 다른 사람이 나옵니다.
**텍스트로 아무리 정확하게 써도 첨부를 대신하지 못합니다.**

컷마다 **그 컷 전용 첨부 목록**이 적혀 있습니다. 서수(1번째·2번째…)는 **컷마다 다릅니다.**
인물이 없는 컷은 스타일 앵커 1장만 올립니다. 하드코딩하지 말고 **매 컷 그 컷의 목록대로** 올리세요.

```
전체에서 쓰이는 첨부 자산 (파일명 고정)
  assets/style-ref/style_anchor_01.png      ← 전 컷 필수. 스타일 프로브 통과본
  assets/character-ref/ref_siyeon_age4.png  ← 시연 (만 4세)
  assets/character-ref/ref_mom.png          ← 엄마 (정아현)
  assets/character-ref/ref_mom_hands.png    ← 엄마 손 전용
  assets/character-ref/ref_dad.png          ← 아빠 (정면/반측면)
  assets/character-ref/ref_dad_back.png     ← 아빠 뒷모습
  ※ ref_siyeon_age7.png · ref_director.png 는 1화 컷에 절대 첨부하지 않습니다
```

**첨부 순서 규칙(고정):** ① 캐릭터 ref(상대 순서 = 시연 → 엄마 → 엄마손 → 아빠 → 아빠뒷모습)
→ ② 스타일 앵커 → ③ 직전 컷 결과(지정된 컷만). **한 컷에 캐릭터 ref 3장 초과 금지.**

---

# 선행 조건 — 아래 둘이 끝나지 않았으면 여기서 멈추세요

| # | 조건 | 확인 방법 | 안 됐으면 |
|---|---|---|---|
| 1 | **스타일 프로브 3장 통과** | `assets/style-ref/style_anchor_01.png` 파일이 존재하고, `PROBE_스타일프로브.md`의 🔴 8항목을 전부 통과했는가 | `PROBE_스타일프로브.md`를 먼저 실행. 이걸 건너뛰면 26컷을 다 뽑고 나서 화풍이 틀렸음을 알게 됩니다 |
| 2 | **캐릭터 ref 5장 확보** | `ref_siyeon_age4` / `ref_mom` / `ref_mom_hands` / `ref_dad` / `ref_dad_back` 5개 파일 존재 + 각 검수 통과 | `10_character_ref_prompts.md`의 의존 순서(1→2→3→4→5)대로 생성. 프로브보다 먼저 뽑지 마세요 |

프로브 3장은 설계표의 C01·C06·C03을 그대로 쓴 것이므로, **통과한 프로브 결과를 C01·C06·C03의 1차 결과로 그대로 채택해도 됩니다.**
다만 아래 C01·C06·C03 프롬프트에는 프로브에 없던 **"글자 자리 비우기" 지시가 추가**돼 있으므로, 오버레이 정합이 중요하면 다시 뽑는 편이 안전합니다.

**화풍이 약하게 나오면**(깔끔한 디지털 웹툰체) 아래 3줄을 `=== STYLE ===` 블록 **바로 위**에 붙이고 재생성하세요. 효과를 본 뒤에는 다시 뺍니다.

```
This is a hand-painted gouache picture-book page, NOT a clean flat digital
webtoon panel. Do NOT default to glossy cel shading or crisp vector lineart.
Keep the brushy, uneven, paper-textured hand-painted surface throughout.
```

---

# 컷별 프롬프트

> 각 코드블록은 **그 자체로 완결**입니다. 블록 하나를 통째로 복사해 붙여넣으세요. "위와 동일"은 없습니다.
> 이 원고는 **클린 원고**입니다 — 대사·나레이션·효과음·검색어·시계 숫자·「자폐」·클로저 4행은 **전부 후처리 오버레이**이며,
> 이미지 모델은 **어떤 글자도 그리지 않습니다.** 그래서 각 프롬프트에는 "글자가 들어갈 자리를 비워두라"는 지시가 수치로 박혀 있습니다.

---

## 장0 — T0 · 타이틀 카드

**비트:** — (본편 외) · **의도:** 형태가 하나도 없는 안개. 아래 1/3만 아주 옅게 밝다 — 바다의 예감(5화 복선).
**비율:** 3:4 · **칸 모양:** 무경계
**첨부 (1장):** 1번째 = `style_anchor_01.png`

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A pure atmospheric colour field of pale slate blue-grey fog, and nothing else.
No objects, no figures, no horizon, no architecture, no recognisable form of any
kind. Dense fog occupies the frame; only the softest tonal drift breaks it up,
everything else dissolves.
The lower third of the image is very slightly brighter and a touch warmer than
the rest — so faint it barely registers. It must NOT resolve into sea, sky,
land, light source or any identifiable shape. It is only a change of value.
No panel border at all: the fog runs to the very edge of the canvas on all four
sides and softens there.
Keep the vertical band from 28% to 64% of the frame height as an even, quiet,
low-incident area with no tonal detail — a title will be placed there later.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 세로 28~64% 대역 = 제목/부제/회차 3행이 얹힐 자리. 형태·톤 변화 금지.

---
## C01 — 대학병원 복도

**비트:** 1 — 2023년 1월, 대학병원 복도 · **의도:** 소실점까지 아무도 없다. 이 화의 기준 테두리를 여기서 확립한다.
**비율:** 9:16 · **칸 모양:** 직사각 — 굵은 테두리(기준) · **안개:** 0 (앵커 내장, 추가 문구 없음)
**첨부 (1장):** 1번째 = `style_anchor_01.png`

```
Aspect ratio 9:16 (tall vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
PANEL FRAME: this panel is bounded on all four sides by a thick, dark, hand-painted
slate border. It is the heaviest border in the sequence — deliberately solid.
Keep the upper 25% of the frame as a quiet, even, low-contrast area (plain
ceiling and far wall) with no detail — the vanishing point stays at mid height.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 상단 25% = 나레이션 3줄(2023년 1월 / 그날의 공기를…) 자리. 소실점은 세로 중앙에 두어 글자와 겹치지 않게 한다.

---
## C02 — 깜빡이는 형광등

**비트:** 1 — 2023년 1월, 대학병원 복도 · **의도:** 복도 끝 형광등 하나가 반쯤 꺼진 순간. 어른의 시선이 아직 낮다(앙각).
**비율:** 4:3 · **칸 모양:** 직사각 · **안개:** 0 (추가 문구 없음)
**첨부 (1장):** 1번째 = `style_anchor_01.png`

```
Aspect ratio 4:3 (horizontal). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A single fluorescent ceiling light at the far end of a hospital corridor, seen
from directly below. Steep upward camera angle, close shot. The tube is caught
mid-flicker — burning at roughly half brightness, its light thin and uncertain.
The ceiling around it is a broad, even, dark expanse.
No people. No signage, no vents, no sprinkler heads, no ceiling tiles with
detail, no props of any kind. Only the light fixture and the dark ceiling.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border, the same weight as the previous panel.
Keep the lower 30% of the frame as an unbroken dark, even, low-contrast ceiling
surface with no fixtures and no tonal incident.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 하단 30% = 나레이션 2줄(복도 끝 형광등 하나가 / 깜빡이고 있었다.) 자리. 반전색(크림) 글자가 얹히므로 어둡고 균질해야 한다.

---
## C03 — 진단서 전면

**비트:** 2 — 두 글자만 읽혔다 · **의도:** 활자가 전부 뭉개져 안 읽힌다. 중앙 부근 두 글자 자리만 또렷.
**비율:** 3:4 · **칸 모양:** 확장형 — 좌우 재단 넘김 · **안개:** 1
**첨부 (1장):** 1번째 = `style_anchor_01.png`

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
CRITICAL — NO LEGIBLE TEXT ANYWHERE IN THIS IMAGE.
A single sheet of medical paperwork filling the whole frame, seen from almost
directly above, high angle, close shot. The sheet is larger than the frame and
is cropped off the left and right edges, pressing down on the viewer.
All printed type on the document is reduced to soft blurred grey bands and
smudges. Not a single readable letter, number, logo or stamp anywhere. Do not
invent lettering of any kind.
The TOP 20% of the sheet is empty margin — clean blank paper with no type bands
at all. The blurred grey type bands begin only below that margin.
Near the centre of the sheet, leave one small empty area of clean paper roughly
35% of the frame width — this patch stays crisp and unblurred, showing the
paper's fibre texture, while everything around it softens.
PANEL FRAME: extended panel — the sheet bleeds off the left and right edges with
no border on those sides.
Mid-depth volumetric haze: background objects lose their edges. No hands, no people.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 상단 20% = 나레이션 2줄(글자가 하나도 / 안 읽혔다.) 자리. 중앙 35% 클린 패치 = C04로 밀고 들어갈 초점.

---
## C04 — 두 글자 자리 (★훅)

**비트:** 2 — 두 글자만 읽혔다 · **의도:** 그 두 글자 자리의 익스트림 클로즈업. 사방은 전부 안개, 이 한 자리만 종이 결이 산다.
**비율:** 3:1 (와이드) · **칸 모양:** 확장형 — 좌우 재단 넘김 · **안개:** 2 ★
**첨부 (1장):** 1번째 = `style_anchor_01.png`

```
Aspect ratio 3:1 (extreme wide horizontal). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
CRITICAL — NO LEGIBLE TEXT ANYWHERE IN THIS IMAGE.
An extreme close-up of one small patch of paper, eye-level, dead flat on.
Dense fog occupies the frame; only one small area holds focus, everything else dissolves.
At the exact centre of the frame, leave one EMPTY area of clean unmarked paper
roughly 35% of the frame width and centred vertically — inside it the paper's
fibre and tooth are sharply visible, warm and alive. Nothing is printed, drawn,
smudged or written inside this patch. It is bare paper.
The LEFT 30% of the frame is a low-contrast field of soft fog with no forms,
no paper edge, no type, no incident of any kind.
The RIGHT 32% of the frame is likewise left empty — soft fog fading out, no
detail whatsoever.
PANEL FRAME: extended panel — the image bleeds off the left and right edges with
no border on those sides.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 중앙 35%(좌우 32.5~67.5%, 세로 중앙) = 「자폐」 두 글자 오버레이 자리 — **위치가 곧 구도, 절대 이동 금지.** 좌측 30% = 나레이션 1줄(딱 두 글자만 빼고.) 자리. 우측 32% = 여운으로 비운다.

---
## C05 — 안개를 쥔 손

**비트:** 3 — 안개를 쥔 손 · **의도:** 엄마의 두 손이 진단서를 쥐는데 종이가 아니라 안개가 쥐어진다. 엄마 대표샷의 확립점.
**비율:** 1:1 · **칸 모양:** 무경계 — 안개가 테두리를 지운다 · **안개:** 2 ★
**첨부 (2장):** 1번째 = `ref_mom_hands.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 1:1 (square). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = hand-study reference for the MOTHER's hands (ref_mom_hands.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A high-angle close shot of a pair of adult woman's hands at the centre of the
frame, seen from above. They belong to a mother in her mid-thirties: short
unpainted nails, prominent knuckles, thin unadorned fingers, no rings, no watch.
Only the cuffs of her charcoal-grey knit sweater are visible; her face and body
are entirely outside the frame.
She is closing her hands around a sheet of paper, but the paper is not paper any
more — it is dissolving into fog as she grips. Pale vapour slips out between her
fingers. The sheet's edges have already lost their form.
Dense fog occupies the frame; only one small area holds focus, everything else dissolves. The one area that holds focus is her hands.
PANEL FRAME: no panel border at all — the fog carries the image out to every
edge of the canvas and softens there.
Keep the upper band of the frame, from the top down to 28% height, as a plain
low-contrast fog surface with no hands, no paper and no detail.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 상단 28% = 나레이션 3줄(종이는 얇았다. / 그런데 손에 / 아무것도 잡히지 않았다.) 자리. **C19와 같은 앵글·같은 손 크기로 뽑아야 매치컷이 성립한다 — 이 컷을 C19 생성 시 첨부한다.**

---
> ### 배치 1 종료 체크포인트 (T0~C05 확정 상태)
> - **장소:** 대학병원 복도 -> 진단서 클로즈업. 집으로 넘어가기 직전.
> - **인물:** 엄마 - **두 손만** 등장(C05). 얼굴·전신 미노출. 시연·아빠 미등장.
> - **소품:** 진단서 1장 - C05에서 안개로 붕괴 완료. 이후 컷에 다시 등장하지 않는다.
> - **감정:** 정적·예감(2) -> 충격(4) -> 무력(4).
> - **안개:** 0 / 0 / 1 / **2** / **2**. 강도 2를 2컷 소진(본편 상한 4컷 중 2 사용, 잔여 2 = C10 역전·C17).
> - **좌우:** 아직 미확정. **다음 컷 C06이 앵커 컷**이다 - 창=오른쪽 / 시연=오른쪽 / 방 안쪽=왼쪽.
> - **테두리 궤적:** C01에서 가장 굵은 직사각으로 기준 확립 -> C03·C04 확장형 -> C05 무경계로 풀림.

---

## C06 — 창가의 아이 (좌우 앵커 컷)

**비트:** 4 - 창가의 아이 · **의도:** 블라인드 빛 줄무늬 앞에 앉은 시연. **이 컷이 이 화의 좌우를 확정한다.**
**비율:** 3:4 · **칸 모양:** 직사각 · **안개:** 1
**첨부 (2장):** 1번째 = `ref_siyeon_age4.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for SIYEON, the four-year-old girl (ref_siyeon_age4.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A living room window in the late afternoon. Venetian blinds cast horizontal
stripes of pale light across the floor and the wall. A four-year-old girl sits
on the floor in front of the window, seen from behind at a three-quarter angle,
full body, eye-level camera.
SIYEON is four years old: a small round silhouette, deep brown-black hair
gathered into one low short ponytail at the back with many loose baby hairs
standing out from the crown and temples in a soft rough halo, no fringe and the
forehead fully exposed, no glasses, a pastel yellow top and mint-green bottoms.
One hand is raised near her face, fingers resting on a stripe of light. Her gaze
goes out of the frame, through the window. She is calm and capable, absorbed in something of her own. She is not sad, not fragile, not pitiful.
LEFT/RIGHT LOCK - this panel sets the geography for the whole episode:
the window is on the RIGHT side of the frame, the girl is on the RIGHT, and the
interior of the room opens to the LEFT.
The room is nearly bare - no toys, no clutter, no decorative furniture.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border.
Mid-depth volumetric haze: background objects lose their edges.
Keep the LEFT column of the frame - from the left edge to 62% width, from the top
down to 46% height - as a plain, evenly lit, low-contrast wall with no furniture,
no pictures, no light stripes and no detail of any kind.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 좌측 컬럼(x0~62%, y0~46%) = 나레이션 4줄 자리. 아이 전신이 y46% 아래에 오도록 하여 글자와 겹치지 않게 한다. 좌우 확정: 창·시연=오른쪽 / 방 안쪽=왼쪽.

---
## C07 — 빛 줄무늬 위의 손가락

**비트:** 4 - 창가의 아이 · **의도:** 시연의 손가락이 바닥의 빛 줄무늬를 따라 까딱인다. 아이의 세계는 아이의 것이다.
**비율:** 9:16 · **칸 모양:** 무경계 - 빛이 테두리를 녹인다 · **안개:** 1
**첨부 (2장):** 1번째 = `ref_siyeon_age4.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 9:16 (tall vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for SIYEON, the four-year-old girl (ref_siyeon_age4.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A high-angle close shot of a four-year-old girl's hand only - no face, no body,
no other part of her in frame. Her small fingers rest on the floor across a
stripe of pale light thrown by venetian blinds, one fingertip lifted mid-tap as
if following the stripe. The pastel yellow cuff of her sleeve is just visible.
The gesture is unhurried, curious and self-possessed - never distressed.
The floor around the light stripes is bare. No toys, no objects, no pattern.
PANEL FRAME: no panel border - the light dissolves the edges and the painting
runs out to the canvas edge on all sides.
Mid-depth volumetric haze: background objects lose their edges.
Keep the UPPER RIGHT area of the frame - from 55% width to the right edge,
from 8% to 34% height - as a dark surface that the light does not reach: an
even, low-contrast shadow with no stripes and no detail.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 우상단(x55~100%, y8~34%) = SFX 「아—」 오버레이 자리. 빛이 닿지 않는 어두운 면이어야 반투명 글자가 읽힌다. 나레이션 2줄은 컷 아래 오프패널 자막이므로 컷 위 자리는 필요 없다.

---
## C08 — 세 번 불렀다

**비트:** 5 - 세 번 불렀다 · **의도:** 엄마가 방 안쪽에서 아이의 뒤를 부른다. 두 사람 사이의 거리가 보이는 관찰자 시점.
**비율:** 4:3 · **칸 모양:** 직사각 · **안개:** 1
**첨부 (3장):** 1번째 = `ref_siyeon_age4.png` / 2번째 = `ref_mom.png` / 3번째 = `style_anchor_01.png`

```
Aspect ratio 4:3 (horizontal). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for SIYEON, the four-year-old girl (ref_siyeon_age4.png).
Image 2 = character reference for the MOTHER (ref_mom.png).
Image 3 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A living room, eye-level camera, medium long shot from an observer's distance so
that the space between the two people is clearly visible.
The MOTHER is in her mid-thirties: hair gathered in a single low ponytail,
smoothly gathered with no flyaway hairs, a charcoal-grey knit sweater, no
accessories, no props in her hands. She stands in the inner part of the room on the LEFT side of the
frame, turned three-quarters toward the window, calling toward the child. Her
face is angled away and shadowed; do not show a full frontal face.
SIYEON is four years old: a small round silhouette, deep brown-black hair
gathered into one low short ponytail at the back with many loose baby hairs
standing out from the crown and temples in a soft rough halo, no fringe and the
forehead fully exposed, no glasses, a pastel yellow top and mint-green bottoms. She sits at the window on the RIGHT side of the frame with her
back to us, unchanged from the earlier window panel. She is calm and capable, absorbed in something of her own. She is not sad, not fragile, not pitiful.
LEFT/RIGHT LOCK: mother LEFT, window and child RIGHT. Do not mirror.
Venetian blind light stripes fall across the floor between them.
The room is bare - no furniture, no clutter, no decoration.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border.
Mid-depth volumetric haze: background objects lose their edges.
Keep the RIGHT HALF of the frame - from 48% width to the right edge, from the
top down to 55% height - completely clear: nothing in that area except the
child's head and the plain wall behind her. No objects, no window-frame detail,
no light incident.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 우측 절반 상단(x48~100%, y0~55%) = **의도적 침묵의 여백.** 말풍선 2개는 좌측 x3~44%에만 얹히고, 이 자리는 대답이 없는 자리로 비워 둔다.

---
## C09 — 빗나가는 시선

**비트:** 5 - 세 번 불렀다 · **의도:** 시연의 두 눈. 시선 궤적이 엄마 얼굴을 통과해 창밖으로 빠져나간다.
**비율:** 1:1 · **칸 모양:** 확장형 - 우측만 재단 넘김 · **안개:** 1
**첨부 (2장):** 1번째 = `ref_siyeon_age4.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 1:1 (square). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for SIYEON, the four-year-old girl (ref_siyeon_age4.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
An extreme close-up of a four-year-old girl's two eyes, eye-level, filling the
centre of the frame. Dark irises, soft lashes, a child's smooth brow.
IMPORTANT: the two eyes are NOT mirror images of each other - the irises sit at
slightly different heights and angles, the catchlights differ, exactly as in a
hand-painted portrait. No anime sparkle, no glossy wet highlights.
Her focus passes straight THROUGH the viewer and continues out beyond the right
edge of the frame. Make this visible as an extremely faint, soft flow of light
travelling left to right across the upper middle of the frame - a drift of
value, not a drawn line, not a beam, not a ray effect.
She does NOT make eye contact with the viewer. Her eyes are focused far beyond
the camera plane, not on it - the pupils are not aimed at the lens.
Her expression is neutral and untroubled. Not vacant, not sad, not pitiful.
PANEL FRAME: bounded by a dark hand-painted border on the top, bottom and left
sides only - on the RIGHT the image runs off the edge with no border, opening in
the direction her focus travels.
Mid-depth volumetric haze: background objects lose their edges.
Keep the LOWER 24% of the frame - below the lashes, across the cheek - as a
single dark, even, low-contrast surface with no detail and no light incident.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 하단 24%(속눈썹 아래·볼) = 나레이션 2줄(세 번 불렀다. / 네 번은 부르지 못했다.) 자리. 시선 궤적은 그 위에서 끝나야 하며, 궤적 위에 글자를 얹지 않는다.

---
## C10 — 반전 - 아이의 눈에는

**비트:** 6 - 반전, 아이의 눈에는 · **의도:** 카메라가 아이 쪽으로 돈다. 아이 눈높이에서 본 엄마는 안개 속에 있다 - 얼굴이 지워졌다.
**비율:** 4:3 · **칸 모양:** 확장형 - 좌우 재단 + 상하 테두리 소실 · **안개:** 역전
**첨부 (2장):** 1번째 = `ref_mom.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 4:3 (horizontal). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for the MOTHER (ref_mom.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
First-person point of view from a four-year-old child's eye height: a LOW camera
angle looking up and across a living room, medium long shot.
The MOTHER is in her mid-thirties: hair gathered in a single low ponytail,
smoothly gathered with no flyaway hairs, a charcoal-grey knit sweater, no
accessories, no props in her hands. She stands on the LEFT side of the frame, in the same position as
the earlier two-shot. But here she is only an OUTLINE - her face is gone,
dissolved away; her ponytail and the shape of her shoulders and knit sweater are
just readable as a soft silhouette and nothing more. Do not draw eyes, nose,
mouth or any facial feature.
INVERTED FOG: the fog surrounds the VIEWER's side of the frame, thickest
closest to the camera; the distant figure is the only clear thing in it.
The room, the window light and the far wall stay comparatively legible; it is the
near air, the space between the viewer and the mother, that is thick.
LEFT/RIGHT LOCK: mother LEFT. Do not mirror.
PANEL FRAME: extended panel - the image bleeds off the left and right edges, and
the top and bottom borders dissolve away into the fog. Effectively borderless,
opening outward.
Keep the UPPER RIGHT area - from 54% width to the right edge, from the top down
to 34% height - as featureless fog: no furniture, no window, no incident.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 우상단(x54~100%, y0~34%) = 나레이션 3줄(나는 아이가 / 안개 속에 있다고 / 생각했다.) 자리. 엄마 윤곽은 좌측에 두어 글자와 분리한다.

---
## C11 — 먼지 한 톨

**비트:** 6 - 반전, 아이의 눈에는 · **의도:** 아이의 눈이 실제로 초점을 맺고 있던 곳. **이 화에서 가장 또렷한 컷** - 아이의 세계엔 안개가 없다.
**비율:** 3:4 · **칸 모양:** 직사각 - 이 화에서 가장 얇고 또렷한 테두리 · **안개:** 0 (안개 없음. 추가 문구 없음)
**첨부 (1장):** 1번째 = `style_anchor_01.png`

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
An extreme close-up of the top edge of a wooden window sill, eye-level, flat on.
A single speck of dust rests on the wood. The speck is startlingly precise -
the sharpest, most exactly rendered thing anywhere in this episode - and the
wood grain beneath it is equally crisp, every fibre and every small nick legible.
NO fog and NO haze in this panel at all, not even in the background plane. The
air is completely clear. This is the one panel where everything holds its edge.
Nothing else is in frame: no window glass detail, no curtain, no room, no
people, no other objects. Just sill, grain and one speck.
PANEL FRAME: bounded on all four sides by the THINNEST and CRISPEST border in the
sequence - a fine, clean, unbroken dark line, noticeably lighter in weight and
sharper than every other panel.
Keep the LOWER 24% of the frame as a plain, evenly toned stretch of sill or wall
with no grain incident, no speck and no detail.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 하단 24% = 나레이션 2줄(아이가 보고 있던 건 / 창틀의 먼지 한 톨이었다.) 자리. 먼지 한 톨은 그 위쪽에 둔다. 이 컷은 종이 우물(paper-well) 없이 글자가 바로 얹히므로 바탕이 균질해야 한다.

---
## C12 — 02:40 (매치컷 마스터)

**비트:** 7 - 02:40 / 03:55 / 05:10 · **의도:** 밤. 엄마가 우는 아이를 안고 방을 걷는다. **세 컷 매치컷의 기준 프레임.**
**비율:** 9:16 · **칸 모양:** 직사각 (3컷 동일 두께) · **안개:** 0 (추가 문구 없음)
**첨부 (3장):** 1번째 = `ref_siyeon_age4.png` / 2번째 = `ref_mom.png` / 3번째 = `style_anchor_01.png`

```
Aspect ratio 9:16 (tall vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for SIYEON, the four-year-old girl (ref_siyeon_age4.png).
Image 2 = character reference for the MOTHER (ref_mom.png).
Image 3 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A bedroom at night, eye-level camera, medium long shot, camera locked off and
completely static.
The MOTHER is in her mid-thirties: hair gathered in a single low ponytail,
smoothly gathered with no flyaway hairs, a charcoal-grey knit sweater, no
accessories. She stands at the CENTRE of the frame, walking the floor with her
child carried on her LEFT arm, caught mid-step. Her face is turned down and away
and stays in shadow; do not show a full frontal face.
SIYEON is four years old: a small round silhouette, deep brown-black hair
gathered into one low short ponytail at the back with many loose baby hairs
standing out from the crown and temples in a soft rough halo, no fringe and the
forehead fully exposed, no glasses, a pastel yellow top and mint-green bottoms. She is carried against her mother's shoulder.
The child is crying - mouth open, face crumpled, her small body arched slightly
away from the shoulder. She is tired and unsettled. Do NOT render her as pitiful
or as a spectacle of suffering; this is a child who cannot find sleep, not a
machine for weeping.
A digital wall clock hangs in the UPPER RIGHT of the frame, occupying the band
from 6% to 16% of the frame height. Its display panel is COMPLETELY BLANK - an
empty dark rectangle. Draw no digits, no colon, no segments, no numerals and no
markings of any kind on it.
The UPPER LEFT of the frame, from 20% to 40% height, is a plain unbroken dark
wall - no pattern, no picture, no furniture, no light incident.
The single light source is a thin band of corridor light falling through a gap in
the door. No lamp, no ceiling light, no window light, no moonlight.
The room is bare - no cot, no toys, no shelves, no decoration.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border, identical in weight to the other two panels of this trio.
MATCH-CUT MASTER: this framing is the master for a trio of three panels. Fix the
camera position, the figure's position and scale, the clock's position and the
light exactly here - the two following panels must reproduce them without any
change.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 우상단 y6~16% = 벽시계 **표시 패널을 완전히 비운다**(시각은 오버레이). 좌상단 y20~40% = SFX 「으—응」 자리, 무늬 없는 어두운 벽면. 나레이션은 컷 아래 오프패널 자막.

---
## C13 — 03:55 (매치컷 2)

**비트:** 7 - 02:40 / 03:55 / 05:10 · **의도:** 완전히 동일한 구도. 아이는 울음을 그쳤으나 몸이 굳어 있다.
**비율:** 9:16 · **칸 모양:** 직사각 (C12와 동일) · **안개:** 0 (추가 문구 없음)
**첨부 (4장):** 1번째 = `ref_siyeon_age4.png` / 2번째 = `ref_mom.png` / 3번째 = `style_anchor_01.png` / 4번째 = `C12 결과 이미지`

```
Aspect ratio 9:16 (tall vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for SIYEON, the four-year-old girl (ref_siyeon_age4.png).
Image 2 = character reference for the MOTHER (ref_mom.png).
Image 3 = style reference (style_anchor_01.png).
Image 4 = your finished result for cut C12.
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
The attached previous panel result defines the exact framing to be reproduced.
Match it; do not reinterpret the staging.
=== END REFERENCE USE ===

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
A bedroom at night, eye-level camera, medium long shot, camera locked off and
completely static.
The MOTHER is in her mid-thirties: hair gathered in a single low ponytail,
smoothly gathered with no flyaway hairs, a charcoal-grey knit sweater, no
accessories. She stands at the CENTRE of the frame, walking the floor with her
child carried on her LEFT arm, caught mid-step. Her face is turned down and away
and stays in shadow; do not show a full frontal face.
SIYEON is four years old: a small round silhouette, deep brown-black hair
gathered into one low short ponytail at the back with many loose baby hairs
standing out from the crown and temples in a soft rough halo, no fringe and the
forehead fully exposed, no glasses, a pastel yellow top and mint-green bottoms. She is carried against her mother's shoulder.
The child has stopped crying. Her eyes are closed, but her body is still rigid
against her mother's shoulder - not asleep, only quiet. Do NOT render her as
pitiful or as a spectacle of suffering.
A digital wall clock hangs in the UPPER RIGHT of the frame, occupying the band
from 6% to 16% of the frame height. Its display panel is COMPLETELY BLANK - an
empty dark rectangle. Draw no digits, no colon, no segments, no numerals and no
markings of any kind on it.
The UPPER LEFT of the frame, from 20% to 40% height, is a plain unbroken dark
wall - no pattern, no picture, no furniture, no light incident.
The single light source is a thin band of corridor light falling through a gap in
the door. No lamp, no ceiling light, no window light, no moonlight.
The room is bare - no cot, no toys, no shelves, no decoration.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border, identical in weight to the other two panels of this trio.
MATCH-CUT LOCK: reproduce the attached previous result with pixel-identical
framing - same camera position, same figure position and scale, same clock
position, same light, same room. The ONLY thing that changes is the child's state
described above. Do not re-stage, re-crop, re-light or redraw anything else.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 우상단 y6~16% = 벽시계 **표시 패널을 완전히 비운다**(시각은 오버레이). 좌상단 y20~40% = SFX 「으—응」 자리, 무늬 없는 어두운 벽면. 나레이션은 컷 아래 오프패널 자막.

---
## C14 — 05:10 (매치컷 3)

**비트:** 7 - 02:40 / 03:55 / 05:10 · **의도:** 완전히 동일한 구도. 아이는 이미 지쳐 눈만 뜨고 있다. 엄마의 어깨선만 조금 더 내려갔다.
**비율:** 9:16 · **칸 모양:** 직사각 (C12·C13과 동일) · **안개:** 0 (추가 문구 없음)
**첨부 (4장):** 1번째 = `ref_siyeon_age4.png` / 2번째 = `ref_mom.png` / 3번째 = `style_anchor_01.png` / 4번째 = `C12 결과 이미지`

```
Aspect ratio 9:16 (tall vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for SIYEON, the four-year-old girl (ref_siyeon_age4.png).
Image 2 = character reference for the MOTHER (ref_mom.png).
Image 3 = style reference (style_anchor_01.png).
Image 4 = your finished result for cut C12.
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
The attached previous panel result defines the exact framing to be reproduced.
Match it; do not reinterpret the staging.
=== END REFERENCE USE ===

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
A bedroom at night, eye-level camera, medium long shot, camera locked off and
completely static.
The MOTHER is in her mid-thirties: hair gathered in a single low ponytail,
smoothly gathered with no flyaway hairs, a charcoal-grey knit sweater, no
accessories. She stands at the CENTRE of the frame, walking the floor with her
child carried on her LEFT arm, caught mid-step. Her face is turned down and away
and stays in shadow; do not show a full frontal face.
SIYEON is four years old: a small round silhouette, deep brown-black hair
gathered into one low short ponytail at the back with many loose baby hairs
standing out from the crown and temples in a soft rough halo, no fringe and the
forehead fully exposed, no glasses, a pastel yellow top and mint-green bottoms. She is carried against her mother's shoulder.
The child is past crying and worn out. Her eyes are simply open, quiet and
unfocused, resting on nothing. The mother's shoulder line has dropped a little
lower than in the previous panels - no more than about 2% of the frame height,
with her head position, her scale and her feet unchanged. This is the only change
in the adult. Do NOT
render the child as pitiful or as a spectacle of suffering.
A digital wall clock hangs in the UPPER RIGHT of the frame, occupying the band
from 6% to 16% of the frame height. Its display panel is COMPLETELY BLANK - an
empty dark rectangle. Draw no digits, no colon, no segments, no numerals and no
markings of any kind on it.
The UPPER LEFT of the frame, from 20% to 40% height, is a plain unbroken dark
wall - no pattern, no picture, no furniture, no light incident.
The single light source is a thin band of corridor light falling through a gap in
the door. No lamp, no ceiling light, no window light, no moonlight.
The room is bare - no cot, no toys, no shelves, no decoration.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border, identical in weight to the other two panels of this trio.
MATCH-CUT LOCK: reproduce the attached previous result with pixel-identical
framing - same camera position, same figure position and scale, same clock
position, same light, same room. The ONLY things that change are the child's
state and the small drop in the mother's shoulder line described above. Do not
re-stage, re-crop, re-light or redraw anything else.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 우상단 y6~16% = 벽시계 **표시 패널을 완전히 비운다**(시각은 오버레이). 좌상단 y20~40% = SFX 「으—응」 자리, 무늬 없는 어두운 벽면. 나레이션은 컷 아래 오프패널 자막.

---
> ### 배치 2 종료 체크포인트 (C06~C14 확정 상태)
> - **장소:** 집 거실(낮, C06~C11) -> 침실(밤, C12~C14). 다음은 같은 밤의 부엌(C15).
> - **좌우 앵커 확정(C06):** 창=오른쪽 / 시연=오른쪽 / 방 안쪽·엄마=왼쪽. C08·C10에서 유지됨. **C17까지 유지한다.**
> - **인물 상태:** 시연 - 만 4세, 파스텔 노랑 상의·민트 하의, **낮은 묶음머리 + 잔머리 후광**(앞머리 없음·이마 노출), 안경 없음, 시선은 늘 프레임 밖.
>   엄마 - 하나 묶음(**잔머리 없이 매끈하게**), 차콜 니트. **온전한 정면 얼굴은 아직 한 번도 나오지 않았다**(C17에서 최초이자 유일, 버즈아이).
>   아빠 - **아직 미등장.** 다음 컷 C15가 첫 등장이며 뒷모습만.
> - **소품:** 없음. 벽시계는 C12~C14 안에서만 존재하고 표시 패널은 비어 있다.
> - **안개:** C06~C09 강도 1 -> C10 **역전** -> C11 **0** -> C12~C14 0.
>   **강도 2·역전 소진 = 3컷(C04·C05·C10).** 잔여 1컷은 **C17 전용**이다. 이후 어느 컷에서도 강도 2를 쓰지 않는다.
> - **테두리 궤적:** C11에서 가장 얇고 또렷한 테두리(도달점 1) -> C12~C14 균일한 직사각. 다음 C15에서 다시 무경계로 풀린다.
> - **매치컷 상태:** C12 마스터 프레임 확정. C13·C14는 C12를 첨부해 재현했다.

---

## C15 — 불을 켜지 않는 사람

**비트:** 8 - 불을 켜지 않는 사람 · **의도:** 불 꺼진 부엌. 아빠가 싱크대 앞에서 물을 마신다. 뒷모습만. 말 없이 지나간 한 장면.
**비율:** 3:4 · **칸 모양:** 무경계 - 어둠에 테두리가 녹아 사라진다 · **안개:** 0 (추가 문구 없음)
**첨부 (2장):** 1번째 = `ref_dad_back.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = back-view reference for the FATHER (ref_dad_back.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
An unlit kitchen at night, eye-level camera, medium long shot taken from behind.
The FATHER is in his late thirties: a large heavy build, broad back, thick
neck with no narrowing between head and shoulders, short dark hair, a dark
slate-grey round-neck knit sweater. He stands at the sink on the RIGHT side of the frame, seen
strictly FROM BEHIND, drinking a glass of water. His face is NEVER visible - no
profile, no three-quarter turn, no reflection of his face anywhere. Back of the
head and shoulders only. He is calm and upright, not slumped, not theatrical.
A single plain drinking glass in his hand is the only prop.
The only light in the room is streetlight coming through a window on the LEFT.
No ceiling light, no lamp, no appliance glow.
The window - and the streetlight it carries - occupies ONLY the vertical band
from 25% to 65% of the frame height. Above and below that band the left side of
the frame is a plain, unbroken, unlit dark surface.
Specifically: the LEFT UPPER area from 0% to 22% height, and the LEFT LOWER area
from 70% to 100% height, are featureless dark wall - no window, no light, no
cupboards, no tiles, no counter detail, no pattern, no props.
The kitchen is otherwise bare - no dishes, no bottles, no clutter.
PANEL FRAME: no panel border - the darkness swallows the edges and the painting
runs out to the canvas edge on all sides.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 좌상단 y0~22% = 나레이션 상블록 2줄 자리 / 좌하단 y70~100% = 하블록 3줄 자리. 창의 밝은 면은 세로 25~65% 대역에만 두어 두 블록과 겹치지 않게 한다.

---
## C16 — 자책 - 말풍선이 안개가 된다

**비트:** 9 - 바닥, 자책 (클라이맥스 전반) · **의도:** 엄마가 앉아 있고, 머리 주위 세 자리에서 안개가 피어오르기 시작한다. 안개는 아직 어깨 아래까지만.
**비율:** 3:4 · **칸 모양:** 확장형 - 좌우 재단 넘김 + 하단 테두리가 안개로 소실 · **안개:** 1 (의도적으로 2가 아니다)
**첨부 (2장):** 1번째 = `ref_mom.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for the MOTHER (ref_mom.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A woman sitting on the floor of a dim room, eye-level camera, medium shot,
nearly frontal but with her head bowed so that her face falls into shadow. Do
not render a clear, readable frontal face.
The MOTHER is in her mid-thirties: hair gathered in a single low ponytail,
smoothly gathered with no flyaway hairs, a charcoal-grey knit sweater, no
accessories.
Mid-depth volumetric haze: background objects lose their edges. The fog is LOCAL and low: it gathers only from her shoulders
downward, thickening around her lap and the floor, and the bottom border of the
panel dissolves into it. Above her shoulders the air is still comparatively
clear. Do not flood the whole frame.
CRITICAL EMPTY AREAS - three places around her head must be left completely
bare, with nothing drawn in them at all (no objects, no fog wisps, no texture
incident, no tonal detail). They are reserved:
  - LEFT: from 2% to 46% of the frame width, around 18% to 34% height.
  - RIGHT: from 54% to 98% of the frame width, around 27% to 43% height.
  - TOP CENTRE: from 20% to 80% of the frame width, from 2% to 18% height.
The central vertical band from 46% to 54% width is NOT emptied - that is where
her bowed head sits, and it stays occupied.
The room is bare - no furniture, no props, no decoration.
PANEL FRAME: extended panel - the image bleeds off the left and right edges with
no border on those sides, and the bottom border dissolves into the fog.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 머리 주위 3자리(좌 x2~46% / 우 x54~98% / 상단중앙 x20~80%) = 붕괴하는 말풍선 3개 오버레이 자리. **중앙 x46~54%는 엄마의 머리이므로 비우지 않는다.** 이 3자리가 막히면 이 컷의 연출이 통째로 불가능해진다 - image-qc 우선 검수 대상.

---
## C17 — 바닥 - 안개에 잠기다

**비트:** 9 - 바닥, 자책 (클라이맥스, 강도 5) · **의도:** 엄마가 안개에 완전히 잠겼다. 그 옆, **안개 밖에** 잠든 아이의 등이 또렷하다. 자책은 엄마의 것이지 아이의 것이 아니다.
**비율:** 4:3 · **칸 모양:** 확장형 - 좌우 재단 넘김, 하단 테두리 소실 · **안개:** 2 (이 화 마지막 강도 2)
**첨부 (3장):** 1번째 = `ref_siyeon_age4.png` / 2번째 = `ref_mom.png` / 3번째 = `style_anchor_01.png`

```
Aspect ratio 4:3 (horizontal). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for SIYEON, the four-year-old girl (ref_siyeon_age4.png).
Image 2 = character reference for the MOTHER (ref_mom.png).
Image 3 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A bird's-eye view looking straight down at a room floor, long shot, camera
directly overhead.
The MOTHER is in her mid-thirties: hair gathered in a single low ponytail,
smoothly gathered with no flyaway hairs, a charcoal-grey knit sweater, no
accessories. She sits on the LEFT side of the frame. Dense fog occupies the frame; only one small area holds focus, everything else dissolves. She is
inside it: her shoulders, her head and her whole seated form are reduced to a
soft outline barely separable from the fog. This is the one panel of the episode
where her face is visible at all, and even here it is seen from directly above
and half dissolved.
SIYEON is four years old: a small round silhouette, deep brown-black hair
gathered into one low short ponytail at the back with many loose baby hairs
standing out from the crown and temples in a soft rough halo, no fringe and the
forehead fully exposed, no glasses, a pastel yellow top and mint-green bottoms. She lies on the RIGHT side of the frame, on her side, with her
back toward the camera, in a relaxed and comfortable sleeping posture. She is
OUTSIDE the fog entirely - her body, her hair and the floor beneath her stay
clear, warm and precisely rendered. She is peaceful and well; she is not
pitiful, not fragile, not a victim.
One small paper wall calendar lies on the floor near the mother's hand, its
surface blurred and completely illegible - no numerals, no grid, no printing.
LEFT/RIGHT LOCK: mother LEFT (in the fog), child RIGHT (outside it).
COMPOSITION LOCK: place the child's body between 40% and 75% of the frame height.
Keep the strip directly above the child's head, from 12% to 30% height on the
right side of the frame, as EMPTY bare floor - no fog, no props, no pattern, no
tonal incident.
Keep the LEFT side from 12% to 30% height as plain fog with no incident.
PANEL FRAME: extended panel - the image bleeds off the left and right edges with
no border on those sides, and the bottom border dissolves into the fog.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 좌 y12~30%(안개 안) = 나레이션 앞 2줄 자리 / 우 y12~30%(아이 머리 위 빈 바닥면) = 뒤 2줄 자리. **아이 몸통 y40~75% 침범 절대 금지** - 대본 조건부 통과 조건 2다.

---
## C18 — 아빠가 처음 말한다

**비트:** 10 - 아빠가 처음 말한다 · **의도:** 아빠의 반측면. 엄마 쪽을 보지 않고 앞을 본다. 안개 구간 이후 테두리가 다시 또렷해진다 - 회복의 첫 신호.
**비율:** 3:4 · **칸 모양:** 직사각 - 안개 구간 이후 테두리가 다시 또렷해진다 · **안개:** 1
**첨부 (2장):** 1번째 = `ref_dad.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for the FATHER (ref_dad.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A man in a dark room, eye-level camera, medium close-up.
The FATHER is in his late thirties: a large heavy build, broad back, thick
neck with no narrowing between head and shoulders, short dark hair, a dark
slate-grey round-neck knit sweater. He is seen in THREE-QUARTER PROFILE ONLY, from the side and
slightly behind - never frontally. Do not draw a full frontal face: no pair of
eyes facing the viewer, no readable frontal features. Only the line of his jaw
and the line of his shoulder catch any light; everything else is dark.
He is looking straight ahead, NOT toward anyone else. Nobody else is in frame.
His body mass and back fill the LEFT side of the frame, while his head and jaw
sit in the right half.
LIGHTING LOCK: the LEFT 55% of the frame - from the left edge to 55% width - is a
very dark, flat, low-contrast area with no highlights, no patterned background and
no props; his body reads there as an almost tonally uniform dark mass.
The ONLY lit edge anywhere in this panel is the line of his jaw and shoulder, and
it sits between 58% and 78% of the frame width.
Mid-depth volumetric haze: background objects lose their edges.
PANEL FRAME: bounded on all four sides by a clear, dark, crisply painted
rectangular border - noticeably more definite than the dissolving borders of the
preceding fog panels.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 좌측 55%의 저대비 어두운 면 = 말풍선 3조각(…, 본체, 「지금 할 수 있는 걸 / 찾자.」) 자리. **주의:** 설계표는 아빠=왼쪽, letterer는 실루엣=우측으로 적혀 있어 충돌한다. 설계표(좌우 확정 권한)를 따라 아빠는 화면 왼쪽에 서되, **빛 받는 턱선·어깨선만 x58~78%**로 옮겨 말풍선 3조각(x3~52%)이 그 유일한 시각 정보를 덮지 않게 했다. 좌측 55%는 균일한 어두운 덩어리로 유지된다.

---
## C19 — 안개 속으로 들어온 손

**비트:** 10 - 아빠가 처음 말한다 · **의도:** 아빠의 손이 안개 속으로 들어와 엄마의 손을 찾는다. **C05의 대구** - 같은 손, 같은 부감, 이번엔 잡히는 것이 있다.
**비율:** 1:1 · **칸 모양:** 직사각 · **안개:** 1
**첨부 (4장):** 1번째 = `ref_mom_hands.png` / 2번째 = `ref_dad.png` / 3번째 = `style_anchor_01.png` / 4번째 = `C05 결과 이미지`

```
Aspect ratio 1:1 (square). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = hand-study reference for the MOTHER's hands (ref_mom_hands.png).
Image 2 = character reference for the FATHER (ref_dad.png).
Image 3 = style reference (style_anchor_01.png).
Image 4 = your finished result for cut C05.
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
The attached earlier hand panel defines the camera angle and the scale of the
mother's hands - match them so the two panels read as a matched pair. Do not
copy its fog density or its borderless treatment.
=== END REFERENCE USE ===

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
A high-angle close shot of two hands meeting at the centre of the frame, seen
from above. Nothing else is in frame - no faces, no bodies, no room, no props.
Same camera angle and same hand scale as the earlier panel of the mother's hands.
On the LEFT, a man's hand: large, square, blunt-knuckled, and at the wrist the
cuff of a coarse dark slate-grey knit with a visibly thicker ribbed edge. It is entering the frame from outside, reaching in.
On the RIGHT, the MOTHER's hand: short unpainted nails, prominent knuckles, thin
unadorned fingers, no rings, no watch, the cuff of a charcoal-grey knit sweater.
It is half submerged in fog - the fog thins and gives way where his hand arrives,
and the point where the two hands touch is the clearest thing in the frame.
Mid-depth volumetric haze: background objects lose their edges. The fog sits on the right half, around her hand.
LEFT/RIGHT LOCK: father's hand LEFT, mother's hand RIGHT.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border.
Keep the upper band of the frame, from the top down to 28% height, as a plain
low-contrast surface with no hands and no detail - matching the empty upper band
of the earlier hand panel.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 상단 28% = 나레이션 4줄 자리. **C05와 같은 위치에 글자가 앉아야 대구가 강화된다** - 두 컷의 상단 여백을 같은 높이로 맞춘다.

---
> ### 배치 3 종료 체크포인트 (C15~C19 확정 상태)
> - **장소:** 부엌(밤) -> 방(자책) -> 손 클로즈업. 다음은 며칠~몇 달 뒤 새벽 3시 노트북 앞(C20).
> - **인물 상태:** 아빠 - C15 뒷모습 첫 등장, C18 반측면, C19 손. **정면 얼굴은 1화 내내 0회**(4화가 처음). 대사 2개 소진 완료.
>   엄마 - C17에서 이 화 유일하게 얼굴 노출(버즈아이·반쯤 안개). 이후 컷은 다시 뒷모습·손·그늘.
>   시연 - C17 이후 등장하지 않는다. 마지막 상태 = 안개 밖, 편안하게 잠듦.
> - **좌우:** C17까지 엄마=왼쪽 / 시연=오른쪽 유지 완료. C18·C19는 아빠=왼쪽 / 엄마=오른쪽. **C20 이후 인물은 엄마 1인뿐이라 좌우 고정 해제.**
> - **소품:** 3년 전 달력(C17, 판독 불가) - 이후 등장하지 않음. 유리컵(C15) - 1회성.
> - **안개:** C15 0 -> C16 **1** -> C17 **2(마지막)** -> C18·C19 1. **강도 2·역전 4컷 전량 소진(C04·C05·C10·C17).**
>   **C20 이후에는 강도 2를 절대 쓰지 않는다.** 남은 안개는 C23의 강도 1 한 컷뿐이다.
> - **테두리 궤적:** C15 무경계 -> C16·C17 확장형+하단 소실 -> **C18에서 다시 또렷한 직사각(회복 신호)** -> C19 직사각.
> - **겹침:** C16과 C17 사이는 칸새가 아니라 **겹침(-0.06배)** 이다. C16의 안개가 C17 상단으로 흘러내리도록 두 컷의 하단/상단 안개 톤을 맞춘다.

---

## C20 — 새벽 3시, 빈 검색창

**비트:** 11 - 새벽 3시, 검색창 · **의도:** 엄마의 어깨 너머로 노트북 화면. 검색 입력창은 비어 있고 커서만 깜빡인다.
**비율:** 4:3 · **칸 모양:** 직사각 · **안개:** 0 (추가 문구 없음)
**첨부 (2장):** 1번째 = `ref_mom.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 4:3 (horizontal). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for the MOTHER (ref_mom.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
An over-the-shoulder medium shot at three in the morning, in a dark room.
The MOTHER is in her mid-thirties: hair gathered in a single low ponytail,
smoothly gathered with no flyaway hairs, a charcoal-grey knit sweater, no
accessories. She occupies the LOWER FOREGROUND of the frame, seen from behind -
the back of her head and one shoulder only, rendered as a plain, untextured,
low-contrast dark silhouette with no pattern, no knit detail and no highlights.
Her face is not visible at all.
The laptop screen occupies the UPPER 55% of the frame, tilted away from us. Its
pale blue glow is the ONLY light source in the room; everything else falls off
into darkness. No lamp, no window, no ceiling light.
CRITICAL - NO LEGIBLE TEXT ANYWHERE IN THIS IMAGE. The search field is an EMPTY
input box with a single blinking text cursor and nothing else. Draw no letters,
no numerals, no placeholder text, no icons with glyphs, no browser chrome text,
no logos, no tabs with labels. Not one character anywhere on the screen.
The empty search input box occupies the horizontal band from 26% to 36% of the
frame height, its content LEFT-ALIGNED, with the blinking cursor at the left end
of the field.
The desk is bare - no mug, no papers, no phone, no cables, no clutter.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 화면 상단 55% 안, 입력창 좌측 정렬 = 검색어 「자폐 장뇌축」 오버레이 자리(y30%). 하단 어깨 실루엣(y78% 부근)은 무늬 없는 어두운 면 = 나레이션 2줄 자리. image-qc 우선 검수 대상 - 가짜 글자가 박히면 오버레이가 겹쳐 읽힌다.

---
## C21 — 지웠다 다시 친다

**비트:** 11 - 새벽 3시, 검색창 · **의도:** 검색창만의 정면 클로즈업. 커서 왼쪽으로 글자가 한 칸씩 지워진 흔적.
**비율:** 1:1 · **칸 모양:** 직사각 · **안개:** 0 (추가 문구 없음)
**첨부 (1장):** 1번째 = `style_anchor_01.png`

```
Aspect ratio 1:1 (square). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
An extreme close-up of a laptop screen's search input field, shot dead flat on,
perpendicular, eye-level. No people, no room, no laptop body - only screen.
CRITICAL - NO LEGIBLE TEXT ANYWHERE IN THIS IMAGE. The search field is an EMPTY
input box with a single blinking text cursor and nothing else. Draw no letters,
no numerals, no placeholder text, no icons with glyphs, no browser chrome text,
no logos, no tabs with labels. Not one character anywhere on the screen.
To the left of the cursor there is only a faint residual glow in the field, the
afterimage of something erased - a soft smear of value with NO letterforms, no
strokes, no shapes that could be read as characters. It must not resemble
writing of any kind.
COMPOSITION LOCK: the input field occupies ONLY the horizontal band from 40% to
62% of the frame height. The TOP 25% of the frame and the BOTTOM 25% of the frame
are plain dark background - empty screen glow with no interface elements, no
buttons, no lines, no icons and no detail whatsoever.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 입력창은 세로 40~62% 대역에만. 상단 25% = 나레이션 2줄 자리 / 하단 25% = 여백. 입력창 안 좌측 정렬 자리 = 검색어 「유기산 검사」 오버레이(y48%). image-qc 우선 검수 대상.

---
## C22 — 아래에서 올라오는 빛

**비트:** 11 - 새벽 3시, 검색창 · **의도:** 카메라가 물러나 엄마의 얼굴을 아래에서 잡는다. 화면의 푸른 빛이 턱 아래에서 올라온다.
**비율:** 9:16 · **칸 모양:** 무경계 - 푸른 빛이 어둠으로 번져 상단 테두리 소실 · **안개:** 0 (추가 문구 없음)
**첨부 (2장):** 1번째 = `ref_mom.png` / 2번째 = `style_anchor_01.png`

```
Aspect ratio 9:16 (tall vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = character reference for the MOTHER (ref_mom.png).
Image 2 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A low-angle medium close-up looking up at a woman's face in a dark room.
The MOTHER is in her mid-thirties: hair gathered in a single low ponytail,
smoothly gathered with no flyaway hairs, a charcoal-grey knit sweater, no
accessories. Her head is bent down toward a screen below her, her eyes half
closed with tiredness. Pale blue light rises from beneath her chin and catches
the underside of her jaw, her lower lip and her cheekbones; everything above eye
level falls away into darkness. Her expression is worn but attentive, not
despairing.
COMPOSITION LOCK: her face occupies the band from 30% to 85% of the frame height.
The TOP 25% of the frame is formless darkness - no hair detail, no ceiling, no
wall, no edge, no tonal incident of any kind.
The bottom edge of a laptop screen clips into the very bottom of the frame,
showing only its glow and a sliver of empty interface. No text, no numerals, no
icons with glyphs, no logos anywhere on it.
The room behind her is empty darkness - no furniture, no window, no props.
PANEL FRAME: no panel border - the blue glow bleeds into the darkness and the
top border dissolves entirely.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 상단 25%(형태 없는 어둠) = 나레이션 2줄(장(腸)을 보라고 / 적혀 있었다.) 자리. 하단에 걸친 화면 안(y90% 부근) = 검색어 「GFCF」 오버레이 자리.

---
## C23 — 아주 작은 불씨

**비트:** 12 - 아주 작은 불씨 · **의도:** 회청색 안개 한가운데 아주 작은 불씨 하나. 불씨 반경 밖은 그대로 안개다 - 아무것도 밝히지 못한다.
**비율:** 3:4 · **칸 모양:** 무경계 - 사방이 안개로 풀림 · **안개:** 1
**첨부 (1장):** 1번째 = `style_anchor_01.png`

```
Aspect ratio 3:4 (vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
A single tiny ember at the centre of a field of pale slate blue-grey fog.
The ember is very small - it must take up no more than 3% of the image area.
Only a hand's breadth of fog immediately around it recovers any warmth or colour;
beyond that narrow radius the fog is completely unchanged, cool and unlit. The
ember illuminates nothing. It does not push the fog back, it does not cast rays,
it does not glow across the frame.
Nothing else is in the image: no figures, no hands, no candle, no lamp, no
objects, no ground, no horizon. Do not add anything to fill the emptiness.
Mid-depth volumetric haze: background objects lose their edges.
PANEL FRAME: no panel border - the fog runs out to every edge of the canvas and
softens there.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 컷 위에는 비워둘 자리가 없다 - 나레이션 5줄은 전량 컷 아래 오프패널 자막이다. 대신 **불씨가 화면 면적의 3%를 넘지 않아야** 이 컷의 폭 46% 연출이 성립한다.

---
## C24 — 공책을 펼치는 손

**비트:** 13 - 클로저: 아무것도 적히지 않은 첫 페이지 · **의도:** 책상 위. 엄마의 손이 공책을 펼친다. **표지 색은 절대 보이지 않는다** - 노란 공책의 첫 등장은 2화다.
**비율:** 4:3 · **칸 모양:** 직사각 · **안개:** 0 (안개 없음. 추가 문구 없음)
**첨부 (3장):** 1번째 = `ref_mom_hands.png` / 2번째 = `style_anchor_01.png` / 3번째 = `C19 결과 이미지`

```
Aspect ratio 4:3 (horizontal). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = hand-study reference for the MOTHER's hands (ref_mom_hands.png).
Image 2 = style reference (style_anchor_01.png).
Image 3 = your finished result for cut C19.
=== END ATTACHMENTS ===

=== REFERENCE USE ===
Use the attached image(s) ONLY for character identity — face, hairstyle, body
proportion, clothing color. Do NOT copy the reference's pose, camera angle,
background, framing or lighting. Composition comes from the panel description below.
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
The attached earlier hand panel defines the mother's hands - same skin tone,
same knuckles, same charcoal-grey knit cuffs. Do not copy its composition.
=== END REFERENCE USE ===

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
A high-angle medium close-up of a desk surface. Only a pair of adult woman's
hands and a notebook are in frame - no face, no body, no room.
The MOTHER's hands: short unpainted nails, prominent knuckles, thin unadorned
fingers, no rings, no watch, the cuffs of a charcoal-grey knit sweater. They are
opening a notebook flat.
NOTEBOOK RULE: the notebook's COVER MUST NOT BE VISIBLE and its colour must not
be readable anywhere. Only the very edge of the cover clips the frame border, and
what little shows of it stays in shadow. Do not give the cover a colour, a
pattern, a texture or a marking. What we see is white paper only.
No pen, no pencil, no writing implement anywhere in this panel.
The desk is bare - no mug, no laptop, no papers, no clutter.
NO fog and NO haze in this panel at all. The air is clear.
PANEL FRAME: bounded on all four sides by a clear dark hand-painted rectangular
border.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 이 컷은 이 화에서 **유일하게 텍스트가 0줄**이다. 비워둘 자리 없음. 대신 **표지 색 노출 금지**가 이 컷의 유일한 절대 조건이다(노란 공책은 2화의 것).

---
## C25 — 클로저 - 아무것도 적히지 않은 첫 페이지

**비트:** 13 - 클로저 · **의도:** 줄만 그어진 빈 페이지. 여백이 화면을 지배한다. **이 화에서 유일하게 완전히 선명한 테두리** - 안개를 지나 마지막에 남은 것은 선명한 사각형 하나, 공책이다.
**비율:** 9:16 · **칸 모양:** 직사각 - 이 화에서 유일하게 완전히 선명한 얇은 테두리 · **안개:** 0 (안개 없음. 추가 문구 없음)
**첨부 (1장):** 1번째 = `style_anchor_01.png`

```
Aspect ratio 9:16 (tall vertical). Canvas 2048px or larger.

=== ATTACHMENTS ===
Image 1 = style reference (style_anchor_01.png).
=== END ATTACHMENTS ===

=== REFERENCE USE ===
The style-reference image defines ONLY brushwork, texture and palette —
ignore everything depicted in it.
=== END REFERENCE USE ===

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
CRITICAL - NO LEGIBLE TEXT ANYWHERE IN THIS IMAGE.
A blank notebook page seen straight down from directly above, bird's-eye, close
shot, perfectly perpendicular. The page fills the frame and the empty white space
dominates it.
Draw ONLY faint horizontal ruled lines on the paper. No writing, no letters, no
numerals, no doodles, no printing, no margins with red lines, no page numbers, no
punch holes, no logo, no header.
RULING LOCK: the horizontal ruled lines are evenly spaced at roughly 9% of the
image height apart, the first line sits at about 22% of the image height, and
there are between 8 and 10 lines in total. They are pale, slightly uneven,
hand-painted lines - not mechanical vector rules.
The paper's fibre and tooth are clearly visible. Warm off-white, never pure white.
No hands, no pen, no people, no desk, no other objects.
NO fog and NO haze in this panel at all. The air is completely clear.
PANEL FRAME: bounded on all four sides by the single CLEANEST and SHARPEST thin
border in the whole episode - a crisp, unbroken, confident dark line. This is the
one panel that closes completely.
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

=== NO LETTERING ===
Draw NO text element anywhere in this image: no speech balloons, no balloon
outlines, no caption or narration boxes, no sound-effect lettering, no signage,
no labels, no numbers, no logos, no watermark, no signature. Every word in this
comic is added later as an overlay.
=== END NO LETTERING ===
```

**이 컷에서 비워둘 자리:** 가로줄 위 = 클로저 4행 오버레이 자리(2025.12 / 검사를 예약했다. / — 뇌만의 문제가 아니라면, / 어디를 봐야 하지?). **글자는 줄 위에 앉아야 하므로 줄 간격(높이의 약 9%)이 행간과 맞아야 한다.** image-qc 우선 검수 대상.

---
> ### 배치 4 종료 체크포인트 (C20~C25 = 1화 종료 상태)
> - **장소:** 2025년 12월, 새벽 3시 노트북 앞 -> 책상 위 공책. 회차 종료.
> - **인물:** 엄마 1인. 뒷모습(C20) -> 아래에서 본 얼굴(C22) -> 두 손(C24). 시연·아빠는 C19 이후 미등장.
> - **소품:** 공책 1권 - **흰 종이, 빈 첫 페이지, 표지 색 미노출, 펜 미등장.** 이 상태 그대로 2화로 넘어간다.
> - **안개:** C20~C22 0 -> C23 **1** -> C24·C25 **0**. 안개는 걷히지 않았다(1화는 평행 이동이지 상승이 아니다).
>   안개가 완전히 없는 컷은 C11·C24·C25 세 컷뿐이며, 이것이 5화에서 회수되는 복선이다.
> - **테두리 궤적 도달점:** C22 무경계 -> C23 무경계 -> C24 직사각 -> **C25에서 이 화 유일하게 완전히 선명한 얇은 테두리로 닫힌다.**
> - **오버레이 미해결 없음.** 26컷 전부 "비워둘 자리"가 프롬프트에 수치로 박혀 있다.

---

# 칸새 간격 가이드 — `plan_gutters.py` 입력

**생성 단위가 컷 1개 = 이미지 1개**이므로, `plan_gutters.py`에는 각 컷을 1컷짜리 장으로 넘긴다.

```bash
python plan_gutters.py --input ./cuts/ep01 \
  --cuts "1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1" \
  --jang-levels "L2,L2,L2,L0,L2,L3,L1,L1,L0,L2,L0,L3,L2,L2,L2,L2,L1,L2,L1,L4,L0,L0,L2,L4,L2" \
  --margin-level L1
```

**★ 17번째 값(C16 -> C17)만 예외다.** 위 명령에서는 자리를 채우려고 `L1`로 넣었으나,
실제 값은 **칸새가 아니라 겹침 `overlap -0.06배`** 다. `plan_gutters.py`에는 겹침 레벨이 없으므로
출력값을 그대로 쓰지 말고, 이 한 구간만 `compose_vertical.py`에서 **음의 간격**으로 덮어쓴다.

### 구간별 레벨 (배수 = 인접 두 컷 높이의 평균에 곱한다)

| 구간 | 레벨 | 배수 | 왜 |
|---|---|---|---|
| T0 -> C01 | L2 | 0.70 | 타이틀에서 본편 진입 |
| C01 -> C02 | L2 | 0.70 | 정적·무음 |
| C02 -> C03 | L2 | 0.70 | 복도에서 진단서로 |
| **C03 -> C04** | **L0** | 0.15 | 같은 대상의 연속 확대. 벌리면 훅이 죽는다 |
| C04 -> C05 | L2 | 0.70 | 훅 뒤의 정지 |
| **C05 -> C06** | **L3** | 1.20 | 병원 -> 집. 장소 전환 |
| C06 -> C07 | L1 | 0.35 | 같은 씬 |
| C07 -> C08 | L1 | 0.35 | 같은 씬 |
| **C08 -> C09** | **L0** | 0.15 | 부름과 빗나감은 같은 순간 |
| C09 -> C10 | L2 | 0.70 | 반전 직전의 호흡 |
| **C10 -> C11** | **L0** | 0.15 | 안개 컷 직후에 붙어야 대비가 산다 |
| **C11 -> C12** | **L3** | 1.20 | 낮 -> 밤 |
| C12 -> C13 | L2 | 0.70 | 02:40 -> 03:55 (1시간 15분) |
| C13 -> C14 | L2 | 0.70 | 03:55 -> 05:10 (동일 간격) |
| C14 -> C15 | L2 | 0.70 | 같은 밤, 다른 방 |
| C15 -> C16 | L2 | 0.70 | 침묵 -> 자책 |
| **C16 -> C17** | **OV** | **-0.06 (겹침)** | ★안개 오버랩. 익사는 끊기면 안 된다 |
| C17 -> C18 | L2 | 0.70 | 바닥 -> 지지 |
| C18 -> C19 | L1 | 0.35 | 같은 대화 |
| **C19 -> C20** | **L4** | 2.00 | 며칠~몇 달의 점프. 이 화 최대 칸새(966px) |
| **C20 -> C21** | **L0** | 0.15 | 같은 동작의 연속 |
| **C21 -> C22** | **L0** | 0.15 | 같은 동작의 연속 |
| C22 -> C23 | L2 | 0.70 | 각성 -> 결의 |
| **C23 -> C24** | **L4** | 2.00 | 2025년 12월로의 시간 점프 |
| C24 -> C25 | L2 | 0.70 | 클로저 진입 |
| C25 이후 | — | **하단 여백 700px 고정** | 5화 클로저 규칙의 개시점 |

- 상단 여백 **200px** / 하단 여백 **700px** / 최종 폭 **690px**
- 폭%·정렬은 프롬프트가 아니라 `compose_vertical.py` CSV 인자다. `11_panel_plan.md` §1 표를 그대로 쓴다
- **오프패널 자막 5블록**(C07·C12·C13·C14·C23)이 칸새를 잠식하므로, 조판 후 여백 비율을 재검산할 것(예상 39.5% -> 41~42%)

### 조립 인계 CSV — `compose_vertical.py` 인자 (`11_panel_plan.md` §1 전사)

폭%·정렬은 프롬프트가 아니라 조립 인자다. 아래는 설계표 §1을 **그대로 옮긴 것**이며 변경값이 없다.

```csv
cut,ratio,width_pct,align
T0,3:4,100,center
C01,9:16,78,center
C02,4:3,88,center
C03,3:4,100,center
C04,3:1,100,center
C05,1:1,96,center
C06,3:4,78,left
C07,9:16,58,right
C08,4:3,88,center
C09,1:1,76,right
C10,4:3,100,center
C11,3:4,66,right
C12,9:16,52,center
C13,9:16,52,center
C14,9:16,52,center
C15,3:4,84,center
C16,3:4,100,center
C17,4:3,100,center
C18,3:4,84,left
C19,1:1,74,right
C20,4:3,88,left
C21,1:1,78,right
C22,9:16,68,left
C23,3:4,46,center
C24,4:3,68,left
C25,9:16,86,center
```

---

# 사용 안내

## 1. 첨부 — 가장 자주 틀리는 곳

- **컷마다 첨부 목록이 다릅니다.** 인물이 없는 컷(T0·C01·C02·C03·C04·C11·C21·C23·C25)은 **스타일 앵커 1장만** 올립니다.
- **서수를 하드코딩하지 마세요.** 같은 `style_anchor_01.png`가 어떤 컷에선 1번째, 어떤 컷에선 3번째입니다. 각 컷의 `=== ATTACHMENTS ===` 블록이 정답입니다.
- **한 컷에 캐릭터 ref 3장을 넘기지 않습니다.** 넘기면 모델이 인물을 섞기 시작합니다.
- `ref_siyeon_age7.png` · `ref_director.png`는 **1화에 절대 첨부하지 않습니다.**

## 2. 비율

- 비율은 **컷마다 다릅니다**(3:4 / 4:3 / 9:16 / 1:1 / 3:1). 프롬프트 첫 줄의 값을 그대로 쓰세요.
- 9:16 일괄 고정이 아닙니다 — 폭 변주가 이 회차 연출의 핵심 레버입니다.
- **캔버스는 2048px 이상.** 조판 폭 690px로 줄일 때 종이 그레인이 살아남아야 합니다.

## 3. 생성 순서와 세션

- **T0 -> C01 -> ... -> C25 순서대로, 같은 세션에서 이어서** 뽑습니다. 세션 관성이 화풍·톤 일관성을 올립니다.
- 세션을 새로 열어야 하면 **직전 2컷 결과를 함께 첨부**하고 시작하세요.
- 한 컷을 완벽하게 만들려고 붙들기보다, **일단 끝까지 뽑고 돌아오는 편이 훨씬 빠릅니다.**

## 4. ★ C12·C13·C14 특수 절차 — 픽셀 단위 매치컷

이 세 컷은 **완전히 같은 프레임**이어야 합니다. 변하는 것은 아이의 각성 상태(+C14의 어깨선)뿐입니다.
시계 숫자는 어차피 그리지 않으므로, 그림에서 눈에 보이는 차이는 아이 하나뿐입니다.

```
1) C12를 먼저 뽑는다 → 마음에 들 때까지 여기서 반복한다. 이것이 마스터 프레임이다.
2) 세션을 닫지 말고 곧바로 C13을 뽑는다. C12 결과를 첨부한다.
3) 이어서 C14를 뽑는다. C13이 아니라 **C12 결과만** 첨부한다.
```

- **C12를 확정하기 전에는 C13으로 넘어가지 마세요.** 마스터가 흔들리면 세 컷이 전부 어긋납니다.
- C13·C14를 **C13 -> C14로 사슬처럼 잇지 않습니다.** 둘 다 **C12에 직접 붙여** 드리프트 누적을 막습니다.
- 세 컷 모두 **벽시계 표시 패널이 비어 있는지** 확인하세요. 숫자가 박히면 오버레이가 이중으로 읽혀 재생성해야 합니다.

## 5. ★ 매치컷 두 쌍 더

| 쌍 | 절차 |
|---|---|
| **C05 ↔ C19** (엄마의 손) | C19를 뽑을 때 **C05 결과를 첨부**합니다(프롬프트에 이미 반영). 같은 앵글·같은 손 크기여야 대구가 성립합니다 |
| **C05 ↔ C19 ↔ C24** (손의 연속) | C24에도 **C19 결과를 첨부**합니다. 세 컷의 손이 같은 사람이어야 합니다 |
| **C10 ↔ C11** (세 레버 반전) | 첨부로 잇지 않습니다. 폭·테두리·안개가 전부 반대라 이어 붙이면 대비가 죽습니다. 연달아 뽑되 서로 첨부하지 마세요 |

## 6. 실패했을 때

| 증상 | 대처 |
|---|---|
| **깔끔한 디지털 웹툰체로 나온다** | 「선행 조건」의 프레이밍 역전 3줄을 `=== STYLE ===` **바로 위**에 붙이고 재생성. 효과를 본 뒤 다시 뺀다 |
| **글자가 박힌다** (가짜 활자·간판·숫자) | `=== NO LETTERING ===`이 뚫린 것. `CRITICAL - NO LEGIBLE TEXT ANYWHERE IN THIS IMAGE.`를 **PANEL 블록 맨 앞줄로 올리고** 재생성. 그래도 뚫리면 orchestrator에 보고 — 오버레이 판정 자체를 다시 정해야 한다 |
| **빈 공간을 가구·소품으로 채운다** | `Emptiness is the subject of this panel.`을 대문자로 바꾸고 반복해 재시도 (특히 C01·C02·C05·C23) |
| **아이가 불쌍하게 나온다** | AVOID의 `pitiful or suffering depiction of the child`가 뚫린 것. PANEL 블록의 "She is calm and capable…" 문장을 **맨 앞으로 올려** 재생성 |
| **테두리가 전부 직사각으로 회귀한다** | `PANEL FRAME:` 문장이 밀린 것. 그 문장을 PANEL 블록 **첫 문장으로 올려** 재생성. ep01의 대표 실패 지점이다 |
| **비워두라 한 자리에 형태가 들어온다** | 해당 좌표 문장을 PANEL 블록 맨 앞으로 올리고, `Leave it completely bare.`를 한 번 더 덧붙인다 |
| **아빠 얼굴이 정면으로 나온다** (C15·C18) | 1화에서 아빠 정면은 0회다. 재생성. 4화 전까지 절대 노출하지 않는다 |
| **공책 표지 색이 보인다** (C24) | 노란 공책의 첫 등장은 2화다. 재생성 |

## 7. image-qc 우선 검수 대상 (7컷)

`C04`(「자폐」 빈 초점 영역) · `C12`·`C13`·`C14`(벽시계 표시 패널) · `C16`(말풍선 3자리) · `C20`·`C21`(검색창) · `C25`(공책 가로줄).
**전부 "비워둔 자리"가 살아 있는지를 보는 검수**입니다. 여기가 막히면 오버레이가 겹쳐 읽혀 재생성밖에 없습니다.

## 8. 이 프롬프트가 다루지 않는 것

대사·나레이션·효과음·검색어·벽시계 시각·「자폐」·클로저 4행은 **전부 후처리 오버레이**입니다.
좌표·서체·크기는 `12_lettering.md`에 확정돼 있고, 조립은 `assembly-master`가 수행합니다.
**이미지 모델에게 글자를 요구하지 마세요.** 한 글자만 틀려도 컷 전체를 다시 뽑아야 합니다.

---

# 수정 이력 (v2)

검수: `14_validation.md` (prompt-validator) / 반영: prompt-smith / 2026-08-21

| # | 심각도 | 컷 | 무엇을 고쳤나 | 반영 |
|---|---|---|---|---|
| 1 | 🔴 | C06·C08·C12·C13·C14·C17 | 시연의 머리 서술 `short dark bob-cut hair`(단발) → ref 확정값인 **낮은 묶음 + 잔머리 후광**으로 통일 교체. 6컷 문장 완전 동일 | ✅ |
| 1b | 🔴 (동반) | C08·C10·C12·C13·C14·C16·C17·C20·C22 | 엄마 묶음머리에 `smoothly gathered with no flyaway hairs` 추가 — 시연의 잔머리 후광과 실루엣을 가른다 | ✅ |
| 2 | 🟡 | C18 | 빛 받는 턱선·어깨선 대역 `45~55%` → **`58% to 78%`**. 말풍선 3조각(x3~52%)이 아빠의 유일한 시각 정보를 덮지 않게 했다. 좌측 55% 저대비 면·아빠=왼쪽은 유지 | ✅ |
| 3 | 🟡 | C09 | 하단 저대비 대역 `18%` → **`24%`**. 나레이션 실제 시작점 y76%를 덮는다 | ✅ |
| 4 | 🟡 | C09 | 아이컨택 차단 문장 추가 (`does NOT make eye contact… pupils are not aimed at the lens`). 1화 아이컨택 0건은 5화 회수의 전제 | ✅ |
| 5 | 🟡 | C20 | 검색 입력창 세로 위치를 수치로 확정 — **`from 26% to 36% of the frame height`**. 검색어 오버레이 y30%와 정합 | ✅ |
| 6 | 🟡 | C14 | 첨부 5장 → **4장**(C13 제거, C12만). `previous results` → `previous result`, MATCH-CUT LOCK 단수화, §4 사용안내 3)도 일치시킴 | ✅ |
| 7 | 🟢 | 전 컷 | 「칸새 간격 가이드」 아래 **조립 인계 CSV 26행**(컷·비율·폭%·정렬) 전사 추가 | ✅ |
| 8 | 🟢 | C19 | 아빠 소매를 **`a coarse dark navy knit with a visibly thicker rib cuff`**로 분리 — 엄마의 차콜 니트와 갈린다 | ✅ |
| 9 | 🟢 | C11·C24·C25 | 안개 완전 부재 override — **의도적 예외로 승인, 수정 없음** | — |
| 10 | 🟢 | — | `11_panel_plan.md` §3 칸새 횟수 열 불일치 — **이 문서 쪽이 정확, 수정 없음** | — |

**손대지 않은 것:** `=== STYLE ===` · `=== AVOID ===` · `=== NO LETTERING ===` 3개 고정 블록(26컷 단일 해시 유지),
지시되지 않은 컷·문장, 설계값(비율·폭%·칸새·앵글·칸 모양), letterer 확정 좌표.


---

# 수정 이력 (v3) — 출고 조건 반영

검수: `14_validation.md` §2차 검수 신규 지적 A / 반영: orchestrator / 2026-08-21

| # | 심각도 | 컷 | 무엇을 | 반영 |
|---|---|---|---|---|
| A | 🟡 (출고 조건) | C18 | `LIGHTING LOCK` 문장을 **두 문장으로 분리**. v2는 lit edge의 좌표(58~78%)가 "좌측 55%"를 설명하는 절 안에 끼어 있어 **한 문장이 스스로를 부정**했다 — "좌측 55% 안에서 그를 드러내는 유일한 것이 lit edge인데 그 lit edge는 55% 바깥에 있다". 값은 옳았으나 **소속 절이 틀렸다.** 소속을 끊어 어두운 면(좌측 55%)과 lit edge(58~78%)를 각각 독립 문장으로 선언했다. **수치·좌우·설계값 변경 없음, 문장 재배열만** | ✅ |
| B | 🟢 | C19 · 엄마 9컷 | 표현 중복(`cuff … rib cuff` / `gathered … gathered`) — **검수가 "출고 차단 사유 아님, 모델도 오해하지 않는다"로 판정**. 생성 착수 직전에 9컷 동일 문자열을 건드리는 회귀 위험이 이득보다 크다고 판단해 **의도적으로 보류**. 다음 회차 프롬프트 작성 시 반영 | ⏸ 보류 |

### v3-b — 독립 검수자 B 지적 반영

검수자 A(문자열 대조)와 B(ref 문서 정합)를 각각 투입했더니 **서로 다른 것을 찾았다.**
아래는 B만 잡아낸 것들이다.

| # | 심각도 | 컷 | 무엇을 | 반영 |
|---|---|---|---|---|
| B | 🟡 | C19 | 아빠 소매 `coarse dark **navy** knit` → **`coarse dark slate-grey knit`**. **1차 🔴#1과 똑같은 실패 클래스(프롬프트 ↔ ref 충돌)의 재발**이었다 — `ref_dad.png` 확정 의상은 `dark slate grey round-neck knit sweater and deep navy cotton trousers`이고 **네이비는 바지 색이지 니트 색이 아니다.** 게다가 `10_character_ref_prompts.md` 체크리스트는 아빠 뒷모습 동일인 판정 기준을 **「니트 색」**으로 못박았다. 실루엣 차별은 질감(coarse·두꺼운 골지)만으로 이미 달성되므로 색까지 바꿀 필요가 없었다. 검수자 A는 "네이비↔차콜로 갈림 ✅"으로 통과시켰다 — **ref 문서를 대조하지 않으면 보이지 않는 결함** | ✅ |
| E | 🟢 | C15·C18 | 아빠 니트 `a dark knit sweater` → **`a dark slate-grey round-neck knit sweater`**. C19와 함께 세 컷이 한 벌이 된다 | ✅ |
| A-보강 | 🟡 | C18 | `He occupies the LEFT side of the frame.` → **`His body mass and back fill the LEFT side of the frame, while his head and jaw sit in the right half.`** 몸=왼쪽 / 얼굴 정보=오른쪽을 모델이 오해할 수 없게 못박는다 | ✅ |
| D | 🟢 | C14 | 어깨 드롭에 수치 한정 추가 — **`no more than about 2% of the frame height, with her head position, her scale and her feet unchanged`**. 픽셀 매치컷 트리오에서 유일하게 허용된 변화이므로 폭을 묶는다 | ✅ |
| C | 🟡 | 배치2 체크포인트 | 인계 기록에 **「단발」이 그대로 남아 있었다** — 🔴#1의 오염원과 같은 표기다. 코드블록 밖이라 이미지 모델에는 안 가지만 **2화·continuity-keeper가 읽는 기록**이고, 상류 설계표는 정정됐는데 이 문서만 남아 어긋나 있었다. 시연 「낮은 묶음머리 + 잔머리 후광」, 엄마 「잔머리 없이 매끈하게」로 정정 | ✅ |

### C14 어깨 문장 — **수용, 유지**

내가 "설계에 없던 변화"로 의심해 판정을 맡겼으나 **전제가 틀렸다.**
`11_panel_plan.md` §1 **C14 행 장면 열**에 *"엄마의 어깨선**만** 조금 더 내려갔다"*로 범위 한정 조사까지 붙여 명시돼 있다.
내가 인용한 "변하는 것은 시계 숫자와 아이의 각성 상태뿐"은 **C13 행의 인물 열**이며, C13의 제약을 C14에 잘못 적용한 것이었다.

연출적으로도 유지가 옳다 — **벽시계 숫자는 오버레이라 그림에 그려지지 않으므로**, 이미지 안에서 시간 경과를 나르는 것은 아이의 각성 상태 하나뿐이다. 아이는 「울다 → 그침 → 지쳐 눈만 뜸」으로 잦아드는 방향이라, 어른 쪽에 아무 변화가 없으면 세 컷이 「아이가 조용해졌다」로 읽혀 나레이션 〈일주일에 닷새〉의 **누적이 그림에서 사라진다.** 어깨선 2%가 그 누적을 진다.

**출고 조건 해소. 26컷 전량 생성 착수 가능.**
