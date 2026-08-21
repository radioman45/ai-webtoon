# 말풍선 사전 — 대사 포함 분기에서 읽는다

> 클린 원고 분기에서는 이 파일을 읽지 않는다.
> **사용법:** 장면 감정 → 아래에서 종류 고르기 → **영어 스니펫을 그대로** 프롬프트의 해당 컷에 붙여넣기.
> 스니펫 안의 형태 단어가 이미지 모델의 작동 토큰이다. **번역하거나 다시 쓰면 형태가 무너진다.**

## 목차
1. 대사 / 생각
2. 외침 / 격한 감정
3. 내레이션 / 매체
4. 장르 확장
5. 꼬리 규칙
6. 위치 거동 (트랙별) ★
7. 프롬프트에 박는 법

---

## 0. 원칙

- **과분류하지 않는다.** 이미지 모델은 비슷한 것을 큰 갈래로 수렴시킨다. 감정 라벨(분노/격노/짜증)마다 항목을 만들지 말고 **형태**에 매핑한다.
- **이름이 형태를 강제한다.** 이름에 "Spike"가 들어가면 뾰족함은 프롬프트로 뺄 수 없다. 빼고 싶으면 그 단어가 없는 종류를 쓴다.
- **사전은 바닥선이지 천장이 아니다.** 이미지 모델이 더 나은 걸 그려내면 그대로 쓴다.
- **한 컷 3개 이하.** 핵심 표정·동작을 가리지 않게.

---

## 1. 대사 / 생각

| 종류 | 영어 스니펫 | 언제 |
|------|-----------|------|
| 기본 대사 | `a normal speech balloon (smooth oval outline, small tail pointing to the speaker's mouth)` | 평범한 대사 |
| 부드러운 대화 | `a soft conversational balloon (gently rounded oval, thin outline)` | 편안한 대화·일상 |
| 속삭임 | `a whisper balloon (dashed/dotted thin outline)` | 작은 목소리·비밀 |
| 떨리는 목소리 | `a wobbly balloon (wavy shaky trembling outline)` | 불안·긴장·겁먹음 |
| 더듬는 말 | `a hand-drawn rough balloon (uneven sketchy wobbling outline; the TEXT itself stays clean sans-serif)` | 당황·말 더듬 |
| 끊어 말하기 | `a split balloon (one speaker's line divided into two linked bubbles, tail only on the second one)` | 뜸 들이기·강조 |
| 생각 (기본) | `a thought balloon with a fine thin spiky aura outline and NO tail` | 속마음·깨달음 |
| 강한 내면 충격 | `a thought balloon with a thick fuzzy fur-like aura and NO tail` | 충격받은 속마음 |
| 소심한 혼잣말 | `a soft cloud thought balloon (cloud shape, dotted edge, small trailing bubbles)` | 중얼거림·망상 |

## 2. 외침 / 격한 감정

| 종류 | 영어 스니펫 | 언제 |
|------|-----------|------|
| 외침·비명 | `a loud shout balloon (sharp spiky starburst outline)` | 소리 지름 |
| 놀람 | `a shocked balloon (jagged irregular burst outline)` | 경악·기겁 |
| 다급함 | `a panic balloon (explosive jagged burst, uneven edges)` | 당황·급박 |
| 억누른 분노 | `an angular polygon balloon where a single sharp SPIKE points toward the mouth and serves AS the tail (one spike only, no separate tail)` | 참는 톤·차가운 분노 |
| 위협 | `a menacing balloon (heavy black spiky jagged outline)` | 협박·불길 |
| 울면서 말하기 | `a crying balloon (drooping sagging outline with teardrop shapes)` | 오열 |
| 북받침 | `a broken-voice balloon (cracked fractured outline)` | 감정이 격해짐 |
| 허탈 | `a dripping balloon (melting drooping outline)` | 충격·기력 상실 |
| 시큰둥·비꼼 | `a dry-voice balloon (thin brittle angular outline)` | 무심·냉소 (일상 코미디) |

## 3. 내레이션 / 매체

| 종류 | 영어 스니펫 | 언제 |
|------|-----------|------|
| 내레이션 | `a NARRATION BOX (rectangular caption box with a visible border, no tail)` | 해설·시간 경과 |
| 전화 너머 | `a telephone balloon (rectangular with a zig-zag electronic outline)` | 통화 상대 목소리 |
| 확성기·방송 | `a megaphone balloon (cone shape attached to the balloon)` | 방송·외침 전달 |
| 기계 음성 | `a robot balloon (angular mechanical frame, hard corners)` | 로봇·AI |
| 메신저 | `a chat message bubble (app-style rounded rectangle with a small tail)` | 문자·톡 |
| 공허·냉랭 | `a void balloon (solid black fill with white text)` | 절망·불길 |

