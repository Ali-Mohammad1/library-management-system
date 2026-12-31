# Library Management System

A Python command-line app for managing a library's admins and books, using OOP, SQLite and bcrypt.

**Features:** Super Admin and Admin roles · hashed passwords · add one or many books · three login attempts

## Run

Requires Python 3.9 or newer.

```bash
pip install -r requirements.txt
python main.py
```

**Libraries:** `bcrypt`, `sqlite3`, `abc`, `dataclasses`, `contextlib`, `getpass`.

**Status:** learning project, in progress; adding members is not finished yet. Next: member subscriptions, search, borrowing and maybe a `tkinter` GUI. Feedback and encouragement are welcome.

**AI use:** I wrote the first version. Claude (by Anthropic) reviewed it, rewrote large parts of it and explained the changes. I studied them, made my own modifications and learned a lot.
