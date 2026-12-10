#!/usr/bin/env python3
"""Convert local reference PDFs in papers/ to clean, token-efficient Markdown in papers_md/
and generate papers_md/INDEX.md with BibTeX metadata, abstracts, and section line numbers.

Usage:
    python papers_md/convert_papers.py            # incremental (only new/updated PDFs)
    python papers_md/convert_papers.py --force    # reconvert all PDFs
"""
import argparse
import os
import re
import sys
import time
import pymupdf
import pymupdf4llm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_DIR = os.path.join(ROOT, "papers")
OUT_DIR = os.path.join(ROOT, "papers_md")
BIB_PATH = os.path.join(ROOT, "Bib_references.bib")
INDEX_PATH = os.path.join(OUT_DIR, "INDEX.md")

REF_HEADING_RE = re.compile(
    r"^\s*(?:#{1,4}\s*)?(?:\*{1,2}\s*)?(?:\d+\.?\s+)?(?:references|bibliography)\s*(?:\*{1,2})?\s*$",
    re.IGNORECASE,
)
APPENDIX_HEADING_RE = re.compile(
    r"^\s*(?:#{1,4}\s*)?(?:\*{1,2}\s*)?(?:[A-Z]\.?\s+)?(?:appendix|appendices|supplementary\s+material)\b",
    re.IGNORECASE,
)
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")


def parse_bib(bib_path):
    """Lightweight BibTeX parser for title, author, year, venue."""
    entries = {}
    if not os.path.exists(bib_path):
        return entries
    with open(bib_path, encoding="utf-8") as f:
        text = f.read()

    # Split entries starting with @type{key,
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)(?=\n@|\Z)", text, re.S):
        key = m.group(2).strip()
        body = m.group(3)
        fields = {}
        for fm in re.finditer(r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|\w+)", body, re.S):
            fname = fm.group(1).lower()
            fval = fm.group(2).strip()
            if fval.startswith("{") and fval.endswith("}"):
                fval = fval[1:-1]
            elif fval.startswith('"') and fval.endswith('"'):
                fval = fval[1:-1]
            fval = re.sub(r"\s+", " ", fval).replace("{", "").replace("}", "").strip()
            fields[fname] = fval
        venue = fields.get("journal") or fields.get("booktitle") or fields.get("howpublished") or ""
        entries[key] = {
            "title": fields.get("title", key),
            "author": fields.get("author", ""),
            "year": fields.get("year", ""),
            "venue": venue,
        }
    return entries


