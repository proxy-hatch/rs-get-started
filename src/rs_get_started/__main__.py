"""Start the program: `python -m rs_get_started <command>`."""

import argparse
import sys
from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("hello", help="print a greeting")
    parser.parse_args(argv)
    sys.stdout.write("Hello, world!\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
