#!/usr/bin/env python3
"""Pre-submission checks for paper.tex (FU HCM SRC 2026).

Usage (from the paper folder):
    python3 tools/check_paper.py            # check the last build
    python3 tools/check_paper.py --build    # run latexmk first, then check

Reads paper.tex (following \\input/\\include), Bib_references.bib and paper.pdf.
Exit code 0 if every check passes, 1 otherwise. Never modifies any file.
"""
import argparse
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = "paper.tex"
BIB = "Bib_references.bib"
PDF = "paper.pdf"
ABSTRACT_MAX_WORDS = 250
KEYWORDS_MIN, KEYWORDS_MAX = 3, 5
BODY_MAX_PAGES = 15  # body pages, excluding references and appendices

results = []  # (ok: bool | None, name, detail); None = info/warning only


def report(ok, name, detail=""):
    results.append((ok, name, detail))


def strip_comments(text):
    """Remove LaTeX comments (unescaped % to end of line)."""
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in text.split("\n"))


def load_tex(name, seen=None):
    """Return list of (file, line_no, raw_line), following \\input/\\include."""
    seen = seen or set()
    path = os.path.join(ROOT, name if name.endswith(".tex") else name + ".tex")
    if path in seen or not os.path.exists(path):
        return []
    seen.add(path)
    out = []
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            out.append((os.path.relpath(path, ROOT), i, line.rstrip("\n")))
            code = re.sub(r"(?<!\\)%.*", "", line)
            for m in re.finditer(r"\\(?:input|include)\{([^}]+)\}", code):
                out.extend(load_tex(m.group(1), seen))
    return out


def block(text, begin, end):
    m = re.search(re.escape(begin) + r"(.*?)" + re.escape(end), text, re.S)
    return m.group(1) if m else None


def braced_arg(text, cmd):
    """Content of the first {...} after \\cmd, honouring nested braces."""
    m = re.search(re.escape(cmd) + r"\s*\{", text)
    if not m:
        return None
    depth, i = 1, m.end()
    while i < len(text) and depth:
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    return text[m.end():i - 1]


def words(text):
    text = re.sub(r"\\[A-Za-z]+\*?", " ", text)  # drop command names, keep arguments
    text = re.sub(r"[{}]", " ", text)
    return [w for w in text.split() if re.search(r"\w", w)]


def forbidden_marks(text):
    """Symbols, footnotes and formulas not allowed in the title/abstract."""
    found = []
    checks = [
        (r"(?<!\\)\$", "math mode ($)"),
        (r"\\\(|\\\[", "math mode (\\( or \\[)"),
        (r"\\begin\{(equation|align|gather|math|displaymath|eqnarray)", "equation environment"),
        (r"\\(footnote|thanks|footnotemark)\b", "footnote"),
        (r"\\cite\w*\{", "citation"),
        (r"(?<!\\)[\^_]", "sub/superscript character"),
        (r"\\(texttrademark|textregistered|textcopyright|textdegree|times|pm|ldots|cdot)\b", "symbol command"),
    ]
    for pat, label in checks:
        if re.search(pat, text):
            found.append(label)
    for ch in sorted(set(text)):
        if ord(ch) > 127 and not ch.isalpha():
            found.append(f"non-ASCII symbol {ch!r}")
    other = sorted(set(re.findall(r"\\[A-Za-z]+", text)) -
                   {"\\textit", "\\emph", "\\textbf", "\\IEEEauthorrefmark"})
    return found, other


