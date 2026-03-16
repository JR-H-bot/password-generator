# 🔐 Password Generator

A Python GUI app for generating random passwords with customizable options.

## Features

- Set any **password length**
- Choose which character sets to include:
  - ✅ Lowercase letters `a–z` (always included by default)
  - ☑️ Uppercase letters `A–Z`
  - ☑️ Numbers `0–9`
  - ☑️ Special characters `!@#$%...`
- **Copy to clipboard** button
- **Add SQL Code** button — appends `');--` to the end of the password for SQL injection testing
- Passwords generated with Python's cryptographically secure `secrets` module

## Requirements

```
pip install pyperclip
```

> `tkinter` is included with most Python installations.

## Usage

```bash
python password_generator.py
```
