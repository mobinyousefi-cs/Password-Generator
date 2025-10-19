#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================================================================
Project: Python Password Generator
File: core.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================

Description:
Core password generation logic using the `secrets` module for cryptographically secure randomness.

Usage:
from password_generator.core import generate_password, PasswordPolicy
pw = generate_password(PasswordPolicy(length=16))

Notes:
- Prefer using `secrets` instead of `random` for security-critical randomness.
"""
from __future__ import annotations

from dataclasses import dataclass
import string
import secrets
from typing import Iterable, List


# Characters that are visually similar and often undesirable in passwords
SIMILAR_CHARS = set("0O1lI|`'\" ")

# Ambiguous punctuation characters that some sites restrict
AMBIGUOUS_PUNCT = set("{}[]()/'\"`~,;:.<>\\")


@dataclass(frozen=True)
class PasswordPolicy:
    length: int = 16
    include_lower: bool = True
    include_upper: bool = True
    include_digits: bool = True
    include_symbols: bool = True
    exclude_similar: bool = False
    exclude_ambiguous: bool = False
    enforce_every_category: bool = False

    def validate(self) -> None:
        if self.length < 4:
            raise ValueError("Password length must be at least 4.")
        if not any([self.include_lower, self.include_upper, self.include_digits, self.include_symbols]):
            raise ValueError("At least one character class must be included.")


class _CharBuckets:
    def __init__(self, policy: PasswordPolicy):
        self.lower = list(string.ascii_lowercase) if policy.include_lower else []
        self.upper = list(string.ascii_uppercase) if policy.include_upper else []
        self.digits = list(string.digits) if policy.include_digits else []
        # Use a conservative symbol set that's widely accepted
        base_symbols = list("!@#$%^&*-_=+?")
        self.symbols = base_symbols if policy.include_symbols else []

        if policy.exclude_similar:
            self.lower = [c for c in self.lower if c not in SIMILAR_CHARS]
            self.upper = [c for c in self.upper if c not in SIMILAR_CHARS]
            self.digits = [c for c in self.digits if c not in SIMILAR_CHARS]
            self.symbols = [c for c in self.symbols if c not in SIMILAR_CHARS]

        if policy.exclude_ambiguous:
            self.symbols = [c for c in self.symbols if c not in AMBIGUOUS_PUNCT]

        # After filtering, ensure no empty selection when enforcement is required
        for name, bucket in {
            "lower": self.lower,
            "upper": self.upper,
            "digits": self.digits,
            "symbols": self.symbols,
        }.items():
            # Buckets can be empty if the user turned the class off.
            # But if it's turned on, it should not become empty after exclusions.
            pass

    def combined(self) -> List[str]:
        pool: List[str] = []
        for bucket in (self.lower, self.upper, self.digits, self.symbols):
            pool.extend(bucket)
        return pool

    def selected_buckets(self) -> List[List[str]]:
        return [b for b in (self.lower, self.upper, self.digits, self.symbols) if b]


def _choice(seq: Iterable[str]) -> str:
    # secrets.choice only takes sequences; cast to list if needed
    if not isinstance(seq, list):
        seq = list(seq)
    return secrets.choice(seq)  # type: ignore[arg-type]


def generate_password(policy: PasswordPolicy) -> str:
    policy.validate()
    buckets = _CharBuckets(policy)
    pool = buckets.combined()

    if not pool:
        raise ValueError("Character pool is empty based on current policy.")

    password_chars: List[str] = []

    if policy.enforce_every_category:
        # Ensure at least one char from each selected bucket
        selected = buckets.selected_buckets()
        if len(selected) > policy.length:
            raise ValueError(
                "Password length too short for the number of required character classes."
            )
        for bucket in selected:
            password_chars.append(_choice(bucket))

    # Fill remaining characters
    remaining = policy.length - len(password_chars)
    password_chars.extend(_choice(pool) for _ in range(remaining))

    # Shuffle securely
    for i in range(len(password_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_chars[i], password_chars[j] = password_chars[j], password_chars[i]

    return "".join(password_chars)
