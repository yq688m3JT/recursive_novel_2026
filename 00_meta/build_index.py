"""重建 INDEX.md 并校验 ID 引用。用法：python 00_meta/build_index.py（在知识库根目录或任意目录运行均可）"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ID_RE = re.compile(
    r"(?<![A-Za-z0-9-])("
    r"LAW-\d{2}|GEN-(?:1T|[0-4])|W-\d{2}[a-z]?|CH-\d{2}|FAC-\d{2}|ARC-(?:[WR]\d|X)|"
    r"N-(?:[PAX]|R\d|\d)\.\d+|S-\d{2}|CON-\d{2}|FS-\d{2}|ISS-\d{2}|BG-\d{2}|TPL-\d{2}"
    r")(?!\d)"
)
# 前缀 -> 允许作为定义来源的文件（相对路径通配）
CANON = {
    "LAW": ["01_laws/*.md"],
    "GEN": ["02_world_tree/generations.md"],
    "W": ["02_world_tree/nodes/*.md"],
    "CH": ["03_characters/CH-*.md"],
    "FAC": ["03_characters/factions.md"],
    "ARC": ["04_arcs/**/*.md"],
    "N": ["04_arcs/**/*.md"],
    "S": ["05_narrative/info_permissions.md"],
    "CON": ["00_meta/canon_constraints.md"],
    "ISS": ["00_meta/open_issues.md"],
    "FS": ["05_narrative/foreshadowing.md"],
    "BG": ["05_narrative/timeline.md"],
    "TPL": ["05_narrative/chapter_templates.md"],
}
GROUP_TITLE = {
    "LAW": "宇宙法则", "GEN": "物理世代", "W": "世界节点", "CH": "角色", "FAC": "势力",
    "ARC": "剧情弧", "N": "剧情节点", "S": "信息条目", "CON": "铁律", "ISS": "待决项",
    "FS": "伏笔", "BG": "背景事件", "TPL": "行文模板",
}


def prefix(i):
    return i.split("-")[0]


def canon_files(p):
    out = set()
    for pat in CANON[p]:
        out.update(ROOT.glob(pat))
    return out


def parse_frontmatter(text):
    fm = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end > 0:
            for line in text[3:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    fm[k.strip()] = v.strip()
    return fm


def clean(s, n=48):
    s = re.sub(r"\s+", " ", s.replace("|", "/")).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def natural_key(i):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", i)]


def main():
    files = [f for f in ROOT.rglob("*.md") if f.name != "INDEX.md"]
    defs, refs = {}, {}
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        text = f.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        fid = fm.get("id", "")
        if ID_RE.fullmatch(fid) and f in canon_files(prefix(fid)):
            defs.setdefault(fid, (rel, clean(fm.get("title", "")), fm.get("layer", "")))
        for line in text.splitlines():
            for m in ID_RE.finditer(line):
                refs.setdefault(m.group(1), set()).add(rel)
            h = re.match(r"^#{1,6}\s+(\S+)\s*(.*)$", line)
            cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
            t = (cells[0], " / ".join(c for c in cells[1:3] if c)) if len(cells) >= 2 else None
            for cand, rest in ((h.group(1), h.group(2)) if h else (None, None),
                               t if t else (None, None)):
                if cand and ID_RE.fullmatch(cand) and f in canon_files(prefix(cand)):
                    lm = re.search(r"L≈?(\d+)", rest)
                    defs.setdefault(cand, (rel, clean(rest), lm.group(1) if lm else ""))
    undefined = sorted(set(refs) - set(defs), key=natural_key)
    unused = sorted(i for i in defs if refs.get(i, set()) <= {defs[i][0]})

    lines = ["# INDEX", "", "自动生成：`python 00_meta/build_index.py`。勿手改。", ""]
    lines += ["## 层号 → 世界", "", "| 层 | ID | 名称 | 文件 |", "|---|---|---|---|"]
    worlds = [(i, d) for i, d in defs.items() if prefix(i) == "W"]

    def layer_num(d):
        m = re.match(r"(\d+)", d[2] or "")
        return int(m.group(1)) if m else 10**6
    for i, d in sorted(worlds, key=lambda x: (layer_num(x[1]), natural_key(x[0]))):
        lines.append(f"| {d[2] or '—'} | {i} | {d[1]} | [{d[0]}]({d[0]}) |")
    lines.append("")
    for p, title in GROUP_TITLE.items():
        ids = sorted((i for i in defs if prefix(i) == p), key=natural_key)
        if not ids:
            continue
        lines += [f"## {p} {title}（{len(ids)}）", "", "| ID | 摘要 | 定义于 | 被引用文件数 |", "|---|---|---|---|"]
        for i in ids:
            rel, summ, _ = defs[i]
            lines.append(f"| {i} | {summ} | [{rel}]({rel}) | {len(refs.get(i, set()) - {rel})} |")
        lines.append("")
    (ROOT / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"defined={len(defs)} referenced={len(refs)} files={len(files)}")
    if undefined:
        print("UNDEFINED:")
        for i in undefined:
            print(f"  {i}: {sorted(refs[i])}")
    if unused:
        print("DEFINED BUT NOT REFERENCED ELSEWHERE:", ", ".join(unused))
    return 1 if undefined else 0


if __name__ == "__main__":
    sys.exit(main())
