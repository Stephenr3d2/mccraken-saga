#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generalized Word builder for any McCracken Saga book.

Builds, from a book's markdown sources in <book-dir>\\src\\:
  * one .docx per chapter (named from the md file's numeric prefix + first heading)
  * a compiled full-draft .docx (title page + every chapter on a new page)

This is a parameterized generalization of build_book1_docx.py. Book 1 can keep
using its own script; Books 2 and 3 (and any future book) use this one via args.
Incremental, single Word COM session, stdlib only, sources never modified.

Examples:
  # Book 2
  "D:\\ComfyUI (1)\\standalone-env\\python.exe" build_book_docx.py \
      --book-dir "D:\\Clever  Baaron\\story-forge\\book2" \
      --title "THE SHADOW OF THE FLOATING ISLES" \
      --subtitle "Book Two of the McCracken Saga" \
      --output "The Shadow of the Floating Isles - draft.docx"
  # Book 3
  "D:\\ComfyUI (1)\\standalone-env\\python.exe" build_book_docx.py \
      --book-dir "D:\\Clever  Baaron\\story-forge\\book3" \
      --title "THE BLADE AND THE CROWN" \
      --subtitle "Book Three of the McCracken Saga" \
      --output "The Blade and the Crown - draft.docx"
"""

import argparse
import glob
import html
import os
import re
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PS1_PATH = os.path.join(SCRIPT_DIR, "convert_html_to_docx.ps1")

AUTHOR_DEFAULT = "Ashley Rayne"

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
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = re.sub(r"\b__(.+?)__\b", r"<strong>\1</strong>", text)
    text = re.sub(r"\b_(.+?)_\b", r"<em>\1</em>", text)
    text = text.replace("**", "").replace("\\*", "*")
    return text


def md_to_blocks(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    blocks = []
    para = []
    first_para_after_break = True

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
            blocks.append('<p class="scenebreak">&#8258;</p>')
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
    base = os.path.basename(md_path)
    m = re.match(r"^(\d+)", base)
    prefix = m.group(1) if m else "xx"
    heading = first_heading(md_path) or os.path.splitext(base)[0]
    name = re.sub(r"[*_#]", "", heading)
    name = name.replace(":", " -")
    name = re.sub(r'[<>"/\\|?]', "", name).strip()
    name = re.sub(r"\s+", " ", name)
    return "%s %s.docx" % (prefix, name)


def needs_build(target, source_mtime):
    return (not os.path.isfile(target)) or os.path.getmtime(target) < source_mtime


def main():
    ap = argparse.ArgumentParser(description="Build Word deliverables for a McCracken Saga book.")
    ap.add_argument("--book-dir", required=True,
                    help=r"Book root (contains src\\); deliverables written here.")
    ap.add_argument("--title", required=True, help="Book title for the title page.")
    ap.add_argument("--subtitle", default="", help="Subtitle for the title page.")
    ap.add_argument("--author", default=AUTHOR_DEFAULT, help="Author byline.")
    ap.add_argument("--output", default="",
                    help="Compiled draft filename (default: '<Title> - draft.docx').")
    args = ap.parse_args()

    book_dir = os.path.abspath(args.book_dir)
    source_dir = os.path.join(book_dir, "src")
    if not os.path.isdir(source_dir):
        sys.exit("ERROR: no src\\ folder in %s" % book_dir)
    output_name = args.output or ("%s - draft.docx" % args.title.title())
    output_docx = os.path.join(book_dir, output_name)

    # per-book build sandbox so HTML/stamp/manifest never collide across books
    book_slug = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(book_dir)) or "book"
    build_dir = os.path.join(SCRIPT_DIR, "build", book_slug)
    os.makedirs(build_dir, exist_ok=True)
    manifest_path = os.path.join(build_dir, "convert_manifest.txt")

    md_files = sorted(glob.glob(os.path.join(source_dir, "*.md")))
    if not md_files:
        sys.exit("ERROR: no .md files found in %s" % source_dir)

    tasks = []
    built, skipped = [], []
    total_words = 0

    for md in md_files:
        with open(md, "r", encoding="utf-8-sig") as f:
            total_words += len(f.read().split())
        docx_path = os.path.join(book_dir, chapter_docx_name(md))
        if needs_build(docx_path, os.path.getmtime(md)):
            html_path = os.path.join(
                build_dir, os.path.splitext(os.path.basename(md))[0] + ".html")
            heading = first_heading(md) or args.title
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(wrap_html(heading, BASE_CSS, md_to_blocks(md)))
            tasks.append((html_path, docx_path))
            built.append(os.path.basename(docx_path))
        else:
            skipped.append(os.path.basename(docx_path))

    stamp_path = os.path.join(build_dir, "full_draft_sources.txt")
    source_stamp = "\n".join(os.path.basename(md) for md in md_files)
    old_stamp = None
    if os.path.isfile(stamp_path):
        with open(stamp_path, "r", encoding="utf-8") as f:
            old_stamp = f.read()
    newest_md = max(os.path.getmtime(md) for md in md_files)
    if needs_build(output_docx, newest_md) or old_stamp != source_stamp:
        body = ['<div class="titlepage">',
                '<p class="booktitle">%s</p>' % html.escape(args.title)]
        if args.subtitle:
            body.append('<p class="subtitle">%s</p>' % html.escape(args.subtitle))
        body.append('<p class="author">%s</p>' % html.escape(args.author))
        body.append("</div>")
        for md in md_files:
            body.extend(md_to_blocks(md))
        full_html = os.path.join(build_dir, "_full.html")
        with open(full_html, "w", encoding="utf-8") as f:
            f.write(wrap_html(args.title, FULL_DRAFT_CSS, body))
        tasks.append((full_html, output_docx))
        built.append(os.path.basename(output_docx))
        with open(stamp_path, "w", encoding="utf-8") as f:
            f.write(source_stamp)
    else:
        skipped.append(os.path.basename(output_docx))

    print("Book: %s" % args.title)
    print("Sources (%d md files in %s):" % (len(md_files), source_dir))
    for p in md_files:
        print("  " + os.path.basename(p))
    print("Approx. word count (source md): %d" % total_words)
    print("Up to date (skipped): %d" % len(skipped))
    for n in skipped:
        print("  = " + n)
    print("To build: %d" % len(built))
    for n in built:
        print("  + " + n)

    if tasks:
        with open(manifest_path, "w", encoding="utf-8") as f:
            for html_path, docx_path in tasks:
                f.write("%s|%s\n" % (html_path, docx_path))
        cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
               "-File", PS1_PATH, "-ManifestPath", manifest_path]
        result = subprocess.run(cmd, capture_output=True, text=True)
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        if result.returncode != 0:
            sys.exit("ERROR: Word COM conversion failed (exit %d)" % result.returncode)

    ok = True
    for md in md_files:
        docx_path = os.path.join(book_dir, chapter_docx_name(md))
        if os.path.isfile(docx_path):
            print("OK  %-55s %d bytes" % (os.path.basename(docx_path),
                                          os.path.getsize(docx_path)))
        else:
            print("MISSING: " + docx_path)
            ok = False
    if os.path.isfile(output_docx):
        print("OK  %-55s %d bytes" % (os.path.basename(output_docx),
                                      os.path.getsize(output_docx)))
    else:
        print("MISSING: " + output_docx)
        ok = False
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
