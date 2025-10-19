#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================================================================
Project: Python Password Generator
File: app.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-19
Updated: 2025-10-19
License: MIT License (see LICENSE file for details)
============================================================================================================================

Description:
Tkinter GUI front-end for the password generator.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk, messagebox

from .core import PasswordPolicy, generate_password
from .utils import copy_to_clipboard


MIN_LEN, MAX_LEN, DEFAULT_LEN = 8, 128, 16


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Password Generator")
        self.geometry("520x320")
        self.resizable(False, False)

        self.var_length = tk.IntVar(value=DEFAULT_LEN)
        self.var_lower = tk.BooleanVar(value=True)
        self.var_upper = tk.BooleanVar(value=True)
        self.var_digits = tk.BooleanVar(value=True)
        self.var_symbols = tk.BooleanVar(value=True)
        self.var_similar = tk.BooleanVar(value=False)
        self.var_ambiguous = tk.BooleanVar(value=False)
        self.var_enforce = tk.BooleanVar(value=False)

        self._build_ui()

    def _build_ui(self) -> None:
        pad = {"padx": 10, "pady": 6}

        # Length
        lf = ttk.LabelFrame(self, text="Length")
        lf.pack(fill=tk.X, **pad)
        scale = ttk.Scale(
            lf,
            from_=MIN_LEN,
            to=MAX_LEN,
            orient=tk.HORIZONTAL,
            command=lambda _v: self._sync_length_label(),
            variable=self.var_length,
        )
        scale.pack(fill=tk.X, padx=10, pady=6)
        self.lbl_len = ttk.Label(lf, text=f"{self.var_length.get()} characters")
        self.lbl_len.pack(anchor=tk.E, padx=10)

        # Options
        of = ttk.LabelFrame(self, text="Options")
        of.pack(fill=tk.X, **pad)
        row1 = ttk.Frame(of)
        row1.pack(fill=tk.X)
        ttk.Checkbutton(row1, text="Lowercase", variable=self.var_lower).pack(side=tk.LEFT)
        ttk.Checkbutton(row1, text="Uppercase", variable=self.var_upper).pack(side=tk.LEFT)
        ttk.Checkbutton(row1, text="Digits", variable=self.var_digits).pack(side=tk.LEFT)
        ttk.Checkbutton(row1, text="Symbols", variable=self.var_symbols).pack(side=tk.LEFT)

        row2 = ttk.Frame(of)
        row2.pack(fill=tk.X)
        ttk.Checkbutton(row2, text="Exclude similar", variable=self.var_similar).pack(side=tk.LEFT)
        ttk.Checkbutton(row2, text="Exclude ambiguous", variable=self.var_ambiguous).pack(side=tk.LEFT)
        ttk.Checkbutton(row2, text="Enforce each class", variable=self.var_enforce).pack(side=tk.LEFT)

        # Output
        out = ttk.LabelFrame(self, text="Generated Password")
        out.pack(fill=tk.X, **pad)
        self.entry = ttk.Entry(out)
        self.entry.configure(font=("Consolas", 12))
        self.entry.pack(fill=tk.X, padx=10, pady=6)

        # Actions
        actions = ttk.Frame(self)
        actions.pack(fill=tk.X, **pad)
        ttk.Button(actions, text="Generate", command=self.on_generate).pack(side=tk.LEFT)
        ttk.Button(actions, text="Copy", command=self.on_copy).pack(side=tk.LEFT, padx=8)

        self.status = ttk.Label(self, anchor=tk.W, relief=tk.SUNKEN)
        self.status.pack(fill=tk.X, padx=10, pady=(0, 10))
        self._set_status("Ready")

    def _set_status(self, msg: str) -> None:
        self.status.config(text=msg)

    def _sync_length_label(self) -> None:
        self.lbl_len.config(text=f"{int(self.var_length.get())} characters")

    def on_generate(self) -> None:
        policy = PasswordPolicy(
            length=int(self.var_length.get()),
            include_lower=self.var_lower.get(),
            include_upper=self.var_upper.get(),
            include_digits=self.var_digits.get(),
            include_symbols=self.var_symbols.get(),
            exclude_similar=self.var_similar.get(),
            exclude_ambiguous=self.var_ambiguous.get(),
            enforce_every_category=self.var_enforce.get(),
        )
        try:
            password = generate_password(policy)
            self.entry.delete(0, tk.END)
            self.entry.insert(0, password)
            self._set_status("Generated a new password")
        except Exception as exc:
            messagebox.showerror("Error", str(exc))
            self._set_status("Generation failed")

    def on_copy(self) -> None:
        text = self.entry.get()
        if not text:
            self._set_status("Nothing to copy")
            return
        ok = copy_to_clipboard(text)
        if ok:
            self._set_status("Copied to clipboard")
        else:
            messagebox.showwarning(
                "Clipboard",
                "Couldn't access the system clipboard. Please copy manually.",
            )
            self._set_status("Copy failed")


def main() -> None:  # pragma: no cover - manual testing
    app = App()
    app.mainloop()


if __name__ == "__main__":  # pragma: no cover
    main()
