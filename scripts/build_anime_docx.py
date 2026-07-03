#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Build Word deliverables for the anime adaptation from the markdown sources in
D:\\Clever  Baaron\\story-forge\\anime\\src\\.

Outputs (into anime\\, the user-facing folder):
  * "Season 1 Episode Map.docx"  <- season1-episode-map.md   (Georgia 12pt, prose styling)
  * "Ep01 Script - Power Five.docx" <- ep01-script.md        (Courier New 12pt, screenplay styling)
  * Any additional anime\\src\\*.md picked up automatically:
    files whose name contains "script" get screenplay styling, others prose.

Conversion path: md -> HTML (written to scripts\\build\\) -> .docx via Word COM,
reusing scripts\\convert_html_to_docx.ps1 (interface: -HtmlPath <in> -DocxPath <out>,
one file per invocation, Windows PowerShell 5.1).

Incremental: a docx is rebuilt only if missing or older than its source md.
Stdlib only. Source .md files are never modified.

Usage:
    "D:\\ComfyUI (1)\\standalone-env\\python.exe" "D:\\Clever  Baaron\\story-forge\\scripts\\build_anime_docx.py"
"""

import glob
import html
import os
import re
import subprocess
import sys

ANIME_DIR = r"D:\Clever  Baaron\story-forge\anime"
SOURCE_DIR = os.path.join(ANIME_DIR, "src")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BUILD_DIR = os.path.join(SCRIPT_DIR, "build")
PS1_PATH = os.path.join(SCRIPT_DIR, "convert_html_to_docx.ps1")

# Explicit names for the two known deliverables; other md files fall back to
# an auto-generated name.
DOCX_NAMES = {
    "season1-episode-map.md": "Season 1 Episode Map.docx",
    "ep01-script.md": "Ep01 Script - Power Five.docx",
}

HEADING_RE = re.compile(r"^(#{1,3})\s+(.*)$")
HR_RE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
BULLET_RE = re.compile(r"^[-*]\s+(.*)$")
# Screenplay structure detection (used only for "script"-styled files)
SLUG_RE = re.compile(r"^(?:\d+\s+)?(?:INT|EXT|INT\./EXT)[\s./-]", re.IGNORECASE)
MARKER_RE = re.compile(r"^\[.*\]$")  # [ OP THEME ], [ EYECATCH ] etc.
CUE_RE = re.compile(r"^[0-9A-ZÀ-ÞŒ' .()\-]{2,40}$")  # ALL-CAPS character cue line

PROSE_CSS = """
body { font-family: Georgia, 'Times New Roman', serif; font-size: 12pt;
       line-height: 145%; }
p  { margin: 6pt 0; }
h1 { font-size: 18pt; text-align: center; margin: 24pt 0 18pt 0; }
h2 { font-size: 14pt; margin: 18pt 0 8pt 0; }
h3 { font-size: 12pt; margin: 14pt 0 6pt 0; }
ul { margin: 6pt 0 6pt 24pt; }
li { margin: 3pt 0; }
hr { margin: 18pt 0; }
"""

SCRIPT_CSS = """
body { font-family: 'Courier New', Courier, monospace; font-size: 12pt;
       line-height: 115%; }
p  { margin: 10pt 0; }
p.slug   { font-weight: bold; text-transform: uppercase; margin-top: 18pt; }
p.dialog { margin-left: 1.2in; margin-right: 1.0in; }
p.marker { text-align: center; font-weight: bold; margin: 14pt 0; }
h1 { font-size: 16pt; text-align: center; text-transform: uppercase;
     margin: 24pt 0 12pt 0; }
h2 { font-size: 13pt; text-align: center; text-transform: uppercase;
     margin: 18pt 0 12pt 0; }
h3 { font-size: 12pt; margin: 14pt 0 8pt 0; }
hr { margin: 18pt 0; }
"""


def inline_md(text):
    """HTML-escape, then convert inline markdown emphasis."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    return text


