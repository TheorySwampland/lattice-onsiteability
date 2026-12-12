"""Check the review copy. Does not import Lean or invoke a prover."""

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / "article"
PDF = ROOT / "output" / "pdf"
NAMES = ("paper-en", "paper-zh", "significance-en", "significance-zh")
MANUAL = "The paper supplies the mathematical arguments. These tests check the files."


def require(condition, detail):
    if not condition:
        raise SystemExit(str(detail))


def read(path):
    return path.read_text(encoding="utf-8")


def command(*args):
    return subprocess.check_output(args, text=True, encoding="utf-8", cwd=ROOT)


def digest_check(manifest, folder):
    seen = set()
    for line in read(manifest).splitlines():
        recorded, item = line.split("  ", 1)
        path = (folder / item).resolve()
        require(path.is_relative_to(folder) and path.is_file(), item)
        require(item not in seen, "Repeated entry " + item)
        seen.add(item)
        require(sha256(path.read_bytes()).hexdigest() == recorded, "Checksum mismatch " + item)
    return len(seen)


def check_review_links():
    notes = list(ROOT.glob("*.md")) + list((ROOT / "review").glob("*.md"))
    notes.extend((ROOT / "lean" / "README.md", ROOT / "lean" / "PaperLib" / "README.md"))
    local_links = 0
    for path in notes:
        columns = 0
        for line in read(path).splitlines():
            if line.startswith("|"):
                columns = columns or line.count("|")
                require(columns == line.count("|"), f"{path.name}: table width")
            else:
                columns = 0
            for href in re.findall(r"\]\(([^)]+)\)", line):
                if href.startswith("https://"):
                    continue
                target = (path.parent / href.split("#", 1)[0]).resolve()
                require(not Path(href).is_absolute() and target.is_relative_to(ROOT) and target.exists(),
                        f"{path.name}: unresolved local link {href}")
                local_links += 1
    print(f"Review material: {len(notes)} Markdown files, {local_links} local links resolved.")


def check_snapshot():
    n = digest_check(ROOT / "evidence/source.sha256", ROOT)
    digest_check(ROOT / "lean/PaperLib/SHA256", ROOT / "lean")
    paths = [p for p in (ROOT / "lean").rglob("*.lean") if ".lake" not in p.parts]
    modules = {".".join(p.relative_to(ROOT / "lean").with_suffix("").parts): p for p in paths}
    dependencies = {}
    for m, path in modules.items():
        imports = re.findall(r"^(?:public )?import ([\w.]+)", read(path), re.MULTILINE)
        local = {k for k in imports if k.split(".")[0] in {"Onsiteability", "PaperLib"}}
        require(local <= modules.keys(), (m, local - modules.keys()))
        dependencies[m] = local
    visited = set()

    def walk(name):
        if name in visited:
            return
        visited.add(name)
        for dep in dependencies[name]:
            walk(dep)

    walk("Onsiteability")
    audits = {k for k in modules if k.startswith("Audit")}
    for audit in audits:
        walk(audit)
    require(visited == modules.keys(), ("Unaccounted source module", modules.keys() - visited))
    archive = read(ROOT / "evidence/lean/result.log")
    for declared in ("necessity", "fixed_scalar_sufficient", "scalar_lift"):
        require(f"'Onsiteability.{declared}' depends on axioms:" in archive, declared)
    require("necessity : Necessity" in archive, "Missing proof record for necessity")
    require("atlas96_iff_sufficiency : Atlas96 ↔ Sufficiency" in archive, "Check the recorded target")
    print(f"Frozen source and record checksums: {n}. Local import closure: {len(visited - audits)} modules, {len(audits)} audits.")
    logs = sorted((ROOT / "evidence" / "lean").glob("*.log"))
    require(len(logs) == len(audits), "Incomplete set of archived transcripts")
    raw = "\n".join(read(log) for log in logs)
    entries = re.findall(r"'([^'\n]+)' depends on axioms:\s*\[([^\]]*)\]", raw)
    require(entries and len(entries) == raw.count("depends on axioms:"), "Unparsed transcript entry")
    for name, axioms in entries:
        require(set(map(str.strip, axioms.split(","))) <= {"propext", "Classical.choice", "Quot.sound"}, name)
    print(f"Archived dependency reports: {len(entries)} entries for {len(set(name for name, _ in entries))} names. No prover invoked.")


