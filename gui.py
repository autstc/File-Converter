import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

from converter.filetype import compatible_targets, extension, supported_extensions
from converter.registry import get_converter


class ConverterGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Nexus File Converter")
        self.root.geometry("560x320")
        self.root.resizable(False, False)

        self.source_path = tk.StringVar()
        self.target_path = tk.StringVar()
        self.target_ext_var = tk.StringVar()

        self._build_ui()

    def _build_ui(self):
        frame = tk.Frame(self.root, padx=16, pady=16)
        frame.pack(fill=tk.BOTH, expand=True)

        tk.Label(frame, text="Source file:", anchor="w").grid(row=0, column=0, sticky="w")
        source_entry = tk.Entry(frame, textvariable=self.source_path, width=54)
        source_entry.grid(row=1, column=0, columnspan=2, sticky="w")
        tk.Button(frame, text="Browse…", width=12, command=self._browse_source).grid(row=1, column=2, padx=8)

        tk.Label(frame, text="Target file:", anchor="w").grid(row=2, column=0, sticky="w", pady=(12, 0))
        target_entry = tk.Entry(frame, textvariable=self.target_path, width=54)
        target_entry.grid(row=3, column=0, columnspan=2, sticky="w")
        tk.Button(frame, text="Browse…", width=12, command=self._browse_target).grid(row=3, column=2, padx=8)

        tk.Label(frame, text="Target format:", anchor="w").grid(row=4, column=0, sticky="w", pady=(12, 0))
        self.target_menu = tk.OptionMenu(frame, self.target_ext_var, "")
        self.target_menu.config(width=12)
        self.target_menu.grid(row=5, column=0, sticky="w")

        tk.Button(frame, text="Convert", width=16, bg="#4a90e2", fg="white", command=self._convert).grid(
            row=5, column=2, padx=8
        )

        self.status_label = tk.Label(frame, text="Supported formats: " + ", ".join(supported_extensions()), wraplength=520, justify="left")
        self.status_label.grid(row=6, column=0, columnspan=3, pady=(16, 0), sticky="w")

        self.source_path.trace_add("write", lambda *_: self._update_target_options())

    def _browse_source(self):
        path = filedialog.askopenfilename(title="Select source file", filetypes=[("All supported", "*.*")])
        if path:
            self.source_path.set(path)

    def _browse_target(self):
        default_ext = self.target_ext_var.get() or ""
        file_name = Path(self.source_path.get()).stem if self.source_path.get() else "output"
        path = filedialog.asksaveasfilename(
            title="Choose target file",
            initialfile=file_name + default_ext,
            defaultextension=default_ext,
            filetypes=[("All supported", "*.*")],
        )
        if path:
            if default_ext and not Path(path).suffix:
                path = path + default_ext
            self.target_path.set(path)

    def _update_target_options(self):
        source_ext = extension(self.source_path.get()) if self.source_path.get() else ""
        targets = sorted(compatible_targets(source_ext))
        menu = self.target_menu["menu"]
        menu.delete(0, "end")

        if not targets:
            self.target_ext_var.set("")
            menu.add_command(label="No compatible targets", command=lambda: None)
            return

        self.target_ext_var.set(targets[0])
        for ext in targets:
            menu.add_command(label=ext, command=lambda value=ext: self.target_ext_var.set(value))

    def _convert(self):
        source_path = self.source_path.get().strip()
        target_path = self.target_path.get().strip()

        if not source_path or not target_path:
            messagebox.showwarning("Missing file", "Please choose both source and target files.")
            return

        source_ext = extension(source_path)
        target_ext = extension(target_path)

        if not source_ext or not target_ext:
            messagebox.showwarning("Invalid file", "Both files must have valid extensions.")
            return

        try:
            converter = get_converter(source_ext, target_ext)
            converter.convert(source_path, target_path)
            messagebox.showinfo("Success", f"Converted:\n{Path(source_path).name} → {Path(target_path).name}")
        except Exception as error:
            messagebox.showerror("Conversion failed", str(error))

    def run(self):
        self.root.mainloop()


def launch_gui():
    ConverterGUI().run()


if __name__ == "__main__":
    launch_gui()
