# Lecturas

Todas son gratuitas en línea. Están ordenadas por tema, y cada una dice para qué leerla.

## Para empezar

- **Hernán y Robins, *Causal Inference: What If*.** Léelo para los resultados potenciales, el ensayo objetivo (*target trial*) y los DAG, con la notación que usa la sesión. También trata variables instrumentales. https://miguelhernan.org/whatifbook
- **Facure, *Causal Inference for the Brave and True*.** Léelo para repasar cada bloque con código en Python y ejemplos de negocio. También tiene capítulos de variables instrumentales (8 y 9), control sintético (15) y efectos heterogéneos (18 a 21). https://matheusfacure.github.io/python-causality-handbook/
- **Facure, *Inferencia Causal para los Valientes y Verdaderos*, traducción al español de donelianc.** Léelo si prefieres el libro anterior en español. El enlace está en el README del proyecto original. https://github.com/donelianc/introduccion-inferencia-causal

## Machine learning para inferencia causal

- **Chernozhukov, Hansen, Kallus, Spindler y Syrgkanis, *Applied Causal Inference Powered by ML and AI*.** Léelo para Double ML y *cross-fitting*, con la teoría detrás del bloque 5. También cubre variables instrumentales. https://causalml-book.org
- **Chernozhukov, Cinelli, Newey, Sharma y Syrgkanis, "Long Story Short: Omitted Variable Bias in Causal Machine Learning".** Léelo para entender el análisis de sensibilidad del bloque 6, que DoubleML implementa con $c_Y$, $c_D$ y $\rho$. https://arxiv.org/abs/2112.13398

## Qué controlar

- **Cinelli, Forney y Pearl (2024), "A Crash Course in Good and Bad Controls".** Léelo para la tabla de buenos y malos controles del bloque 3, con un DAG por caso. https://ftp.cs.ucla.edu/pub/stat_ser/r493.pdf

## Diseños con experimentos naturales

- **Cattaneo, Idrobo y Titiunik, *A Practical Introduction to Regression Discontinuity Designs*.** Léelo para la elección del ancho de banda, los intervalos robustos y la prueba de densidad del bloque 7, escritos por los autores de `rdrobust` y `rddensity`. https://arxiv.org/abs/1911.09511
- **Baker, Callaway, Cunningham, Goodman-Bacon y Sant'Anna (2025), "Difference-in-Differences Designs: A Practitioner's Guide".** Léelo para saber qué estimador usar con adopción escalonada y por qué TWFE falla en el bloque 8. https://arxiv.org/abs/2503.13323

## El signo del efecto de subir el límite

- **Pitso y Michael (2026), "Bayesian Causal Inference for Credit Default Risk", *Risks* 14(2), 38.** Léelo para ver un caso real donde el signo sale al revés que en el simulador. Con datos de 30,000 tarjetas de Taiwán, estiman que un límite más alto baja la probabilidad de default. https://doi.org/10.3390/risks14020038
- **Miao, Zhao, Wang, Jiang, Jia, Fang y Yu (2020), "Intelligent Credit Limit Management in Consumer Loans Based on Causal Inference".** Léelo para ver cómo un equipo de Ant Financial estima el efecto heterogéneo de subir el límite sobre el saldo, con datos de pruebas diseñadas para eso. El saldo es el camino que en el simulador lleva a más mora. https://arxiv.org/abs/2007.05188

## Si sigues con uplift

- **Yadlowsky, Fleming, Shah, Brunskill y Wager, "Evaluating Treatment Prioritization Rules via Rank-Weighted Average Treatment Effects".** Léelo para evaluar un modelo que decide a quién tratar, con la RATE y su relación con la curva de Qini. https://arxiv.org/abs/2111.07966

## SHAP y causalidad

- **Lundberg, "Be careful when interpreting predictive models in search of causal insights", en la documentación de SHAP.** Léelo para ver el problema del bloque 1 con otro ejemplo, del autor de SHAP. https://shap.readthedocs.io/en/latest/example_notebooks/overviews/Be%20careful%20when%20interpreting%20predictive%20models%20in%20search%20of%20causal%20insights.html
