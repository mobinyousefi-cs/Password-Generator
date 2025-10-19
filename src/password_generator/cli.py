#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================================================================
Project: Python Password Generator
File: cli.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================

Description:
Command-line interface for the password generator.
"""
from __future__ import annotations

import argparse
import sys

from .core import PasswordPolicy, generate_password
from .utils import copy_to_clipboard


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="password-gen", description="Generate secure passwords")
    p.add_argument("-l", "--length", type=int, default=16, help="Password length (default: 16)")
    p.add_argument("--no-lower", action="store_true", help="Exclude lowercase letters")
    p.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    p.add_argument("--no-digits", action="store_true", help="Exclude digits")
    p.add_argument("--no-symbols", action="store_true", help="Exclude symbols")
    p.add_argument(
        "--exclude-similar", action="store_true", help="Exclude visually similar characters"
    )
    p.add_argument(
        "--exclude-ambiguous", action="store_true", help="Exclude ambiguous punctuation"
    )
    p.add_argument(
        "--enforce",
        action="store_true",
        help="Enforce at least one from each selected class",
    )
    p.add_argument("--copy", action="store_true", help="Copy the password to clipboard")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    policy = PasswordPolicy(
        length=args.length,
        include_lower=not args.no_lower,
        include_upper=not args.no_upper,
        include_digits=not args.no_digits,
        include_symbols=not args.no_symbols,
        exclude_similar=args.exclude_similar,
        exclude_ambiguous=args.exclude_ambiguous,
        enforce_every_category=args.enforce,
    )

    try:
        pw = generate_password(policy)
    except Exception as exc:  # pragma: no cover - surfaced to user
        parser.error(str(exc))
        return 2

    print(pw)

    if args.copy:
        ok = copy_to_clipboard(pw)
        if not ok:
            print("[warn] Could not access system clipboard.", file=sys.stderr)

    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
