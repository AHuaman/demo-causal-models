# Guía del instructor

Guía para dictar la Parte 4 del curso, inferencia causal. Los datos de todos los notebooks son simulados y el banco es ficticio.

## Agenda

La parte central, los bloques 1 a 6 y el cierre, dura unas 3 h 10 min con la pausa. Con los bloques 7 y 8 llega a unas 4 h 5 min. La columna "Ejecución" es lo que tarda el notebook completo de punta a punta, medido con `uv run pytest -m slow --durations=0` en la Mac del instructor (Apple M5 Pro, Python 3.13), con DoWhy ya compilado por `doctor`. En otras máquinas variará.

| # | Bloque | Notebook | Tiempo en clase | Ejecución | Mitad |
| --- | --- | --- | --- | --- | --- |
| 0 | Preparación (`uv sync`, `doctor`) | | antes de clase | | |
| 1 | SHAP no es causal | [01](../notebooks/01_shap_no_es_causal.ipynb) | 20 min | 3.8 s | central |
| 2 | ¿Predicción o causalidad? | [02](../notebooks/02_prediccion_o_causalidad.ipynb) | 25 min | 1.7 s | central |
| 3 | DAGs y controles | [03](../notebooks/03_dags_y_controles.ipynb) | 35 min | 2.9 s | central |
| | Pausa | | 10 min | | |
| 4 | Ajuste, IPW y AIPW | [04](../notebooks/04_ajuste_ipw_aipw.ipynb) | 35 min | 4.7 s | central |
| 5 | Double ML | [05](../notebooks/05_double_ml.ipynb) | 30 min | 25.3 s | central |
| 6 | Refutación y sensibilidad | [06](../notebooks/06_refutacion_y_sensibilidad.ipynb) | 25 min | 52.5 s | central |
| 7 | Regresión discontinua | [07](../notebooks/07_regresion_discontinua.ipynb) | 25 min | 5.3 s | si hay tiempo |
| 8 | Diferencias en diferencias | [08](../notebooks/08_diferencias_en_diferencias.ipynb) | 30 min | 3.6 s | si hay tiempo |
| 9 | Cierre con el [mapa de decisión](mapa-de-decision.md) | | 10 min | | central |

En el cierre, junto con el mapa de decisión, vuelve a mostrar el gráfico de estimaciones frente a la verdad del notebook 05. Hace de gráfico final de la sesión, porque los notebooks no acumulan resultados de un archivo a otro.

Los ocho notebooks juntos, `uv run pytest -m slow`, tardaron 102 s. Los notebooks 05 y 06 son los únicos que hacen esperar, y casi todo el tiempo se va en una celda de cada uno. Según los tiempos por celda que guardó la última ejecución de cada notebook, el barrido de semillas de "La brecha que queda" tardó 14.8 s en el 05 y 31.8 s en el 06, y el gráfico de contornos del 06 tardó 8.7 s. Lanza esas celdas y sigue hablando de la anterior mientras corren.

En un entorno recién creado los tiempos suben. En la misma Mac, con un `.venv` nuevo, la suite tardó 162 s. El notebook 01 pasó de 3.8 a 11.9 s y el 03 de 2.9 a 9.7 s. Ese es el caso del CI. El job `notebooks` tiene un límite de 15 min, con margen para un runner más lento que la Mac, la instalación del entorno y la primera importación de DoWhy. En la misma situación, `doctor` tardó 60 s, 51.2 s de ellos en importar DoWhy. La segunda vez tardó 2.2 s, con DoWhy en 1.5 s. Las pruebas rápidas, `uv run pytest`, tardaron 11 s.

## Antes de clase

- [ ] Fusiona el trabajo en `main` de `AHuaman/demo-causal-models`. "Use this template" copia solo la rama por defecto.
- [ ] Haz público el repositorio (**Settings**, **General**, **Danger Zone**, **Change visibility**) o da acceso de lectura a los estudiantes. Hoy es privado, y una plantilla privada solo la ve quien tiene acceso.
- [ ] Marca `AHuaman/demo-causal-models` como repositorio plantilla (**Settings**, **General**, casilla **Template repository**). Sin esto los estudiantes no ven el botón **Use this template**.
- [ ] Envía el enlace del repositorio con el inicio rápido del README unos días antes. Los estudiantes ya tienen uv de las partes anteriores.
- [ ] Pide a cada estudiante que, en la raíz de su repositorio, ejecute `uv sync` y después `uv run python -m causal_credit.doctor`, y que te mande la salida. Ninguna línea debe tener `✗`. `doctor` revisa la versión de Python y que cada librería importe.
- [ ] Insiste en que corran `doctor` antes de clase y no en clase. La primera vez que un entorno importa DoWhy, la importación es lenta. `doctor` hace esa importación y muestra cuánto tardó en la línea de `dowhy`. En la Mac del instructor, con un `.venv` nuevo, tardó 51.2 s, y la segunda vez 1.5 s. Esa primera vez DoWhy también imprime varios `SyntaxWarning` sobre sus propios archivos. No son errores y no aparecieron en la segunda ejecución. Avísales para que no se asusten.
- [ ] En tu propia máquina, ejecuta `uv run pytest -m slow` el día anterior. Si pasa, los ocho notebooks corren de punta a punta con las versiones de `uv.lock`.
- [ ] Revisa que la corrida de CI más reciente de `main` esté en verde, incluido el job `notebooks`. Si ese job se corta por el límite de 15 min, el runner fue más lento que la Mac. Sube `timeout-minutes` en `.github/workflows/ci.yml`.

