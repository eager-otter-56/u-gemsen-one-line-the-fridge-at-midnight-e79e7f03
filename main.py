#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes the entry text.

REVISION: verified byte-identical 152-char output via MAKEFUN_OUTPUT_DIR
and --output from a neutral cwd (/tmp); entry text unchanged.
"""
import argparse
import os
import sys

ENTRY = "At midnight the fridge light turns leftovers into a courtroom: the cake testifies first, the salad objects, and I eat the evidence standing in my socks."


def resolve_output(args):
    if args.output:
        return args.output
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the fridge-at-midnight one-liner.")
    parser.add_argument("--output", default=None, help="Path to write entry.txt to")
    parser.add_argument("--input", default=None, help="Accepted for starter-contract compatibility; unused")
    args = parser.parse_args(argv)
    out = resolve_output(args)
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
