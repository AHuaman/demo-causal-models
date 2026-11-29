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