## Qué recortar

Si vas tarde, recorta primero el bloque 8 y después el bloque 7. El cierre con el mapa de decisión va siempre, aunque tengas que dejar un bloque a medias, porque es lo que los estudiantes se llevan para elegir un método en su trabajo. Los notebooks 07 y 08 están guardados con sus salidas, así que los estudiantes pueden leerlos después por su cuenta. Las respuestas de sus ejercicios están en esta guía.

Dentro de los bloques centrales, lo que menos se pierde al acortar es el gráfico de contornos del notebook 06. Si das el bloque 7, que es de la segunda mitad, lo que menos se pierde es su variante manipulada. No recortes la sección "La brecha que queda" del notebook 06, que separa el *confounder* oculto del error de estimación.

Si el bloque 2 se alarga, deja como lectura la sección "Experimento u observación: lo que cuesta no sortear" del notebook 02. Si te queda un minuto, muestra en pantalla su tabla "La cuenta que pagas", que anuncia qué supuesto trata cada bloque de la sesión.

## Planes B

**El entorno de un estudiante falla en clase.** Los ocho notebooks están guardados con sus salidas. El estudiante abre el notebook en GitHub o en Jupyter sin ejecutarlo y sigue la clase leyendo las salidas. Después de clase, borra `.venv`, vuelve a correr `uv sync` y `doctor`, y te manda la salida.

**DoWhy tarda en importar.** Pasa la primera vez que un entorno nuevo lo importa, 51 s en la Mac del instructor y más en una laptop lenta. Si un estudiante no corrió `doctor` antes de clase, que lo corra al empezar la sesión, mientras ves el bloque 1. El notebook 03 es el primero que importa DoWhy, así que para entonces ya estará listo.

**Un notebook tarda más de lo esperado.** En una laptop lenta, los notebooks 05 y 06 tardan más que en la columna "Ejecución" de la agenda. Sigue con las salidas guardadas en pantalla mientras la celda corre. Los notebooks usan semilla fija. En la Mac del instructor, volver a ejecutar los ocho notebooks dio las mismas salidas de texto que las guardadas.

**Jupyter no encuentra el kernel.** Todos los notebooks usan el kernel `python3` que instala `ipykernel` en `.venv`. Abre Jupyter con `uv run jupyter notebook`, desde la raíz del repositorio, para que use ese entorno.

**Un número del estudiante no coincide con el del notebook.** Pregunta si cambió la semilla o editó una celda. Con la semilla del notebook y las versiones de `uv.lock`, los números se repitieron al volver a ejecutar los notebooks en la Mac del instructor. La excepción son los ejercicios del notebook 05 que dejan a DoubleML sortear sus *folds*, explicada en la respuesta del ejercicio 1 de ese notebook. En Windows no se comprobó. Si ahí cambia algún decimal, `uv run pytest -m slow` revisa que cada lección se siga cumpliendo.

## Respuestas de los ejercicios

### Notebook 01

**1. Quitar `balance_6m_pen` de las features.** Con la semilla por defecto, el SHAP medio de `limit_increase` entre los tratados del holdout pasa de -0.0923 a +0.0668 log-odds (en probabilidad, de -0.47 pp a +0.35 pp). El AUC baja poco, de 0.7990 a 0.7896. El signo cambia porque el modelo ya no condiciona en el mediador, así que el camino aumento → saldo → default vuelve a quedar dentro de `limit_increase`. Aun así no es una estimación causal. Sigue faltando `job_stability`, el modelo está afinado para AUC y no para el efecto, nadie revisó el *overlap* y el número no trae intervalo. Que el signo ahora coincida con la verdad (ATT de +1.11 pp) es una buena noticia sobre este simulador, no una garantía del método. El punto para la clase es que la respuesta de SHAP depende de qué features metiste, y esa elección la decide un argumento causal, no el AUC.

**2. Cobranza.** La primera analista tiene una pregunta predictiva. Quiere ordenar a los clientes por riesgo, y para eso basta un buen score, aunque no sepa por qué un cliente es riesgoso. La segunda tiene una pregunta causal, porque pregunta qué pasa si actúa (llamar o no llamar). Para ella el score no sirve, porque los clientes que ya reciben llamadas son distintos de los que no. Necesita un experimento (llamar al azar a una parte de la cartera) o un diseño observacional con un DAG y un estimador como los de los bloques 4 y 5. Este ejercicio anticipa el bloque 2.

### Notebook 02

**1. Cambiar la semilla.** Con `SEED = 7`, la diferencia de medias de la campaña sorteada da +0.0249 (IC 95% de +0.0166 a +0.0331) y el ATE verdadero es +0.0207, así que el intervalo lo cubre. La diferencia ingenua de la campaña observacional sigue negativa, -0.0752. Lo esperable es que el intervalo falle en cerca del 5% de las semillas, porque es un intervalo al 95%. Para comprobarlo, un bucle sobre `seed in range(200)` que llama a `simulate_limit_campaign(seed=seed, randomized=True)` y a `difference_in_means(..., "limit_increase", "default_12m")` da una cobertura de 96% (192 de 200). Si un alumno encuentra una semilla donde no cubre, es el punto para la clase. Un intervalo al 95% falla a veces por diseño, y eso no significa que el sorteo haya fallado.

