#!/usr/bin/env python3
"""Call the apk.pixcat.cn MCP endpoint (no auth) and print JSON.

Usage:
  apk_search.py search <关键词或包名> [--sources github,fdroid,apkpure] [--limit 3] [--pkg com.example.app] [--fdroid-mirror tuna]
  apk_search.py github <owner/repo 或仓库URL>
  apk_search.py sources
  apk_search.py channels [--category website|telegram|all]
  apk_search.py accel
  apk_search.py guide
  apk_search.py tools
"""
import argparse
import json
import sys

ENDPOINT = "https://apk.pixcat.cn/mcp"


def rpc(method, params=None):
    payload = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}
    headers = {"Accept": "application/json, text/event-stream"}
    try:
        import requests

        r = requests.post(ENDPOINT, json=payload, headers=headers, timeout=60)
        r.raise_for_status()
        return r.json()
    except ImportError:
        import urllib.request

        req = urllib.request.Request(
            ENDPOINT,
            data=json.dumps(payload).encode(),
            headers={**headers, "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read())


def call_tool(name, arguments):
    out = rpc("tools/call", {"name": name, "arguments": arguments})
    if "error" in out:
        raise SystemExit(f"MCP error: {json.dumps(out['error'], ensure_ascii=False)}")
    result = out.get("result", {})
    content = result.get("content", [])
    text = content[0].get("text", "") if content else ""
    if result.get("isError"):
        raise SystemExit(f"Tool error: {text}")
    try:
        return json.loads(text)
    except (ValueError, TypeError):
        return text


def main():
    p = argparse.ArgumentParser(description="apk.pixcat.cn APK 搜索（MCP）")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search", help="按应用名或包名搜索")
    s.add_argument("q")
    s.add_argument("--sources", help="逗号分隔的来源 id，如 github,fdroid,apkpure；缺省综合搜索全部 34 来源")
    s.add_argument("--limit", type=int, help="每来源条数 1-12，综合缺省 5，单源缺省 12")
    s.add_argument("--pkg", help="只保留包名完全一致的条目（防仿冒/克隆）")
    s.add_argument("--fdroid-mirror", choices=["official", "tuna", "nju"], help="F-Droid 下载镜像")

    g = sub.add_parser("github", help="解析 GitHub 仓库最新 Release 的 APK 资产")
    g.add_argument("repo", help="owner/name 或完整仓库 URL")

    sub.add_parser("sources", help="列出 34 个来源及下载方式")
    c = sub.add_parser("channels", help="列出更多 APK 获取渠道（网站/Telegram 频道）")
    c.add_argument("--category", choices=["website", "telegram", "all"], default="all")
    sub.add_parser("accel", help="列出 GitHub 加速下载节点")
    sub.add_parser("guide", help="读取站方使用指南")
    sub.add_parser("tools", help="列出 MCP 工具及参数（接口变更时先查这个）")

    args = p.parse_args()

    if args.cmd == "search":
        arguments = {"q": args.q}
        if args.sources:
            arguments["sources"] = [x.strip() for x in args.sources.split(",") if x.strip()]
        if args.limit:
            arguments["limit"] = args.limit
        if args.fdroid_mirror:
            arguments["fdroid_mirror"] = args.fdroid_mirror
        data = call_tool("search_apk", arguments)
        if args.pkg and isinstance(data, dict):
            for group in data.get("results", []):
                group["items"] = [i for i in group.get("items", []) if i.get("pkg") == args.pkg]
                group["count"] = len(group["items"])
            data["results"] = [g for g in data.get("results", []) if g["count"]]
    elif args.cmd == "github":
        data = call_tool("parse_github_repo", {"repo": args.repo})
    elif args.cmd == "sources":
        data = call_tool("list_sources", {})
    elif args.cmd == "channels":
        data = call_tool("list_channels", {"category": args.category})
    elif args.cmd == "accel":
        data = call_tool("list_accel_nodes", {})
    elif args.cmd == "guide":
        data = call_tool("get_guide", {})
    elif args.cmd == "tools":
        data = rpc("tools/list").get("result", {})

    if isinstance(data, str):
        print(data)
    else:
        json.dump(data, sys.stdout, ensure_ascii=False, indent=1)
        print()


if __name__ == "__main__":
    main()
