#!/usr/bin/env python3
"""세로 스크롤 미리보기 뷰어 HTML을 만든다.

세로 웹툰은 한 화면에 담기지 않아 전체 흐름을 보기 어렵다.
브라우저에서 실제 스크롤 감각으로 훑어보는 것이 사실상 유일한 전체 검수 방법이다.

사용 예:
    python build_viewer.py --input ./upload --output ./preview.html --title "1화"
"""

from __future__ import annotations

import argparse
import base64
import html
import mimetypes
import os
from pathlib import Path

from common import collect_images

TEMPLATE = """<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{
    --bg: #f4f4f5; --panel: #ffffff; --fg: #18181b; --muted: #71717a; --line: #e4e4e7;
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --bg: #18181b; --panel: #27272a; --fg: #fafafa; --muted: #a1a1aa; --line: #3f3f46; }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: var(--bg); color: var(--fg);
    font: 14px/1.5 system-ui, -apple-system, "Segoe UI", "Malgun Gothic", sans-serif;
  }}
  header {{
    position: sticky; top: 0; z-index: 10;
    display: flex; gap: 16px; align-items: center; flex-wrap: wrap;
    padding: 10px 16px; background: var(--panel);
    border-bottom: 1px solid var(--line);
  }}
  h1 {{ font-size: 15px; margin: 0; font-weight: 600; }}
  .meta {{ color: var(--muted); font-size: 12px; }}
  label {{ display: flex; gap: 6px; align-items: center; color: var(--muted); font-size: 12px; }}
  input[type=range] {{ width: 140px; }}
  main {{ display: flex; flex-direction: column; align-items: center; padding: 0 0 80px; }}
  .strip {{ width: 100%; max-width: var(--w, 690px); }}
  .strip img {{ display: block; width: 100%; height: auto; }}
  /* 파일 경계 라벨 — 기본은 숨긴다. 실제 독자가 보는 것과 같게 읽혀야 하므로. */
  .idx {{
    display: none;
    color: var(--muted); font-size: 11px; text-align: center;
    padding: 6px 0; border-top: 1px dashed var(--line);
  }}
  .show-idx .idx {{ display: block; }}
</style>
<header>
  <h1>{title}</h1>
  <span class="meta">{count}개 이미지</span>
  <label>폭 <input id="w" type="range" min="320" max="1200" value="690"><span id="wv">690px</span></label>
  <label><input id="gap" type="checkbox"> 파일 경계 표시</label>
</header>
<main id="main">
{items}
</main>
<script>
  const main = document.getElementById('main');
  const w = document.getElementById('w');
  const wv = document.getElementById('wv');
  w.addEventListener('input', () => {{
    document.documentElement.style.setProperty('--w', w.value + 'px');
    wv.textContent = w.value + 'px';
  }});
  document.getElementById('gap').addEventListener('change', e => {{
    main.classList.toggle('show-idx', e.target.checked);
  }});
</script>
"""

ITEM = """  <div class="strip">
    <img src="{src}" alt="{alt}" loading="lazy">
    <div class="idx">{idx} / {total} — {name}</div>
  </div>"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, type=Path, help="이미지 폴더")
    ap.add_argument("--output", required=True, type=Path, help="HTML 출력 경로")
    ap.add_argument("--title", default="웹툰 미리보기", help="문서 제목")
    ap.add_argument("--embed", action="store_true",
                    help="이미지를 HTML 안에 심어 단일 파일로 만든다 (파일 하나만 주고받으면 됨)")
    args = ap.parse_args()

    images = collect_images(args.input)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    base = args.output.parent.resolve()

    items = []
    for i, path in enumerate(images, start=1):
        if args.embed:
            mime = mimetypes.guess_type(path.name)[0] or "image/jpeg"
            b64 = base64.b64encode(path.read_bytes()).decode("ascii")
            src = f"data:{mime};base64,{b64}"
        else:
            src = html.escape(os.path.relpath(path.resolve(), base).replace(os.sep, "/"),
                              quote=True)
        items.append(ITEM.format(
            src=src,
            alt=html.escape(path.name, quote=True),
            idx=i, total=len(images),
            name=html.escape(path.name),
        ))

    args.output.write_text(
        TEMPLATE.format(
            title=html.escape(args.title),
            count=len(images),
            items="\n".join(items),
        ),
        encoding="utf-8",
    )
    print(f"[OK] {len(images)}개 이미지 -> {args.output}")
    print("브라우저에서 열어 스크롤하며 전체 흐름을 확인하세요.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
