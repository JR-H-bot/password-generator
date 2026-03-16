import tkinter as tk
from tkinter import ttk, messagebox
import secrets
import string
import pyperclip


def generate_password():
    # Get password length
    try:
        length = int(length_entry.get())
        if length < 1:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Length", "Please enter a valid positive integer for the password length.")
        return

    # Build character pool
    char_pool = string.ascii_lowercase  # Default: lowercase letters

    if uppercase_var.get():
        char_pool += string.ascii_uppercase
    if digits_var.get():
        char_pool += string.digits
    if special_var.get():
        char_pool += string.punctuation

    if not char_pool:
        messagebox.showerror("No Characters Selected", "At least one character type must be selected.")
        return

    # Generate password using secrets for cryptographic security
    password = "".join(secrets.choice(char_pool) for _ in range(length))

    # Display password
    password_var.set(password)
    copy_btn.config(state="normal")


SQL_SUFFIX = "');--"


def add_sql_injection():
    current = password_var.get()
    if not current:
        messagebox.showwarning("No Password", "Generate a password first before adding SQL code.")
        return
    # Don't double-append the suffix
    if not current.endswith(SQL_SUFFIX):
        password_var.set(current + SQL_SUFFIX)
    sql_status_label.config(text=f"💉 SQL suffix '{SQL_SUFFIX}' appended!", foreground="#f38ba8")
    root.after(2500, lambda: sql_status_label.config(text=""))


def copy_to_clipboard():
    password = password_var.get()
    if password:
        try:
            pyperclip.copy(password)
            copy_status_label.config(text="✓ Copied to clipboard!", foreground="#2ecc71")
            root.after(2500, lambda: copy_status_label.config(text=""))
        except Exception:
            # Fallback using tkinter clipboard
            root.clipboard_clear()
            root.clipboard_append(password)
            root.update()
            copy_status_label.config(text="✓ Copied to clipboard!", foreground="#2ecc71")
            root.after(2500, lambda: copy_status_label.config(text=""))


# ── Main Window ──────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("🔐 Random Password Generator")
root.resizable(False, False)
root.configure(bg="#1e1e2e")

STYLE = {
    "bg":         "#1e1e2e",
    "card_bg":    "#2a2a3e",
    "accent":     "#7c3aed",
    "accent_hover": "#6d28d9",
    "fg":         "#cdd6f4",
    "fg_dim":     "#a6adc8",
    "entry_bg":   "#313244",
    "border":     "#45475a",
    "success":    "#2ecc71",
    "font":       ("Segoe UI", 11),
    "font_bold":  ("Segoe UI", 11, "bold"),
    "font_title": ("Segoe UI", 16, "bold"),
}

# ── Style configuration for ttk widgets ──────────────────────────────────────
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Custom.TCheckbutton",
    background=STYLE["card_bg"],
    foreground=STYLE["fg"],
    font=STYLE["font"],
    focuscolor=STYLE["card_bg"],
)
style.map(
    "Custom.TCheckbutton",
    background=[("active", STYLE["card_bg"])],
    foreground=[("active", STYLE["fg"])],
)

# ── Outer padding frame ───────────────────────────────────────────────────────
outer = tk.Frame(root, bg=STYLE["bg"], padx=24, pady=20)
outer.pack(fill="both", expand=True)

# ── Title ─────────────────────────────────────────────────────────────────────
title_label = tk.Label(
    outer,
    text="Random Password Generator",
    font=STYLE["font_title"],
    bg=STYLE["bg"],
    fg=STYLE["fg"],
)
title_label.pack(pady=(0, 16))

# ── Card frame ────────────────────────────────────────────────────────────────
card = tk.Frame(outer, bg=STYLE["card_bg"], padx=20, pady=18, relief="flat", bd=0)
card.pack(fill="x")

# ── Password Length ───────────────────────────────────────────────────────────
len_frame = tk.Frame(card, bg=STYLE["card_bg"])
len_frame.pack(fill="x", pady=(0, 14))

tk.Label(
    len_frame,
    text="Password Length:",
    font=STYLE["font_bold"],
    bg=STYLE["card_bg"],
    fg=STYLE["fg"],
).pack(side="left")

length_entry = tk.Entry(
    len_frame,
    width=6,
    font=STYLE["font"],
    bg=STYLE["entry_bg"],
    fg=STYLE["fg"],
    insertbackground=STYLE["fg"],
    relief="flat",
    bd=4,
    justify="center",
)
length_entry.insert(0, "16")
length_entry.pack(side="left", padx=(10, 0))

# ── Separator ─────────────────────────────────────────────────────────────────
sep = tk.Frame(card, bg=STYLE["border"], height=1)
sep.pack(fill="x", pady=(0, 14))

# ── Character options label ───────────────────────────────────────────────────
tk.Label(
    card,
    text="Include in password:",
    font=STYLE["font_bold"],
    bg=STYLE["card_bg"],
    fg=STYLE["fg"],
).pack(anchor="w", pady=(0, 8))

