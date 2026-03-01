import os
from tkinter import filedialog, messagebox
from tkinter import ttk

from app.services.csv_service import read_csv_file


class LoaderTab(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self._build_loader_tab()

    def _build_loader_tab(self):
        container = ttk.Frame(self, style="Panel.TFrame")
        container.pack(fill="both", expand=True, padx=20, pady=20)

        ttk.Label(container, text="Panel de carga de datos", style="Title.TLabel").pack(anchor="w", pady=(0, 10))

        top_card = ttk.Frame(container, style="Card.TFrame", padding=14)
        top_card.pack(fill="x", pady=(0, 12))

        self.load_button = ttk.Button(
            top_card,
            text="Cargar CSV",
            style="Primary.TButton",
            width=22,
            command=self.load_csv,
        )
        self.load_button.pack(side="left")

        self.loader_info = ttk.Label(top_card, text="Selecciona un archivo para comenzar.", style="Card.TLabel")
        self.loader_info.pack(side="left", padx=14)

        table_card = ttk.Frame(container, style="Card.TFrame", padding=10)
        table_card.pack(fill="both", expand=True)

        tree_wrap = ttk.Frame(table_card, style="Card.TFrame")
        tree_wrap.pack(fill="both", expand=True)

        self.tree = ttk.Treeview(tree_wrap, show="headings")
        vsb = ttk.Scrollbar(tree_wrap, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(tree_wrap, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        tree_wrap.columnconfigure(0, weight=1)
        tree_wrap.rowconfigure(0, weight=1)

    def load_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if not path:
            return

        try:
            headers, rows = read_csv_file(path)
        except Exception as exc:
            messagebox.showerror("Error al cargar", f"No se pudo leer el CSV.\nDetalle: {exc}")
            return

        if not headers:
            messagebox.showwarning("CSV sin encabezados", "El archivo no contiene encabezados validos.")
            return

        self.app.csv_headers = headers
        self.app.csv_rows = rows

        filename = os.path.basename(path)
        self.loader_info.config(text=f"{filename}: {len(rows)} registros cargados")

        self.tree.delete(*self.tree.get_children())
        self.tree["columns"] = headers

        for h in headers:
            self.tree.heading(h, text=h)
            self.tree.column(h, anchor="center", width=140, minwidth=100)

        for row in rows[:300]:
            self.tree.insert("", "end", values=[row.get(h, "") for h in headers])
