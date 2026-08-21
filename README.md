# AI 웹툰 제작 하네스

기획 → 시나리오 → **연출** → 복붙 이미지 프롬프트 → 조립까지, 웹툰 한 회차를 에이전트 팀이 단계별로 만드는 [Claude Code](https://claude.com/claude-code) 하네스.

에이전트 13 · 스킬 9 · 조립 스크립트 7.

---

## 전제

**Claude는 이미지를 생성하지 않는다.** 기획·시나리오·**연출**·프롬프트까지 담당하고, 그림은 사람이 이미지 모델(GPT-Image·나노바나나 등)에 복붙해 뽑는다. 이미지 모델은 프린터다.

**연출이 승부처다.** 스토리·화풍·캐릭터가 다 좋아도 연출 없이 컷을 나열하면 결과는 "글과 그림의 덩어리"가 된다. 이 하네스의 절반 이상이 연출 엔진(`webtoon-direction`)에 있다.

지원 트랙 — 세로 스크롤 웹툰 / 페이지형 컷만화 / 인스타툰 4컷 / 시네마틱 스토리보드.

---

## 설치

```bash
git clone https://github.com/radioman45/ai-webtoon
cd ai-webtoon
pip install Pillow numpy
```

동작 확인:

```bash
python .claude/skills/webtoon-assembly/scripts/plan_gutters.py --help
```

도움말이 뜨면 정상이다. Claude Code를 켜고 `"웹툰 만들어줘"` 라고 하면 `webtoon-orchestrator` 스킬이 트리거된다.

이식용 단일 파일 `handoff.md` 하나만 가져가도 하네스 전체가 복원된다. `▶▶▶ FILE: ` 로 시작하는 줄이 파일 경계다.

---

## 파이프라인

| Phase | 하는 일 | 에이전트 | 산출물 |
|---|---|---|---|
| 0 | 실행 모드 판별 | — | — |
| 1 | 트랙·원고분기·레이아웃 강도 확정 | — | `00_setup.md` |
| 2 | 트렌드 리서치 (선택) | `trend-scout` | `01_trend_brief.md` |
| 3 | 시나리오 | `story-architect` → `episode-writer` ⇄ `tension-editor` | `08_script_final.md` |
| 4 | 화풍·캐릭터 | `style-analyst` → `character-designer` | `09_style_tokens.md` · `10_character_ref_prompts.md` |
| 5 | **연출 → 프롬프트** | `panel-director` → `letterer` → `prompt-smith` ⇄ `prompt-validator` | `13_prompts.md` |
| 6 | QC (선택) | `image-qc` | — |
| 7 | 조립 (선택) | `assembly-master` | `output/` |
| 8 | 연속성 기록 | `continuity-keeper` | `continuity.md` |

각 Phase 끝에 **휴먼 윈도우**를 둔다. 처음부터 끝까지 자동으로 돌리면 사용자의 취향이 들어갈 자리가 없어 "도장 찍은 결과물"이 나온다.

`⇄` 는 생성-검증 루프다. **검증은 항상 격리된 별도 에이전트가 한다** — 만든 쪽이 자기 결과를 평가하면 결함의 극히 일부만 잡힌다.

---

## 이 하네스의 값어치는 `CLAUDE.md`의 변경 이력에 있다

규칙 16건이 **왜 생겼는지**가 사유와 함께 적혀 있다. 전부 실제 회차를 만들며 밟은 함정이다. 몇 가지만:

- **칸새를 절대 픽셀 → 인접 컷 높이의 배수로 재정의**했다. 절대 픽셀은 스케일 보정을 매번 요구하고 컷 크기를 무시한다. 여백 66.2% → 39.3%.
- **세로 설계표에 `칸 모양` 열을 추가**했다. 페이지 트랙엔 있는데 세로에서 누락돼 30컷 내내 칸 모양이 한 번도 지정되지 않았다. **스키마에 없는 것은 설계되지 않는다.**
- **컷 폭 기본값을 전폭 → 65~80%로** 내리고 전폭 상한을 40%로 걸었다. 30컷 중 28컷이 전폭이라 "너무 네모칸에 정적"이라는 피드백을 받았다.
- **"글자 배율 40%" 규칙.** 폭을 줄이면 말풍선 글자도 같이 줄어 안 읽힌다. 시험본에서 34%·24%인 컷이 나왔다. **폭 변주는 대사 없는 컷에서 벌어야 한다.**
- **빈 띠 판정을 밝기+균일도 2조건으로** 바꿨다. 여백이 크림색·질감이면 순백 기준으로 경계를 못 잡는다 (13장 중 11장 실패).

---

## 작품 예시 — 「시연이의 바다」

`sources/` 와 `_workspace/` 에 이 하네스로 만든 실제 1화 작업물이 들어 있다. 하네스가 어떤 산출물을 내는지 보려면 이쪽이 빠르다.

```
sources/스토리바이블_v1.md        기획서 (SSOT)
_workspace/00_setup.md            확정 설정
_workspace/ep01/06_beatsheet.md   비트시트 + 감정 곡선
_workspace/ep01/08_script_final.md 대본 확정본 + 검수 기록 14건
_workspace/ep01/09_style_tokens.md 화풍 7토큰 + 영어 앵커 + 안개 강도 다이얼
_workspace/ep01/10_character_ref_prompts.md 캐릭터 ref 프롬프트 7종
_workspace/ep01/11_panel_plan.md  컷 설계표 26컷 + 검산 4종
_workspace/ep01/12_lettering.md   말풍선·SFX 명세 + 자리 충돌 13건
_workspace/ep01/13_prompts.md     복붙 프롬프트 26개
_workspace/ep01/14_validation.md  프롬프트 검수 결과
```

> ⚠️ 이미지(가족 사진·캐릭터 ref·생성된 컷)는 저장소에 포함하지 않는다.

각 문서의 검수 기록·정정 이력을 따라 읽으면 **어디서 무엇이 어긋났고 왜 그렇게 고쳤는지**가 남아 있다. 몇 가지:

- `tension-editor` 가 대본 초고의 자체 진단("전 비트에서 문체 규칙을 지켰다")이 **사실이 아님**을 잡아냈다. 3개 비트에 관찰 사실이 0줄이었다.
- `prompt-validator` 가 6컷의 캐릭터 서술이 **첨부될 ref 이미지와 정면으로 모순**됨을 잡아냈다. 설계표의 한 단어가 오염원이었다.
- `panel-director` 가 안개 강도 상한 계산의 단위 오류(비트 단위 vs 컷 단위)를 지적하고 재배분했다.

---

## 라이선스 · 범위

하네스(`.claude/`·`CLAUDE.md`·`handoff.md`)는 자유롭게 가져다 써도 된다.

`sources/`·`_workspace/` 의 작품 내용은 실제 가족의 이야기를 소재로 한 창작물이다. 참고용으로 두었을 뿐이며 재배포·2차 창작 대상이 아니다.
