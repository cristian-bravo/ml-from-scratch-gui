import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from app.models.knn import euclidean_distance, knn_predict
from app.utils.converters import to_float


class KNNTab(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.distance_fn = euclidean_distance
        self.predict_fn = knn_predict

        self.knn_points = []
        self.knn_prediction = None

        self.k_var = tk.StringVar(value="3")
        self.query_x_var = tk.StringVar(value="")
        self.query_y_var = tk.StringVar(value="")

        self._build_knn_tab()

    def _build_knn_tab(self):
        container = ttk.Frame(self, style="Panel.TFrame")
        container.pack(fill="both", expand=True, padx=20, pady=20)
        container.columnconfigure(0, minsize=310)
        container.columnconfigure(1, weight=1)
        container.rowconfigure(0, weight=1)

        controls = ttk.Frame(container, style="Panel.TFrame")
        controls.grid(row=0, column=0, sticky="nsew", padx=(0, 14))

        chart_card = ttk.Frame(container, style="Card.TFrame", padding=12)
        chart_card.grid(row=0, column=1, sticky="nsew")

        ttk.Label(controls, text="Clasificacion KNN", style="Title.TLabel").pack(anchor="w", pady=(0, 10))

        model_frame = ttk.LabelFrame(
            controls,
            text="Configuracion del modelo",
            style="Card.TLabelframe",
            padding=12,
        )
        model_frame.pack(fill="x", pady=(0, 12))

        ttk.Button(
            model_frame,
            text="Usar datos cargados",
            style="Primary.TButton",
            width=24,
            command=self.knn_use_loaded_csv,
        ).pack(fill="x", pady=(0, 8))

        ttk.Label(model_frame, text="Valor de K", style="Card.TLabel").pack(anchor="w")
        ttk.Entry(model_frame, textvariable=self.k_var).pack(fill="x", pady=(4, 0))

        classify_frame = ttk.LabelFrame(
            controls,
            text="Clasificacion de nuevo punto",
            style="Card.TLabelframe",
            padding=12,
        )
        classify_frame.pack(fill="x", pady=(0, 12))

        ttk.Label(classify_frame, text="X", style="Card.TLabel").pack(anchor="w")
        ttk.Entry(classify_frame, textvariable=self.query_x_var).pack(fill="x", pady=(4, 8))

        ttk.Label(classify_frame, text="Y", style="Card.TLabel").pack(anchor="w")
        ttk.Entry(classify_frame, textvariable=self.query_y_var).pack(fill="x", pady=(4, 8))

        ttk.Button(
            classify_frame,
            text="Clasificar punto",
            style="Accent.TButton",
            width=24,
            command=self.knn_classify_point,
        ).pack(fill="x")

        result_frame = ttk.LabelFrame(
            controls,
            text="Resultado",
            style="Card.TLabelframe",
            padding=12,
        )
        result_frame.pack(fill="x")

        self.knn_result_lbl = ttk.Label(result_frame, text="Sin clasificacion", style="Card.TLabel")
        self.knn_result_lbl.pack(anchor="w")

        fig = Figure(figsize=(6.6, 4.2), dpi=100)
        self.knn_ax = fig.add_subplot(111)
        self.knn_canvas = FigureCanvasTkAgg(fig, master=chart_card)
        self.knn_canvas.get_tk_widget().pack(fill="both", expand=True)

        self.knn_draw()

    def _get_valid_k(self):
        raw_k = self.k_var.get().strip()
        if not raw_k:
            raise ValueError("K es obligatorio.")

        try:
            k_val = int(raw_k)
        except ValueError as exc:
            raise ValueError("K debe ser un numero entero.") from exc

        if k_val <= 0:
            raise ValueError("K debe ser mayor que 0.")

        if self.knn_points and k_val > len(self.knn_points):
            raise ValueError(f"K debe ser menor o igual al numero de puntos ({len(self.knn_points)}).")

        return k_val

    def knn_use_loaded_csv(self):
        if not self.app.csv_rows:
            messagebox.showwarning("Sin datos", "Primero carga un archivo CSV en la pestana de datos.")
            return

        points = []

        try:
            for row in self.app.csv_rows:
                x_val = to_float(row["x"])
                y_val = to_float(row["y"])
                label = str(row["label"]).strip()
                if not label:
                    raise ValueError("Etiqueta vacia")
                points.append((x_val, y_val, label))
        except KeyError:
            messagebox.showerror("Columnas faltantes", "El CSV debe incluir columnas 'x', 'y' y 'label'.")
            return
        except ValueError:
            messagebox.showerror("Datos invalidos", "Verifica que x e y sean numericos y label no este vacio.")
            return

        if not points:
            messagebox.showwarning("Sin puntos", "No se encontraron puntos validos para KNN.")
            return

        self.knn_points = points
        self.knn_prediction = None
        self.knn_result_lbl.config(text=f"Datos listos: {len(points)} puntos cargados")

        try:
            self._get_valid_k()
        except ValueError as exc:
            messagebox.showwarning("K invalido", str(exc))

        self.knn_draw()

    def knn_classify_point(self):
        if not self.knn_points:
            messagebox.showwarning("Sin datos", "Carga datos antes de clasificar un nuevo punto.")
            return

        try:
            k_val = self._get_valid_k()
        except ValueError as exc:
            messagebox.showerror("K invalido", str(exc))
            return

        raw_x = self.query_x_var.get().strip()
        raw_y = self.query_y_var.get().strip()

        if not raw_x or not raw_y:
            messagebox.showwarning("Datos incompletos", "Ingresa valores para X y Y.")
            return

        try:
            x_val = to_float(raw_x)
            y_val = to_float(raw_y)
        except ValueError:
            messagebox.showerror("Valores invalidos", "X e Y deben ser numeros validos.")
            return

        try:
            pred_label = self.predict_fn(self.knn_points, (x_val, y_val), k_val)
        except ValueError as exc:
            messagebox.showerror("No se pudo clasificar", str(exc))
            return

        self.knn_prediction = (x_val, y_val, pred_label)
        self.knn_result_lbl.config(text=f"Clase asignada: {pred_label}")
        self.knn_draw()

    def knn_draw(self):
        self.knn_ax.clear()
        self.knn_ax.set_facecolor("white")
        self.knn_ax.grid(True, linestyle="--", linewidth=0.8, color="#a2aabc", alpha=0.35)

        self.knn_ax.set_title("Puntos por clase", fontsize=11, color="#2f3a56", pad=10)
        self.knn_ax.set_xlabel("X", color="#5d677d")
        self.knn_ax.set_ylabel("Y", color="#5d677d")

        if not self.knn_points:
            self.knn_ax.text(
                0.5,
                0.5,
                "Carga datos para visualizar la grafica KNN",
                ha="center",
                va="center",
                color="#6c758d",
                transform=self.knn_ax.transAxes,
            )
            self.knn_canvas.draw()
            return

        grouped = {}
        for x_val, y_val, label in self.knn_points:
            grouped.setdefault(label, []).append((x_val, y_val))

        palette = ["#4e73df", "#1cc88a", "#f6c23e", "#36b9cc", "#e74a3b", "#858796", "#fd7e14"]

        for idx, label in enumerate(sorted(grouped.keys())):
            pts = grouped[label]
            xs = [point[0] for point in pts]
            ys = [point[1] for point in pts]
            self.knn_ax.scatter(
                xs,
                ys,
                label=label,
                color=palette[idx % len(palette)],
                edgecolors="#ffffff",
                linewidths=0.8,
                s=45,
            )

        if self.knn_prediction is not None:
            pred_x, pred_y, pred_label = self.knn_prediction
            self.knn_ax.scatter(
                [pred_x],
                [pred_y],
                label=f"Nuevo: {pred_label}",
                marker="x",
                color="#111111",
                s=140,
                linewidths=2.2,
            )

        self.knn_ax.legend(loc="best")
        self.knn_canvas.draw()
