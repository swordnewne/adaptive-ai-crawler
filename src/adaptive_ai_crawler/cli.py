"""Command-line entry point for the S12 crawler framework."""

import argparse
import json
from pathlib import Path

from . import __version__


def main(argv=None):
    parser = argparse.ArgumentParser(prog="adaptive-ai-crawler", description="Adaptive AI Crawler · 通用智能网页采集与结果核验框架")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("info", help="显示版本、开发阶段与本地设计文档位置")
    args = parser.parse_args(argv)

    # Framework commands (validate / plan / run / report) are added in the P0 implementation milestone.
    if args.command in (None, "info"):
        repo_root = Path(__file__).resolve().parents[2]
        design_doc = repo_root / "docs" / "design" / "general-intelligent-crawler-v1.md"
        print(json.dumps({
            "name": "adaptive-ai-crawler",
            "version": __version__,
            "stage": "architecture-and-p0-design",
            "engine_implemented": False,
            "design_doc": str(design_doc) if design_doc.exists() else "see GitHub repository docs/design/",
        }, ensure_ascii=False, indent=2))
        return 0
    return 2
