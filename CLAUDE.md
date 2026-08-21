# AI-Webtoon

## 하네스: AI 웹툰 제작

**목표:** 기획·시나리오 → 연출(컷 설계) → 복붙 이미지 프롬프트 → 조립·업로드 규격까지, 웹툰 한 회차를 에이전트 팀이 단계별로 만든다. Claude는 연출과 프롬프트까지 담당하고, 그림은 사용자가 이미지 모델(GPT·나노바나나 등)에 복붙해 뽑는다.

**트리거:** 웹툰·만화·툰 제작 관련 요청 시 `webtoon-orchestrator` 스킬을 사용하라. 후속 요청("다음 화", "이 컷 다시", "칸새 다시", "네이버 업로드본")도 같은 스킬로 진입한다. 단순 용어 질문은 직접 응답 가능.

**지원 트랙:** 세로 스크롤 웹툰 / 페이지형 컷만화 / 인스타툰 4컷 / 시네마틱 스토리보드

**스킬 라우팅:** 여러 Phase에 걸친 요청은 `webtoon-orchestrator`로 진입한다. 한 단계로 끝나는 좁은 요청은 해당 스킬을 직접 써도 된다 — 스토리만(`webtoon-story`), 연출만(`webtoon-direction`), 조립만(`webtoon-assembly`), 결과 진단만(`webtoon-qc`). 어느 쪽이든 같은 `_workspace/` 파일 규약을 지킨다.

**변경 이력:**

| 날짜 | 변경 내용 | 대상 | 사유 |
|------|----------|------|------|
| 2026-08-20 | 초기 구성 — 에이전트 13종, 스킬 9종 | 전체 | - |
| 2026-08-20 | 빈 띠 판정을 밝기+균일도 2조건으로 변경 | `webtoon-assembly/scripts/common.py` | 여백이 크림색·질감이면 순백 기준으로 경계를 못 잡음 (ep01 13장 중 11장 실패) |
| 2026-08-20 | 상하단 여백 밴드를 내부 밴드에서 제외 | `webtoon-assembly/scripts/common.py` | 하단 여백이 실제 칸새보다 두꺼우면 거기서 잘림 (ep01 11.png) |
| 2026-08-20 | 원고 전체 여백을 `merge_strips`로 이관 | `gutter_inserter.py`·`merge_strips.py` | `gutter_inserter` 여백이 장마다 붙어 장 사이 간격이 3배가 됨 |
| 2026-08-20 | "칸새 스케일"·"여백의 소속"·"경계 진단 먼저" 절 추가 | `webtoon-assembly/SKILL.md` | 원본 폭≠최종 폭일 때 칸새가 줄어드는 함정을 문서화 |
| 2026-08-20 | 말풍선·SFX 자리 충돌 검토를 절차로 추가 | `agents/letterer.md`·`webtoon-prompt/references/sfx-dictionary.md` | 1패스에서 여백을 비워두라 해도 말풍선이 그 자리를 차지함 (ep01 C19) |
| 2026-08-20 | 2패스 프롬프트에 "명령 먼저·소극 형용사 금지·상대 크기·대비 외곽선" 규칙 추가 | `sfx-dictionary.md`·`webtoon-qc/references/failure-patterns.md` | 보존 지시가 추가 지시를 눌러 효과음 글자가 아예 안 그려짐 (ep01 장3 v1) |
| 2026-08-20 | **칸새를 절대 픽셀 → 인접 컷 높이 배수로 재정의** + `plan_gutters.py` 신설 | `track-vertical.md`·`webtoon-assembly/SKILL.md`·`scripts/plan_gutters.py` | 절대 픽셀은 스케일 보정을 매번 요구하고 컷 크기를 무시함. ep01 여백 66.2% → 39.3% |
| 2026-08-20 | 여백 예산(회차 전체 비율) 검산 절차 추가 | `track-vertical.md`·`webtoon-assembly/SKILL.md` | 개별 칸새가 다 적정해도 합치면 과할 수 있음 |
| 2026-08-20 | **세로 설계표에 `칸 모양` 열 추가** | `track-vertical.md`·`agents/panel-director.md` | 페이지 트랙엔 있는데 세로에서 누락 → ep01 30컷 내내 칸 모양이 한 번도 지정 안 됨. 스키마에 없는 것은 설계되지 않는다 |
| 2026-08-20 | 컷 폭 기본값을 전폭 → 65~80%로, 전폭 상한 40% | `track-vertical.md`·`agents/prompt-validator.md` | ep01 30컷 중 28컷이 전폭이라 "너무 네모칸에 정적" 피드백 |
| 2026-08-20 | **레이아웃 강도(정적/표준/역동) 선택지 + `compose_vertical.py` 신설** | `webtoon-orchestrator`·`track-vertical.md`·`scripts/compose_vertical.py` | 통생성은 이미지 모델이 한 장을 꽉 채워 폭 변주가 원천 불가. 표준·역동은 컷 개별 생성 후 조판에서 폭·정렬·겹침 통제 |
| 2026-08-20 | 타이틀 카드(장0) 절 추가 | `track-vertical.md`·`webtoon-orchestrator` | 회차에 제목이 없었음 |
| 2026-08-20 | 뷰어의 파일 경계 라벨을 기본 숨김으로 | `scripts/build_viewer.py` | 미리보기가 실제 독자가 보는 것과 같게 읽혀야 함 |
| 2026-08-20 | **"글자 배율 40%" 규칙 추가** — 대사 컷은 세로형 비율·폭 88%+ / 폭 60% 이하엔 말풍선 금지 | `track-vertical.md`·`agents/prompt-validator.md` | 폭을 줄이면 말풍선 글자도 같이 줄어 안 읽힘. 시험본에서 34%·24%인 컷 발견. **폭 변주는 대사 없는 컷에서 벌어야 한다** |
| 2026-08-20 | **컷 안 텍스트 규칙 추가** — 한 줄 15자 이내·폭 70%+ (글자당 14px 이상) | `track-vertical.md`·`agents/prompt-validator.md` | 배율 공식은 말풍선만 상정. 화면·문서 텍스트는 한 줄 글자 수가 지배. ep02 인서트가 글자당 12px로 판독 불가였음 |

