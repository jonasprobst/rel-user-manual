#!/usr/bin/env python3
"""Build the PDFs, the SD card Quick Starts and the website from the Markdown files.

CI runs this. Writers don't need to. Needs pandoc and, for PDFs, XeLaTeX.

    python3 .github/scripts/build.py [--pdf] [--html] [--version v0.1.0]

With neither --pdf nor --html, builds both. Output goes to build/:
    build/pdf/<folder>-<document>.pdf
    build/card/<folder>-quick-start.md   device Quick Starts for the SD card, built with the PDFs
    build/site/...           one HTML page per Markdown file, index.html at the top

Each folder's README.md sets the manual's chapter order: the numbered list of
links under the "## User Manual" heading.
"""
import argparse
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FOLDERS = ["coughdetector", "dustmonitor", "devicetool"]
SITE_DIRS = FOLDERS  # plus the top-level README.md
SITE_URL = os.environ.get("SITE_URL", "https://jonasprobst.github.io/rel-user-manual/")
REPO_URL = os.environ.get("REPO_URL", "https://github.com/jonasprobst/rel-user-manual/")
# The picture on a User Manual's title page, from <folder>/images/.
COVER_IMAGES = {
    "coughdetector": "CoughDetector-3D.png",
    "dustmonitor": "DustMonitor-3D-back.png",
}
# Device folders whose Quick Start also goes on the SD card, as Markdown.
CARD_FOLDERS = ["coughdetector", "dustmonitor"]
LINK = re.compile(r'(!?)\[([^\]]*)\]\(([^)\s]+)((?:\s+"[^"]*")?)\)')
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.I)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def title_of(rel):
    m = re.search(r"^# (.+)$", read(rel), re.M)
    return m.group(1).strip() if m else rel