def read_lines(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        return f.read().splitlines()


def md_to_prose_blocks(path):
    """Episode-map rendering: paragraphs, headings, bullet lists, hr."""
    blocks, para, bullets = [], [], []

    def flush_para():
        if para:
            blocks.append("<p>%s</p>" % inline_md(" ".join(para)))
            del para[:]

    def flush_bullets():
        if bullets:
            blocks.append("<ul>%s</ul>" %
                          "".join("<li>%s</li>" % inline_md(b) for b in bullets))
            del bullets[:]

    for line in read_lines(path):
        stripped = line.strip()
        if not stripped:
            flush_para(); flush_bullets()
            continue
        if HR_RE.match(stripped):
            flush_para(); flush_bullets()
            blocks.append("<hr>")
            continue
        m = HEADING_RE.match(stripped)
        if m:
            flush_para(); flush_bullets()
            level = len(m.group(1))
            blocks.append("<h%d>%s</h%d>" % (level, inline_md(m.group(2)), level))
            continue
        m = BULLET_RE.match(stripped)
        if m:
            flush_para()
            bullets.append(m.group(1))
            continue
        flush_bullets()
        para.append(stripped)
    flush_para(); flush_bullets()
    return blocks


def classify_script_block(lines):
    """Return the CSS class for a screenplay block."""
    first = lines[0]
    if SLUG_RE.match(first):
        return "slug"
    if MARKER_RE.match(first):
        return "marker"
    # Dialogue: an ALL-CAPS cue line followed by at least one more line.
    if len(lines) > 1 and CUE_RE.match(first) and first == first.upper() \
            and any(c.isalpha() for c in first):
        return "dialog"
    return ""


def md_to_script_blocks(path):
    """Teleplay rendering: blank-line-separated blocks, line breaks preserved."""
    blocks, cur = [], []

    def flush():
        if not cur:
            return
        cls = classify_script_block(cur)
        attr = ' class="%s"' % cls if cls else ""
        body = "<br>".join(inline_md(l) for l in cur)
        blocks.append("<p%s>%s</p>" % (attr, body))
        del cur[:]

    for line in read_lines(path):
        stripped = line.rstrip()
        bare = stripped.strip()
        if not bare:
            flush()
            continue
        if HR_RE.match(bare):
            flush()
            blocks.append("<hr>")
            continue
        m = HEADING_RE.match(bare)
        if m:
            flush()
            level = len(m.group(1))
            blocks.append("<h%d>%s</h%d>" % (level, inline_md(m.group(2)), level))
            continue
        cur.append(bare)
    flush()
    return blocks


def wrap_html(title, css, body_blocks):
    return (
        "<!DOCTYPE html>\n<html>\n<head>\n"
        '<meta charset="utf-8">\n'
        "<title>%s</title>\n<style>%s</style>\n</head>\n<body>\n%s\n</body>\n</html>\n"
        % (html.escape(title), css, "\n".join(body_blocks))
    )


def first_heading(path):
    for line in read_lines(path):
        m = HEADING_RE.match(line.strip())
        if m:
            return m.group(2).strip()
    return None


def docx_name_for(md_path):
    base = os.path.basename(md_path)
    if base in DOCX_NAMES:
        return DOCX_NAMES[base]
    name = first_heading(md_path) or os.path.splitext(base)[0]
    name = re.sub(r"[*_#]", "", name).replace(":", " -")
    name = re.sub(r'[<>"/\\|?]', "", name).strip()
    return re.sub(r"\s+", " ", name) + ".docx"


def convert(html_path, docx_path):
    cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
           "-File", PS1_PATH, "-HtmlPath", html_path, "-DocxPath", docx_path]
    result = subprocess.run(cmd, capture_output=True, text=True)
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    return result.returncode == 0


def main():
    md_files = sorted(glob.glob(os.path.join(SOURCE_DIR, "*.md")))
    if not md_files:
        sys.exit("ERROR: no .md files found in %s" % SOURCE_DIR)
    if not os.path.isfile(PS1_PATH):
        sys.exit("ERROR: converter helper not found: %s" % PS1_PATH)
    os.makedirs(BUILD_DIR, exist_ok=True)

    failures = 0
    for md in md_files:
        docx_path = os.path.join(ANIME_DIR, docx_name_for(md))
        if os.path.isfile(docx_path) and \
                os.path.getmtime(docx_path) >= os.path.getmtime(md):
            print("up to date: %s" % os.path.basename(docx_path))
            continue

        is_script = "script" in os.path.basename(md).lower()
        css = SCRIPT_CSS if is_script else PROSE_CSS
        blocks = md_to_script_blocks(md) if is_script else md_to_prose_blocks(md)
        title = first_heading(md) or os.path.basename(md)

        html_path = os.path.join(
            BUILD_DIR, "anime-" + os.path.splitext(os.path.basename(md))[0] + ".html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(wrap_html(title, css, blocks))
        print("converting: %s -> %s" % (os.path.basename(md),
                                        os.path.basename(docx_path)))
        if not convert(html_path, docx_path):
            failures += 1

    # verify
    print("-" * 60)
    ok = True
    for md in md_files:
        docx_path = os.path.join(ANIME_DIR, docx_name_for(md))
        if os.path.isfile(docx_path):
            print("OK  %-40s %d bytes" % (os.path.basename(docx_path),
                                          os.path.getsize(docx_path)))
        else:
            print("MISSING: %s" % docx_path)
            ok = False
    if failures or not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