---

## 레퍼런스 출처와 라이선스

이 하네스는 아래를 참고해 **새로 작성**했다. 원본 파일을 복사해 오지 않았다.

| 출처 | 라이선스 | 참고 범위 |
|------|---------|----------|
| [revfactory/webtoon-harness](https://github.com/revfactory/webtoon-harness) | MIT | 에이전트 팀 구성, Phase 파이프라인 구조 |
| [nk-mjk/aitoon](https://github.com/nk-mjk/aitoon) | **All rights reserved (조남경)** | 스킬 라우팅·스테이지 분리 개념만 |
| [nk-mjk/aitoon-page-director](https://github.com/nk-mjk/aitoon-page-director) | 명시적 라이선스 없음 | 연출 명세 구조·실패 패턴 개념만 |
| [nk-mjk/aitoon-vertical-director](https://github.com/nk-mjk/aitoon-vertical-director) | 명시적 라이선스 없음 | 세로 트랙 칸새·빈 띠 개념만 |
| AI 프렌즈 세미나 (조남경, 2026) — `참고.txt` | — | 설계 철학 (연출=간 / 휴먼 윈도우 / 90% 룰) |

`nk-mjk/*` 저장소는 저작권이 유보된 자료다. 이 하네스의 문서·스크립트는 위 저장소의 텍스트를 옮기지 않고 도메인 지식과 구조 원리를 바탕으로 독립 작성했다. 원본 스킬을 그대로 쓰고 싶다면 저작자의 배포 경로를 따르라.

---

## 작업 규약

- 중간 산출물은 `_workspace/`, 최종 산출물은 `output/`에 둔다
- `_workspace/continuity.md`(연속성 대장)는 회차를 넘어 누적하며 **절대 초기화하지 않는다**
- 조립 스크립트는 Pillow가 필요하다 (`pip install Pillow`). numpy가 있으면 빠른 경로로 동작한다
- 조립 시 원본 컷 폴더를 덮어쓰지 않는다. 재조립은 항상 원본에서 다시 시작한다


