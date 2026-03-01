# ml-from-scratch-gui

Aplicación de escritorio en Tkinter para cargar datos CSV y visualizar dos módulos de ML desde cero: regresión lineal por mínimos cuadrados y visualización de datos para KNN.

## Arquitectura

- `app/ui/`: interfaz gráfica dividida por pestañas (`main_window`, `loader_tab`, `regression_tab`, `knn_tab`).
- `app/models/`: funciones matemáticas puras (`linear_regression.py`, `knn.py`).
- `app/services/`: acceso a datos CSV (`csv_service.py`).
- `app/utils/`: utilidades de conversión (`converters.py`).
- `main.py`: punto de entrada de la aplicación.

## Ejecución

1. Instala dependencias:
   `pip install -r requirements.txt`
2. Ejecuta:
   `python main.py`