def pdf_pages_text():
    pdf = os.path.join(ROOT, PDF)
    if not os.path.exists(pdf):
        return None
    try:
        txt = subprocess.run(["pdftotext", "-layout", pdf, "-"],
                             capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    pages = txt.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", action="store_true", help="run latexmk before checking")
    args = ap.parse_args()
    os.chdir(ROOT)

    if args.build:
        r = subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", MAIN],
                           capture_output=True, text=True)
        report(None, "Build", f"latexmk exit code {r.returncode} (see paper.log)")

    lines = load_tex(MAIN)
    raw = "\n".join(l for _, _, l in lines)
    code = strip_comments(raw)

    # 1. Abstract length
    abstract = block(code, "\\begin{abstract}", "\\end{abstract}")
    if abstract is None:
        report(False, "Abstract", "no abstract environment found")
    else:
        n = len(words(abstract))
        report(n <= ABSTRACT_MAX_WORDS, "Abstract words", f"{n} / {ABSTRACT_MAX_WORDS}")

    # 2. Keywords
    kw = block(code, "\\begin{IEEEkeywords}", "\\end{IEEEkeywords}")
    if kw is None:
        report(False, "Keywords", "no IEEEkeywords environment found")
    else:
        items = [k.strip() for k in re.split(r"[,;]", " ".join(kw.split())) if k.strip()]
        report(KEYWORDS_MIN <= len(items) <= KEYWORDS_MAX, "Keywords",
               f"{len(items)} ({KEYWORDS_MIN}-{KEYWORDS_MAX}): " + "; ".join(items))

    # 3. Symbols / footnotes / formulas in title and abstract
    for label, part in (("Title", braced_arg(code, "\\title")), ("Abstract", abstract)):
        if part is None:
            continue
        found, other = forbidden_marks(part)
        report(not found, f"{label}: no symbols/footnotes/formulas",
               ", ".join(found) if found else "clean")
        if other:
            report(None, f"{label}: other LaTeX commands (check by hand)", " ".join(other))

    # 4. Body pages (up to the start of References)
    pages = pdf_pages_text()
    if pages is None:
        report(False, "Body pages", f"cannot read {PDF} (missing, or pdftotext not installed)")
    else:
        ref_page = None
        for i, p in enumerate(pages, 1):
            for line in p.splitlines():
                if re.sub(r"\s+", "", line).upper() == "REFERENCES":
                    ref_page = i
                    break
            if ref_page:
                break
        if ref_page is None:
            report(None, "Body pages",
                   f"References heading not found; PDF has {len(pages)} page(s) in total")
            report(len(pages) <= BODY_MAX_PAGES, "Total pages (no References yet)",
                   f"{len(pages)} / {BODY_MAX_PAGES}")
        else:
            report(ref_page <= BODY_MAX_PAGES, "Body pages (References starts on page)",
                   f"page {ref_page} / {BODY_MAX_PAGES}; PDF total {len(pages)}")

    # 5-6. Citations vs bibliography
    cited = set()
    for m in re.finditer(r"\\(?:no)?cite\w*\*?(?:\[[^\]]*\])*\{([^}]*)\}", code):
        cited.update(k.strip() for k in m.group(1).split(",") if k.strip())
    nocite_all = "*" in cited
    cited.discard("*")
    bib_keys = []
    bib_path = os.path.join(ROOT, BIB)
    if os.path.exists(bib_path):
        with open(bib_path, encoding="utf-8") as f:
            bib_keys = re.findall(r"^\s*@\w+\s*\{\s*([^,\s]+)\s*,", f.read(), re.M)
    missing = sorted(cited - set(bib_keys))
    unused = [] if nocite_all else [k for k in bib_keys if k not in cited]
    report(not missing, "Cited keys missing from .bib", ", ".join(missing) or "none")
    report(None if unused else True, "Bib entries never cited",
           f"{len(unused)} of {len(bib_keys)}: " + ", ".join(unused) if unused else "none")
    dup = sorted({k for k in bib_keys if bib_keys.count(k) > 1})
    if dup:
        report(False, "Duplicate .bib keys", ", ".join(dup))

    # 7. TODO left in the text (comments ignored)
    todos = [f"{f}:{n}" for f, n, l in lines
             if re.search(r"\bTODO\b", re.sub(r"(?<!\\)%.*", "", l))]
    report(not todos, "TODO remaining", f"{len(todos)}: " + " ".join(todos) if todos else "none")

    # 8. Placeholder e-mails
    ph = [f"{f}:{n}" for f, n, l in lines
          if re.search(r"\b(email|mentor|author|name)\d*\b[^\n]*@|example\.(com|org)|xxx@",
                       re.sub(r"(?<!\\)%.*", "", l), re.I)]
    report(not ph, "Placeholder e-mails", " ".join(ph) or "none")

    # 9. \nocite{*}
    report(not nocite_all, "\\nocite{*} absent", "present!" if nocite_all else "ok")

    # Output
    tag = {True: "PASS", False: "FAIL", None: "NOTE"}
    for ok, name, detail in results:
        print(f"[{tag[ok]}] {name}: {detail}")
    failed = sum(1 for ok, _, _ in results if ok is False)
    print(f"\n{failed} check(s) failed." if failed else "\nAll checks passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