def manual_order(folder):
    """Return the chapter paths (repo-relative) listed under '## User Manual'."""
    text = read(f"{folder}/README.md")
    m = re.search(r"^## User Manual\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        sys.exit(f"{folder}/README.md: no '## User Manual' section")
    chapters = []
    for line in m.group(1).splitlines():
        item = re.match(r"\s*\d+\.\s+\[[^\]]*\]\(([^)]+)\)", line)
        if item:
            path = posixpath.normpath(posixpath.join(folder, item.group(1)))
            if not os.path.isfile(os.path.join(ROOT, path)):
                sys.exit(f"{folder}/README.md lists {path}, which does not exist")
            chapters.append(path)
    if not chapters:
        sys.exit(f"{folder}/README.md: the User Manual list is empty")
    return chapters


def documents():
    """Yield (pdf name, title, chapter list, numbered) for every document."""
    for folder in FOLDERS:
        name = title_of(f"{folder}/README.md")
        yield f"{folder}-quick-start", f"{name} Quick Start", [f"{folder}/quick-start.md"], False
        yield f"{folder}-manual", f"{name} User Manual", manual_order(folder), True
        if os.path.isfile(os.path.join(ROOT, folder, "data-reference.md")):
            yield (f"{folder}-data-reference", f"{name} Data & Log Reference",
                   [f"{folder}/data-reference.md"], False)


def anchor(rel):
    return "ch-" + re.sub(r"[^a-z0-9]+", "-", rel.lower().removesuffix(".md")).strip("-")


def html_path(rel):
    base = rel[:-len("README.md")] + "index.html" if rel.endswith("README.md") else rel[:-3] + ".html"
    return base


def site_only_in_repo(full):
    """True for a Markdown file or folder in the repo that the site doesn't publish."""
    if not hasattr(site_only_in_repo, "pages"):
        site_only_in_repo.pages = set(site_files())
    pages = site_only_in_repo.pages
    if full.endswith(".md"):
        return full not in pages
    folder = os.path.isdir(os.path.join(ROOT, full))
    return folder and posixpath.join(full, "README.md") not in pages


def repo_link(full, frag):
    """Link to a repo file or folder that the site doesn't publish, such as AGENTS.md."""
    kind = "tree" if os.path.isdir(os.path.join(ROOT, full)) else "blob"
    return f"{REPO_URL}{kind}/main/{full}{'#' + frag if frag else ''}"


def rewrite_for_pdf(rel, text, in_doc, heading_id=True):
    """Make links and images work once chapters from several folders are joined."""
    here = posixpath.dirname(rel)

    def fix(m):
        bang, label, target, title = m.groups()
        if SCHEME.match(target) or target.startswith("#"):
            return m.group(0)
        path, _, frag = target.partition("#")
        full = posixpath.normpath(posixpath.join(here, path)) if path else rel
        if bang:  # image: pandoc runs from the repo root
            return f"{bang}[{label}]({full}{title})"
        if full.endswith(".md") and full in in_doc:
            return f"[{label}](#{frag or anchor(full)})"
        if site_only_in_repo(full):
            return f"[{label}]({repo_link(full, frag)})"
        if full.endswith(".md"):
            full = html_path(full)
        return f"[{label}]({SITE_URL}{full}{'#' + frag if frag else ''})"

    text = LINK.sub(fix, text)
    if not heading_id:
        return text
    # Give each chapter's first heading a fixed id, so links to the file land there.
    return re.sub(r"^(# [^\n{]+?)[ \t]*$", rf"\1 {{#{anchor(rel)}}}", text, count=1, flags=re.M)


def rewrite_for_html(rel, text):
    here = posixpath.dirname(rel)

    def fix(m):
        bang, label, target, title = m.groups()
        if bang or SCHEME.match(target) or target.startswith("#"):
            return m.group(0)
        path, _, frag = target.partition("#")
        full = posixpath.normpath(posixpath.join(here, path)) if path else rel
        if site_only_in_repo(full):
            return f"[{label}]({repo_link(full, frag)}{title})"
        if path.endswith(".md"):
            path = html_path(path)
        elif path.endswith("/"):
            path += "index.html"
        return f"[{label}]({path}{'#' + frag if frag else ''}{title})"

    return LINK.sub(fix, text)


def pandoc(args, cwd=ROOT):
    result = subprocess.run(["pandoc", *args], cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(result.stderr)
    for line in result.stderr.splitlines():
        print("  pandoc:", line)


def cover_header(folder, tmp):
    """Write a LaTeX header that adds the folder's COVER_IMAGES picture under the title."""
    if folder not in COVER_IMAGES:
        return None
    picture = os.path.join(ROOT, folder, "images", COVER_IMAGES[folder])
    if not os.path.isfile(picture):
        sys.exit(f"title page picture {os.path.relpath(picture, ROOT)} does not exist")
    header = os.path.join(tmp, folder + "-cover.tex")
    with open(header, "w", encoding="utf-8") as f:
        # \maketitle prints \@title; add the picture to it once the title is set.
        f.write("\\usepackage{graphicx}\n\\makeatletter\n\\AtBeginDocument{\\g@addto@macro\\@title{"
                f"\\par\\vspace{{3em}}\\includegraphics[width=0.8\\textwidth]{{{picture}}}}}}}\n"
                "\\makeatother\n")
    return header


def build_pdfs(out, version):
    os.makedirs(out, exist_ok=True)
    font = os.environ.get("PDF_MAINFONT")
    with tempfile.TemporaryDirectory() as tmp:
        for name, title, chapters, numbered in documents():
            in_doc = set(chapters)
            parts = []
            for rel in chapters:
                parts.append(rewrite_for_pdf(rel, read(rel), in_doc))
            if not numbered:
                # The title block already shows the file's first heading.
                parts[0] = re.sub(r"\A\s*# [^\n]*\n+", "", parts[0])
            src = os.path.join(tmp, name + ".md")
            with open(src, "w", encoding="utf-8") as f:
                f.write("\n\n".join(parts))
            args = [src, "-o", os.path.join(out, name + ".pdf"), "--pdf-engine=xelatex",
                    "-M", f"title={title}", "-M", f"subtitle=Version {version}",
                    "-V", "geometry:margin=2.2cm", "-V", "colorlinks=true",
                    "--resource-path", ROOT]
            if font:
                args += ["-V", f"mainfont={font}"]
            if numbered:
                args += ["--toc", "--number-sections", "--top-level-division=chapter",
                         "-V", "documentclass=report", "--shift-heading-level-by=0"]
                cover = cover_header(name.removesuffix("-manual"), tmp)
                if cover:
                    args += ["--include-in-header", cover]
            print("pdf ", name)
            pandoc(args)


def build_card(out, version):
    """Write each device Quick Start as Markdown for the SD card, to read in a text
    editor: no pictures, links as numbered references to the website, wrapped tables."""
    os.makedirs(out, exist_ok=True)
    picture = re.compile(r"^!\[[^\]]*\]\([^)]*\)(?:\{[^}]*\})?[ \t]*\n+", re.M)
    with tempfile.TemporaryDirectory() as tmp:
        for folder in CARD_FOLDERS:
            rel = f"{folder}/quick-start.md"
            text = rewrite_for_pdf(rel, picture.sub("", read(rel)), {rel}, heading_id=False)
            text = re.sub(r"^(# .+\n)", rf"\1\nVersion {version}\n", text, count=1, flags=re.M)
            src = os.path.join(tmp, "card.md")
            with open(src, "w", encoding="utf-8") as f:
                f.write(text)
            print("card", rel)
            pandoc([src, "-f", "markdown-smart", "-o", os.path.join(out, f"{folder}-quick-start.md"),
                    "-t", "markdown-smart-header_attributes-pipe_tables-simple_tables-multiline_tables",
                    "--reference-links", "--columns=72", "--markdown-headings=setext"])


def site_files():
    yield "README.md"
    for d in SITE_DIRS:
        for base, _, files in os.walk(os.path.join(ROOT, d)):
            for f in sorted(files):
                if f.endswith(".md"):
                    yield os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, "/")


def build_site(out, version):
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    shutil.copy(os.path.join(ROOT, ".github", "scripts", "site.css"), os.path.join(out, "site.css"))
    open(os.path.join(out, ".nojekyll"), "w").close()
    for d in FOLDERS:
        images = os.path.join(ROOT, d, "images")
        if os.path.isdir(images):
            shutil.copytree(images, os.path.join(out, d, "images"),
                            ignore=shutil.ignore_patterns(".gitkeep"))
    with tempfile.TemporaryDirectory() as tmp:
        for rel in site_files():
            target = os.path.join(out, html_path(rel))
            os.makedirs(os.path.dirname(target), exist_ok=True)
            up = "../" * rel.count("/")
            nav = os.path.join(tmp, "nav.html")
            with open(nav, "w", encoding="utf-8") as f:
                f.write(f'<nav><a href="{up}index.html">Home</a> · Version {version}</nav>\n')
            src = os.path.join(tmp, "page.md")
            with open(src, "w", encoding="utf-8") as f:
                f.write(rewrite_for_html(rel, read(rel)))
            print("html", rel)
            pandoc([src, "-o", target, "--standalone", "--css", f"{up}site.css",
                    "-M", f"pagetitle={title_of(rel)}", "--include-before-body", nav])


def check_site(out):
    """Fail if a page links to a local file that the site doesn't have."""
    attr = re.compile(r'(?:href|src)="([^"#]+)(?:#[^"]*)?"')
    broken = []
    for base, _, files in os.walk(out):
        for f in files:
            if not f.endswith(".html"):
                continue
            page = os.path.join(base, f)
            with open(page, encoding="utf-8") as fh:
                for target in attr.findall(fh.read()):
                    if SCHEME.match(target) or target.startswith("//"):
                        continue
                    if not os.path.exists(os.path.normpath(os.path.join(base, target))):
                        broken.append(f"{os.path.relpath(page, out)} -> {target}")
    if broken:
        sys.exit("Broken links on the site:\n  " + "\n  ".join(broken))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--pdf", action="store_true")
    p.add_argument("--html", action="store_true")
    p.add_argument("--version", default="draft")
    p.add_argument("--out", default=os.path.join(ROOT, "build"))
    a = p.parse_args()
    both = not (a.pdf or a.html)
    if a.pdf or both:
        build_pdfs(os.path.join(a.out, "pdf"), a.version)
        build_card(os.path.join(a.out, "card"), a.version)
    if a.html or both:
        build_site(os.path.join(a.out, "site"), a.version)
        pdf_dir = os.path.join(a.out, "pdf")
        if os.path.isdir(pdf_dir):
            shutil.copytree(pdf_dir, os.path.join(a.out, "site", "pdf"))
        check_site(os.path.join(a.out, "site"))


if __name__ == "__main__":
    main()
