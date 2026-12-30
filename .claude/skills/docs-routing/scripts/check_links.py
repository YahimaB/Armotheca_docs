"""Report broken relative Markdown links, <img> sources and #section anchors.

Usage, from Armotheca_docs/:  python3 .claude/skills/docs-routing/scripts/check_links.py [root]

Checks every document and every skill in .claude/skills/. Prints "file:line: target (reason)"
for each broken link and exits 1 if there are any. Standard library only.

A template's links are written for the documents made from it, so they resolve from the folder
in its "<!-- File: path -->" comment. Where a link in a skill holds a placeholder such as <Name>,
only the folders before the first placeholder are checked.

On the rebuild branch most documents are not back yet (Development_Phases/Rebuild_Plan.md). A link
to a file that is missing here but exists on the branch named in WAITING_BRANCH is counted as
waiting, not as broken, and does not fail the check. So is a link to a section that is missing
here but stands in the same file on that branch: a document comes back without the parts that
need a later system.
"""
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

SKIP_DIRS = {".git", ".obsidian", ".idea", ".trash"}
SKILLS_DIR = Path(".claude/skills")
WAITING_BRANCH = "master"
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IMG = re.compile(r"<img\s[^>]*src=\"([^\"]+)\"")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.*?)(?:\s+#+)?\s*$")
HTML_ANCHOR = re.compile(r"<a\s[^>]*(?:id|name)=\"([^\"]+)\"")
CODE_SPAN = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)")
TEMPLATE_FILE = re.compile(r"<!-- File: (\S+) -->")
PLACEHOLDER = re.compile(r"<[^>]*>|…")


def iter_files(root):
    for path in sorted(root.rglob("*.md")):
        relative = path.relative_to(root)
        if SKIP_DIRS.intersection(relative.parts):
            continue
        if ".claude" in relative.parts and not relative.is_relative_to(SKILLS_DIR):
            continue
        yield path


def text_lines(path):
    """Yield (number, line) of a file outside fenced code blocks."""
    return body_lines(path.read_text(encoding="utf-8").splitlines())


def body_lines(lines):
    """Yield (number, line) outside fenced code blocks, including fences inside quotes."""
    fence = None
    for number, line in enumerate(lines, 1):
        marker = re.match(r"[\s>]*(`{3,}|~{3,})", line)
        if fence is None and marker:
            fence = marker.group(1)
        elif fence is not None:
            if marker and marker.group(1).startswith(fence):
                fence = None
        else:
            yield number, line


def slug(heading):
    """Turn heading text into its anchor, the way Git hosts do."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = re.sub(r"[^\w\- ]", "", text.strip().lower())
    return text.replace(" ", "-")


def anchors_in(lines):
    """Return every anchor of a document's lines; repeated headings get -1, -2, ..."""
    found, counts = set(), {}
    for line in lines:
        found.update(HTML_ANCHOR.findall(line))
        heading = HEADING.match(line)
        if heading:
            name = slug(heading.group(1))
            repeat = counts.get(name, 0)
            counts[name] = repeat + 1
            found.add(f"{name}-{repeat}" if repeat else name)
    return found


def anchors(path, cache):
    """Return every anchor of a document on disk."""
    if path not in cache:
        cache[path] = anchors_in(line for _, line in text_lines(path))
    return cache[path]


def anchors_on(branch, root, path, cache):
    """Return every anchor a document has on another branch; empty if it is not there."""
    key = (branch, path)
    if key not in cache:
        shown = subprocess.run(["git", "-C", str(root), "show", f"{branch}:{path.relative_to(root).as_posix()}"],
                               capture_output=True, text=True, check=False)
        cache[key] = anchors_in(line for _, line in body_lines(shown.stdout.splitlines())) if shown.returncode == 0 else set()
    return cache[key]


def files_on(branch, root):
    """Return the files and folders of another branch, as paths from the root; empty if it cannot be read."""
    listing = subprocess.run(["git", "-C", str(root), "ls-tree", "-r", "--name-only", "-z", branch],
                             capture_output=True, text=True, check=False)
    if listing.returncode != 0:
        return set()
    files = {name for name in listing.stdout.split("\0") if name}
    folders = {parent.as_posix() for name in files for parent in Path(name).parents}
    return files | folders


def link_base(path, root, in_skill):
    """Return the folder a file's links resolve from."""
    if in_skill:
        home = TEMPLATE_FILE.search(path.read_text(encoding="utf-8"))
        if home:
            return root / os.path.dirname(home.group(1))
    return path.parent


def find_problem(target, path, base, in_skill, cache):
    """Return why a link is broken (or None), the file it misses or misses a section of, and that section's anchor."""
    file_part, _, anchor = target.partition("#")
    if file_part:
        destination = Path(os.path.normpath(base / unquote(file_part)))
        if in_skill and PLACEHOLDER.search(str(destination)):
            parts = destination.parts
            first = next(i for i, part in enumerate(parts) if PLACEHOLDER.search(part))
            folder = Path(*parts[:first])
            return (None, None, None) if folder.is_dir() else ("missing folder", folder, None)
        if not destination.exists():
            return "missing file", destination, None
    else:
        destination = path
    if not anchor or destination.suffix != ".md" or (in_skill and PLACEHOLDER.search(anchor)):
        return None, None, None
    anchor = unquote(anchor)
    return (None, None, None) if anchor in anchors(destination, cache) else ("missing section", destination, anchor)


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not (root / SKILLS_DIR).is_dir():
        print(f"{root} has no {SKILLS_DIR}: run this from Armotheca_docs/ or pass its path")
        return 2
    broken, waiting, cache = 0, 0, {}
    elsewhere = files_on(WAITING_BRANCH, root)
    for path in iter_files(root):
        relative = path.relative_to(root)
        in_skill = relative.is_relative_to(SKILLS_DIR)
        base = link_base(path, root, in_skill)
        for number, line in text_lines(path):
            line = CODE_SPAN.sub("", line)
            for target in LINK.findall(line) + IMG.findall(line):
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                    continue
                problem, missing, section = find_problem(target, path, base, in_skill, cache)
                if not problem:
                    continue
                if missing.is_relative_to(root) and (section in anchors_on(WAITING_BRANCH, root, missing, cache) if section
                                                     else missing.relative_to(root).as_posix() in elsewhere):
                    waiting += 1
                    continue
                broken += 1
                print(f"{relative}:{number}: {target} ({problem})")
    print(f"{broken} broken link(s)")
    if waiting:
        print(f"{waiting} link(s) waiting for a document or a section that is not back from {WAITING_BRANCH} yet")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
