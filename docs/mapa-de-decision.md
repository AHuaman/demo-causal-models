# Mapa de decisión

Esta hoja te ayuda a elegir un enfoque cuando llega una pregunta nueva. Empieza por decidir si la pregunta es causal. Si lo es, el mapa te lleva a un diseño, te dice en qué supuesto descansa y dónde lo viste en la sesión.

## Primero, ¿la pregunta es causal?

Es la regla del notebook 02. Hazte estas tres preguntas antes de elegir un modelo.

1. **¿Hay una acción?** ¿La pregunta tiene la forma "qué le pasa a Y si hacemos X, frente a si no lo hacemos"?
2. **¿La decisión depende del efecto?** ¿Para decidir necesitas saber cuánto cambia Y cuando haces X, más allá de qué casos tienen Y alto?
3. **¿Falta un mundo?** ¿La respuesta correcta incluye un resultado que nunca vas a observar, aunque esperes?

Si respondes no a las tres, la pregunta es predictiva y el desempeño en un holdout basta para juzgar el modelo. Si respondes sí a alguna, la pregunta es causal y necesitas un estimand, un diseño y supuestos que el holdout no puede comprobar.

> **Nota del practicante.** Lee la pregunta 1 al pie de la letra. Un sistema predictivo que actúa, por ejemplo uno que bloquea una transacción marcada como fraude, no vuelve causal la pregunta. El modelo de fraude se juzga por cuántos fraudes detecta. La pregunta pasa a ser causal solo si necesitas saber qué le hace la acción a Y, por ejemplo cuánto baja la pérdida por fraude cuando bloqueas, o cuántos clientes buenos se van porque les bloqueaste una compra.

## Cuándo basta un modelo predictivo

Un modelo predictivo es la herramienta correcta en dos casos.

- **No vas a actuar sobre la predicción para cambiar el resultado.** Pronosticar la demanda de efectivo de una agencia o estimar la probabilidad de default de una solicitud para fijar provisiones son preguntas predictivas.
- **Solo necesitas ordenar casos, en condiciones estables.** Un score que ordena a los clientes por riesgo sirve mientras la población y las políticas se parezcan a las de los datos de entrenamiento.

El supuesto es que el futuro se parece al holdout. La parte que no puedes comprobar hoy es que las condiciones no cambien, y tu propia política es una de esas condiciones. Si empiezas a usar el score para decidir a quién subir el límite, los datos que lleguen después ya reflejan tu decisión. El notebook 01 muestra lo que pasa cuando un buen modelo predictivo responde una pregunta causal, y el notebook 02 trae la regla.

## El árbol

```
¿La pregunta es causal? (tres preguntas del notebook 02)
├── No ............................................... modelo predictivo, holdout (01, 02)
└── Sí
    ├── ¿Puedes sortear el tratamiento? .............. experimento A/B (02)
    ├── ¿La asignación sigue un corte en un score? ... regresión discontinua (07)
    ├── ¿El tratamiento llega por olas en el tiempo? . diferencias en diferencias (08)
    ├── ¿Hay un instrumento? ......................... variables instrumentales (lecturas)
    ├── ¿Pocas unidades agregadas tratadas? .......... control sintético (lecturas)
    └── Ninguna de las anteriores .................... ajuste observacional con DAG,
                                                       AIPW o Double ML y sensibilidad (03 a 06)

Después, ¿necesitas decidir a quién tratar? ......... efectos heterogéneos y uplift (lecturas)
```

Recorre las preguntas en orden. Un experimento es la opción más fuerte, porque el sorteo garantiza por diseño lo que los demás métodos tienen que suponer. Los cuatro diseños siguientes aprovechan una regla o un evento que el negocio ya produjo. El ajuste observacional va al final porque descansa en el supuesto más difícil de defender, que mediste todas las variables que mueven a la vez el tratamiento y el resultado.

## Las hojas