def strip_references(md_text):
    """Remove the References/Bibliography section while preserving any Appendix after it."""
    lines = md_text.splitlines()
    ref_idx = None
    # Search from the second half (or after line 40) to avoid TOC entries
    start_search = min(max(len(lines) // 4, 30), len(lines))
    for i in range(start_search, len(lines)):
        if REF_HEADING_RE.match(lines[i]):
            ref_idx = i
            break

    if ref_idx is None:
        return md_text, False, 0

    # Check if an Appendix starts after References
    app_idx = None
    for j in range(ref_idx + 1, len(lines)):
        if APPENDIX_HEADING_RE.match(lines[j]):
            app_idx = j
            break

    if app_idx is not None:
        omitted_lines = app_idx - ref_idx
        new_lines = (
            lines[:ref_idx]
            + ["", f"<!-- References section omitted ({omitted_lines} lines); see original PDF -->", ""]
            + lines[app_idx:]
        )
    else:
        omitted_lines = len(lines) - ref_idx
        new_lines = (
            lines[:ref_idx]
            + ["", f"<!-- References section omitted ({omitted_lines} lines); see original PDF -->"]
        )
    return "\n".join(new_lines), True, omitted_lines


def clean_markdown(md_text):
    """Clean excessive whitespace and redundant blank lines without altering technical content."""
    # Remove trailing spaces per line
    lines = [line.rstrip() for line in md_text.splitlines()]
    text = "\n".join(lines)
    # Collapse 3+ blank lines to 2
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def extract_abstract(md_text, max_chars=700):
    """Extract a concise abstract snippet from the markdown."""
    lines = md_text.splitlines()
    abs_start = None
    for i, line in enumerate(lines[:150]):
        if re.match(r"^\s*(?:#{1,4}\s*)?(?:\*{1,2}\s*)?abstract\b", line, re.IGNORECASE):
            abs_start = i
            break
    if abs_start is None:
        return ""
    buf = []
    # Check if abstract text is on the same line after "Abstract:" or "**Abstract**"
    first = re.sub(r"^\s*(?:#{1,4}\s*)?(?:\*{1,2}\s*)?abstract[\s:\.\-\—\*]*", "", lines[abs_start], flags=re.IGNORECASE).strip()
    if first:
        buf.append(first)
    for line in lines[abs_start + 1 : abs_start + 40]:
        if HEADING_RE.match(line) or re.match(r"^\s*(\*\*\s*)?(1\.?\s+introduction|keywords|index terms)\b", line, re.IGNORECASE):
            break
        if line.strip():
            buf.append(line.strip())
        elif buf and len(" ".join(buf)) > 250:
            break
    abstract = re.sub(r"\s+", " ", " ".join(buf)).strip()
    if len(abstract) > max_chars:
        abstract = abstract[: max_chars - 3].rsplit(" ", 1)[0] + "..."
    return abstract


def extract_headings(md_text):
    """Return list of (line_no, level, title) for headings in the markdown file."""
    headings = []
    for idx, line in enumerate(md_text.splitlines(), 1):
        m = HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            title = re.sub(r"\*+", "", m.group(2)).strip()
            if title and len(title) <= 140:
                headings.append((idx, level, title))
    return headings


def convert_one(pdf_path, out_path, bib_entry, force=False):
    citekey = os.path.splitext(os.path.basename(pdf_path))[0]
    with pymupdf.open(pdf_path) as doc:
        page_count = len(doc)

    if not force and os.path.exists(out_path) and os.path.getmtime(out_path) >= os.path.getmtime(pdf_path):
        with open(out_path, encoding="utf-8") as f:
            final_md = f.read()
        return {
            "citekey": citekey,
            "pages": page_count,
            "chars_raw": len(final_md),
            "chars_final": len(final_md),
            "lines": len(final_md.splitlines()),
            "stripped": "References section omitted" in final_md,
            "skipped": True,
            "md": final_md,
        }

    raw_md = pymupdf4llm.to_markdown(
        pdf_path,
        write_images=False,
        ignore_images=True,
        show_progress=False,
        use_ocr=False,
        header=False,
        footer=False,
    )
    chars_raw = len(raw_md)
    stripped_md, did_strip, _ = strip_references(raw_md)
    cleaned_md = clean_markdown(stripped_md)

    # Prepend compact YAML-like header for quick agent orientation
    title = bib_entry.get("title", citekey)
    year = bib_entry.get("year", "")
    venue = bib_entry.get("venue", "")
    author = bib_entry.get("author", "")
    header = (
        f"<!-- citekey: {citekey} | year: {year} | pages: {page_count} -->\n"
        f"<!-- title: {title} -->\n"
        f"<!-- authors: {author} -->\n"
        f"<!-- venue: {venue} -->\n\n"
    )
    final_md = header + cleaned_md
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(final_md)

    return {
        "citekey": citekey,
        "pages": page_count,
        "chars_raw": chars_raw,
        "chars_final": len(final_md),
        "lines": len(final_md.splitlines()),
        "stripped": did_strip,
        "skipped": False,
        "md": final_md,
    }


def write_index(records, bib):
    lines = [
        "# Reference Papers Index (`papers_md/`)",
        "",
        "Auto-generated from `papers/*.pdf` via `pymupdf4llm` (References stripped to save tokens; Appendices preserved).",
        "Workflow for agents: locate the relevant `citekey` and section line range below, then read only that line range in `papers_md/<citekey>.md`.",
        "",
        "## Overview Table",
        "",
        "| Citekey | Year | Pages | Lines | ~Tokens | Refs Stripped | File |",
        "|---|---:|---:|---:|---:|:---:|---|",
    ]
    total_pages = 0
    total_tokens = 0
    for r in records:
        ck = r["citekey"]
        meta = bib.get(ck, {})
        est_tok = r["chars_final"] // 4
        total_pages += r["pages"]
        total_tokens += est_tok
        lines.append(
            f"| `{ck}` | {meta.get('year', '')} | {r['pages']} | {r['lines']} | ~{est_tok:,} | "
            f"{'yes' if r['stripped'] else 'no'} | `papers_md/{ck}.md` |"
        )

    lines.extend([
        "",
        f"**Totals:** {len(records)} papers, {total_pages} pages, ~{total_tokens:,} estimated tokens (vs full PDFs with References).",
        "",
        "---",
        "",
        "## Paper Cards & Section Outlines",
        "",
    ])

    for r in records:
        ck = r["citekey"]
        meta = bib.get(ck, {})
        title = meta.get("title", ck)
        year = meta.get("year", "")
        venue = meta.get("venue", "")
        abstract = extract_abstract(r["md"])
        headings = extract_headings(r["md"])

        lines.append(f"### `{ck}` ({year}) — {title}")
        if venue:
            lines.append(f"- **Venue:** {venue}")
        lines.append(f"- **File:** `papers_md/{ck}.md` ({r['lines']} lines, {r['pages']} pages)")
        if abstract:
            lines.append(f"- **Abstract:** {abstract}")
        if headings:
            lines.append("- **Sections (line numbers):**")
            # Limit to top 35 headings so INDEX stays compact
            for line_no, lvl, htitle in headings[:35]:
                indent = "  " * min(lvl - 1, 2)
                lines.append(f"  {indent}- `L{line_no}`: {htitle}")
            if len(headings) > 35:
                lines.append(f"  - *(+{len(headings) - 35} more subheadings)*")
        lines.append("")

    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="Reconvert all PDFs even if up to date")
    args = ap.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)
    bib = parse_bib(BIB_PATH)
    pdfs = sorted(
        os.path.join(PDF_DIR, f)
        for f in os.listdir(PDF_DIR)
        if f.lower().endswith(".pdf")
    )
    if not pdfs:
        print("No PDF files found in papers/", file=sys.stderr)
        return 1

    t0 = time.time()
    records = []
    raw_total = 0
    final_total = 0
    for pdf_path in pdfs:
        ck = os.path.splitext(os.path.basename(pdf_path))[0]
        out_path = os.path.join(OUT_DIR, f"{ck}.md")
        rec = convert_one(pdf_path, out_path, bib.get(ck, {}), force=args.force)
        records.append(rec)
        raw_total += rec["chars_raw"]
        final_total += rec["chars_final"]
        status = "cached" if rec["skipped"] else ("refs-stripped" if rec["stripped"] else "full")
        print(f"  [{status:13s}] {ck:28s} ({rec['pages']:2d}p -> {rec['lines']:4d} lines, ~{rec['chars_final']//4:6,d} tok)")

    write_index(records, bib)
    dt = time.time() - t0
    saved_pct = (1 - final_total / raw_total) * 100 if raw_total else 0.0
    print(f"\nDone {len(records)} papers in {dt:.1f}s -> papers_md/INDEX.md")
    print(f"Chars: {raw_total:,} raw -> {final_total:,} final (saved {saved_pct:.1f}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
