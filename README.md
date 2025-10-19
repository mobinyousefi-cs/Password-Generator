# Python Password Generator

A clean, extensible password generator with both **GUI (Tkinter)** and **CLI** front-ends, powered by a cryptographically secure core.

https://github.com/mobinyousefi-cs

---

## ✨ Features
- **Secure generation** using `secrets` (not `random`).
- **GUI app** built with Tkinter (length slider, character class checkboxes, copy-to-clipboard).
- **CLI tool** with flags and piping support.
- **Fine-grained options**: include/exclude lowercase, uppercase, digits, symbols; exclude similar/ambiguous characters; enforce at least one from each chosen class.
- **Copy to clipboard** via `pyperclip` (with graceful fallback if unavailable).
- **PEP 621** packaging with `pyproject.toml`, `ruff`, `black`, and GitHub Actions CI.

---

## 🗂️ Project Structure
```
password_generator/
├─ src/
│  └─ password_generator/
│     ├─ __init__.py
│     ├─ core.py
│     ├─ utils.py
│     ├─ cli.py
│     └─ app.py
├─ tests/
│  └─ test_core.py
├─ .github/
│  └─ workflows/
│     └─ ci.yml
├─ .editorconfig
├─ .gitignore
├─ LICENSE
├─ pyproject.toml
└─ README.md
```

---

## 🚀 Quickstart

### 1) Install
```bash
# From the repository root
pip install -e .
```

### 2) Run the GUI
```bash
gui-password
```

### 3) Use the CLI
```bash
# Generate a 20-char password using all classes
password-gen -l 20

# Lowercase + digits only, excluding similar characters
password-gen -l 16 --no-upper --no-symbols --exclude-similar

# Require at least one from each included class
password-gen -l 24 --enforce
```

---

## 🧰 CLI Usage
```text
usage: password-gen [-h] [-l LENGTH] [--no-lower] [--no-upper]
                    [--no-digits] [--no-symbols]
                    [--exclude-similar] [--exclude-ambiguous] [--enforce]
                    [--copy]

options:
  -h, --help            show this help message and exit
  -l, --length LENGTH   Password length (default: 16)
  --no-lower            Exclude lowercase letters
  --no-upper            Exclude uppercase letters
  --no-digits           Exclude digits
  --no-symbols          Exclude symbols
  --exclude-similar     Exclude visually similar chars (e.g., 0/O, 1/l/I)
  --exclude-ambiguous   Exclude ambiguous punctuation (e.g., {}[]()/\\'"`~,;:.<>)
  --enforce             Enforce at least one character from each selected class
  --copy                Copy the generated password to clipboard
```

---

## 🖼️ GUI Preview (Tkinter)
- Length slider from 8 to 128
- Checkboxes for character classes
- Buttons: **Generate** and **Copy**
- Read-only field displaying the password

> Note: `pyperclip` is used for clipboard integration; if the system clipboard isn't
> accessible, the app shows a friendly message.

---

## 🧪 Testing
```bash
pytest -q
```

---

## 🧹 Code Quality
- `ruff` for fast linting
- `black` for formatting

Run locally:
```bash
ruff check .
black --check .
```

---

## 📦 Packaging / Entry Points
- `password-gen` → `password_generator.cli:main`
- `gui-password` → `password_generator.app:main`

---

## 📄 License
MIT — see [LICENSE](./LICENSE).

---

## 👤 Author
**Mobin Yousefi** — [GitHub: mobinyousefi-cs](https://github.com/mobinyousefi-cs)