| Diseño | Supuesto principal | Lo que no puedes comprobar | Dónde lo viste |
| --- | --- | --- | --- |
| Experimento A/B | El sorteo se respeta. Nadie cambia de grupo, no pierdes seguimiento y el tratamiento de uno no afecta a otro | Que no hay interferencia entre unidades (SUTVA) | [Notebook 02](../notebooks/02_prediccion_o_causalidad.ipynb) |
| Regresión discontinua | Continuidad de las curvas de resultados potenciales en el corte | La continuidad misma. La prueba de densidad y las covariables en el corte revisan solo sus consecuencias | [Notebook 07](../notebooks/07_regresion_discontinua.ipynb) |
| Diferencias en diferencias | Tendencias paralelas y sin anticipación | Las tendencias en los meses con tratamiento. Las tendencias previas planas no las prueban | [Notebook 08](../notebooks/08_diferencias_en_diferencias.ipynb) |
| Variables instrumentales | El instrumento mueve el tratamiento, no tiene confusión con el resultado y afecta al resultado solo a través del tratamiento | La restricción de exclusión, que el instrumento no tiene otro camino hacia el resultado | [Lecturas](lecturas.md) |
| Control sintético | Una combinación de unidades de control reproduce la trayectoria de la unidad tratada sin tratamiento | Que esa combinación lo seguiría haciendo después del tratamiento | [Lecturas](lecturas.md) |
| Ajuste observacional | Las covariables bloquean toda la confusión, hay *overlap* y ninguna es mediador ni collider | Que no falta ningún *confounder* | Notebooks [03](../notebooks/03_dags_y_controles.ipynb), [04](../notebooks/04_ajuste_ipw_aipw.ipynb), [05](../notebooks/05_double_ml.ipynb) y [06](../notebooks/06_refutacion_y_sensibilidad.ipynb) |
| Efectos heterogéneos y uplift | Los del diseño que identifica el efecto, más un modelo que ordene bien a los clientes por su efecto | El efecto de cada cliente, que nunca observas | [Lecturas](lecturas.md) |

### Experimento A/B

Si puedes sortear quién recibe el tratamiento, sortéalo. La diferencia de medias entre los grupos estima el ATE sin modelo. Lo que se sortea es la oferta. Si algunos clientes la rechazan, la diferencia por grupo sorteado estima el efecto de ofrecer (*intention-to-treat*), no el de recibir. El notebook 02 muestra que con la campaña sorteada el intervalo cubre el ATE verdadero, y su sección "Cuándo se rompe" lista las formas de echar a perder un experimento después de hacerlo.

### Regresión discontinua

Si el tratamiento se asigna con un corte en un score, compara a los clientes justo debajo y justo encima. El estimand es local, el efecto para los clientes en el corte. No es el ATE de la población ni el efecto en otro corte. Antes de estimar, corre la prueba de densidad (`rddensity`) y revisa que las covariables previas no salten en el corte. Pregunta también si otra política usa el mismo corte. Lo ves en el notebook 07.

### Diferencias en diferencias

Si el tratamiento llega a grupos distintos en momentos distintos, compara cambios en el tiempo entre los que lo reciben y los que todavía no o nunca. Con adopción escalonada y efectos que cambian con el tiempo, no reportes el coeficiente de efectos fijos de dos vías (TWFE). Usa un estimador que nunca use unidades ya tratadas como control, como el de Callaway y Sant'Anna. Con pocas unidades de control, reporta el intervalo con cautela. Lo ves en el notebook 08.

### Variables instrumentales

Un instrumento es algo que cambia la probabilidad de recibir el tratamiento sin afectar el resultado por otro camino. Un ejemplo es una carta de oferta enviada al azar, que algunos clientes aceptan y otros no. Que el instrumento mueve el tratamiento se comprueba con los datos. Que no tiene otro camino hacia el resultado se defiende con el negocio. El estimand suele ser local, el efecto para quienes cambian de tratamiento por el instrumento. La sesión no lo practica. Está en las [lecturas](lecturas.md).

