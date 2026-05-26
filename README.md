# To-Do List Desktop App (Tkinter)

Week 4 — **GUI Development** (Internship Afyniix Digital)

A small desktop **to-do list** built with **Python** and **Tkinter**. Tasks can be **added**, **updated**, and **deleted**, and they are **saved automatically** when you close the app and **loaded** when you open it again.

## Features

- **Widgets used:** `Label`, `Frame` / `LabelFrame`, `Listbox`, `Entry`, `Button`, `Scrollbar`
- **Add** — Type a task and click **Add** (or press **Enter** in the entry field)
- **Update** — Select a task, edit the text in the entry, click **Update**
- **Delete** — Select a task and click **Delete** (confirmation dialog)
- **Persistence** — Tasks are stored in `tasks.json` in this folder (UTF-8 JSON array of strings)
- **Layout** — Sections separated with frames for a clear, simple UX

## Requirements

- **Windows** (or any OS with Python + Tkinter; this repo was written with Windows in mind)
- **Python 3.9+** recommended (uses modern type hints such as `list[str]`)

Tkinter is part of the standard Python installer on Windows — you usually do **not** need to install it separately.

## How to run

1. Open a terminal in the **`GUI Development`** folder (the same folder as `todo_app.py`).
2. Run:

```bash
python todo_app.py
```

The first time you run the app, `tasks.json` will be created when you add tasks or close the window.

## Project files

| File | Description |
|------|-------------|
| `todo_app.py` | Main application |
| `tasks.json` | Saved tasks (created at runtime; listed in `.gitignore`) |
| `README.md` | This file |
| `requirements.txt` | Optional: `python-docx` for generating documentation |
| `generate_documentation.py` | Builds `PROJECT_DOCUMENTATION.docx` |
| `PROJECT_DOCUMENTATION.docx` | Full project documentation (Word) |

## Optional: regenerate the Word documentation

If you change the project and want to refresh the `.docx` file:

```bash
pip install -r requirements.txt
python generate_documentation.py
```

## License / use

Educational use for the internship week-4 GUI assignment. Adapt freely for learning.
