"""
To-Do List Desktop Application (Tkinter)
Week 4 – GUI Development

Provides add, update, and delete operations with JSON persistence
so tasks survive closing and reopening the program.
"""

from __future__ import annotations

import json
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

# Store tasks next to this script so the app is portable
TASKS_FILE = Path(__file__).resolve().parent / "tasks.json"


def load_tasks() -> list[str]:
    """Load task strings from disk. Returns an empty list if the file is missing or invalid."""
    if not TASKS_FILE.exists():
        return []
    try:
        with TASKS_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list) and all(isinstance(item, str) for item in data):
            return data
    except (json.JSONDecodeError, OSError):
        pass
    return []


def save_tasks(tasks: list[str]) -> None:
    """Persist the current task list to JSON."""
    try:
        with TASKS_FILE.open("w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2, ensure_ascii=False)
    except OSError as exc:
        messagebox.showerror("Save failed", f"Could not write tasks file:\n{exc}")


class TodoApp:
    """Main window: listbox for tasks, entry for text, and action buttons."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("To-Do List")
        self.root.minsize(420, 360)
        self.root.geometry("520x420")

        # In-memory list mirrors the listbox order
        self.tasks: list[str] = load_tasks()

        self._build_ui()
        self._refresh_listbox()

        # Save when the user closes the window (X button)
        self.root.protocol("WM_DELETE_WINDOW", self._on_quit)

        # Enter key in the entry field adds a new task quickly
        self.entry.bind("<Return>", lambda e: self.add_task())

    def _build_ui(self) -> None:
        """Lay out frames, labels, listbox, entry, and buttons."""
        # --- Header ---
        header = tk.Frame(self.root, padx=10, pady=8)
        header.pack(fill=tk.X)
        title = tk.Label(header, text="My To-Do List", font=("Segoe UI", 16, "bold"))
        title.pack(anchor=tk.W)
        subtitle = tk.Label(
            header,
            text="Add tasks below. Select a task to update or delete it.",
            font=("Segoe UI", 9),
            fg="#555555",
        )
        subtitle.pack(anchor=tk.W, pady=(4, 0))

        # --- Task list (scrollable) ---
        list_frame = tk.LabelFrame(self.root, text=" Tasks ", padx=8, pady=8)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 8))

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            font=("Segoe UI", 10),
            selectmode=tk.SINGLE,
            activestyle="dotbox",
        )
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox.yview)

        # Double-click loads the task into the entry for editing
        self.listbox.bind("<Double-Button-1>", self._load_selection_to_entry)

        # --- Input and actions ---
        input_frame = tk.LabelFrame(self.root, text=" New / edit task ", padx=8, pady=8)
        input_frame.pack(fill=tk.X, padx=10, pady=(0, 8))

        self.entry = tk.Entry(input_frame, font=("Segoe UI", 10))
        self.entry.pack(fill=tk.X, pady=(0, 8))

        btn_row = tk.Frame(input_frame)
        btn_row.pack(fill=tk.X)

        add_btn = tk.Button(btn_row, text="Add", width=10, command=self.add_task)
        add_btn.pack(side=tk.LEFT, padx=(0, 6))

        update_btn = tk.Button(btn_row, text="Update", width=10, command=self.update_task)
        update_btn.pack(side=tk.LEFT, padx=(0, 6))

        delete_btn = tk.Button(btn_row, text="Delete", width=10, command=self.delete_task)
        delete_btn.pack(side=tk.LEFT)

    def _refresh_listbox(self) -> None:
        """Rebuild listbox contents from self.tasks."""
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            self.listbox.insert(tk.END, task)

    def _current_selection_index(self) -> int | None:
        """Return the selected list index, or None if nothing is selected."""
        selection = self.listbox.curselection()
        if not selection:
            return None
        return int(selection[0])

    def _load_selection_to_entry(self, event: tk.Event | None = None) -> None:
        """Copy the selected task text into the entry (used on double-click)."""
        idx = self._current_selection_index()
        if idx is None:
            return
        self.entry.delete(0, tk.END)
        self.entry.insert(0, self.tasks[idx])
        self.entry.focus_set()

    def add_task(self) -> None:
        """Append a new task from the entry field."""
        text = self.entry.get().strip()
        if not text:
            messagebox.showinfo("Add task", "Please type a task before clicking Add.")
            return
        self.tasks.append(text)
        self._refresh_listbox()
        self.listbox.selection_clear(0, tk.END)
        self.listbox.selection_set(tk.END)
        self.listbox.see(tk.END)
        self.entry.delete(0, tk.END)
        save_tasks(self.tasks)

    def update_task(self) -> None:
        """Replace the selected task with the text in the entry field."""
        idx = self._current_selection_index()
        if idx is None:
            messagebox.showinfo("Update task", "Select a task in the list first.")
            return
        text = self.entry.get().strip()
        if not text:
            messagebox.showinfo("Update task", "The task text cannot be empty.")
            return
        self.tasks[idx] = text
        self._refresh_listbox()
        self.listbox.selection_set(idx)
        self.listbox.see(idx)
        save_tasks(self.tasks)

    def delete_task(self) -> None:
        """Remove the selected task after confirmation."""
        idx = self._current_selection_index()
        if idx is None:
            messagebox.showinfo("Delete task", "Select a task in the list first.")
            return
        task_preview = self.tasks[idx][:80] + ("…" if len(self.tasks[idx]) > 80 else "")
        if not messagebox.askyesno("Delete task", f"Remove this task?\n\n{task_preview}"):
            return
        del self.tasks[idx]
        self._refresh_listbox()
        self.entry.delete(0, tk.END)
        save_tasks(self.tasks)

    def _on_quit(self) -> None:
        """Save tasks and close the application."""
        save_tasks(self.tasks)
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    TodoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
