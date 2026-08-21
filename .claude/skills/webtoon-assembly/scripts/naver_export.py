#!/usr/bin/env python3
"""최종 원고를 플랫폼 업로드 규격으로 변환한다.

기본값은 네이버 웹툰 도전만화 기준 — 가로 690px, 이미지당 5MB 이하.
세로가 너무 길면 분할하며, 분할 지점은 빈 흰 띠(칸새 자리)를 우선한다.

사용 예:
    python naver_export.py --input ./merged.png --output ./upload
    python naver_export.py --input ./strips --output ./upload --width 690 --max-height 20000
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import List

from PIL import Image

from common import (
    blank_row_mask,
    collect_images,
    find_blank_bands,
    interior_bands,
    load_rgb,
)

QUALITY_LADDER = (95, 92, 88, 84, 80, 75, 70, 65, 60)


def best_split_point(img: Image.Image, target: int, threshold: int, window: int,
                     uniformity: int = 25) -> int:
    """target 근처에서 빈 여백 띠 한가운데를 찾아 자를 지점을 고른다."""
    lo = max(1, target - window)
    hi = min(img.height - 1, target + window)
    if lo >= hi:
        return target

    strip = img.crop((0, lo, img.width, hi))
    mask = blank_row_mask(strip, threshold, uniformity)
    bands = find_blank_bands(mask)
    if not bands:
        return target

    # target에 가장 가까운 밴드의 중앙
    def center(b):
        return lo + (b[0] + b[1]) // 2

    return min((center(b) for b in bands), key=lambda y: abs(y - target))


def save_under_limit(img: Image.Image, dest: Path, max_bytes: int) -> int:
    """5MB 같은 상한 아래로 들어갈 때까지 JPEG 품질을 낮춰 저장한다."""
    for quality in QUALITY_LADDER:
        # 초대형 이미지에서는 optimize가 매우 느려 건너뛴다
        optimize = img.width * img.height < 40_000_000
        img.save(dest, "JPEG", quality=quality, optimize=optimize, subsampling=0)
        size = dest.stat().st_size
        if size <= max_bytes:
            return quality
    return QUALITY_LADDER[-1]


def process(src: Path, out_dir: Path, args) -> List[Path]:
    img = load_rgb(src)

    if img.width != args.width:
        new_h = round(img.height * args.width / img.width)
        img = img.resize((args.width, new_h), Image.LANCZOS)

    pieces: List[Image.Image] = []
    if args.max_height and img.height > args.max_height:
        y = 0
        while y < img.height:
            remaining = img.height - y
            if remaining <= args.max_height:
                pieces.append(img.crop((0, y, img.width, img.height)))
                break
            cut = best_split_point(img, y + args.max_height, args.threshold,
                                   args.split_window, args.uniformity)
            cut = max(y + args.max_height // 2, min(cut, img.height - 1))
            pieces.append(img.crop((0, y, img.width, cut)))
            y = cut
    else:
        pieces = [img]

    out_dir.mkdir(parents=True, exist_ok=True)
    written: List[Path] = []
    for i, piece in enumerate(pieces, start=1):
        name = f"{src.stem}.jpg" if len(pieces) == 1 else f"{src.stem}_{i:02d}.jpg"
        dest = out_dir / name
        quality = save_under_limit(piece, dest, args.max_bytes)
        mb = dest.stat().st_size / 1024 / 1024
        flag = "" if dest.stat().st_size <= args.max_bytes else "  ⚠️ 상한 초과 — --max-height로 더 분할하세요"
        print(f"[OK] {dest.name}  {piece.width}x{piece.height}  q{quality}  {mb:.2f}MB{flag}")
        written.append(dest)
    return written


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, type=Path, help="이미지 파일 또는 폴더")
    ap.add_argument("--output", required=True, type=Path, help="결과 폴더")
    ap.add_argument("--width", type=int, default=690, help="목표 가로 폭 (기본 690)")
    ap.add_argument("--max-bytes", type=int, default=5 * 1024 * 1024,
                    help="이미지당 최대 바이트 (기본 5MB)")
    ap.add_argument("--max-height", type=int, default=0,
                    help="이 높이를 넘으면 분할. 0이면 분할 안 함. "
                         "실제 분할 지점은 근처 빈 띠로 스냅되므로 ±--split-window 범위에서 달라진다")
    ap.add_argument("--threshold", type=int, default=200, help="빈 행 판정 밝기 하한")
    ap.add_argument("--uniformity", type=int, default=25, help="빈 행 판정 밝기 레인지 상한")
    ap.add_argument("--split-window", type=int, default=600,
                    help="분할 지점 탐색 범위 (기본 ±600px)")
    args = ap.parse_args()

    sources = collect_images(args.input) if args.input.is_dir() else [args.input]

    total = 0
    for src in sources:
        total += len(process(src, args.output, args))

    print(f"\n완료: {len(sources)}개 입력 -> {total}개 파일  ({args.output})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
