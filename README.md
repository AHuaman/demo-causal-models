# causal-credit

Repositorio de una sesión de inferencia causal de unas 4 horas, la Parte 4 de un curso de posgrado en ciencia de datos. Ocho notebooks enseñan a distinguir una pregunta predictiva de una causal y a estimar el efecto de una decisión de crédito con ajuste por covariables, Double ML, regresión discontinua y diferencias en diferencias, cada método con sus supuestos y las formas en que falla.

Los datos son simulados y el banco es ficticio. Un simulador con semilla fija genera los clientes, las campañas y la verdad que en tu trabajo nunca verías, para que puedas comparar cada estimación con el efecto real. Ningún número describe a una institución, un programa o una economía reales.

## Inicio rápido

1. Instala uv, si no lo tienes de las partes anteriores del curso. uv descarga Python 3.13 por ti.

   macOS:

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   Windows (PowerShell):

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. Crea tu copia del repositorio. Entra a https://github.com/AHuaman/demo-causal-models, pulsa **Use this template**, elige **Create a new repository** y clónalo.
3. En la raíz de tu repositorio, instala las dependencias y revisa el entorno.

   ```bash
   uv sync
   uv run python -m causal_credit.doctor
   ```

`doctor` revisa la versión de Python y que cada librería importe, y marca con `✗` lo que falla. Ejecútalo antes de clase. La primera importación de DoWhy en un entorno nuevo es lenta, 51 s en la Mac del instructor, y `doctor` la hace por ti para que no pase en clase. Esa primera vez DoWhy también imprime varios `SyntaxWarning` sobre sus propios archivos. No son errores. Cuando no muestre ninguna `✗`, abre Jupyter con `uv run jupyter notebook` y empieza por el notebook 01.

## Agenda

| # | Bloque | Tiempo |
| --- | --- | --- |
| 0 | Preparación (`uv sync`, `doctor`) | antes de clase |
| 1 | [SHAP no es causal](notebooks/01_shap_no_es_causal.ipynb) | 20 min |
| 2 | [¿Predicción o causalidad?](notebooks/02_prediccion_o_causalidad.ipynb) | 25 min |
| 3 | [DAGs y controles](notebooks/03_dags_y_controles.ipynb) | 35 min |
| | Pausa | 10 min |
| 4 | [Ajuste, IPW y AIPW](notebooks/04_ajuste_ipw_aipw.ipynb) | 35 min |
| 5 | [Double ML](notebooks/05_double_ml.ipynb) | 30 min |
| 6 | [Refutación y sensibilidad](notebooks/06_refutacion_y_sensibilidad.ipynb) | 25 min |
| 7 | [Regresión discontinua](notebooks/07_regresion_discontinua.ipynb) | 25 min, si hay tiempo |
| 8 | [Diferencias en diferencias](notebooks/08_diferencias_en_diferencias.ipynb) | 30 min, si hay tiempo |
| 9 | Cierre con el [mapa de decisión](docs/mapa-de-decision.md) | 10 min |

Los notebooks están guardados con sus salidas, así que puedes leerlos sin ejecutarlos. Ninguno depende de otro. En la Mac del instructor, el más lento, el 06, tardó 52 s de punta a punta.

## Documentos

- El [mapa de decisión](docs/mapa-de-decision.md) te ayuda a elegir un método ante una pregunta nueva, con su supuesto principal y el notebook donde lo viste. Es la hoja para llevarte.
- Las [lecturas](docs/lecturas.md) son libros y artículos para seguir, cada uno con una línea sobre para qué leerlo.
- La [guía del instructor](docs/guia-instructor.md) tiene la agenda con tiempos medidos, la preparación previa, qué recortar, los planes B y las respuestas de los ejercicios.

## Pruebas

```bash
uv run pytest
uv run pytest -m slow
```

El primer comando corre las pruebas rápidas del paquete y tardó 11 s. El segundo ejecuta los ocho notebooks de punta a punta y revisa que cada lección se cumpla. Tardó 102 s en la Mac del instructor con DoWhy ya compilado, y 162 s en un entorno recién creado. Los más lentos son el notebook 06, con 52 s, y el 05, con 25 s.

## Librerías

DoWhy, DoubleML, rdrobust, rddensity, pyfixest, moderndid, LightGBM, XGBoost, SHAP, scikit-learn, statsmodels, pandas, networkx y matplotlib, con uv para el entorno.
