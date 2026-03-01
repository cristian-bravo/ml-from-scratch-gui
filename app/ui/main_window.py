import tkinter as tk
from tkinter import ttk

from app.ui.knn_tab import KNNTab
from app.ui.loader_tab import LoaderTab
from app.ui.regression_tab import RegressionTab


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Regresion Lineal y KNN")
        self.geometry("1180x700")
        self.minsize(980, 620)
        self.configure(bg="#f5f6fa")

        self._setup_styles()

        self.csv_headers = []
        self.csv_rows = []

        self._build_ui()

    def _setup_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure("TFrame", background="#f5f6fa")
        style.configure("Card.TFrame", background="#ffffff")
        style.configure("Panel.TFrame", background="#f5f6fa")

        style.configure("TLabel", background="#f5f6fa", foreground="#2f3a56", font=("Segoe UI", 10))
        style.configure("Card.TLabel", background="#ffffff", foreground="#2f3a56", font=("Segoe UI", 10))
        style.configure("Title.TLabel", background="#f5f6fa", foreground="#2f3a56", font=("Segoe UI", 11, "bold"))

        style.configure(
            "Card.TLabelframe",
            background="#ffffff",
            bordercolor="#dfe3ec",
            borderwidth=1,
            relief="solid",
        )
        style.configure(
            "Card.TLabelframe.Label",
            background="#ffffff",
            foreground="#2f3a56",
            font=("Segoe UI", 10, "bold"),
        )

        style.configure("TEntry", fieldbackground="#ffffff", bordercolor="#d6dbe6", padding=6)

        style.configure("TButton", font=("Segoe UI", 10), padding=(10, 7))

        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 10, "bold"),
            foreground="#ffffff",
            background="#4e73df",
            borderwidth=0,
            padding=(12, 8),
        )
        style.map(
            "Primary.TButton",
            background=[("active", "#3f63cf"), ("pressed", "#3657ba"), ("disabled", "#9eaad1")],
            foreground=[("disabled", "#eef1f8"), ("!disabled", "#ffffff")],
        )

        style.configure(
            "Accent.TButton",
            font=("Segoe UI", 10, "bold"),
            foreground="#ffffff",
            background="#e74a3b",
            borderwidth=0,
            padding=(12, 8),
        )
        style.map(
            "Accent.TButton",
            background=[("active", "#d53f31"), ("pressed", "#c3362a"), ("disabled", "#e4a39c")],
            foreground=[("disabled", "#f8eeec"), ("!disabled", "#ffffff")],
        )

        style.configure("Treeview", rowheight=24, font=("Segoe UI", 9))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#eef1f8")

        style.configure("TNotebook", background="#f5f6fa", borderwidth=0)
        style.configure(
            "TNotebook.Tab",
            padding=[16, 8],
            font=("Segoe UI", 10, "bold"),
            borderwidth=0,
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", "#ffffff"), ("!selected", "#e9edf5")],
            foreground=[("selected", "#2f3a56"), ("!selected", "#6c758d")],
        )

    def _build_ui(self):
        root_container = ttk.Frame(self, style="Panel.TFrame")
        root_container.pack(fill="both", expand=True, padx=16, pady=16)

        notebook = ttk.Notebook(root_container)
        notebook.pack(fill="both", expand=True)

        self.tab_loader = LoaderTab(notebook, self)
        self.tab_reg = RegressionTab(notebook, self)
        self.tab_knn = KNNTab(notebook, self)

        notebook.add(self.tab_loader, text="Carga de datos")
        notebook.add(self.tab_reg, text="Regresion lineal")
        notebook.add(self.tab_knn, text="KNN")