def inline(s):
    return Counter(re.sub(r"\s+", "", formula)
                   for formula in re.findall(r"(?<!\\)\$([^$]*)\$", s))


def displays(s):
    groups = re.findall(r"\\begin\{(align\*?|equation\*?)\}([\s\S]+?)\\end\{\1\}", s)
    result = []
    for env, math in groups:
        math = re.sub(r"\\text\{[^{}]*\}", "TEXT", math)
        result.append((env, re.sub(r"\s+", "", math).rstrip(".,")))
    return result


def check_parallel_text():
    order = re.findall(r"\\chapterfile\{([^}]+)\}", read(TEX / "body.tex"))
    require(len(order) == len(set(order)), "Repeated component")
    expected = {f"{item}-{lang}.tex" for item in order + ["paper", "significance"] for lang in ["en", "zh"]}
    require(expected == {p.name for p in TEX.glob("*-??.tex")}, "Unaccounted language file")
    all_labels, all_refs, all_cites = [], [], []
    count = inline_count = 0
    for piece in order + ["paper", "significance"]:
        en, zh = [read(TEX / f"{piece}-{lang}.tex") for lang in ("en", "zh")]
        for s in (en, zh):
            stack = []
            for op, env in re.findall(r"\\(begin|end)\{([^}]+)\}", s):
                if op == "begin":
                    stack.append(env)
                else:
                    require(stack and stack.pop() == env, f"{piece}: unmatched {env}")
            require(not stack, f"{piece}: unclosed environment")
            require(s.count("$") % 2 == 0, f"{piece}: unmatched math delimiter")
        label = r"\\label\{([^{}]+)\}"
        refs = r"\\(?:eq)?ref\{([^{}]+)\}"
        cite = r"\\cite(?:\[[^\]]*\])?\{([^{}]+)\}"
        require(re.findall(label, en) == re.findall(label, zh), f"{piece}: labels")
        for pattern in (refs, cite, r"\\begin\{(lemma|theorem|definition|proof|remark)\}"):
            require(Counter(re.findall(pattern, en)) == Counter(re.findall(pattern, zh)), f"{piece}: {pattern}")
        all_labels.extend(re.findall(label, en))
        all_refs.extend(re.findall(refs, en))
        for group in re.findall(cite, en):
            all_cites.extend(group.split(","))
        require(displays(en) == displays(zh), f"{piece}: displayed mathematics differs")
        require(inline(en) == inline(zh), f"{piece}: inline mathematics differs")
        inline_count += sum(inline(en).values())
        count += len(displays(en))
    require(len(all_labels) == len(set(all_labels)), "Duplicate label")
    require(set(all_refs) <= set(all_labels), "Unknown reference")
    bibliography = re.findall(r"\\bibitem\{([^}]+)\}", read(TEX / "reference.tex"))
    require(set(bibliography) == set(all_cites) and len(set(bibliography)) == len(bibliography), "Check bibliography")
    print(f"Parallel text: {len(all_labels)} labels, {count} displays, {inline_count} inline formulas, {len(bibliography)} cited works.")
    return set(all_labels)


def check_chinese(name, text):
    source = read(TEX / (name + ".tex"))
    body = source.split(r"\begin{document}")[1]
    if name == "paper-zh":
        body += re.search(r"\\newcommand\{\\doctitle\}\{(.*)\}", source).group(1)
        order = re.findall(r"\\chapterfile\{([^}]+)\}", read(TEX / "body.tex"))
        body += "".join(read(TEX / (part + "-zh.tex")) for part in order)

    def characters(s):
        return Counter(re.findall(r"[\u3400-\u9fff]", s))

    expected = characters(body)
    missing = expected - characters(text)
    require(expected and not missing, (name, "Chinese character shortfall", missing))
    print(f"{name}: extracted text covers the source counts for {len(expected)} distinct Han characters.")


