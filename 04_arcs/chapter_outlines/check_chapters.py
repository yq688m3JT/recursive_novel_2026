"""章纲字数与格式检查。用法: python check_chapters.py <file.md> [...]

每章以 '## 第' 开头的标题行起，到下一个 '## ' 或文件尾为止。
- 衔接、情节、章末悬念（即“心理与博弈”栏以外的部分）：非空白字符 ≤ 500。
- 视角含“指针”的章必须有“心理与博弈”栏，栏内非空白字符 ≤ 600，且含“起点”“推演”“落点”。
"""
import re
import sys

PLOT_LIMIT = 500
PSY_LIMIT = 600
PSY = "**心理与博弈**"
REQUIRED = ["**衔接**", "**情节**", "**章末悬念**"]
PSY_KEYS = ["起点", "推演", "落点"]


def split_psy(body):
    """返回 (心理栏文本, 其余文本)。心理栏从标记起，到下一个 **xx** 栏标记为止。"""
    i = body.find(PSY)
    if i < 0:
        return "", body
    rest = body[i + len(PSY):]
    m = re.search(r"\n\*\*[^*\n]+\*\*", rest)
    j = m.start() if m else len(rest)
    return rest[:j], body[:i] + rest[j:]


def check(path):
    text = open(path, encoding="utf-8").read()
    chunks = re.split(r"\n(?=## )", text)
    bad = n = 0
    for c in chunks:
        if not c.startswith("## 第"):
            continue
        n += 1
        head, _, body = c.partition("\n")
        meta = re.search(r"〔(.*?)〕", body)
        pointer = bool(meta and re.search(r"视角：[^｜]*指针", meta.group(1)))
        psy, plot = split_psy(body)
        pc = len(re.sub(r"\s", "", plot))
        sc = len(re.sub(r"\s", "", psy))
        flag = []
        if pc > PLOT_LIMIT:
            flag.append(f"情节超字数 {pc}")
        miss = [r for r in REQUIRED if r not in body]
        if miss:
            flag.append("缺 " + "、".join(miss))
        if pointer:
            if not psy:
                flag.append("缺心理与博弈栏")
            else:
                if sc > PSY_LIMIT:
                    flag.append(f"心理栏超字数 {sc}")
                km = [k for k in PSY_KEYS if k not in psy]
                if km:
                    flag.append("心理栏缺 " + "、".join(km))
        if flag:
            bad += 1
        status = "BAD" if flag else "OK "
        print(f"{status} 情节{pc:4d} 心理{sc:4d}  {head[3:]}  {'；'.join(flag)}")
    print(f"-- {path}: {n} 章, {bad} 章有问题")
    return bad


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    total = sum(check(p) for p in sys.argv[1:])
    sys.exit(1 if total else 0)
