"""웹툰 조립 스크립트 공통 유틸."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Iterable, List, Sequence, Tuple

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("Pillow가 필요합니다.  pip install Pillow")

try:
    import numpy as np
except ImportError:  # numpy는 선택 — 없으면 느린 경로로 동작
    np = None

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def natural_key(path: Path):
    """파일명을 자연 정렬한다 (2 < 10)."""
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", path.name)]


def collect_images(folder: Path) -> List[Path]:
    if not folder.is_dir():
        sys.exit(f"폴더를 찾을 수 없습니다: {folder}")
    files = [p for p in folder.iterdir() if p.suffix.lower() in IMAGE_EXTS and p.is_file()]
    if not files:
        sys.exit(f"이미지가 없습니다: {folder}")
    return sorted(files, key=natural_key)


def parse_int_list(text: str, label: str) -> List[int]:
    try:
        return [int(t.strip()) for t in text.split(",") if t.strip()]
    except ValueError:
        sys.exit(f"--{label} 값을 정수 콤마 목록으로 주세요. 받은 값: {text!r}")


def parse_grouped_int_list(text: str, label: str) -> List[List[int]]:
    """'400,700|400' -> [[400, 700], [400]]  (장 구분=| , 장 안=,)"""
    groups: List[List[int]] = []
    for chunk in text.split("|"):
        chunk = chunk.strip()
        groups.append(parse_int_list(chunk, label) if chunk else [])
    return groups


def blank_row_mask(img: "Image.Image", threshold: int = 200,
                   uniformity: int = 25) -> List[bool]:
    """각 행이 '비어 있는지'(컷 사이 여백인지) 판정한 마스크.

    두 조건을 모두 만족해야 빈 행이다:
      1. 밝다   — 행 안의 가장 어두운 픽셀이 `threshold` 이상
      2. 균일하다 — 행 안의 밝기 레인지(max-min)가 `uniformity` 이하

    ★ 밝기만 보면 안 되는 이유: 이미지 모델이 그린 원고의 여백은 순백이 아니라
    크림색·아이보리에 종이 질감이 섞인 경우가 많다(예: RGB 246,239,229).
    순백 기준(245 이상)으로는 이런 여백을 전부 놓친다. 반대로 밝기 기준만
    낮추면 밝은 하늘·벽면까지 여백으로 오판한다. 균일도 조건이 그걸 막는다.
    """
    gray = img.convert("L")
    width, height = gray.size

    if np is not None:
        arr = np.asarray(gray, dtype=np.int16)
        lo = arr.min(axis=1)
        hi = arr.max(axis=1)
        return ((lo >= threshold) & ((hi - lo) <= uniformity)).tolist()

    # numpy 없을 때: 행 단위 crop + getextrema (C 레벨이라 픽셀 루프보다 훨씬 빠름)
    mask = []
    for y in range(height):
        lo, hi = gray.crop((0, y, width, y + 1)).getextrema()
        mask.append(lo >= threshold and (hi - lo) <= uniformity)
    return mask


def find_blank_bands(mask: Sequence[bool]) -> List[Tuple[int, int]]:
    """연속된 빈 행 구간을 [start, end) 목록으로 반환한다."""
    bands: List[Tuple[int, int]] = []
    start = None
    for y, blank in enumerate(mask):
        if blank and start is None:
            start = y
        elif not blank and start is not None:
            bands.append((start, y))
            start = None
    if start is not None:
        bands.append((start, len(mask)))
    return bands


def interior_bands(bands: Iterable[Tuple[int, int]], height: int,
                   tol: int = None) -> List[Tuple[int, int]]:
    """위/아래 끝에 붙은 여백 밴드를 제외한 내부 밴드만 남긴다.

    `tol`은 '끝에 붙었다'고 볼 여유 픽셀이다. 원고 상하단 여백이 마지막 행에
    1px 못 미치게 끝나는 일이 흔한데, 그걸 내부 밴드로 오인하면 컷 경계 대신
    상하단 여백에서 잘라버린다(상하단 여백이 실제 칸새보다 두꺼울 수 있다).
    """
    if tol is None:
        tol = max(2, height // 100)
    return [(s, e) for (s, e) in bands if s > tol and e < height - tol]


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def load_rgb(path: Path) -> "Image.Image":
    img = Image.open(path)
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    elif img.mode == "L":
        img = img.convert("RGB")
    return img
