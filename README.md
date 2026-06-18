# Password Generator

A simple secure password generator written in Python.

It uses Python's built-in `secrets` library, so no extra packages are required.

## Run With `.venv`

```powershell
.\.venv\Scripts\Activate.ps1
python main.py
```

Or run directly with the `.venv` Python:

```powershell
.\.venv\Scripts\python.exe main.py
```

You can also generate a password without prompts:

```powershell
.\.venv\Scripts\python.exe main.py --length 12
```

## Options

```powershell
python main.py --length 16
python main.py --length 16 --no-symbols
python main.py --length 16 --no-uppercase --no-numbers
```

## Create `.venv` Again

If `.venv` is missing:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```
