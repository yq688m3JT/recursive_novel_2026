"""生成知识库索引，或使用 --check 进行只读校验。仅使用 Python 标准库。"""

import argparse
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "INDEX.md"
GROUPS = {
    "PHIL": "哲学", "CS": "计算机科学", "MATH": "数学与逻辑", "PHYS": "物理与信息",
    "LAW": "法则", "GEN": "物理世代", "W": "世界材料", "CH": "人物", "FAC": "组织",
}
THEORY = {"PHIL", "CS", "MATH", "PHYS"}
IDENTIFIER = re.compile(
    r"(?<![a-zA-Z0-9-])(?:PHIL|CS|MATH|PHYS|LAW|W|CH|FAC)-\d+[a-z]?(?![a-zA-Z0-9])"
    r"|(?<![a-zA-Z0-9-])GEN-\d+T?(?![a-zA-Z0-9])"
)
HISTORICAL = re.compile(r"(?<![A-Za-z0-9-])(?:(?:CON|ISS|FS|BG|TPL|S)-\d+|ARC-[A-Z]\d*|N-[A-Z0-9]+\.\d+)")
ANCHOR = re.compile(r'<a id="([^"]+)"></a>')
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
SINGLE_HEADING = re.compile(r"^#{1,6}\s+(\S+)\s+(.+)$")
TABLE_ID = re.compile(r'^<a id="([^"]+)"></a>(\S+)$')


@dataclass(frozen=True)
class Entry:
    id: str
    name: str
    path: Path
    aliases: str = ""

    @property
    def prefix(self):
        return self.id.split("-")[0]

    @property
    def target(self):
        return f"{self.path.as_posix()}#{self.id.lower()}"


def active_documents():
    for directory, subdirs, files in os.walk(ROOT):
        subdirs[:] = sorted(d for d in subdirs if d != "archive" and not d.startswith("."))
        for name in sorted(files):
            path = Path(directory, name)
            if path.suffix == ".md" and path != INDEX:
                yield path.relative_to(ROOT), path.read_text(encoding="utf-8")


def read_entries(path, content, errors):
    lines = content.splitlines()
    for number, line in enumerate(lines, 1):
        cells = [c.strip() for c in line.strip("|").split("|")] if line.startswith("|") else []
        table = TABLE_ID.fullmatch(cells[0]) if cells else None
        heading = SINGLE_HEADING.match(line)
        if table:
            anchor, key = table.groups()
            prefix = key.split("-")[0]
            required = 6 if prefix in THEORY else 3
            if len(cells) != required or not all(cells):
                errors.append(f"{path}:{number} 实体表缺列或有空字段")
                continue
            entry = Entry(key, cells[1], path, cells[2] if prefix in THEORY else "")
        elif heading and IDENTIFIER.fullmatch(heading[1]):
            key, title = heading.groups()
            prev = ANCHOR.fullmatch(lines[number - 2]) if number > 1 else None
            anchor = prev[1] if prev else ""
            entry = Entry(key, title, path)
        else:
            continue
        if not IDENTIFIER.fullmatch(entry.id) or anchor != entry.id.lower():
            errors.append(f"{path}:{number} 实体 ID 或锚点无效：{entry.id}")
        if entry.prefix in THEORY:
            if not re.fullmatch(r"[A-Z]+-\d{4}", entry.id) or path.parts[0] != "06_theory":
                errors.append(f"{path}:{number} 理论实体须在学科目录内使用四位 ID")
        yield entry


def validate_links(path, content, anchors, errors):
    for target in LINK.findall(content):
        link = urlsplit(target)
        if link.scheme or link.netloc:
            continue
        file = (ROOT / path.parent / unquote(link.path)).resolve() if link.path else ROOT / path
        if not file.is_relative_to(ROOT):
            errors.append(f"{path} 链接越出仓库：{target}")
            continue
        relative = file.relative_to(ROOT)
        if relative.parts[:1] == ("archive",) and path.as_posix() != "00_meta/migration.md":
            errors.append(f"{path} 写作入口直接引用归档：{target}")
        if file != INDEX and not file.is_file():
            errors.append(f"{path} 链接不存在：{target}")
        elif link.fragment and unquote(link.fragment) not in anchors.get(relative, set()):
            errors.append(f"{path} 锚点不存在：{target}")


def validate_canon(docs, errors):
    def contents(path):
        return docs.get(Path(path), "")

    rulings = contents("00_meta/canon_constraints.md")
    if len(re.findall(r"^第[一二三四五六七八九十]+，", rulings, re.M)) != 20:
        errors.append("最高作者裁定须保留二十项")
    quotes = [line for line in rulings.splitlines() if line.startswith("> ")]
    if len(quotes) != 5:
        errors.append("最高作者裁定须保留五段原话")
    else:
        for quote, target in zip(quotes, ["03_characters/CH-01_witch.md"] * 3 +
                                 ["01_laws/absolute_evil.md", "00_meta/style_guide.md"]):
            if quote not in contents(target).splitlines():
                errors.append(f"{target} 与最高裁定的作者引文不同步")

    required = {
        "01_laws/absolute_evil.md": ("归约", "恢复", "时域", "承诺"),
        "01_laws/asymmetry.md": ("规范形式", "序列", "认识域", "形式体系", "OPEN"),
        "03_characters/CH-08_unitary.md": ("融合后的主角", "继续融合", "残余盲点"),
        "01_laws/prophecy.md": ("沉默", "实际所指", "上游", "OPEN"),
        "05_narrative/workflow.md": ("角色目的", "误信", "读者", "绝对邪恶"),
    }
    for target, terms in required.items():
        for term in terms:
            if term not in contents(target):
                errors.append(f"{target} 缺少核心约束，请复核：{term}")
    writing_paths = set(required) | {
        "00_meta/canon_constraints.md", "03_characters/CH-01_witch.md", "03_characters/states.md",
        "01_laws/compiler.md", "00_meta/style_guide.md", "05_narrative/info_permissions.md",
        "00_meta/science_basis.md",
    }
    for entrypoint in ["README.md", "AGENTS.md"]:
        linked = set(LINK.findall(contents(entrypoint)))
        for missing in sorted(writing_paths - {"03_characters/CH-08_unitary.md"} - linked):
            errors.append(f"{entrypoint} 必读清单缺少 {missing}")
    if contents("05_narrative/workflow.md").count("- [ ]") < 18:
        errors.append("正文自检项目不全")


