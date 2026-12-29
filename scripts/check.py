#!/usr/bin/env python3
"""重新核实 data/projects.json 里的全部仓库。

用法:
    python3 scripts/check.py            # 核实并打印报告
    python3 scripts/check.py --update   # 核实并把最新数据写回 data/projects.json

未认证请求限速 60 次/小时；仓库数较多时请耐心等待，或设置 GITHUB_TOKEN 环境变量。
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://api.github.com"
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "projects.json"
STALE_DAYS = 45


def fetch(url: str):
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "awesome-snapdragon-macos-check")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode()), resp.status
    except urllib.error.HTTPError as exc:
        return None, exc.code
    except Exception as exc:  # 网络错误
        return None, str(exc)


def latest_release(full_name: str):
    data, status = fetch(f"{API}/repos/{full_name}/releases/latest")
    if isinstance(data, dict) and "tag_name" in data:
        return data["tag_name"]
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true",
                        help="把核实结果写回 data/projects.json")
    args = parser.parse_args()

    if not DATA.exists():
        print(f"找不到 {DATA}", file=sys.stderr)
        return 1

    meta = json.loads(DATA.read_text(encoding="utf-8"))
    projects = meta["projects"]
    print(f"核实 {len(projects)} 个仓库…（未认证限速 60 次/小时）\n")

    dead, stale, changed, ok = [], [], [], 0

    for rec in projects:
        full = rec["repo"]
        data, status = fetch(f"{API}/repos/{full}")

        if status == 403 or status == 429:
            print(f"  !! {full:<46} 触发限速，停止核实")
            print("     设置 GITHUB_TOKEN 环境变量后重跑可获得更高配额。")
            break

        if not isinstance(data, dict) or "full_name" not in data:
            dead.append((full, status))
            print(f"  ✗  {full:<46} 无法访问 (HTTP {status})")
            continue

        rel = latest_release(full)
        pushed = data["pushed_at"][:10]
        days = (datetime.now(timezone.utc)
                - datetime.fromisoformat(data["pushed_at"].replace("Z", "+00:00"))).days

        flags = []
        if data.get("archived"):
            flags.append("已归档")
        if days > STALE_DAYS:
            flags.append(f"{days} 天未更新")
            stale.append((full, days))
        if data["stargazers_count"] != rec.get("stars"):
            changed.append((full, rec.get("stars"), data["stargazers_count"]))

        rec.update({
            "stars": data["stargazers_count"],
            "pushed": pushed,
            "latest_release": rel,
            "license": (data.get("license") or {}).get("spdx_id"),
            "archived": data.get("archived", False),
            "verified": True,
        })

        mark = "⚠️" if flags else "✓"
        note = f"  [{' / '.join(flags)}]" if flags else ""
        print(f"  {mark} {full:<46} ⭐{data['stargazers_count']:<6} "
              f"push={pushed} rel={rel or '—'}{note}")
        ok += 1
        time.sleep(0.5)

    print(f"\n{'=' * 62}")
    print(f"核实成功 {ok} / {len(projects)}")
    if dead:
        print(f"\n失效 {len(dead)} 个（建议移除或标注）:")
        for full, status in dead:
            print(f"  - {full}  (HTTP {status})")
    if stale:
        print(f"\n超过 {STALE_DAYS} 天未更新 {len(stale)} 个（建议在 README 标注）:")
        for full, days in stale:
            print(f"  - {full}  ({days} 天)")
    if changed:
        print(f"\nstar 数有变化 {len(changed)} 个（记得同步 README 表格）:")
        for full, old, new in changed:
            print(f"  - {full}: {old} → {new}")

    if args.update:
        meta["generated_at"] = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
        meta["count"] = ok
        DATA.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")
        print(f"\n已写回 {DATA}")

    return 0 if not dead else 2


if __name__ == "__main__":
    sys.exit(main())