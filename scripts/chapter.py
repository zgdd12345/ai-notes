#!/usr/bin/env python3
"""
Alba AI Notes — 章节增删、移动与自动重编号管理工具

用法（建议在项目根目录通过虚拟环境运行）：
  ./.venv/bin/python scripts/chapter.py list [volume]
  ./.venv/bin/python scripts/chapter.py add <volume> <pos> <title>
  ./.venv/bin/python scripts/chapter.py move <volume> <from_pos> <to_pos>
  ./.venv/bin/python scripts/chapter.py remove <volume> <pos> [--force]
  ./.venv/bin/python scripts/chapter.py renumber <volume>
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import urllib.parse
import uuid
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_VOLUMES = ["machine-learning", "deep-learning", "llm", "agent-harness"]
CHAPTER_RE = re.compile(r"^(\d+[a-zA-Z]?)-(.*)$")


def natural_key(name: str):
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r"(\d+)", name)]


def strip_prefix(folder_name: str) -> str:
    m = CHAPTER_RE.match(folder_name)
    return m.group(2).strip() if m else folder_name.strip()


def get_chapters(vol_dir: Path) -> list[Path]:
    if not vol_dir.is_dir():
        sys.exit(f"错误：未找到知识卷目录 {vol_dir}")
    dirs = [
        p
        for p in vol_dir.iterdir()
        if p.is_dir() and not p.name.startswith(".") and p.name != "assets"
    ]
    return sorted(dirs, key=lambda p: natural_key(p.name))


def count_chapter_stats(ch_dir: Path) -> tuple[int, int, int]:
    pub, draft = 0, 0
    for md in ch_dir.glob("*.md"):
        if md.name == "index.md":
            continue
        txt = md.read_text(encoding="utf-8")
        if re.search(r"^draft:\s*true\b", txt, re.M):
            draft += 1
        else:
            pub += 1
    assets_dir = ch_dir / "assets"
    assets = 0
    if assets_dir.is_dir():
        assets = sum(
            1 for f in assets_dir.iterdir() if f.is_file() and not f.name.startswith(".")
        )
    return pub, draft, assets


def apply_renames_and_update_refs(vol_name: str, rename_pairs: list[tuple[str, str]]) -> None:
    """Two-phase directory rename + global path reference update."""
    active = [(old, new) for old, new in rename_pairs if old != new]
    if not active:
        return

    vol_dir = ROOT_DIR / vol_name
    temp_map: list[tuple[Path, Path, str, str]] = []
    token = uuid.uuid4().hex[:8]

    # Phase 1: move to temporary names to avoid collisions (e.g. 03->04, 04->05)
    for idx, (old_name, new_name) in enumerate(active):
        src = vol_dir / old_name
        tmp = vol_dir / f".__tmp_ch_{token}_{idx}__"
        dst = vol_dir / new_name
        src.rename(tmp)
        temp_map.append((tmp, dst, old_name, new_name))

    # Phase 2: move to final names and ensure assets/.gitkeep
    for tmp, dst, _, _ in temp_map:
        tmp.rename(dst)
        assets_dir = dst / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)
        gitkeep = assets_dir / ".gitkeep"
        if not gitkeep.exists():
            gitkeep.touch()

    # Phase 3: update explicit path references across markdown files (slides, templates, notes)
    replacements: list[tuple[str, str]] = []
    for _, _, old_name, new_name in temp_map:
        old_rel = f"{vol_name}/{old_name}"
        new_rel = f"{vol_name}/{new_name}"
        replacements.append((old_rel, new_rel))
        old_enc = f"{vol_name}/{urllib.parse.quote(old_name)}"
        new_enc = f"{vol_name}/{urllib.parse.quote(new_name)}"
        if old_enc != old_rel:
            replacements.append((old_enc, new_enc))

    for md_file in ROOT_DIR.rglob("*.md"):
        rel_parts = md_file.relative_to(ROOT_DIR).parts
        if any(part.startswith(".") for part in rel_parts):
            continue
        txt = md_file.read_text(encoding="utf-8")
        updated = txt
        for old_str, new_str in replacements:
            updated = updated.replace(old_str, new_str)
        if updated != txt:
            md_file.write_text(updated, encoding="utf-8")
            print(f"  [同步引用] {md_file.relative_to(ROOT_DIR)}")


def cmd_list(args: argparse.Namespace) -> None:
    vols = [args.volume] if args.volume else [v for v in DEFAULT_VOLUMES if (ROOT_DIR / v).is_dir()]
    for vol in vols:
        vol_dir = ROOT_DIR / vol
        chapters = get_chapters(vol_dir)
        print(f"\n=== {vol}/ （共 {len(chapters)} 章） ===")
        for idx, ch in enumerate(chapters, 1):
            pub, draft, assets = count_chapter_stats(ch)
            print(f"  [{idx:02d}] {ch.name:<34} | 已发布: {pub:2d}  草稿: {draft:2d}  配图: {assets:2d}")


def cmd_renumber(args: argparse.Namespace) -> None:
    vol_dir = ROOT_DIR / args.volume
    chapters = get_chapters(vol_dir)
    pairs: list[tuple[str, str]] = []
    for idx, ch in enumerate(chapters, 1):
        clean_title = strip_prefix(ch.name)
        target_name = f"{idx:02d}-{clean_title}"
        pairs.append((ch.name, target_name))
        assets_gk = ch / "assets" / ".gitkeep"
        assets_gk.parent.mkdir(parents=True, exist_ok=True)
        if not assets_gk.exists():
            assets_gk.touch()

    apply_renames_and_update_refs(args.volume, pairs)
    print(f"已完成 {args.volume}/ 章节连续编号规整（共 {len(chapters)} 章）。")


def cmd_add(args: argparse.Namespace) -> None:
    vol_dir = ROOT_DIR / args.volume
    chapters = get_chapters(vol_dir)
    pos = max(1, min(args.pos, len(chapters) + 1))
    clean_title = strip_prefix(args.title)

    ordered_titles = [strip_prefix(c.name) for c in chapters]
    ordered_titles.insert(pos - 1, clean_title)

    # First shift existing chapters to their new indices
    pairs: list[tuple[str, str]] = []
    for old_idx, ch in enumerate(chapters):
        new_idx = old_idx + 1 if (old_idx + 1) < pos else old_idx + 2
        pairs.append((ch.name, f"{new_idx:02d}-{strip_prefix(ch.name)}"))

    apply_renames_and_update_refs(args.volume, pairs)

    # Create the newly inserted chapter folder
    new_folder_name = f"{pos:02d}-{clean_title}"
    new_dir = vol_dir / new_folder_name / "assets"
    new_dir.mkdir(parents=True, exist_ok=True)
    (new_dir / ".gitkeep").touch()
    print(f"已在 {args.volume}/ 第 {pos:02d} 章位置新增：{new_folder_name}")


def cmd_move(args: argparse.Namespace) -> None:
    vol_dir = ROOT_DIR / args.volume
    chapters = get_chapters(vol_dir)
    n = len(chapters)
    if not (1 <= args.from_pos <= n and 1 <= args.to_pos <= n):
        sys.exit(f"错误：章节序号需在 1..{n} 之间")

    reordered = list(chapters)
    moved = reordered.pop(args.from_pos - 1)
    reordered.insert(args.to_pos - 1, moved)

    pairs = [(ch.name, f"{idx:02d}-{strip_prefix(ch.name)}") for idx, ch in enumerate(reordered, 1)]
    apply_renames_and_update_refs(args.volume, pairs)
    print(f"已将《{strip_prefix(moved.name)}》从第 {args.from_pos:02d} 章移至第 {args.to_pos:02d} 章并完成重编号。")


def cmd_remove(args: argparse.Namespace) -> None:
    vol_dir = ROOT_DIR / args.volume
    chapters = get_chapters(vol_dir)
    n = len(chapters)
    if not (1 <= args.pos <= n):
        sys.exit(f"错误：章节序号需在 1..{n} 之间")

    target = chapters[args.pos - 1]
    pub, draft, assets = count_chapter_stats(target)
    if (pub + draft + assets) > 0 and not args.force:
        sys.exit(
            f"拒绝删除：{target.name} 非空（含 {pub + draft} 篇笔记、{assets} 张配图）。"
            f"请先迁移其中的笔记，或确认无用后添加 --force 参数。"
        )

    shutil.rmtree(target)
    remaining = [ch for i, ch in enumerate(chapters) if i != (args.pos - 1)]
    pairs = [(ch.name, f"{idx:02d}-{strip_prefix(ch.name)}") for idx, ch in enumerate(remaining, 1)]
    apply_renames_and_update_refs(args.volume, pairs)
    print(f"已删除 {target.name}，并将其余 {len(remaining)} 章重新连续编号。")


def main() -> None:
    parser = argparse.ArgumentParser(description="章节增删与自动重编号工具")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="查看章节列表与笔记统计")
    p_list.add_argument("volume", nargs="?", help="知识卷目录名（省略则列出全部）")
    p_list.set_defaults(func=cmd_list)

    p_add = sub.add_parser("add", help="在指定位置插入新章并顺延编号")
    p_add.add_argument("volume", help="知识卷目录名，如 deep-learning")
    p_add.add_argument("pos", type=int, help="插入的目标章序号（从 1 开始）")
    p_add.add_argument("title", help="新章节名称（无需带数字前缀）")
    p_add.set_defaults(func=cmd_add)

    p_move = sub.add_parser("move", help="移动章节顺序并自动重编号")
    p_move.add_argument("volume", help="知识卷目录名")
    p_move.add_argument("from_pos", type=int, help="原章序号（从 1 开始）")
    p_move.add_argument("to_pos", type=int, help="目标章序号（从 1 开始）")
    p_move.set_defaults(func=cmd_move)

    p_rm = sub.add_parser("remove", help="删除指定章节并补齐后续编号")
    p_rm.add_argument("volume", help="知识卷目录名")
    p_rm.add_argument("pos", type=int, help="要删除的章序号（从 1 开始）")
    p_rm.add_argument("--force", action="store_true", help="强制删除非空章节")
    p_rm.set_defaults(func=cmd_remove)

    p_renum = sub.add_parser("renumber", help="手动调整目录后重新规整为连续编号")
    p_renum.add_argument("volume", help="知识卷目录名")
    p_renum.set_defaults(func=cmd_renumber)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
