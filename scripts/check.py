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
import subprocess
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


def _curl(url: str):
    """curl 回退：某些网络环境下 Python 的 TLS 栈会被代理干扰，curl 却正常。"""
    cmd = ["curl", "-s", "--max-time", "30", "-w", "\n%{http_code}",
           "-H", "Accept: application/vnd.github+json",
           "-H", "User-Agent: awesome-snapdragon-macos-check"]
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        cmd += ["-H", f"Authorization: Bearer {token}"]
    cmd.append(url)
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=45).stdout
    except Exception as exc:
        return None, f"ERR:curl 失败 {exc}"
    body, _, code = out.rpartition("\n")
    try:
        return json.loads(body), int(code.strip())
    except Exception:
        return None, f"ERR:无法解析响应 (HTTP {code.strip()})"


def fetch(url: str):
    """返回 (data, status)。

    status 为整数时表示 HTTP 状态码；
    以 "ERR:" 开头的字符串表示**网络层故障**，此时不能判定仓库是否存在。
    """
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
    except Exception:
        # TLS / 连接 / 超时等传输层问题 → 回退 curl，别误判成仓库失效
        return _curl(url)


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

    dead, stale, changed, ok, neterr = [], [], [], 0, []
    rate_limited = False

    for rec in projects:
        full = rec["repo"]
        data, status = fetch(f"{API}/repos/{full}")

        if status == 403 or status == 429:
            print(f"  !! {full:<46} 触发限速，停止核实")
            print("     设置 GITHUB_TOKEN 环境变量后重跑可获得更高配额。")
            rate_limited = True
            break

        if isinstance(status, str) and status.startswith("ERR:"):
            neterr.append((full, status))
            print(f"  ?  {full:<46} 网络故障，未核实（不代表仓库失效）")
            continue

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
    if stale:
        print(f"\n超过 {STALE_DAYS} 天未更新 {len(stale)} 个（建议人工确认是否仍值得收录）:")
        for full, days in stale:
            print(f"  - {full}  ({days} 天)")
    if changed:
        print(f"\nstar 数有变化 {len(changed)} 个（已写入 data/projects.json，README 不含数字无需同步）:")
        for full, old, new in changed:
            print(f"  - {full}: {old} → {new}")

    if args.update:
        if rate_limited:
            print("\n限速导致本次核实不完整，跳过写回，保留上一次的完整数据。")
        else:
            # 故意不写 generated_at：它每次都变，会让 CI 在数据毫无变化时也提交一次，
            # 一年下来就是 365 个噪音提交。刷新时间由 git log 与 Actions 运行记录体现。
            meta.pop("generated_at", None)
            meta["count"] = len(projects)
            meta["verified"] = ok
            DATA.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")
            print(f"\n已写回 {DATA}（{ok}/{len(projects)} 条已核实）")

    if rate_limited:
        print("\n因限速提前结束，本次结果不完整。")
        return 1

    if neterr:
        print(f"\n网络故障未核实 {len(neterr)} 个（TLS / 连接 / 超时，**不是**仓库失效）:")
        for full, why in neterr[:8]:
            print(f"  - {full}  {why[:70]}")
        if len(neterr) > 8:
            print(f"  … 其余 {len(neterr) - 8} 个同类")

    if dead:
        print(f"\n⚠️  确认失效 {len(dead)} 个，需要人工处理：")
        for full, status in dead:
            print(f"  - {full}  (HTTP {status})")
        print("   请先确认是「已删除」「已改名」还是「临时故障」，再更正或移除 data/projects.json。")
        print("   （脚本不会自动删除条目，避免误删。）")
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())