def validate_relations(docs, entries, errors):
    """只有定义前置构成先修图；等价、误比与叙事联系允许成环。"""
    path = Path("06_theory/relations.md")
    prerequisites = defaultdict(set)
    kinds = {
        "定义前置", "数学等价", "实现条件", "结构联系", "数学推导", "适用条件",
        "迭代构造", "小说公设", "思想联系", "跨学科联系", "角色误比", "叙事联系",
        "作品前置", "候选归约",
    }
    seen = set()
    for number, line in enumerate(docs.get(path, "").splitlines(), 1):
        if not line.startswith("| ["):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 4 or cells[1] not in kinds or not cells[3]:
            errors.append(f"{path}:{number} 关系缺类型、端点或适用条件")
            continue
        source, kind, target, _ = cells
        ends = []
        for cell in (source, target):
            keys = IDENTIFIER.findall(cell)
            links = LINK.findall(cell)
            if len(keys) != 1 or keys[0] not in entries or len(links) != 1:
                break
            entry = entries[keys[0]]
            file, _, anchor = links[0].partition("#")
            if (ROOT / path.parent / file).resolve() != ROOT / entry.path or anchor != entry.id.lower():
                break
            ends.append(entry.id)
        if len(ends) != 2:
            errors.append(f"{path}:{number} 关系端点未链接到对应实体")
            continue
        seen.add(kind)
        if kind == "定义前置":
            prerequisites[ends[1]].add(ends[0])
    for missing in sorted({"定义前置", "跨学科联系", "角色误比", "小说公设", "候选归约"} - seen):
        errors.append(f"{path} 缺少关系类型：{missing}")
    try:
        tuple(TopologicalSorter(prerequisites).static_order())
    except CycleError as exc:
        errors.append(f"{path} 定义前置关系成环：{exc.args[1]}")


def render(entries):
    lines = [
        "# 《指针魔女的预言魔法》索引", "",
        "由 `python 00_meta/build_index.py` 生成。条目链接直达定义。"
        "查旧弧、旧揭示节点或废弃铁律，从[迁移报告](00_meta/migration.md)进入历史索引。", "",
        "[作者裁定](00_meta/canon_constraints.md) · [绝对邪恶](01_laws/absolute_evil.md) · "
        "[正义与邪恶](01_laws/asymmetry.md) · [人物状态](03_characters/states.md) · "
        "[有类型的理论关系图](06_theory/relations.md) · [维护约定](00_meta/conventions.md)", "",
    ]
    for prefix, title in GROUPS.items():
        group = sorted((e for e in entries.values() if e.prefix == prefix), key=lambda e: e.id)
        lines.extend([f"## {title}（{len(group)}）", ""])
        if prefix in THEORY:
            lines.extend(["| ID | 概念 | English / 别名 |", "|---|---|---|"])
        else:
            lines.extend(["| ID | 名称 |", "|---|---|"])
        for entry in group:
            row = f"| {entry.id} | [{entry.name}]({entry.target}) |"
            if prefix in THEORY:
                row += f" {entry.aliases} |"
            lines.append(row)
        lines.append("")
    return "\n".join(lines)


def build(check):
    errors = []
    docs = dict(active_documents())
    entries, anchors, names = {}, {}, {}
    for path, content in docs.items():
        counts = Counter(ANCHOR.findall(content))
        anchors[path] = set(counts)
        for anchor, count in counts.items():
            if count > 1:
                errors.append(f"{path} 重复锚点 {anchor}")
        for entry in read_entries(path, content, errors):
            if entry.id in entries:
                errors.append(f"{path} 与 {entries[entry.id].path} 重复定义 {entry.id}")
            entries[entry.id] = entry
            if entry.prefix in THEORY:
                if entry.name in names:
                    errors.append(f"{path} 概念重名：{entry.name}")
                names[entry.name] = entry.id
    for path, content in docs.items():
        validate_links(path, content, anchors, errors)
        for key in sorted(set(IDENTIFIER.findall(content)) - entries.keys()):
            errors.append(f"{path} 引用未定义：{key}")
        if path.as_posix() != "00_meta/migration.md" and HISTORICAL.search(content):
            errors.append(f"{path} 正文入口引用了已退役的第一版编号")
    validate_canon(docs, errors)
    validate_relations(docs, entries, errors)
    output = render(entries)
    validate_links(Path("INDEX.md"), output, anchors, errors)
    existing = INDEX.read_text(encoding="utf-8") if INDEX.exists() else ""
    if check and output != existing:
        errors.append("INDEX.md 过期，请运行不带 --check 的生成命令")
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    if not check and output != existing:
        with NamedTemporaryFile("w", dir=ROOT, delete=False, encoding="utf-8", newline="\n") as tmp:
            tmp.write(output)
        Path(tmp.name).replace(INDEX)
    print(f"通过：{len(entries)} 个实体，{len(docs)} 份生效文档；引用、链接、索引及核心约束一致。")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只读检查，包括索引是否过期")
    sys.exit(build(parser.parse_args().check))