**2. Ensayo objetivo para la subida de tasa.** Un ensayo razonable tiene estos componentes.

- **Elegibilidad.** Clientes que pueden pedir un préstamo personal en la ventana del estudio.
- **Estrategias.** Cotizar la tasa actual o la tasa nueva.
- **Asignación.** Al azar por cliente, o por agencia si el banco no puede cotizar dos tasas en la misma agencia.
- **Tiempo cero.** El momento de la cotización.
- **Resultado.** Si el cliente toma el préstamo dentro de un plazo fijo después de la cotización.
- **Contraste.** La diferencia en la tasa de toma entre los dos grupos.

El componente más difícil de emular con datos históricos es la asignación. Las tasas que vio cada cliente las fijó el banco según su riesgo, su segmento o el momento del mercado, y esos factores también mueven la demanda. Además, si la tasa nueva nunca se cotizó, no hay clientes comparables que la hayan visto, que es un problema de *overlap*. Una buena respuesta nombra la asignación y al menos una de estas dos razones.

### Notebook 03

Los números de estas respuestas salen de AIPW con modelos logísticos (`fit_nuisances(..., learner="logistic")` y `aipw_estimate`), con `COVARIATES` como conjunto backdoor, igual que en el notebook. Este fragmento los reproduce para cualquier semilla.

```python
import numpy as np

from causal_credit.estimators import aipw_estimate, fit_nuisances
from causal_credit.simulation import COVARIATES, simulate_limit_campaign

T, Y = "limit_increase", "default_12m"


def aipw(data, covariates):
    nuis = fit_nuisances(data, T, Y, covariates, learner="logistic")
    return aipw_estimate(data[Y].to_numpy(), data[T].to_numpy(), nuis, "").value


r = simulate_limit_campaign(seed=0)
df = r.observed.assign(log_balance_6m=np.log(r.observed["balance_6m_pen"]))
active = df["account_active_12m"] == 1
print(r.params["true_ate"])
print(aipw(df, COVARIATES))  # backdoor
print(aipw(df, COVARIATES + ["log_balance_6m"]))  # mediator trap
print(aipw(df[active], COVARIATES))  # active accounts only
# Simulator only: add the hidden confounder from truth to the adjustment set.
print(aipw(df.assign(job_stability=r.truth["job_stability"]), COVARIATES + ["job_stability"]))
print(aipw(df, COVARIATES + ["account_active_12m"]))  # exercise 2
```

**1. Cambiar la semilla a 0.** Con `SEED = 0` el ATE verdadero es +0.0207. El AIPW backdoor da +0.0086 (brecha 0.0120), el AIPW con el log del saldo da -0.0128 (brecha 0.0335) y el AIPW sobre cuentas activas da +0.0108 (brecha 0.0098). El conjunto backdoor deja de ser la estimación más cercana y la cartera activa queda un poco mejor. La trampa del mediador sigue lejos con las dos semillas. Esto no contradice el notebook, porque el criterio de la puerta trasera garantiza ausencia de sesgo solo si el DAG está completo, y el DAG del analista no tiene `job_stability`. El sesgo de ese *confounder* oculto es del mismo tamaño que el error de la cartera activa, así que con otra semilla el orden de las brechas puede cambiar. Si en el simulador agregas `job_stability` desde `result.truth` al conjunto de ajuste (solo el simulador puede hacer esto), el AIPW pasa a +0.0148 y la brecha baja a 0.0059. El resto es ruido de muestreo. Con la semilla 2026, el mismo control da +0.0209 frente a un ATE de +0.0206. La respuesta que buscamos es "falta un *confounder* en el DAG", y el bloque 6 la retoma. Una buena respuesta también nota que una semilla donde la trampa queda más cerca no la vuelve buena, porque el filtro cambia la población de la pregunta.

**2. `account_active_12m` como covariable.** Es un collider, efecto común del aumento y del default, y además descendiente de los dos. El criterio la excluye como filtro y como covariable. Con la semilla 2026, `aipw(df, backdoor + ["account_active_12m"], ...)` da +0.0423, el doble del ATE verdadero (+0.0206). El sesgo, +0.0217, va en sentido contrario al del filtro, que es de -0.0075. Condicionar en un collider abre un camino falso, pero la dirección y el tamaño del sesgo dependen de los detalles, así que no se puede "corregir a ojo". Un alumno que esperaba un resultado cercano al del filtro tiene la intuición correcta sobre el rol y la equivocada sobre el número. Con la semilla 0 da +0.0333 (última línea del fragmento).

### Notebook 04

Los números de estas respuestas salen de los modelos logísticos del notebook (`fit_nuisances(..., learner="logistic")`, que da los mismos valores que las funciones escritas en las celdas) con `COVARIATES`. Como en el notebook, el recorte reutiliza los modelos ajustados con todos los clientes. Este fragmento los reproduce para cualquier semilla.

