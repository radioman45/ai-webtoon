#!/usr/bin/env python3
"""개별 컷 이미지를 세로 웹툰 원고로 조판한다 (역동 레이아웃용).

★ 왜 별도 스크립트인가

`gutter_inserter.py`는 **한 장에 2~3컷이 통생성된 이미지**를 받아 컷 사이 여백만 넓힌다.
컷의 폭·좌우 위치는 이미지 모델이 정한 대로 굳어 있어 바꿀 수 없다. 그래서 통생성
방식은 컷이 거의 전부 전폭이 되고, 레이아웃이 정적으로 보인다.

이 스크립트는 **컷 하나 = 이미지 하나**를 전제로, 조판 단계에서 컷마다
폭·정렬·간격·겹침을 픽셀 단위로 통제한다. 폭 변주가 세로 웹툰 역동성의 핵심이다.

레이아웃 명세는 CSV로 준다 (`--layout`):

    cut,width,align,gap
    01,78,center,L1
    02,52,left,L0
    03,52,right,L2
    04,100,center,L4      # width 100 = 재단 넘김(bleed)
    05,64,center,-40      # 음수 = 앞 컷과 40px 겹침
    06,45,center,end

컬럼:
  cut    파일명 앞부분 (자연 정렬로 매칭). 파일 확장자는 생략
  width  캔버스 폭 대비 % (30~100)
  align  left | center | right
  gap    다음 컷까지 간격 — 레벨(L0~L5) 또는 픽셀 정수(음수는 겹침) 또는 end

사용 예:
    python compose_vertical.py --input ./cuts_ep02 --layout ./layout_ep02.csv \
        --output ./output/ep02/merged.png --width 1400 --margin-level L1
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from typing import List, NamedTuple

from PIL import Image

from common import IMAGE_EXTS, ensure_parent, load_rgb, natural_key

Image.MAX_IMAGE_PIXELS = None

# plan_gutters.py와 같은 값을 쓴다 — 한쪽만 바꾸면 두 경로의 리듬이 어긋난다
LEVELS = {"L0": 0.15, "L1": 0.35, "L2": 0.70, "L3": 1.20, "L4": 2.00, "L5": 3.00}

ALIGNS = ("left", "center", "right")


class Row(NamedTuple):
    cut: str
    width_pct: float
    align: str
    gap: str


def read_layout(path: Path) -> List[Row]:
    if not path.is_file():
        sys.exit(f"레이아웃 파일을 찾을 수 없습니다: {path}")
    rows: List[Row] = []
    with path.open(encoding="utf-8-sig", newline="") as f:
        for lineno, raw in enumerate(csv.reader(f), start=1):
            cells = [c.split("#")[0].strip() for c in raw]
            if not cells or not cells[0] or cells[0].lower() == "cut":
                continue
            if len(cells) < 4:
                sys.exit(f"{path}:{lineno} 컬럼이 4개(cut,width,align,gap)여야 합니다: {raw}")
            cut, width, align, gap = cells[:4]
            try:
                w = float(width)
            except ValueError:
                sys.exit(f"{path}:{lineno} width는 숫자여야 합니다: {width!r}")
            if not 10 <= w <= 100:
                sys.exit(f"{path}:{lineno} width는 10~100 사이여야 합니다: {w}")
            if align.lower() not in ALIGNS:
                sys.exit(f"{path}:{lineno} align은 {'/'.join(ALIGNS)} 중 하나여야 합니다: {align!r}")
            rows.append(Row(cut, w, align.lower(), gap.strip()))
    if not rows:
        sys.exit(f"레이아웃에 유효한 행이 없습니다: {path}")
    return rows


def match_files(folder: Path, rows: List[Row]) -> List[Path]:
    if not folder.is_dir():
        sys.exit(f"폴더를 찾을 수 없습니다: {folder}")
    pool = sorted((p for p in folder.iterdir()
                   if p.is_file() and p.suffix.lower() in IMAGE_EXTS),
                  key=natural_key)
    by_stem = {p.stem: p for p in pool}
    out, missing = [], []
    for r in rows:
        hit = by_stem.get(r.cut) or next((p for p in pool if p.stem.startswith(r.cut)), None)
        (out.append(hit) if hit else missing.append(r.cut))
    if missing:
        sys.exit("레이아웃에 있는 컷 이미지를 못 찾았습니다: " + ", ".join(missing)
                 + f"\n폴더에 있는 것: {', '.join(p.stem for p in pool)}")
    return out


def resolve_gap(spec: str, h_here: int, h_next: int) -> int:
    """레벨 또는 픽셀 문자열을 실제 간격(px)으로. 음수면 겹침."""
    key = spec.upper()
    if key in LEVELS:
        return round((h_here + h_next) / 2 * LEVELS[key])
    try:
        return int(spec)
    except ValueError:
        sys.exit(f"gap 값을 해석할 수 없습니다: {spec!r} (레벨 L0~L5 / 정수 / end)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, type=Path, help="개별 컷 이미지 폴더")
    ap.add_argument("--layout", required=True, type=Path, help="레이아웃 CSV")
    ap.add_argument("--output", required=True, type=Path, help="합본 출력 경로 (.png)")
    ap.add_argument("--width", type=int, default=0,
                    help="캔버스 폭. 0이면 가장 넓은 컷의 원본 폭을 쓴다")
    ap.add_argument("--margin-level", default="L1", help="원고 위·아래 여백 레벨 (기본 L1)")
    ap.add_argument("--bg", default="white", help="배경색 (기본 white)")
    args = ap.parse_args()

    rows = read_layout(args.layout)
    files = match_files(args.input, rows)
    originals = [load_rgb(p) for p in files]

    canvas_w = args.width or max(im.width for im in originals)

    # 폭 비율에 맞춰 리사이즈
    scaled: List[Image.Image] = []
    for im, r in zip(originals, rows):
        target = max(1, round(canvas_w * r.width_pct / 100))
        scaled.append(im.resize((target, round(im.height * target / im.width)), Image.LANCZOS))

    # 간격 계산
    gaps: List[int] = []
    for i, r in enumerate(rows[:-1]):
        gaps.append(resolve_gap(r.gap, scaled[i].height, scaled[i + 1].height))

    mlv = args.margin_level.upper()
    if mlv not in LEVELS:
        sys.exit(f"--margin-level은 L0~L5 중 하나여야 합니다: {args.margin_level!r}")
    margin_top = round(scaled[0].height * LEVELS[mlv])
    margin_bottom = round(scaled[-1].height * LEVELS[mlv])

    total_h = margin_top + sum(im.height for im in scaled) + sum(gaps) + margin_bottom
    canvas = Image.new("RGB", (canvas_w, total_h), args.bg)

    y = margin_top
    print(f"{'컷':>4}  {'폭%':>5}  {'정렬':<7} {'크기':<14} {'y위치':>8}  간격")
    print("-" * 62)
    for i, (im, r) in enumerate(zip(scaled, rows)):
        if r.align == "left":
            x = 0
        elif r.align == "right":
            x = canvas_w - im.width
        else:
            x = (canvas_w - im.width) // 2
        canvas.paste(im, (x, y))
        gap_txt = f"{gaps[i]:,}px ({r.gap})" if i < len(gaps) else "— 끝"
        print(f"{r.cut:>4}  {r.width_pct:>5.0f}  {r.align:<7} "
              f"{f'{im.width}x{im.height}':<14} {y:>8,}  {gap_txt}")
        y += im.height + (gaps[i] if i < len(gaps) else 0)

    ensure_parent(args.output)
    canvas.save(args.output)

    content = sum(im.height for im in scaled)
    blank = total_h - content
    widths = [r.width_pct for r in rows]
    full = sum(1 for w in widths if w >= 95)
    print(f"\n[OK] {len(rows)}컷 -> {args.output}  ({canvas_w}x{total_h})")
    print(f"그림 {content:,}px / 여백 {blank:,}px → 여백 비율 {blank / total_h * 100:.1f}%")
    print(f"폭 변주: 전폭(95%+) {full}/{len(rows)}컷 = {full / len(rows) * 100:.0f}%"
          f"  |  최소 {min(widths):.0f}% ~ 최대 {max(widths):.0f}%")

    if full / len(rows) > 0.4:
        print("⚠️ 전폭 비율이 40%를 넘습니다. 폭 변주를 더 주면 레이아웃이 살아납니다.")
    if blank / total_h > 0.5:
        print("⚠️ 여백이 50%를 넘습니다. 간격 레벨을 한 단계씩 낮춰보세요.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
