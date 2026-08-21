#!/usr/bin/env python3
"""칸새 레벨 → 실제 픽셀값을 계산해 gutter_inserter/merge_strips 인자를 만든다.

★ 왜 이 스크립트가 있는가

칸새를 절대 픽셀로 정하면 두 가지가 깨진다.
  1. 원본 폭이 최종 업로드 폭과 다르면 축소 과정에서 칸새도 같이 줄어든다
     (941px 원고에 700px 칸새를 넣고 690px로 줄이면 513px이 된다)
  2. 컷이 작으면 같은 픽셀 칸새라도 상대적으로 훨씬 넓게 느껴진다
     (컷 높이 450px에 칸새 700px = 컷의 1.5배 = 화면이 텅 빈다)

그래서 칸새를 **인접 컷 높이의 배수**로 정의한다. 배수는 스케일과 무관하므로
원본 폭이 얼마든 자동으로 맞고, 컷이 커지면 칸새도 함께 커진다.

사용 예:
    python plan_gutters.py --input ./cuts_sfx/ep01 \
        --cuts "3,2,2" \
        --cut-levels "L1,L0|L0|L0" \
        --jang-levels "L1,L4" \
        --margin-level L1
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Tuple

from common import (
    blank_row_mask,
    collect_images,
    find_blank_bands,
    interior_bands,
    load_rgb,
    parse_int_list,
)

# 칸새 레벨 → 인접 컷 높이 대비 배수
LEVELS = {
    "L0": 0.15,   # 거의 동시 — 같은 동작의 연속 컷
    "L1": 0.35,   # 기본 — 같은 씬, 자연스러운 흐름
    "L2": 0.70,   # 시간이 조금 — 감정 전환·침묵
    "L3": 1.20,   # 시간이 많이 — 다른 장소로 이동
    "L4": 2.00,   # 하루 이상 — 다음 날·며칠 후
    "L5": 3.00,   # 큰 시공간 점프 — 회상·꿈 진입/탈출
}


def parse_levels(text: str, label: str) -> List[str]:
    out = []
    for token in text.replace("|", ",").split(","):
        token = token.strip().upper()
        if not token:
            continue
        if token not in LEVELS:
            sys.exit(f"--{label}: 알 수 없는 레벨 {token!r}. 사용 가능: {', '.join(LEVELS)}")
        out.append(token)
    return out


def parse_level_groups(text: str, label: str) -> List[List[str]]:
    return [parse_levels(chunk, label) if chunk.strip() else []
            for chunk in text.split("|")]


def cut_heights(img, n_cuts: int, threshold: int, uniformity: int,
                min_band: int) -> List[int]:
    """장 이미지에서 컷 경계를 찾아 각 컷의 높이를 잰다."""
    mask = blank_row_mask(img, threshold, uniformity)
    bands = [b for b in interior_bands(find_blank_bands(mask), img.height)
             if b[1] - b[0] >= min_band]
    need = n_cuts - 1
    if need == 0:
        return [img.height]
    if len(bands) < need:
        return []
    seams = sorted(sorted(bands, key=lambda b: b[1] - b[0], reverse=True)[:need],
                   key=lambda b: b[0])

    heights, cursor = [], 0
    for s, e in seams:
        heights.append(s - cursor)
        cursor = e
    heights.append(img.height - cursor)
    return heights


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, type=Path, help="장 이미지 폴더")
    ap.add_argument("--cuts", required=True, help="장별 컷 개수. 예: \"3,2,2\"")
    ap.add_argument("--cut-levels", required=True,
                    help="장 안 컷 사이 레벨. 장 구분=| , 장 안=, 예: \"L1,L0|L0|L0\"")
    ap.add_argument("--jang-levels", required=True,
                    help="장 사이 레벨 (콤마 구분, 장수-1개). 예: \"L1,L4\"")
    ap.add_argument("--margin-level", default="L1", help="원고 위·아래 여백 레벨 (기본 L1)")
    ap.add_argument("--threshold", type=int, default=200)
    ap.add_argument("--uniformity", type=int, default=25)
    ap.add_argument("--min-band", type=int, default=8)
    args = ap.parse_args()

    cuts = parse_int_list(args.cuts, "cuts")
    cut_lv = parse_level_groups(args.cut_levels, "cut-levels")
    jang_lv = parse_levels(args.jang_levels, "jang-levels")
    margin_lv = parse_levels(args.margin_level, "margin-level")[0]
    images = collect_images(args.input)

    if not (len(cuts) == len(cut_lv) == len(images)):
        sys.exit(f"장 수 불일치 — cuts {len(cuts)} / cut-levels {len(cut_lv)} / 이미지 {len(images)}")
    if len(jang_lv) != len(cuts) - 1:
        sys.exit(f"--jang-levels는 {len(cuts) - 1}개여야 하는데 {len(jang_lv)}개입니다.")
    for i, (n, lv) in enumerate(zip(cuts, cut_lv), start=1):
        if len(lv) != n - 1:
            sys.exit(f"{i}번째 장: 컷 {n}개면 레벨은 {n - 1}개여야 하는데 {len(lv)}개입니다.")

    all_heights: List[List[int]] = []
    print(f"{'장':>3}  {'컷':>2}  컷 높이(px)")
    print("-" * 46)
    for idx, (path, n) in enumerate(zip(images, cuts), start=1):
        img = load_rgb(path)
        h = cut_heights(img, n, args.threshold, args.uniformity, args.min_band)
        if not h:
            sys.exit(f"{path.name}: 컷 {n}개를 나눌 경계를 못 찾았습니다. "
                     f"--threshold를 낮추거나 --uniformity를 키워보세요.")
        all_heights.append(h)
        print(f"{idx:>3}  {n:>2}  {', '.join(f'{x:,}' for x in h)}")

    # 장 안 칸새
    cut_gap_groups: List[List[int]] = []
    for heights, levels in zip(all_heights, cut_lv):
        gaps = [round((heights[i] + heights[i + 1]) / 2 * LEVELS[lv])
                for i, lv in enumerate(levels)]
        cut_gap_groups.append(gaps)

    # 장 사이 칸새 — 앞 장 마지막 컷과 다음 장 첫 컷의 평균
    jang_gaps = [round((all_heights[i][-1] + all_heights[i + 1][0]) / 2 * LEVELS[lv])
                 for i, lv in enumerate(jang_lv)]

    margin_top = round(all_heights[0][0] * LEVELS[margin_lv])
    margin_bottom = round(all_heights[-1][-1] * LEVELS[margin_lv])

    cut_gaps_str = "|".join(",".join(str(g) for g in grp) if grp else ""
                            for grp in cut_gap_groups)
    jang_gaps_str = ",".join(str(g) for g in jang_gaps)

    total_cut = sum(sum(h) for h in all_heights)
    total_gap = sum(sum(g) for g in cut_gap_groups) + sum(jang_gaps) + margin_top + margin_bottom
    print(f"\n그림 {total_cut:,}px / 여백 {total_gap:,}px "
          f"→ 여백 비율 {total_gap / (total_cut + total_gap) * 100:.1f}%")

    print("\n=== gutter_inserter.py 인자 ===")
    print(f'--cuts "{args.cuts}" --cut-gaps "{cut_gaps_str}"')
    print("\n=== merge_strips.py 인자 ===")
    print(f'--jang-gaps "{jang_gaps_str}" --margin-top {margin_top} --margin-bottom {margin_bottom}')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