```python
import numpy as np

from causal_credit.estimators import aipw_ate, fit_nuisances, ipw_ate
from causal_credit.simulation import COVARIATES, simulate_limit_campaign

T, Y = "limit_increase", "default_12m"
r = simulate_limit_campaign(seed=2026)
df = r.observed
t, y = df[T].to_numpy(), df[Y].to_numpy()
nu = fit_nuisances(df, T, Y, COVARIATES, learner="logistic")
effect = (r.truth["p1"] - r.truth["p0"]).to_numpy()  # simulator only

# Exercise 1: trimming bounds, with the nuisances fitted on all clients as in the notebook.
for lo in (0.05, 0.1):
    k = (nu.e >= lo) & (nu.e <= 1 - lo)
    ipw_k = ipw_ate(y[k], t[k], nu.e[k])
    aipw_k = aipw_ate(y[k], t[k], nu.e[k], nu.mu0[k], nu.mu1[k])
    print(lo, (~k).sum(), t[~k].sum(), f"{ipw_k:+.4f} {aipw_k:+.4f} {effect[k].mean():+.4f}")

# Exercise 2: both models wrong.
m = np.full(len(y), y.mean())
print(f"{aipw_ate(y, t, np.full(len(y), 0.3), m, m):+.4f}")  # constant propensity 0.3
print(f"{y[t == 1].mean() - y[t == 0].mean():+.4f}")  # naive difference
print(f"{aipw_ate(y, t, np.full(len(y), t.mean()), m, m):+.4f}")  # e = treated share
```

**1. Recortar a [0.1, 0.9].** Con la semilla 2026 salen 4,953 clientes (379 con aumento), frente a 1,790 con [0.05, 0.95]. IPW baja de +0.0122 a +0.0090 y AIPW de +0.0123 a +0.0072. El ATE verdadero de la población recortada también baja, de +0.0187 a +0.0157, porque los clientes que salen tienen en promedio un efecto mayor que los que quedan. El número describe ahora a los 25,047 clientes con *propensity* entre 0.1 y 0.9, no a la campaña. Para la campaña completa la referencia sigue siendo +0.0206. Las dos brechas a su propia referencia son -0.0067 (IPW) y -0.0085 (AIPW), mayores que con [0.05, 0.95] (-0.0065 y -0.0064). En esta semilla, recortar más no acercó las estimaciones a su referencia. Con la semilla 0, [0.1, 0.9] saca 5,057 clientes, IPW da +0.0075, AIPW +0.0077 y el ATE recortado es +0.0157, con brechas de -0.0082 y -0.0080. Con [0.05, 0.95] la semilla 0 da IPW +0.0043 y AIPW +0.0052 frente a +0.0188, brechas de -0.0145 y -0.0136, así que ahí recortar más sí acerca las estimaciones a su referencia. El punto para la clase es que el recorte elige la población, y que la comparación justa es siempre con el ATE de los clientes que quedan.

**2. Los dos modelos malos.** Con el *propensity* fijo en 0.3 y el modelo del resultado que predice solo la media, AIPW da -0.0804 con la semilla 2026, casi la diferencia ingenua (-0.0782). Ninguno de los dos modelos mira las covariables, así que nada ajusta la confusión. Con un *propensity* constante, la corrección de AIPW es una diferencia de medias entre tratados y no tratados con pesos fijos. Si el *propensity* constante es la proporción de tratados (0.3151), AIPW da exactamente la diferencia ingenua, -0.0782 (última línea del fragmento). Con 0.3 la escala de cada grupo cambia un poco y queda en -0.0804. Con la semilla 0 da -0.0836 frente a una ingenua de -0.0816. La respuesta que buscamos es "doblemente robusto quiere decir que basta uno, no que funciona con ninguno".

### Notebook 05

Los números salen de este fragmento con la semilla 2026, la del notebook. Usa los mismos hiperparámetros que la versión 3 y que `DoubleMLIRM` en el notebook. DoubleML sortea sus *folds* con el generador global de numpy, y los sortea al crear el objeto, así que el fragmento fija `np.random.seed(0)` antes de crear cada `DoubleMLIRM` para que el resultado se pueda repetir. Sin esa línea, el número del ejercicio 1 cambia en cada ejecución.