# ── Checkboxes ────────────────────────────────────────────────────────────────
checkbox_frame = tk.Frame(card, bg=STYLE["card_bg"])
checkbox_frame.pack(fill="x", padx=8)

uppercase_var = tk.BooleanVar(value=False)
digits_var    = tk.BooleanVar(value=False)
special_var   = tk.BooleanVar(value=False)

checkboxes = [
    ("Lowercase letters  (a–z)", None,          True,  "#a6e3a1"),  # always enabled, informational
    ("Uppercase letters (A–Z)", uppercase_var, False, STYLE["fg"]),
    ("Numbers              (0–9)", digits_var,    False, STYLE["fg"]),
    ("Special characters (!@#…)", special_var,  False, STYLE["fg"]),
]

for i, (label, var, disabled, color) in enumerate(checkboxes):
    if disabled:
        # Static label styled like a checked-but-disabled checkbox
        row = tk.Frame(checkbox_frame, bg=STYLE["card_bg"])
        row.grid(row=i, column=0, sticky="w", pady=3)
        tk.Label(row, text="☑", font=("Segoe UI", 12), bg=STYLE["card_bg"], fg=color).pack(side="left")
        tk.Label(row, text=f"  {label}  (default)", font=STYLE["font"], bg=STYLE["card_bg"], fg=color).pack(side="left")
    else:
        cb = ttk.Checkbutton(
            checkbox_frame,
            text=label,
            variable=var,
            style="Custom.TCheckbutton",
        )
        cb.grid(row=i, column=0, sticky="w", pady=3)

# ── Generate Button ───────────────────────────────────────────────────────────
gen_btn = tk.Button(
    card,
    text="Generate Password",
    command=generate_password,
    font=STYLE["font_bold"],
    bg=STYLE["accent"],
    fg="#ffffff",
    activebackground=STYLE["accent_hover"],
    activeforeground="#ffffff",
    relief="flat",
    bd=0,
    padx=14,
    pady=8,
    cursor="hand2",
)
gen_btn.pack(pady=(18, 0))

# ── Separator ─────────────────────────────────────────────────────────────────
sep2 = tk.Frame(outer, bg=STYLE["border"], height=1)
sep2.pack(fill="x", pady=16)

# ── Result card ───────────────────────────────────────────────────────────────
result_card = tk.Frame(outer, bg=STYLE["card_bg"], padx=20, pady=16)
result_card.pack(fill="x")

tk.Label(
    result_card,
    text="Your Password:",
    font=STYLE["font_bold"],
    bg=STYLE["card_bg"],
    fg=STYLE["fg"],
).pack(anchor="w", pady=(0, 8))

password_var = tk.StringVar()
password_display = tk.Entry(
    result_card,
    textvariable=password_var,
    font=("Courier New", 13, "bold"),
    bg=STYLE["entry_bg"],
    fg="#f9e2af",
    insertbackground=STYLE["fg"],
    relief="flat",
    bd=6,
    state="readonly",
    readonlybackground=STYLE["entry_bg"],
    width=36,
    justify="center",
)
password_display.pack(fill="x", pady=(0, 10))

# ── Action buttons row ────────────────────────────────────────────────────────
btn_row = tk.Frame(result_card, bg=STYLE["card_bg"])
btn_row.pack(pady=(0, 4))

copy_btn = tk.Button(
    btn_row,
    text="📋  Copy to Clipboard",
    command=copy_to_clipboard,
    font=STYLE["font_bold"],
    bg=STYLE["entry_bg"],
    fg=STYLE["fg_dim"],
    activebackground=STYLE["border"],
    activeforeground=STYLE["fg"],
    relief="flat",
    bd=0,
    padx=12,
    pady=6,
    cursor="hand2",
    state="disabled",
)
copy_btn.pack(side="left", padx=(0, 8))

sql_btn = tk.Button(
    btn_row,
    text="💉  Add SQL Code",
    command=add_sql_injection,
    font=STYLE["font_bold"],
    bg="#4a1942",
    fg="#f38ba8",
    activebackground="#6b2155",
    activeforeground="#ffb3c6",
    relief="flat",
    bd=0,
    padx=12,
    pady=6,
    cursor="hand2",
)
sql_btn.pack(side="left")

copy_status_label = tk.Label(
    result_card,
    text="",
    font=("Segoe UI", 10),
    bg=STYLE["card_bg"],
    fg=STYLE["success"],
)
copy_status_label.pack(pady=(4, 0))

sql_status_label = tk.Label(
    result_card,
    text="",
    font=("Segoe UI", 10),
    bg=STYLE["card_bg"],
    fg="#f38ba8",
)
sql_status_label.pack(pady=(2, 0))

# ── Footer ────────────────────────────────────────────────────────────────────
tk.Label(
    outer,
    text="Passwords are generated using Python's cryptographically secure secrets module.",
    font=("Segoe UI", 9),
    bg=STYLE["bg"],
    fg=STYLE["fg_dim"],
    wraplength=400,
    justify="center",
).pack(pady=(12, 0))

root.mainloop()
