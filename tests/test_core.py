#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================================================================
Project: Python Password Generator
File: test_core.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================

Description:
Pytest test cases for the core password generator.
"""
from __future__ import annotations

import re

import pytest

from password_generator.core import PasswordPolicy, generate_password


def test_length_and_types_default():
    p = PasswordPolicy(length=20)
    pw = generate_password(p)
    assert len(pw) == 20
    assert any(c.islower() for c in pw)
    assert any(c.isupper() for c in pw)
    assert any(c.isdigit() for c in pw)
    assert any(c in "!@#$%^&*-_=+?" for c in pw)


def test_enforce_each_class_lower_digits_only():
    p = PasswordPolicy(
        length=10,
        include_lower=True,
        include_upper=False,
        include_digits=True,
        include_symbols=False,
        enforce_every_category=True,
    )
    pw = generate_password(p)
    assert len(pw) == 10
    assert any(c.islower() for c in pw)
    assert any(c.isdigit() for c in pw)
    assert not any(c.isupper() for c in pw)
    assert not any(c in "!@#$%^&*-_=+?" for c in pw)


def test_error_when_no_classes():
    p = PasswordPolicy(length=8, include_lower=False, include_upper=False, include_digits=False, include_symbols=False)
    with pytest.raises(ValueError):
        generate_password(p)


def test_error_when_length_too_small():
    with pytest.raises(ValueError):
        generate_password(PasswordPolicy(length=3))