```python
import numpy as np
from doubleml import DoubleMLData, DoubleMLIRM
from lightgbm import LGBMClassifier

from causal_credit.estimators import (
    FLEXIBLE_LGBM_PARAMS,
    REGULARIZED_LGBM_PARAMS,
    aipw_estimate,
    design_matrix,
    effective_sample_size,
    fit_nuisances,
)
from causal_credit.simulation import COVARIATES, simulate_limit_campaign

T, Y = "limit_increase", "default_12m"
r = simulate_limit_campaign(seed=2026)
df = r.observed
x = design_matrix(df, COVARIATES)
t, y = df[T].to_numpy(), df[Y].to_numpy()
params = {**FLEXIBLE_LGBM_PARAMS, **REGULARIZED_LGBM_PARAMS}
data = DoubleMLData(x.assign(**{Y: y, T: t}), y_col=Y, d_cols=T, x_cols=list(x.columns))

# Exercise 1: DoubleML draws its own folds.
for n_rep in (1, 5):
    np.random.seed(0)  # DoubleML draws the folds when the object is created
    irm = DoubleMLIRM(
        data,
        ml_g=LGBMClassifier(**params, random_state=0),
        ml_m=LGBMClassifier(**params, random_state=0),
        n_folds=5,
        trimming_threshold=0.01,
        n_rep=n_rep,
    )
    irm.fit()
    print(n_rep, f"{irm.coef[0]:+.4f}", irm.confint().round(4).to_numpy())

# Exercise 2: loosen the regularized learner one hyperparameter at a time.
for extra in ({}, {"min_child_samples": 5}, {"num_leaves": 63}):
    nu = fit_nuisances(
        df,
        T,
        Y,
        COVARIATES,
        learner="lightgbm",
        cross_fit=True,
        lgbm_params={**REGULARIZED_LGBM_PARAMS, **extra},
    )
    w = t / nu.e + (1 - t) / (1 - nu.e)
    est = aipw_estimate(y, t, nu, "")
    clipped = np.mean((nu.e <= 0.01) | (nu.e >= 0.99))
    print(
        extra,
        f"{est.value:+.4f} [{est.ci_low:+.4f}, {est.ci_high:+.4f}]",
        f"{clipped:.2%}",
        f"{effective_sample_size(w):,.0f}",
    )
```

**1. DoubleML con sus propios *folds*.** Con la semilla 2026 y `np.random.seed(0)`, `DoubleMLIRM` da +0.0123 (IC de +0.0015 a +0.0230), frente a +0.0125 (IC de +0.0020 a +0.0230) con los *folds* del notebook. Sin fijar `np.random.seed` el número cambia en cada ejecución. En dos pruebas sin semilla dio +0.0135 y +0.0106, siempre dentro del intervalo del notebook. Con `n_rep=5`, DoubleML repite el sorteo cinco veces y reporta la mediana de las cinco estimaciones, +0.0127 (IC de +0.0019 a +0.0235). Con la semilla 0 los números son +0.0089 con un sorteo y +0.0085 con cinco. La respuesta que buscamos es que el sorteo de los *folds* es una fuente de variación más, chica frente al ancho del intervalo en esta campaña, y que `n_rep` la reduce. Si un alumno pregunta por qué la mediana, la respuesta es que un sorteo raro la mueve poco.

**2. Volver flexible la versión 3.** Con la semilla 2026, la versión 3 da +0.0125 (IC de +0.0020 a +0.0230), ESS 16,820 y ningún cliente en el recorte. Con `min_child_samples=5` da +0.0118 (IC de +0.0012 a +0.0225), ESS 16,896 y ningún cliente en el recorte. Casi no cambia. Con `num_leaves=63` da +0.0147 (IC de +0.0013 a +0.0281), el 0.05% de los clientes en el recorte y el ESS baja a 12,897, así que el intervalo se ensancha. Ninguno de los dos cambios por separado repite la versión 2 (+0.0647, 4.45% en el recorte, ESS 4,825). La versión 2 cambia varias cosas a la vez, árboles grandes, hojas chicas, más árboles y la tasa de aprendizaje por defecto de LightGBM. El ejercicio prueba solo dos por separado y ninguna basta, así que una buena respuesta sugiere probar combinaciones antes de culpar a un solo hiperparámetro. Con la semilla 0 el patrón se repite. La versión 3 da +0.0084 (ESS 16,070), `min_child_samples=5` da +0.0079 (ESS 16,329) y `num_leaves=63` da +0.0095 (ESS 12,400, con el 0.21% en el recorte). La respuesta que buscamos es que la calidad del modelo auxiliar se mide con el *overlap* que deja y el ESS, no con un solo hiperparámetro.

### Notebook 06

Los números salen de este fragmento. Usa los mismos modelos, el mismo recorte y los mismos *folds* que el notebook. El ejercicio 1 ajusta 40 modelos, la mitad con 600 árboles, y tarda unos dos minutos.