### Control sintético

Si el tratamiento afecta a pocas unidades grandes, por ejemplo una sola región, el método arma una región sintética con un promedio ponderado de las regiones sin tratamiento, elegido para que siga a la región tratada antes del tratamiento. Después del tratamiento, la diferencia entre las dos es la estimación. Que el ajuste previo sea bueno se comprueba. Que la región sintética siga siendo un buen reflejo después no se puede comprobar. La sesión no lo practica. Está en las [lecturas](lecturas.md).

### Ajuste observacional

Si nada de lo anterior aplica, ajustas por covariables. Es el camino de la primera mitad de la sesión.

1. Dibuja el DAG y elige el conjunto de ajuste con el criterio de la puerta trasera. No ajustes por mediadores ni por colliders, y no filtres por variables que dependen del tratamiento o del resultado. Notebook 03.
2. Estima con un método doblemente robusto, AIPW, y revisa el *overlap*, el tamaño de muestra efectivo y el balance. Notebook 04.
3. Si usas modelos flexibles para los modelos auxiliares, usa Double ML con *cross-fitting*. Notebook 05.
4. Corre los refutadores y un análisis de sensibilidad con *benchmarks* contra covariables observadas. Reporta cuán fuerte tendría que ser un *confounder* oculto para cambiar la conclusión. Notebook 06.

### Efectos heterogéneos y uplift

Si la decisión es a quién tratar, el promedio no basta. Necesitas el efecto condicional en las covariables (CATE). Las librerías habituales son EconML y CausalML. Un modelo de uplift se evalúa con curvas como la de Qini o con la RATE, que miden si los clientes con mayor efecto estimado tienen de verdad un efecto mayor. Para eso hace falta un experimento o un diseño que identifique el efecto, porque el CATE hereda los supuestos del diseño. La sesión no lo practica, y EconML y CausalML no son dependencias de este repositorio. Está en las [lecturas](lecturas.md).

## Lo que puede fallar aunque elijas bien el método

Elegir la hoja correcta no garantiza una respuesta correcta. La sesión mostró tres formas de equivocarse con el método adecuado.

- **Error de estimación.** En el notebook 06, el oráculo de DoubleML incluye `job_stability` y no omite ningún *confounder*, y aun así queda por debajo de la verdad en 9 de las 10 campañas simuladas. Lo que queda es el error al estimar los modelos auxiliares, y el análisis de sensibilidad no lo mide. Reporta la estimación con más de un aprendiz y revisa el *overlap* y el ESS con cada uno. El notebook 05 muestra cómo un modelo auxiliar sobreajustado inventa falta de *overlap*. Ver [notebook 05](../notebooks/05_double_ml.ipynb) y [notebook 06](../notebooks/06_refutacion_y_sensibilidad.ipynb).
- **Una conclusión que depende de $\rho$.** En el notebook 06, un *confounder* tan fuerte como el ingreso y alineado como el ingreso deja la cota inferior arriba de cero. Con $\rho = 1$, el peor caso, la misma fuerza la lleva bajo cero. La conclusión también cambia según el *benchmark* que elijas. Reporta las dos versiones y más de un *benchmark*, incluido el más fuerte. Ver [notebook 06](../notebooks/06_refutacion_y_sensibilidad.ipynb).
- **Un estimand local.** La regresión discontinua estima el efecto en el corte. En el notebook 07 el efecto verdadero cambia con el score, así que la estimación en 650 no dice qué pasa al bajar el corte a 600. El 2x2 del notebook 08 mide el efecto de Lima en sus seis primeros meses con la app, no el del despliegue completo. Antes de usar un número, pregunta sobre qué población habla. Ver [notebook 07](../notebooks/07_regresion_discontinua.ipynb) y [notebook 08](../notebooks/08_diferencias_en_diferencias.ipynb).
