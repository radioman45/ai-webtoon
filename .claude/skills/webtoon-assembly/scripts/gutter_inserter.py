#!/usr/bin/env python3
"""컷 사이 빈 흰 띠를 찾아 지정한 칸새 높이로 넓힌다.

세로 스크롤 웹툰에서 컷 사이 간격은 '시간의 경과'를 표현하는 연출이다.
이미지 생성 단계에서는 컷만 클린하게 뽑고(컷 사이엔 빈 여백만), 실제 간격은
여기서 픽셀 단위로 넣는다.

사용 예:
    python gutter_inserter.py --input ./cuts --output ./strips \
        --cuts "3,2,3" --cut-gaps "400,700|400|400,700" \
        --margin-top 700 --margin-bottom 700
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Tuple

from PIL import Image

from common import (
    blank_row_mask,
    collect_images,
    ensure_parent,
    find_blank_bands,
    interior_bands,
    load_rgb,
    parse_grouped_int_list,
    parse_int_list,
)


def pick_seams(bands: List[Tuple[int, int]], need: int) -> List[Tuple[int, int]]:
    """가장 두꺼운 밴드 need개를 위→아래 순서로 고른다."""
    if len(bands) < need:
        return []
    widest = sorted(bands, key=lambda b: b[1] - b[0], reverse=True)[:need]
    return sorted(widest, key=lambda b: b[0])


def rebuild(img: Image.Image, seams: List[Tuple[int, int]], gaps: List[int],
            margin_top: int, margin_bottom: int, bg: str) -> Image.Image:
    """각 seam 밴드를 gaps[i] 높이의 배경색 띠로 교체하고 양끝 여백을 붙인다."""
    width, height = img.size

    segments: List[Image.Image] = []
    cursor = 0
    for (start, end), gap in zip(seams, gaps):
        segments.append(img.crop((0, cursor, width, start)))
        segments.append(Image.new("RGB", (width, gap), bg))
        cursor = end
    segments.append(img.crop((0, cursor, width, height)))

    total = margin_top + sum(s.height for s in segments) + margin_bottom
    canvas = Image.new("RGB", (width, total), bg)

    y = margin_top
    for seg in segments:
        canvas.paste(seg, (0, y))
        y += seg.height
    return canvas


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, type=Path, help="장 이미지가 든 폴더")
    ap.add_argument("--output", required=True, type=Path, help="결과를 쓸 폴더")
    ap.add_argument("--cuts", required=True,
                    help="장별 컷 개수. 예: \"3,2,3\"")
    ap.add_argument("--cut-gaps", required=True,
                    help="장별 컷 사이 칸새. 장 구분=| , 장 안=, 예: \"400,700|400|400,700\"")
    ap.add_argument("--margin-top", type=int, default=0,
                    help="이 장 위에 덧붙일 여백(px). 기본 0. "
                         "★ 원고 전체의 위·아래 여백은 여기가 아니라 merge_strips.py에서 준다 — "
                         "여기서 주면 장마다 붙어 장 사이 간격이 부풀어 오른다")
    ap.add_argument("--margin-bottom", type=int, default=0,
                    help="이 장 아래에 덧붙일 여백(px). 기본 0. --margin-top 설명 참조")
    ap.add_argument("--bg", default="white", help="배경색 (기본 white)")
    ap.add_argument("--threshold", type=int, default=200,
                    help="빈 행 판정 밝기 하한 0-255 (기본 200). "
                         "여백이 크림색·아이보리여도 잡히도록 낮게 잡혀 있다")
    ap.add_argument("--uniformity", type=int, default=25,
                    help="빈 행 판정 밝기 레인지 상한 (기본 25). "
                         "밝은 하늘·벽면을 여백으로 오판하지 않게 막는 조건")
    ap.add_argument("--min-band", type=int, default=8,
                    help="이보다 얇은 빈 띠는 무시 (기본 8px)")
    args = ap.parse_args()

    cuts = parse_int_list(args.cuts, "cuts")
    gap_groups = parse_grouped_int_list(args.cut_gaps, "cut-gaps")
    images = collect_images(args.input)

    if not (len(cuts) == len(gap_groups) == len(images)):
        sys.exit(
            "장 수가 맞지 않습니다.\n"
            f"  --cuts       {len(cuts)}개\n"
            f"  --cut-gaps   {len(gap_groups)}개\n"
            f"  입력 이미지  {len(images)}개"
        )

    for i, (n, gaps) in enumerate(zip(cuts, gap_groups), start=1):
        if len(gaps) != n - 1:
            sys.exit(f"{i}번째 장: 컷 {n}개면 칸새는 {n - 1}개여야 하는데 {len(gaps)}개입니다. "
                     f"(장 안은 콤마, 장 사이는 파이프)")

    args.output.mkdir(parents=True, exist_ok=True)
    skipped: List[str] = []
    made = 0

    for idx, (path, n_cuts, gaps) in enumerate(zip(images, cuts, gap_groups), start=1):
        img = load_rgb(path)
        mask = blank_row_mask(img, args.threshold, args.uniformity)
        bands = [b for b in interior_bands(find_blank_bands(mask), img.height)
                 if b[1] - b[0] >= args.min_band]
        seams = pick_seams(bands, n_cuts - 1)

        if n_cuts > 1 and not seams:
            skipped.append(
                f"{path.name}: 컷 {n_cuts}개를 나눌 빈 띠를 {len(bands)}개만 찾았습니다 "
                f"(필요 {n_cuts - 1}개). 컷이 붙어 있어 수작업이 필요합니다."
            )
            continue

        out = rebuild(img, seams, gaps, args.margin_top, args.margin_bottom, args.bg)
        dest = args.output / f"{idx:03d}_{path.stem}.png"
        ensure_parent(dest)
        out.save(dest)
        made += 1
        print(f"[OK] {path.name} -> {dest.name}  ({img.size} -> {out.size})")

    print(f"\n완료: {made}개 생성, {len(skipped)}개 건너뜀")
    if skipped:
        print("\n=== 수작업 필요 ===")
        for line in skipped:
            print(" -", line)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