```python
import numpy as np
from doubleml import DoubleMLData, DoubleMLIRM
from lightgbm import LGBMClassifier
from sklearn.model_selection import StratifiedKFold

from causal_credit.estimators import FLEXIBLE_LGBM_PARAMS, REGULARIZED_LGBM_PARAMS, design_matrix
from causal_credit.simulation import COVARIATES, simulate_limit_campaign

T, Y = "limit_increase", "default_12m"
REGULARIZED = {**FLEXIBLE_LGBM_PARAMS, **REGULARIZED_LGBM_PARAMS}
LOOSER = {**REGULARIZED, "n_estimators": 600}


def fit_irm(features, t, y, params=REGULARIZED):
    data = DoubleMLData(
        features.assign(**{Y: y, T: t}), y_col=Y, d_cols=T, x_cols=list(features.columns)
    )
    irm = DoubleMLIRM(
        data,
        ml_g=LGBMClassifier(**params, random_state=0),
        ml_m=LGBMClassifier(**params, random_state=0),
        n_folds=5,
        trimming_threshold=0.01,
        draw_sample_splitting=False,
    )
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=0).split(features, t)
    irm.set_sample_splitting(list(folds))
    irm.fit()
    return irm


# Exercise 1 (simulator only): regularized and looser DoubleML, without and with job_stability.
gaps = []
for seed in range(10):
    r = simulate_limit_campaign(seed=seed)
    x = design_matrix(r.observed, COVARIATES)
    t, y = r.observed[T].to_numpy(), r.observed[Y].to_numpy()
    oracle_x = x.assign(job_stability=r.truth["job_stability"].to_numpy())
    row = [fit_irm(f, t, y, p).coef[0] for f in (x, oracle_x) for p in (REGULARIZED, LOOSER)]
    gaps.append(np.array(row) - r.params["true_ate"])
    print(seed, np.round(gaps[-1], 4))
g = np.array(gaps)
# Columns: observed regularized, observed looser, oracle regularized, oracle looser.
print("mean", np.round(g.mean(axis=0), 4), "below truth", (g < 0).sum(axis=0))

# Exercise 2: other benchmarks, seed 2026.
r = simulate_limit_campaign(seed=2026)
x = design_matrix(r.observed, COVARIATES)
irm = fit_irm(x, r.observed[T].to_numpy(), r.observed[Y].to_numpy())


def point_lower(cf_y, cf_d, rho):
    irm.sensitivity_analysis(cf_y=cf_y, cf_d=cf_d, rho=rho)
    return irm.sensitivity_params["theta"]["lower"][0]


def multiple(b, rho):
    # Bisection for the k that takes the point lower bound to zero.
    low, high = 0.0, 0.99 / b.cf_d
    for _ in range(50):
        k = (low + high) / 2
        if point_lower(k * b.cf_y, k * b.cf_d, rho) > 0:
            low = k
        else:
            high = k
    return (low + high) / 2


for col in ["monthly_income_pen", "bureau_score", "utilization_pre"]:
    b = irm.sensitivity_benchmark(benchmarking_set=[col]).iloc[0]
    print(col, b.round(4).to_dict(), f"{point_lower(b.cf_y, b.cf_d, b.rho):+.4f}")
    if b.cf_y > 0:  # with cf_y = 0 the bias bound is zero for every multiple
        print(f"  k = {multiple(b, b.rho):.2f} with its rho, {multiple(b, 1.0):.2f} with rho = 1")
```

**1. Un DoubleML menos regularizado.** Con las semillas 0 a 9, el oráculo regularizado del notebook queda en promedio 0.56 pp por debajo de la verdad, por debajo en 9 de 10. Con 600 árboles en lugar de 200 queda 0.31 pp por debajo, por debajo en 7 de 10. El oráculo logístico del notebook queda 0.19 pp por debajo. El modelo observado, sin `job_stability`, pasa de -1.26 a -1.12 pp. Agregar árboles acerca el oráculo a la verdad sin agregar ninguna variable, así que parte de lo que queda depende del aprendiz. Es error al estimar los modelos auxiliares, no confusión. La respuesta que buscamos tiene dos partes. La brecha de los bloques 4 y 5 mezcla un *confounder* oculto y error de estimación. El análisis de sensibilidad solo habla del primero. Si un alumno propone "entonces usemos siempre 600 árboles", recuérdale el bloque 5. Menos regularización también puede mandar el *propensity* al recorte, y en tu trabajo no hay verdad contra la cual elegir. Lo que se puede hacer es revisar el *overlap* y el ESS, y reportar la estimación con más de un aprendiz.

**2. Otros *benchmarks*.** Con la semilla 2026, el ingreso da $c_Y = 0.0117$, $c_D = 0.0291$ y $\rho = -0.454$, y hacen falta 1.73 veces su fuerza para llevar la cota inferior puntual a cero (0.80 con $\rho = 1$), como en el notebook. `bureau_score` es mucho más fuerte, con $c_Y = 0.0373$, $c_D = 0.1797$ y $\rho = -0.438$. Sin el score, la estimación baja 2.78 pp. Un *confounder* tan fuerte como el score, con su $\rho$, deja la cota inferior puntual en -2.08 pp. Bastan 0.40 veces su fuerza para llegar a cero, y 0.18 veces con $\rho = 1$. La frase pasa a ser "un *confounder* con 0.4 veces la fuerza del score bastaría para llevar el efecto a cero". `utilization_pre` da $c_Y = 0$, $c_D = 0.0137$ y $\rho = 1$, con un `delta_theta` de +0.08 pp. DoubleML recorta $c_Y$ a [0, 1], y el 0 dice que con esta semilla y estos modelos quitar la utilización no empeora el modelo del resultado. El $\rho = 1$ es el valor que DoubleML pone cuando no lo puede calcular. Con $c_Y = 0$ la cota del sesgo es cero, así que ningún múltiplo de la utilización lleva la cota a cero. La respuesta que buscamos es que la conclusión depende de contra qué variable compares. Frente al ingreso la estimación resiste, y frente al score no. En un comité conviene mostrar dos o tres *benchmarks*, incluido el más fuerte, y discutir con el negocio si lo que falta se parece más al ingreso o al score. En el notebook, la conclusión frente al ingreso coincidió con la que da la fuerza verdadera de `job_stability`, pero eso solo se puede comprobar en el simulador.