def check_pdf(name):
    pdf = PDF / (name + ".pdf")
    info = command("pdfinfo", pdf)
    url_report = command("pdfinfo", "-url", pdf)
    links = set(re.findall(r"Annotation\s+(\S+)", url_report))
    require(not re.search(r"^Author:[ \t]*\S", info, re.MULTILINE), name + " author")
    require(re.search(r"^Title:[ \t]*\S", info, re.MULTILINE), name + " title")
    require(all(u.startswith(("https://doi.org/", "https://arxiv.org/", "https://link.aps.org/",
                              "https://mathoverflow.net/")) for u in links), name + " unexpected URL")
    text = command("pdftotext", "-layout", pdf, "-")
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.MULTILINE).group(1))
    require(len([p for p in text.split("\f") if p.strip()]) == pages, name + " empty page")
    require("\ufffd" not in text and "??" not in text, name + " unreadable character or reference")
    require(not re.search(r"(?:file:/{2,}|/Users/|/home/|[a-z]:\\|@[\w.-]+\.[a-z]{2,})", text + info, re.I),
            name + " private contact or path")
    fonts = command("pdffonts", pdf).splitlines()[2:]
    require(fonts and all(line.split()[-5] == "yes" for line in fonts), name + " font embedding")
    for line in fonts:
        if line.split()[-3] != "yes":
            require(name.endswith("-zh") and "Fandol" in line and "CID" in line, (name, line))
    if name.endswith("-zh"):
        check_chinese(name, text)
    print(f"{name}: {pages} pages, {len(fonts)} embedded fonts, {len(links)} distinct external links.")
    return links


def check_logs(labels):
    cross = []
    for name in NAMES:
        base = TEX / ".aux"
        s = read(base / f"{name}.log")
        errors = re.findall(r"^.*(?:Overfull \\[hv]box|Underfull \\[hv]box|Missing character:|"
                            r"\bWarning:|LaTeX Error:|^!|undefined references|undefined citations|"
                            r"multiply defined|undefined on input line).*$", s, re.MULTILINE)
        require(not errors, (name, errors[:5]))
        require((base / f"{name}.pdf").read_bytes() == (PDF / f"{name}.pdf").read_bytes(), name + " PDF mismatch")
        if name.startswith("paper-"):
            values = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^{}]+)\}", read(base / f"{name}.aux"), re.MULTILINE)
            mapping = {key: number for key, number in values if key in labels}
            require(mapping.keys() == labels, f"{name} label count")
            cross.append(mapping)
    require(cross[0] == cross[1], "Different numbering")
    print("All four build logs clean. All label numbers agree.")


def main():
    parser = argparse.ArgumentParser(description=MANUAL)
    parser.add_argument("--logs", action="store_true", help="also compare local build logs and numbered references")
    parser.add_argument("--manifest", action="store_true", help="check the entire frozen copy before rebuilding")
    options = parser.parse_args()
    if options.manifest:
        print("Frozen file checksums:", digest_check(ROOT / "SHA256", ROOT))
    check_review_links()
    check_snapshot()
    labels = check_parallel_text()
    urls = [check_pdf(name) for name in NAMES]
    require(urls[0] == urls[1] and urls[2] == urls[3], "The two languages cite different links")
    if options.logs:
        check_logs(labels)
    for name in ("example", "cycle", "pump"):
        observed = command(sys.executable, "-B", ROOT / "script" / f"{name}.py")
        require(observed == read(ROOT / "evidence" / f"{name}.txt"), name + " changed")
    print("All three finite checks reproduced.")
    print(MANUAL)


if __name__ == "__main__":
    main()
