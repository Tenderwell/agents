"""Render the standalone Gemini CLI instructions from the packaged skill."""
import argparse
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1] / "tenderwell-agent"
SKILL = PACKAGE / "skills/tenderwell-mcp/SKILL.md"
CLIENTS = PACKAGE / "clients"


def render():
    start, metadata, body = SKILL.read_text(encoding="utf-8").split("---\n", 2)
    if start or not body.strip():
        raise ValueError("Expected skill frontmatter and instructions")
    fields = dict(line.split(": ", 1) for line in metadata.splitlines())
    if fields["name"] != SKILL.parent.name or not fields["description"].strip():
        raise ValueError("Check skill name and description")
    return (
        "<!-- Generated from tenderwell-agent/skills/tenderwell-mcp/SKILL.md by scripts/sync_instructions.py -->\n\n"
        + fields["description"] + "\n\n" + body.lstrip()
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on stale files without writing")
    args = parser.parse_args()
    expected = render().encode("utf-8")
    stale = []
    for name in ("GEMINI.md",):
        path = CLIENTS / name
        if path.is_file() and path.read_bytes() == expected:
            continue
        if args.check:
            stale.append(name)
        else:
            CLIENTS.mkdir(exist_ok=True)
            path.write_bytes(expected)
    if stale:
        raise SystemExit(f"Outdated {', '.join(stale)}. Run python3 scripts/sync_instructions.py")


if __name__ == "__main__":
    main()
