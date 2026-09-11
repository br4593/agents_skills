#!/usr/bin/env python3
"""Create a new model project without overwriting an existing directory."""
import argparse
import json
import re
from pathlib import Path


def create_project(parent, name, usage, printer, material_system=None):
    if not usage.strip() or not printer.strip():
        raise ValueError("Intended usage and printer are required")
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:64].rstrip("-")
    if not slug:
        raise ValueError("Name must include at least one ASCII letter or digit")
    parent = Path(parent).expanduser().resolve()
    if not parent.is_dir():
        raise ValueError("Parent must be an existing directory")
    for number in range(1, 10001):
        target = parent / (slug if number == 1 else f"{slug}-{number:02d}")
        try:
            target.mkdir()
            break
        except FileExistsError:
            continue
    else:
        raise ValueError("No unused project name found")
    for folder in ("inputs", "source", "exports", "previews", "reports"):
        (target / folder).mkdir()
    brief = {
        "schema_version": 1,
        "name": name,
        "intended_use": usage,
        "printer": {"model": printer, "material_system": material_system,
                    "nozzle": None, "plate": None},
        "units": "mm",
        "requirements": [],
        "measurements": {},
        "assumptions": [],
        "unresolved": [],
        "status": "brief-only; model, preview, printing guide and validation still required"
    }
    (target / "brief.json").write_text(json.dumps(brief, indent=2) + "\n", encoding="utf-8")
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--usage", required=True)
    parser.add_argument("--printer", required=True)
    parser.add_argument("--material-system")
    args = parser.parse_args()
    try:
        target = create_project(args.parent, args.name, args.usage, args.printer, args.material_system)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Cannot create model project: {exc}\n")
    print(target)


if __name__ == "__main__":
    main()
