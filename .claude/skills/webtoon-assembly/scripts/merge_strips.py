#!/usr/bin/env python3
"""장별 편집본을 세로로 이어붙여 합본을 만든다.

칸새 삽입(gutter_inserter.py)이 이미 장 안 간격과 양끝 여백을 넣었으므로,
여기서는 장과 장 사이 간격만 추가로 넣고 단순 연결한다.

사용 예:
    python merge_strips.py --input ./strips --output ./merged.png --jang-gaps "700,1200"
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List

from PIL import Image

from common import collect_images, ensure_parent, load_rgb, parse_int_list


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, type=Path, help="장별 이미지 폴더")
    ap.add_argument("--output", required=True, type=Path, help="합본 파일 경로 (.png)")
    ap.add_argument("--jang-gaps", default="",
                    help="장 사이 간격 (콤마 구분, 장 수-1개). 비우면 0")
    ap.add_argument("--margin-top", type=int, default=0,
                    help="원고 전체의 맨 위 여백(px). 사용자에게 물어 정한다")
    ap.add_argument("--margin-bottom", type=int, default=0,
                    help="원고 전체의 맨 아래 여백(px). 사용자에게 물어 정한다")
    ap.add_argument("--bg", default="white", help="배경색 (기본 white)")
    ap.add_argument("--align", choices=("left", "center", "right"), default="center",
                    help="폭이 다를 때 정렬 기준 (기본 center)")
    args = ap.parse_args()

    images: List[Image.Image] = [load_rgb(p) for p in collect_images(args.input)]
    gaps = parse_int_list(args.jang_gaps, "jang-gaps") if args.jang_gaps.strip() else []

    if gaps and len(gaps) != len(images) - 1:
        sys.exit(f"장 {len(images)}개면 --jang-gaps는 {len(images) - 1}개여야 하는데 {len(gaps)}개입니다.")
    if not gaps:
        gaps = [0] * max(0, len(images) - 1)

    width = max(im.width for im in images)
    height = (args.margin_top + sum(im.height for im in images)
              + sum(gaps) + args.margin_bottom)

    canvas = Image.new("RGB", (width, height), args.bg)
    y = args.margin_top
    for i, im in enumerate(images):
        if args.align == "left":
            x = 0
        elif args.align == "right":
            x = width - im.width
        else:
            x = (width - im.width) // 2
        canvas.paste(im, (x, y))
        y += im.height
        if i < len(gaps):
            y += gaps[i]

    ensure_parent(args.output)
    canvas.save(args.output)
    print(f"[OK] {len(images)}개 장 합본 -> {args.output}  ({width}x{height})")

    if width > 1_000 and height > 60_000:
        print("주의: 세로가 매우 깁니다. 업로드 전 naver_export.py --max-height로 분할하세요.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
