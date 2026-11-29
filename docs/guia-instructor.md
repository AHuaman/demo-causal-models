# Guía del instructor

Guía para dictar la Parte 4 del curso, inferencia causal. Los datos de todos los notebooks son simulados y el banco es ficticio.

## Agenda

Pendiente. Se completa con los tiempos medidos cuando estén los ocho notebooks.

## Antes de clase

Pendiente.

## Qué recortar

Pendiente.

## Planes B

Pendiente.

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

**2. `account_active_12m` como covariable.** Es un collider, efecto común del aumento y del default, y además descendiente de los dos. El criterio la excluye como filtro y como covariable. Con la semilla 2026, `aipw(df, backdoor + ["account_active_12m"], ...)` da +0.0423, el doble del ATE verdadero (+0.0206). El sesgo va en sentido contrario al del filtro (+0.0131). Condicionar en un collider abre un camino falso, pero la dirección y el tamaño del sesgo dependen de los detalles, así que no se puede "corregir a ojo". Un alumno que esperaba un resultado cercano al del filtro tiene la intuición correcta sobre el rol y la equivocada sobre el número. Con la semilla 0 da +0.0333 (última línea del fragmento).
