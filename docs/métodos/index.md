# Proyecto de Cálculo de π en Python

Este proyecto surge de la exploración de métodos numéricos para calcular el número π, un elemento fundamental en matemáticas, física y ciencias computacionales. Utilizamos **métodos de integración y series infinitas** para aproximar su valor y analizamos su **convergencia y precisión** desde un enfoque técnico y físico.

El objetivo no es solo obtener un valor numérico, sino comprender cómo distintas aproximaciones reflejan el comportamiento de las series y las integrales en la práctica.

---

## Motivación

El número π aparece en múltiples contextos físicos y matemáticos: desde la geometría de círculos hasta integrales complejas y problemas de propagación de ondas. Su cálculo exacto mediante métodos analíticos es imposible en la práctica; por eso recurrimos a **aproximaciones numéricas**, que permiten estudiar:

- Convergencia de métodos discretos.
- Eficiencia computacional frente a precisión.
- Comportamiento de errores relativos y absolutos.

Este proyecto combina teoría y práctica para que el lector pueda **experimentar y visualizar la aproximación de π** desde distintos enfoques.

---

## Métodos implementados

Se incluyen tres métodos principales.

1. **Cuadratura Gauss-Legendre (Gaussiana)**  
   Aproxima integrales utilizando **puntos y pesos optimizados**, minimizando el error para un número dado de evaluaciones. Es altamente eficiente y converge rápidamente al valor real de $\pi$.

   La integral considerada es:

   \[
   \pi = \int_0^1 \frac{4}{1+x^2} \, dx
   \]

   que se aproxima con lo siguiente

   $$\int_a^b f(x)\,dx \approx \sum_{i=1}^{n} w_i \, f(x_i)$$

   donde \(x_i\) son los puntos de Gauss y \(w_i\) los pesos asociados.

2. **Serie de Leibniz**  
   Una aproximación clásica basada en una **serie alternante infinita**:

   $$\pi = 4 \sum_{k=0}^{\infty} \frac{(-1)^k}{2k+1}$$

   Es conceptualmente sencilla y útil para comprender series infinitas y su convergencia, aunque requiere muchos términos para alcanzar precisión alta.

3. **Regla del Trapecio**  
   Método de integración numérica que **divide el intervalo de integración en subintervalos**, aproximando el área bajo la curva como trapecios. Es intuitivo y permite controlar la precisión aumentando el número de subintervalos \(n\)

   
  $$\int_a^b f(x)\,dx \approx \frac{h}{2}\left[f(a) + 2\sum_{i=1}^{n-1} f(x_i) + f(b)\right], \quad h = \frac{b-a}{n}$$   

## Resultados esperados

Cada método produce una aproximación distinta de π. La **cuadratura Gaussiana** tiende a ser la más precisa con menos evaluaciones; la **serie de Leibniz** converge lentamente pero es útil para análisis teórico; y la **regla del trapecio** permite un control directo del error al variar \(n\).

Se incluye un **gráfico de convergencia** que muestra cómo el **error absoluto** disminuye al aumentar los puntos, términos o subintervalos. Esto facilita la comparación visual de los métodos y permite extraer conclusiones sobre eficiencia y comportamiento numérico.



## Cómo explorar este proyecto

1. Ejecuta `calculos_pi.py` para calcular π usando los tres métodos.
2. Observa los valores impresos en consola y el gráfico de convergencia `convergence_plot.png`.
3. Modifica parámetros como número de puntos, términos o subintervalos para **experimentar con la precisión**.

> Este proyecto busca que el lector **comprenda la relación entre teoría matemática y práctica computacional**, aplicando métodos numéricos aplicados a un problema clásico de la física y la matemática.


## Autor

**Sebastián Alí Sacasa Céspedes**  