Dos detalles de DoWhy 0.14 que pueden aparecer si un alumno modifica la celda de los refutadores. Con `random_state` entero, el refutador de subconjunto usa la misma semilla en cada simulación, saca 20 veces el mismo subconjunto y reporta un valor p de 0. Por eso el notebook le pasa un `np.random.RandomState(0)`. Además, con el estimador `backdoor.propensity_score_weighting` el refutador placebo da un efecto lejos de cero aunque el tratamiento sea aleatorio. En las pruebas de las librerías que se hicieron al armar el repositorio, con un ejemplo de juguete de efecto verdadero 2, el placebo dio cerca de -2.4. Por eso el notebook usa `backdoor.linear_regression`.

### Notebook 07

Los números salen de este fragmento con la semilla 2027, la del notebook. Tarda unos segundos.

```python
import contextlib
import io

import numpy as np
from rdrobust import rdrobust

from causal_credit.simulation import simulate_automated_rule

CUTOFF = 650.0


def rd(outcome, score, c=CUTOFF):
    with contextlib.redirect_stdout(io.StringIO()):  # hide the mass-points message
        res = rdrobust(outcome, score, c=c, masspoints="adjust")
    low, high = res.ci.loc["Robust", ["CI Lower", "CI Upper"]]
    return res.coef.loc["Conventional", "Coeff"], low, high, res.pv.loc["Robust", "P>|z|"]


# Exercise 1: pre-treatment covariates as placebo outcomes, seed 2027.
for manipulation in (False, True):
    obs = simulate_automated_rule(seed=2027, manipulation=manipulation).observed
    for col in ["utilization_pre", "monthly_income_pen"]:
        est, low, high, p = rd(obs[col].to_numpy(), obs["bureau_score"].to_numpy())
        print(f"manipulation={manipulation} {col}: {est:+.4f} [{low:+.4f}, {high:+.4f}] p={p:.3f}")

# Exercise 2: what the cutoff at 650 says about clients near 600 (simulator only).
r = simulate_automated_rule(seed=2027)
eff = r.truth.p1 - r.truth.p0
score = r.truth.true_score
new_treated = (score >= 600) & (score < 650)
print(f"true effect at 650: {r.params['true_effect_at_cutoff']:+.4f}")
print(f"true effect near 600 (|score - 600| <= 2): {eff[(score - 600).abs() <= 2].mean():+.4f}")
print(f"true effect for new treated (600 <= score < 650): {eff[new_treated].mean():+.4f}")
obs = r.observed
est, low, high, p = rd(obs.default_12m.to_numpy(), obs.bureau_score.to_numpy(), c=600.0)
print(f"placebo cutoff at 600 in the 650 data: {est:+.4f} [{low:+.4f}, {high:+.4f}]")
r600 = simulate_automated_rule(seed=2027, cutoff=600.0)
obs = r600.observed
est, low, high, p = rd(obs.default_12m.to_numpy(), obs.bureau_score.to_numpy(), c=600.0)
truth_600 = r600.params["true_effect_at_cutoff"]
print(f"rule at 600: {est:+.4f} [{low:+.4f}, {high:+.4f}], truth {truth_600:+.4f}")
```

**1. Covariables en el corte.** Si la continuidad vale, una covariable medida antes de la regla no salta en 650. En los datos limpios, `utilization_pre` da +0.0068, con un intervalo robusto de -0.0052 a +0.0183, y `monthly_income_pen` da -12.0 soles, con un intervalo de -104.3 a +93.1. Ninguna salta. En los datos manipulados tampoco saltan. Dan +0.0099 (de -0.0024 a +0.0220) y -22.8 soles (de -116.0 a +66.4). La respuesta que buscamos tiene dos partes. Esto es lo que esperas en los datos limpios. En los manipulados, muchos alumnos esperan un salto, y no aparece. Los clientes movidos tienen un score real de 642 a 649, así que sus covariables se parecen a las de los clientes del corte. La revisión de covariables solo detecta una manipulación que mueve clientes distintos de los del corte. La prueba de densidad la detectó porque cuenta clientes, no compara sus características. Por eso conviene correr las dos revisiones.

**2. Bajar el corte a 600.** La estimación del notebook no responde la pregunta, porque habla de los clientes con score 650. Con la semilla 2027, el efecto verdadero en 650 es +1.11 pp. Cerca de 600 (score real a 2 puntos o menos) es +2.29 pp, y el promedio entre los clientes de 600 a 649, los que pasarían a recibir el aumento, es +1.67 pp. Usar +1.37 pp para decidir subestimaría el daño. Tampoco sirve correr `rdrobust` en 600 con los datos de la regla actual. En 600 no cambia el tratamiento, así que da un salto que no se distingue de cero (-0.98 pp, de -3.10 a +1.01 pp). Es una prueba placebo útil, no una respuesta. Las respuestas posibles son tres. La primera es probar la regla nueva y estimar el efecto en 600 con los datos que produzca. Con la regla en 600, `rdrobust` da +1.71 pp (de -0.45 a +3.65 pp) frente a una verdad de +2.29 pp. La segunda es sortear el aumento entre una parte de los clientes de 600 a 649 durante un tiempo. La tercera es volver a los métodos de los bloques 4 a 6, con sus supuestos. Si un alumno propone extrapolar la recta de la derecha hasta 600, recuérdale que esa recta describe el default con aumento de clientes con score sobre 650, y que nada en los datos dice cómo se comporta más abajo.

