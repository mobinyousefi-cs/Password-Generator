#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================================================================
Project: Python Password Generator
File: __init__.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================

Package initializer for the password generator project.
"""

from .core import generate_password, PasswordPolicy

__all__ = ["generate_password", "PasswordPolicy"]
__version__ = "0.1.0"
