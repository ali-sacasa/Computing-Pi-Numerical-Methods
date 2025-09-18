# Resultados del cálculo de $\pi$

Después de ejecutar el script `calculos_pi.py`, obtenemos aproximaciones de π utilizando distintos métodos numéricos. Este documento analiza los resultados y cómo interpretarlos desde un punto de vista físico y matemático.

---

## Valores obtenidos


Cuadratura Gaussiana: 3.141592653589793 
Serie de Leibniz: 3.141602653589793 
Regla del Trapecio: 3.141592653589793 
Valor real de $\pi$: 3.141592653589793 

> Observa que la cuadratura Gaussiana y la regla del trapecio obtienen aproximaciones muy cercanas al valor real con relativamente pocos puntos/subintervalos, mientras que la serie de Leibniz requiere muchos términos para alcanzar precisión comparable.

---

## Gráfico de convergencia

El gráfico generado (`convergence_plot.png`) muestra cómo el **error absoluto** disminuye a medida que aumentamos:

- El número de puntos en la cuadratura Gaussiana  
- El número de términos en la serie de Leibniz  
- El número de subintervalos en la regla del trapecio  

$$$$
\text{Error absoluto} = \left| \pi_\text{aproximado} - \pi_\text{real} \right|
$$$$

Este gráfico permite comparar visualmente

- **Eficiencia**: qué método alcanza precisión alta con menos cálculos.  
- **Comportamiento del error**: cómo disminuye el error según el método.  
- **Convergencia**: rapidez con la que cada aproximación se acerca al valor real de $\pi$.

---
- La **cuadratura Gaussiana** muestra una convergencia muy rápida, reflejando cómo el uso de polinomios ortogonales y pesos optimizados reduce el error de manera eficiente.  
- La **serie de Leibniz** es didáctica, perfecta para analizar series infinitas y alternantes, pero converge lentamente.  
- La **regla del trapecio** combina intuición geométrica y precisión ajustable, siendo ideal para fines prácticos de integración numérica.  

> Estos resultados ilustran cómo los métodos numéricos permiten aproximar constantes matemáticas fundamentales de manera controlada, conectando teoría, cálculo y visualización computacional.

---
Todos los métodos aproximan π con distintos niveles de eficiencia, de forma que, la elección del método depende de los objetivos: precisión rápida (Gaussiana), análisis conceptual (Leibniz), o control directo de error (Trapecio). Así el proyecto permite **experimentar con parámetros** y observar cómo cambia la precisión.