### Notebook 08

Los números salen de este fragmento con la semilla 2028, la del notebook. Tarda unos segundos.

```python
import warnings
from unittest.mock import patch

import moderndid as md
import pyfixest as pf

from causal_credit.simulation import rollout, simulate_digital_rollout

warnings.filterwarnings("ignore", message="The inplace keyword")  # pyfixest on pandas 3.1
warnings.filterwarnings("ignore", message="Not returning pre-test Wald statistic")


def fit(r):
    o = r.observed
    twfe = pf.feols("arrears_rate ~ treated | agency_id + month", data=o).coef()["treated"]
    cs = md.att_gt(
        o,
        yname="arrears_rate",
        tname="month",
        idname="agency_id",
        gname="first_treated",
        control_group="nevertreated",
        cband=False,
    )
    return twfe, cs


# Exercise 1: ATT by wave, seed 2028.
r = simulate_digital_rollout(seed=2028)
twfe, cs = fit(r)
grp = md.aggte(cs, type="group")
panel = r.observed.merge(r.truth, on=["agency_id", "month"])
truth_g = panel[panel.treated == 1].groupby("first_treated").true_effect.agg(["mean", "size"])
for g, att, se in zip(grp.event_times, grp.att_by_event, grp.se_by_event, strict=True):
    print(
        f"wave {int(g)}: CS {att:+.3f} (se {se:.3f})  truth {truth_g.loc[int(g), 'mean']:+.3f}"
        f"  treated agency-months {truth_g.loc[int(g), 'size']}"
    )
print(
    f"group overall: {grp.overall_att:+.3f}; simple: {md.aggte(cs, type='simple').overall_att:+.3f}"
    f"; truth: {r.params['true_overall_att']:+.3f}"
)

# Exercise 2: TWFE under three effect patterns, seed 2028.
regions = ["Lima", "Norte", "Sur", "Centro"]
cases = {
    "constant -1 pp": ({w: 1.0 for w in regions}, {w: 0.0 for w in regions}),
    "same growth": ({w: 0.4 for w in regions}, {w: 0.4 for w in regions}),
    "constant by wave": ({}, {w: 0.0 for w in regions}),
}
for name, (base, slope) in cases.items():
    with patch.dict(rollout.EFFECT_BASE, base), patch.dict(rollout.EFFECT_SLOPE, slope):
        rc = simulate_digital_rollout(seed=2028)
    twfe_c, cs_c = fit(rc)
    print(
        f"{name}: truth {rc.params['true_overall_att']:+.3f}  TWFE {twfe_c:+.3f}  "
        f"CS {md.aggte(cs_c, type='simple').overall_att:+.3f}"
    )
```

**1. El ATT de cada ola.** Callaway y Sant'Anna da -3.937 pp para Lima (verdad -3.900), -0.913 pp para Norte y Sur (verdad -0.967) y -0.427 pp para Centro (verdad -0.375). Lima es la ola que más gana. La segunda pregunta es la importante. El ATT de Lima promedia 24 meses con la app, del 13 al 36, y el de Centro solo 12, del 25 al 36. Como el efecto crece con el tiempo, comparar los ATT por ola mezcla "qué ola" con "cuánto tiempo lleva". Para separar las dos cosas hay que comparar a igual tiempo desde la adopción. La tabla de efectos verdaderos del notebook lo hace. En el mes 11 desde la adopción, Lima está en -4.8 pp, Norte y Sur en -1.3 pp y Centro en -0.65 pp, así que en este simulador Lima gana más también a igual exposición. En tu trabajo eso se ve con el estudio de eventos por ola, no con el ATT por ola. Un buen alumno nota además que el promedio por olas que reporta `aggte(type="group")`, -2.335 pp, no es el ATT simple, -2.641 pp. El primero pesa cada ola por sus agencias y el segundo cada agencia-mes con la app. Lima tiene 1,296 de las 2,220 agencias-mes tratadas, así que pesa más en el simple. Son dos respuestas a dos preguntas distintas.

**2. ¿TWFE falla siempre?** No. Con el mismo efecto constante de -1 pp en todas las olas, TWFE da -0.999 pp frente a una verdad de -1.000 pp. Con un efecto que crece igual en todas las olas (base y pendiente de 0.4, las de Lima), TWFE da -1.687 pp frente a -3.654 pp, y Callaway y Sant'Anna -3.661 pp. Con efectos constantes pero distintos por ola (las bases originales, sin crecimiento), TWFE da -0.262 pp frente a -0.309 pp, una brecha menor. La respuesta que buscamos es que lo que rompe a TWFE es que el efecto cambie con el tiempo desde la adopción. En ese caso las agencias ya tratadas que hacen de control cambian por el efecto, no por la tendencia, y la comparación resta parte del efecto, como en la comparación prohibida del notebook. La heterogeneidad entre olas con efectos constantes produce una distorsión menor, porque TWFE pondera las olas con pesos distintos a los del ATT (Goodman-Bacon 2021). Si el alumno predijo que TWFE falla por tener varias olas, el primer caso lo corrige.
