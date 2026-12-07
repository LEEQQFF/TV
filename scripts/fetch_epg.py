#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""拉取 EPG 节目单并写入仓库根目录 e.xml（Pages 公网地址 /e.xml）。

多源回退；任一地址拿到合法 XMLTV 即成功。全部失败时保留仓库已有 e.xml，
保证公网订阅始终附带节目单地址。
"""
from __future__ import annotations

import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import main as legacy  # noqa: E402

URLS = [
    "https://leeqqff.github.io/iptv-live/e.xml",
    "https://raw.githubusercontent.com/LEEQQFF/iptv-live/main/output/e.xml",
    "https://live.fanmingming.com/e.xml",
    "https://epg.51zmt.top:8000/e.xml",
    "https://raw.githubusercontent.com/fanmingming/live/main/e.xml",
]


def valid(text: str) -> bool:
    return ("<tv" in text[:2000] and "<programme" in text
            and "</tv>" in text[-2000:])


def main() -> None:
    for url in URLS:
        try:
            r = requests.get(url, headers={"User-Agent": legacy.UA}, timeout=30)
            if r.status_code != 200:
                print(f"[EPG] {url} -> HTTP {r.status_code}", flush=True)
                continue
            text = r.content.decode("utf-8", errors="replace")
            if not valid(text):
                print(f"[EPG] {url} -> 非法 XMLTV", flush=True)
                continue
            (ROOT / "e.xml").write_text(text, encoding="utf-8")
            (ROOT / "output").mkdir(exist_ok=True)
            (ROOT / "output" / "e.xml").write_text(text, encoding="utf-8")
            print(f"[EPG] 更新成功 {url} ({len(text)} 字符)", flush=True)
            return
        except Exception as e:
            print(f"[EPG] {url} -> {type(e).__name__}", flush=True)
    print("[EPG] 全部源失败，保留现有 e.xml", flush=True)


if __name__ == "__main__":
    main()
