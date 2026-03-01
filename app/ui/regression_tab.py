import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from app.models.linear_regression import linear_regression_least_squares, mse_for_line
from app.utils.converters import to_float


class RegressionTab(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        self.reg_xs = []
        self.reg_ys = []
        self.reg_b0 = None
        self.reg_b1 = None

        self.predict_x_var = tk.StringVar(value="")

        self._build_regression_tab()

    def _build_regression_tab(self):
        container = ttk.Frame(self, style="Panel.TFrame")
        container.pack(fill="both", expand=True, padx=20, pady=20)
        container.columnconfigure(0, minsize=310)
        container.columnconfigure(1, weight=1)
        container.rowconfigure(0, weight=1)

        controls = ttk.Frame(container, style="Panel.TFrame")
        controls.grid(row=0, column=0, sticky="nsew", padx=(0, 14))

        chart_card = ttk.Frame(container, style="Card.TFrame", padding=12)
        chart_card.grid(row=0, column=1, sticky="nsew")

        ttk.Label(controls, text="Regresion lineal", style="Title.TLabel").pack(anchor="w", pady=(0, 10))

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
            command=self.reg_use_loaded_csv,
        ).pack(fill="x", pady=(0, 8))

        ttk.Button(
            model_frame,
            text="Entrenar modelo",
            style="Accent.TButton",
            width=24,
            command=self.reg_fit,
        ).pack(fill="x")

        result_frame = ttk.LabelFrame(
            controls,
            text="Resultado del modelo",
            style="Card.TLabelframe",
            padding=12,
        )
        result_frame.pack(fill="x", pady=(0, 12))

        self.reg_result_lbl = ttk.Label(result_frame, text="Modelo no entrenado", style="Card.TLabel")
        self.reg_result_lbl.pack(anchor="w")

        predict_frame = ttk.LabelFrame(
            controls,
            text="Prediccion",
            style="Card.TLabelframe",
            padding=12,
        )
        predict_frame.pack(fill="x")

        ttk.Label(predict_frame, text="Valor de X", style="Card.TLabel").pack(anchor="w")
        ttk.Entry(predict_frame, textvariable=self.predict_x_var).pack(fill="x", pady=(4, 8))

        ttk.Button(
            predict_frame,
            text="Predecir Y",
            style="Primary.TButton",
            width=24,
            command=self.reg_predict,
        ).pack(fill="x", pady=(0, 8))

        self.reg_predict_lbl = ttk.Label(predict_frame, text="Sin prediccion", style="Card.TLabel")
        self.reg_predict_lbl.pack(anchor="w")

        fig = Figure(figsize=(6.6, 4.2), dpi=100)
        self.reg_ax = fig.add_subplot(111)
        self.reg_canvas = FigureCanvasTkAgg(fig, master=chart_card)
        self.reg_canvas.get_tk_widget().pack(fill="both", expand=True)

        self.reg_draw()

    def reg_use_loaded_csv(self):
        if not self.app.csv_rows:
            messagebox.showwarning("Sin datos", "Primero carga un archivo CSV en la pestana de datos.")
            return

        xs = []
        ys = []

        try:
            for row in self.app.csv_rows:
                xs.append(to_float(row["x"]))
                ys.append(to_float(row["y"]))
        except KeyError:
            messagebox.showerror("Columnas faltantes", "El CSV debe incluir columnas llamadas 'x' y 'y'.")
            return
        except ValueError:
            messagebox.showerror("Dato invalido", "Se encontraron valores no numericos en 'x' o 'y'.")
            return

        if len(xs) < 2:
            messagebox.showwarning("Pocos datos", "Se necesitan al menos 2 puntos para entrenar regresion.")
            return

        self.reg_xs = xs
        self.reg_ys = ys
        self.reg_b0 = None
        self.reg_b1 = None

        self.reg_result_lbl.config(text=f"Datos listos: {len(xs)} puntos cargados")
        self.reg_predict_lbl.config(text="Sin prediccion")
        self.reg_draw()

    def reg_fit(self):
        if len(self.reg_xs) < 2:
            messagebox.showwarning("Sin datos", "Carga datos validos antes de entrenar el modelo.")
            return

        try:
            b0, b1 = linear_regression_least_squares(self.reg_xs, self.reg_ys)
            mse = mse_for_line(self.reg_xs, self.reg_ys, b0, b1)
        except ValueError as exc:
            messagebox.showerror("No se pudo entrenar", str(exc))
            return

        self.reg_b0 = b0
        self.reg_b1 = b1

        self.reg_result_lbl.config(text=f"y = {b0:.4f} + {b1:.4f}x | MSE = {mse:.4f}")
        self.reg_draw(b0, b1)

    def reg_predict(self):
        if self.reg_b0 is None or self.reg_b1 is None:
            messagebox.showwarning("Modelo no entrenado", "Primero entrena el modelo para poder predecir Y.")
            return

        raw_x = self.predict_x_var.get().strip()
        if not raw_x:
            messagebox.showwarning("Dato faltante", "Ingresa un valor de X para calcular la prediccion.")
            return

        try:
            x_val = to_float(raw_x)
        except ValueError:
            messagebox.showerror("Valor invalido", "X debe ser un numero valido.")
            return

        y_pred = self.reg_b0 + self.reg_b1 * x_val
        self.reg_predict_lbl.config(text=f"Para X = {x_val:.4f} -> Y = {y_pred:.4f}")

    def reg_draw(self, b0=None, b1=None):
        self.reg_ax.clear()
        self.reg_ax.set_facecolor("white")
        self.reg_ax.grid(True, linestyle="--", linewidth=0.8, color="#a2aabc", alpha=0.35)

        self.reg_ax.set_title("Dispersion y recta de regresion", fontsize=11, color="#2f3a56", pad=10)
        self.reg_ax.set_xlabel("X", color="#5d677d")
        self.reg_ax.set_ylabel("Y", color="#5d677d")

        if not self.reg_xs:
            self.reg_ax.text(
                0.5,
                0.5,
                "Carga datos para visualizar la grafica",
                ha="center",
                va="center",
                color="#6c758d",
                transform=self.reg_ax.transAxes,
            )
            self.reg_canvas.draw()
            return

        self.reg_ax.scatter(
            self.reg_xs,
            self.reg_ys,
            color="#4e73df",
            edgecolors="#ffffff",
            linewidths=0.8,
            s=45,
            label="Puntos",
        )

        if b0 is None:
            b0 = self.reg_b0
            b1 = self.reg_b1

        if b0 is not None and b1 is not None:
            x_min = min(self.reg_xs)
            x_max = max(self.reg_xs)
            self.reg_ax.plot(
                [x_min, x_max],
                [b0 + b1 * x_min, b0 + b1 * x_max],
                color="#e74a3b",
                linewidth=2.3,
                label="Recta",
            )

        self.reg_ax.legend(loc="best")
        self.reg_canvas.draw()
