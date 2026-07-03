#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Build Word deliverables for Book One from the markdown sources in
D:\\Clever  Baaron\\story-forge\\book1-revised\\src\\.

Outputs (all in book1-revised\\, the user-facing folder):
  * One .docx per chapter, named from the md file's numeric prefix and its
    first heading, e.g. "00 Prologue - The Testing.docx".
  * The compiled full draft "The Clever Baron - revised draft.docx"
    (title page + every chapter, each starting on a new page).

Incremental: a docx is regenerated only if missing or older than its source
md (the full draft: older than the newest md). Word is launched at most once
per run, converting every stale file in a single COM session.

Usage (one command, re-run any time as new chapters land):
    "D:\\ComfyUI (1)\\standalone-env\\python.exe" "D:\\Clever  Baaron\\story-forge\\scripts\\build_book1_docx.py"

Stdlib only. Source .md files are never modified.
"""

import glob
import html
import os
import re
import subprocess
import sys

BOOK_DIR = r"D:\Clever  Baaron\story-forge\book1-revised"
SOURCE_DIR = os.path.join(BOOK_DIR, "src")
OUTPUT_DOCX = os.path.join(BOOK_DIR, "The Clever Baron - revised draft.docx")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BUILD_DIR = os.path.join(SCRIPT_DIR, "build")
PS1_PATH = os.path.join(SCRIPT_DIR, "convert_html_to_docx.ps1")
MANIFEST_PATH = os.path.join(BUILD_DIR, "convert_manifest.txt")

TITLE = "THE CLEVER BARON"
SUBTITLE = "Book One of the McCracken Saga"
AUTHOR = "Ashley Rayne"

SCENE_BREAK_RE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,}|\* \* \*|⁂)\s*$")
HEADING_RE = re.compile(r"^(#{1,3})\s+(.*)$")

BASE_CSS = """
body { font-family: Georgia, 'Times New Roman', serif; font-size: 12pt;
       line-height: 150%; }
p { margin: 0; text-indent: 0.3in; }
p.noindent { text-indent: 0; }
p.scenebreak { text-indent: 0; text-align: center; margin: 12pt 0; }
h1 { font-size: 16pt; text-align: center; margin: 24pt 0 24pt 0;
     font-weight: bold; }
h2 { font-size: 14pt; margin: 18pt 0 12pt 0; }
h3 { font-size: 12pt; margin: 14pt 0 10pt 0; }
div.titlepage { text-align: center; page-break-after: always; }
div.titlepage p { text-indent: 0; }
p.booktitle { font-size: 24pt; font-weight: bold; margin-top: 3in; }
p.subtitle { font-size: 14pt; margin-top: 24pt; }
p.author { font-size: 14pt; margin-top: 48pt; }
"""
FULL_DRAFT_CSS = BASE_CSS + "h1 { page-break-before: always; }\n"


def inline_md(text):
    """HTML-escape, then convert inline markdown emphasis. No raw * or ** may leak."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = re.sub(r"\b__(.+?)__\b", r"<strong>\1</strong>", text)
    text = re.sub(r"\b_(.+?)_\b", r"<em>\1</em>", text)
    text = text.replace("**", "").replace("\\*", "*")
    return text


def md_to_blocks(path):
    """Convert one markdown file to a list of HTML block strings."""
    with open(path, "r", encoding="utf-8-sig") as f:
        lines = f.read().splitlines()

    blocks = []
    para = []
    first_para_after_break = True  # no indent on first paragraph after heading/break

    def flush_para():
        nonlocal para, first_para_after_break
        if para:
            cls = ' class="noindent"' if first_para_after_break else ""
            blocks.append("<p%s>%s</p>" % (cls, inline_md(" ".join(para))))
            para = []
            first_para_after_break = False

    for line in lines:
        stripped = line.strip()
        if not stripped:
            flush_para()
            continue
        if SCENE_BREAK_RE.match(stripped):
            flush_para()
            blocks.append('<p class="scenebreak">&#8258;</p>')  # centered ⁂
            first_para_after_break = True
            continue
        m = HEADING_RE.match(stripped)
        if m:
            flush_para()
            level = len(m.group(1))
            blocks.append("<h%d>%s</h%d>" % (level, inline_md(m.group(2).strip()), level))
            first_para_after_break = True
            continue
        para.append(stripped)
    flush_para()
    return blocks


def wrap_html(title, css, body_blocks):
    return (
        "<!DOCTYPE html>\n<html>\n<head>\n"
        '<meta charset="utf-8">\n'
        "<title>%s</title>\n<style>%s</style>\n</head>\n<body>\n%s\n</body>\n</html>\n"
        % (html.escape(title), css, "\n".join(body_blocks))
    )


