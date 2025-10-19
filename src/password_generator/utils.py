#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================================================================
Project: Python Password Generator
File: utils.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================

Description:
Utility helpers for clipboard operations and small UI-bound utilities.
"""
from __future__ import annotations

from typing import Optional


def copy_to_clipboard(text: str) -> bool:
    """Try to copy text to clipboard using pyperclip.

    Returns True on success, False otherwise.
    """
    try:
        import pyperclip  # type: ignore

        pyperclip.copy(text)
        return True
    except Exception:
        return False


def safe_int(value: str, default: int) -> int:
    try:
        return int(value)
    except Exception:
        return default