## 4. 장르 확장

필요할 때만 꺼내 쓴다.

| 종류 | 영어 스니펫 | 장르 |
|------|-----------|------|
| 메아리 | `an echo balloon (concentric repeated outlines)` | 동굴·넓은 공간 |
| 물속 | `an underwater balloon (wavy bubbly outline)` | 수중 |
| 냉기 | `a frozen balloon (icy angular frost edges)` | 추위·얼어붙음 |
| 화염 | `a fire balloon (flame-shaped wavering outline)` | 분노·열정 |
| 전기 | `an electric balloon (lightning-jagged outline)` | 감전·에너지 |
| 신호 불량 | `a glitch balloon (broken digital glitch edges)` | 통신 장애 |
| 두루마리 | `a scroll balloon (parchment scroll shape)` | 사극·판타지 |
| 마법 | `a magic balloon (ornate outline with sparkles)` | 주문·마법 |
| 유리 | `a glass balloon (thin sharp cracked-glass outline)` | 연약·깨질 듯 |
| 꽃 | `a flower balloon (soft floral petal edge)` | 로맨스·사랑스러움 |
| 붓글씨 | `a calligraphy balloon (brush-stroke frame)` | 시적·역사극 |
| 별 | `a star balloon (star-shaped body)` | 밝은 흥분 |

---

## 5. 꼬리 규칙

- **꼬리가 있으면 화자 입 쪽을 향한다.** 한 컷에 여러 풍선이면 각자 자기 화자 입 쪽.
- **꼬리 없는 종류:** 생각 계열(aura·구름), 내레이션 박스, 전화·전자 계열.
- **예외:** 억누른 분노 — 스파이크 하나가 곧 꼬리다. 별도 꼬리를 그리게 하면 안 된다.

## 6. 위치 거동 ★ 트랙마다 다르다

### 페이지형 — 거터로 통제, 걸침 적극 사용

| 거동 | 스니펫 |
|------|--------|
| 컷 안 고정 | `keep this balloon fully inside the panel` |
| 컷 경계 걸침 | `draw it LARGE so it crosses the gutter and spans both panels` |
| 오버플로우 | `oversized so it clearly BREAKS OUT past the panel border into the white gutter` |

오버플로우가 약하게 나오면 명령형을 더 강하게 쓴다. 이미지 모델은 기본적으로 풍선을 컷 안에 가두려 한다.

### 세로 스크롤 — ★ 빈 띠 규칙 (가장 중요)

세로 스크롤은 컷 사이 여백에 나중에 **칸새를 넣어 잘라야 한다.** 컷 밖으로 뜬 말풍선이 옆 컷 그림에 닿으면 자를 수 없다.

**매 장 프롬프트에 아래 블록을 그대로 넣는다:**

```
★ 패널과 패널 사이에는 그림도 말풍선도 없는 깨끗한 가로 흰 띠를 넉넉히 남겨줘
   (말풍선 높이의 약 1.5~2배). 이 흰 띠가 나중에 칸새를 넣어 자를 자리야 —
   여기엔 어떤 그림도 말풍선도 닿지 않아야 해.
★ 말풍선이 자기 패널 밖(위/아래 여백)으로 떠오르는 건 좋지만, 반드시 자기 패널 쪽
   여백 안에만 머물러. 옆 패널의 그림에는 절대 닿지 마.
```

**세로에서는 컷 경계 걸침을 지양한다.** 큰 외침도 자기 컷 여백 안에서 크게 띄운다.

### 인스타툰 — 컷 안 고정 기본

작은 화면이라 걸침·오버플로우는 산만해진다. 컷 안 고정 + 큰 글자.

---

## 7. 프롬프트에 박는 법

각 컷 장면 묘사 **아래에** `💬`로 세 가지를 적는다: **[영어 스니펫] + [위치 한 줄] + [한국어 대사]**

```
- 패널4 (세로중컷 — 전폭, 높이 비중 35%):
  지우가 폰 화면을 보고 흠칫 굳는 상반신. 미디엄 클로즈업.
  💬 a shocked balloon (jagged irregular burst outline), tail to her mouth
     — 지우 머리 오른쪽 위, 자기 패널 여백 안에만
     — "헉, 엄마?!"
```

프롬프트 맨 끝 금지문을 **"지정된 💬 말풍선만 그리고 그 외 텍스트는 넣지 마세요"**로 바꾼다.

**폰트:** 깔끔한 산세리프. 손글씨는 효과음 전용이다.
**내레이션 박스:** "박스 안에 한국어 텍스트를 반드시 써넣어"라고 강조한다 — 안 그러면 빈 박스만 그려지는 경우가 있다.
