"""Report broken relative Markdown links, <img> sources and #section anchors.

Usage, from Armotheca_docs/:  python3 .claude/skills/docs-routing/scripts/check_links.py [root]

Checks every document and every skill in .claude/skills/. Prints "file:line: target (reason)"
for each broken link and exits 1 if there are any. Standard library only.

A template's links are written for the documents made from it, so they resolve from the folder
in its "<!-- File: path -->" comment. Where a link in a skill holds a placeholder such as <Name>,
only the folders before the first placeholder are checked.

On the rebuild branch most documents are not back yet (Development_Phases/Rebuild_Plan.md). A link
to a file that is missing here but exists on the branch named in WAITING_BRANCH is counted as
waiting, not as broken, and does not fail the check.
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
    """Yield (number, line) outside fenced code blocks, including fences inside quotes."""
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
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


def anchors(path, cache):
    """Return every anchor of a document; repeated headings get -1, -2, ..."""
    if path not in cache:
        found, counts = set(), {}
        for _, line in text_lines(path):
            found.update(HTML_ANCHOR.findall(line))
            heading = HEADING.match(line)
            if heading:
                name = slug(heading.group(1))
                repeat = counts.get(name, 0)
                counts[name] = repeat + 1
                found.add(f"{name}-{repeat}" if repeat else name)
        cache[path] = found
    return cache[path]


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
    """Return why a link is broken (or None), and the file it misses (or None)."""
    file_part, _, anchor = target.partition("#")
    if file_part:
        destination = Path(os.path.normpath(base / unquote(file_part)))
        if in_skill and PLACEHOLDER.search(str(destination)):
            parts = destination.parts
            first = next(i for i, part in enumerate(parts) if PLACEHOLDER.search(part))
            folder = Path(*parts[:first])
            return (None, None) if folder.is_dir() else ("missing folder", folder)
        if not destination.exists():
            return "missing file", destination
    else:
        destination = path
    if not anchor or destination.suffix != ".md" or (in_skill and PLACEHOLDER.search(anchor)):
        return None, None
    return (None if unquote(anchor) in anchors(destination, cache) else "missing section"), None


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
                problem, missing = find_problem(target, path, base, in_skill, cache)
                if not problem:
                    continue
                if missing is not None and missing.is_relative_to(root) and missing.relative_to(root).as_posix() in elsewhere:
                    waiting += 1
                    continue
                broken += 1
                print(f"{relative}:{number}: {target} ({problem})")
    print(f"{broken} broken link(s)")
    if waiting:
        print(f"{waiting} link(s) waiting for a document that is not back from {WAITING_BRANCH} yet")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
