"""
One-off script to build PROJECT_DOCUMENTATION.docx for this project.
Run: pip install -r requirements.txt && python generate_documentation.py
"""

from pathlib import Path

from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH


def add_heading(doc: Document, text: str, level: int = 1) -> None:
    doc.add_heading(text, level=level)


def add_para(doc: Document, text: str, bold: bool = False) -> None:
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(11)


def main() -> None:
    out_path = Path(__file__).resolve().parent / "PROJECT_DOCUMENTATION.docx"
    doc = Document()

    title = doc.add_heading("To-Do List Desktop App (Tkinter)", 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    add_para(doc, "Internship Afyniix Digital — Week 4: GUI Development", bold=True)
    add_para(doc, "This document describes the project goals, architecture, features, and usage.")

    add_heading(doc, "1. Project overview", 1)
    add_para(
        doc,
        "The application is a simple desktop to-do manager built with Python and Tkinter. "
        "It demonstrates fundamental GUI concepts: layout with frames and labels, "
        "a scrollable listbox for tasks, an entry field for text input, and buttons for actions. "
        "Tasks are stored in a JSON file so the list is restored when the program starts again.",
    )

    add_heading(doc, "2. Objectives", 1)
    for item in (
        "Provide a clean, intuitive layout separated into logical sections using frames.",
        "Support adding, updating, and deleting tasks.",
        "Persist tasks automatically on exit and reload them on startup.",
        "Keep the codebase readable with clear structure and comments where helpful.",
    ):
        doc.add_paragraph(item, style="List Bullet")

    add_heading(doc, "3. Technical stack", 1)
    add_para(doc, "Language: Python 3.x")
    add_para(doc, "GUI library: Tkinter (standard library on Windows).")
    add_para(doc, "Persistence: JSON file (tasks.json) in the application folder.")

    add_heading(doc, "4. File structure", 1)
    structure = (
        "todo_app.py — Main application entry point and all GUI logic.\n"
        "tasks.json — Created at runtime; stores the list of task strings (optional to commit).\n"
        "README.md — GitHub-oriented setup and usage instructions.\n"
        "requirements.txt — Lists python-docx for generating this documentation file.\n"
        "generate_documentation.py — Builds PROJECT_DOCUMENTATION.docx.\n"
        "PROJECT_DOCUMENTATION.docx — This packaged documentation (output of the generator).",
    )
    add_para(doc, structure[0])

    add_heading(doc, "5. User interface layout", 1)
    add_para(
        doc,
        "The window is divided into three main areas: "
        "(1) a header with title and short instructions, "
        "(2) a labeled frame containing a listbox with vertical scrollbar for all tasks, "
        "(3) a labeled frame with an entry field and three buttons: Add, Update, and Delete.",
    )
    add_para(
        doc,
        "Double-clicking a list item copies its text into the entry field to make editing faster. "
        "Pressing Enter while the entry has focus runs the same action as Add.",
    )

    add_heading(doc, "6. Features and behavior", 1)
    doc.add_paragraph("Add: Appends the trimmed text from the entry to the list and saves.", style="List Bullet")
    doc.add_paragraph(
        "Update: Requires a selected list item; replaces that item with the trimmed entry text and saves.",
        style="List Bullet",
    )
    doc.add_paragraph(
        "Delete: Requires a selected list item; asks for confirmation, removes the task, and saves.",
        style="List Bullet",
    )
    doc.add_paragraph(
        "Save on exit: When the user closes the window, the current list is written to tasks.json.",
        style="List Bullet",
    )
    doc.add_paragraph(
        "Load on start: On launch, the app reads tasks.json if it exists and is valid JSON list of strings.",
        style="List Bullet",
    )

    add_heading(doc, "7. Data format", 1)
    add_para(
        doc,
        'tasks.json is a UTF-8 JSON array of strings, for example: ["Buy milk", "Email mentor"]. '
        "If the file is missing or invalid, the app starts with an empty list.",
    )

    add_heading(doc, "8. Error handling", 1)
    add_para(
        doc,
        "Disk write failures show an error dialog. "
        "Empty input for Add or Update shows an informational message. "
        "Update and Delete prompt the user when no list selection is active.",
    )

    add_heading(doc, "9. How to run", 1)
    add_para(doc, "From the GUI Development folder:")
    add_para(doc, "python todo_app.py", bold=True)

    add_heading(doc, "10. Future improvements (optional)", 1)
    for item in (
        "Due dates, priorities, or categories.",
        "Dark theme using ttk themes or custom colors.",
        "Drag-and-drop reordering of tasks.",
        "Export/import to CSV for sharing.",
    ):
        doc.add_paragraph(item, style="List Bullet")

    doc.save(out_path)
    print(f"Wrote: {out_path}")


if __name__ == "__main__":
    main()
