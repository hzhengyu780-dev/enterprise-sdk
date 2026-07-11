"""Command-line contract validation."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .contracts import ContractValidationError, validate_file
from .manifests import validate_code_ownership


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ees")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "validate-manifest"):
        command = subparsers.add_parser(name)
        command.add_argument("--schema", required=True)
        command.add_argument("--artifact", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        validate_file(args.artifact, args.schema)
        if args.command == "validate-manifest":
            manifest = json.loads(Path(args.artifact).read_text(encoding="utf-8"))
            ownership_errors = validate_code_ownership(manifest)
            if ownership_errors:
                raise ContractValidationError(ownership_errors)
    except (ContractValidationError, OSError, json.JSONDecodeError) as error:
        print(f"INVALID: {error}")
        return 1
    print("VALID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
