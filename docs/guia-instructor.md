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
