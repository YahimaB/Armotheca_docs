"""Compare the reference code in Technical_Design with the game's source files.

Usage, from Armotheca_docs/:
    python3 .claude/skills/docs-technical-design/scripts/check_reference_code.py [--write] [scripts-folder]

A ```csharp block whose first line is "// <path>.cs" is the listing of that file, with the path
counted from Assets/_Project/Scripts of the game repository (default: ../Armotheca_unity/...).
Prints every block that differs from its file and exits 1 if there is one. With --write the
blocks are replaced by their files instead. Blocks without such a first line are not checked.
Standard library only.
"""
import re
import sys
from pathlib import Path

BLOCK = re.compile(r"(```csharp\n)(// (\S+\.cs)\n)(.*?)(```)", re.S)
DEFAULT_SCRIPTS = Path("../Armotheca_unity/Assets/_Project/Scripts")


def source_of(path):
    return path.read_text(encoding="utf-8-sig").replace("\r", "").rstrip() + "\n"


def main():
    arguments = [argument for argument in sys.argv[1:] if argument != "--write"]
    write = "--write" in sys.argv[1:]
    scripts = Path(arguments[0]) if arguments else DEFAULT_SCRIPTS
    if not scripts.is_dir():
        print(f"{scripts} is not a folder: pass the game's Assets/_Project/Scripts")
        return 2
    differing, checked = 0, 0
    for document in sorted(Path("Technical_Design").rglob("*.md")):
        text = document.read_text(encoding="utf-8")

        def settle(match):
            nonlocal differing, checked
            checked += 1
            line = text[:match.start()].count("\n") + 1
            source = scripts / match.group(3)
            if not source.is_file():
                differing += 1
                print(f"{document}:{line}: {match.group(3)} (no such file)")
                return match.group(0)
            listing = source_of(source)
            if match.group(4).rstrip() + "\n" == listing:
                return match.group(0)
            differing += 1
            print(f"{document}:{line}: {match.group(3)} ({'rewritten' if write else 'differs from the file'})")
            return match.group(1) + match.group(2) + listing + match.group(5) if write else match.group(0)

        updated = BLOCK.sub(settle, text)
        if write and updated != text:
            document.write_text(updated, encoding="utf-8")
    print(f"{checked} listing(s) checked, {differing} {'rewritten' if write else 'differing'}")
    return 1 if differing and not write else 0


if __name__ == "__main__":
    sys.exit(main())