def first_heading(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        for line in f:
            m = HEADING_RE.match(line.strip())
            if m:
                return m.group(2).strip()
    return None


def chapter_docx_name(md_path):
    """'01-chapter-01.md' with heading 'Chapter 1: The City of Kung Key'
    -> '01 Chapter 1 - The City of Kung Key.docx'"""
    base = os.path.basename(md_path)
    m = re.match(r"^(\d+)", base)
    prefix = m.group(1) if m else "xx"
    heading = first_heading(md_path) or os.path.splitext(base)[0]
    # strip inline emphasis markers from the heading, then sanitize for a filename
    name = re.sub(r"[*_#]", "", heading)
    name = name.replace(":", " -")
    name = re.sub(r'[<>"/\\|?]', "", name).strip()
    name = re.sub(r"\s+", " ", name)
    return "%s %s.docx" % (prefix, name)


def needs_build(target, source_mtime):
    return (not os.path.isfile(target)) or os.path.getmtime(target) < source_mtime


def main():
    md_files = sorted(glob.glob(os.path.join(SOURCE_DIR, "*.md")))
    if not md_files:
        sys.exit("ERROR: no .md files found in %s" % SOURCE_DIR)
    os.makedirs(BUILD_DIR, exist_ok=True)

    tasks = []      # (html_path, docx_path)
    built, skipped = [], []
    total_words = 0

    # --- per-chapter docx ---
    for md in md_files:
        with open(md, "r", encoding="utf-8-sig") as f:
            total_words += len(f.read().split())
        docx_path = os.path.join(BOOK_DIR, chapter_docx_name(md))
        if needs_build(docx_path, os.path.getmtime(md)):
            html_path = os.path.join(
                BUILD_DIR, os.path.splitext(os.path.basename(md))[0] + ".html")
            heading = first_heading(md) or TITLE
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(wrap_html(heading, BASE_CSS, md_to_blocks(md)))
            tasks.append((html_path, docx_path))
            built.append(os.path.basename(docx_path))
        else:
            skipped.append(os.path.basename(docx_path))

    # --- full draft ---
    # Stale if older than the newest md, OR if the set of chapter files has
    # changed since the last full-draft build (mtimes alone miss added or
    # removed chapters).
    stamp_path = os.path.join(BUILD_DIR, "full_draft_sources.txt")
    source_stamp = "\n".join(os.path.basename(md) for md in md_files)
    old_stamp = None
    if os.path.isfile(stamp_path):
        with open(stamp_path, "r", encoding="utf-8") as f:
            old_stamp = f.read()
    newest_md = max(os.path.getmtime(md) for md in md_files)
    if needs_build(OUTPUT_DOCX, newest_md) or old_stamp != source_stamp:
        body = ['<div class="titlepage">',
                '<p class="booktitle">%s</p>' % html.escape(TITLE),
                '<p class="subtitle">%s</p>' % html.escape(SUBTITLE),
                '<p class="author">%s</p>' % html.escape(AUTHOR),
                "</div>"]
        for md in md_files:
            body.extend(md_to_blocks(md))
        full_html = os.path.join(BUILD_DIR, "book1-revised-full.html")
        with open(full_html, "w", encoding="utf-8") as f:
            f.write(wrap_html(TITLE, FULL_DRAFT_CSS, body))
        tasks.append((full_html, OUTPUT_DOCX))
        built.append(os.path.basename(OUTPUT_DOCX))
        with open(stamp_path, "w", encoding="utf-8") as f:
            f.write(source_stamp)
    else:
        skipped.append(os.path.basename(OUTPUT_DOCX))

    print("Sources (%d md files in src\\):" % len(md_files))
    for p in md_files:
        print("  " + os.path.basename(p))
    print("Approx. word count (source md): %d" % total_words)
    print("Up to date (skipped): %d" % len(skipped))
    for n in skipped:
        print("  = " + n)
    print("To build: %d" % len(built))
    for n in built:
        print("  + " + n)

    # --- Word COM conversion (single Word session for all stale files) ---
    if tasks:
        with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
            for html_path, docx_path in tasks:
                f.write("%s|%s\n" % (html_path, docx_path))
        cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
               "-File", PS1_PATH, "-ManifestPath", MANIFEST_PATH]
        result = subprocess.run(cmd, capture_output=True, text=True)
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        if result.returncode != 0:
            sys.exit("ERROR: Word COM conversion failed (exit %d)" % result.returncode)

    # --- verify ---
    ok = True
    for md in md_files:
        docx_path = os.path.join(BOOK_DIR, chapter_docx_name(md))
        if os.path.isfile(docx_path):
            print("OK  %-55s %d bytes" % (os.path.basename(docx_path),
                                          os.path.getsize(docx_path)))
        else:
            print("MISSING: " + docx_path)
            ok = False
    if os.path.isfile(OUTPUT_DOCX):
        print("OK  %-55s %d bytes" % (os.path.basename(OUTPUT_DOCX),
                                      os.path.getsize(OUTPUT_DOCX)))
    else:
        print("MISSING: " + OUTPUT_DOCX)
        ok = False
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
