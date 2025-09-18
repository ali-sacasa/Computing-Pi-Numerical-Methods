# Método de Cuadratura Gauss-Legendre

La **cuadratura Gauss-Legendre** es un método de integración numérica extremadamente eficiente, basado en **puntos y pesos optimizados** que minimizan el error para un número dado de evaluaciones. Es ideal para aproximar integrales como la que nos permite calcular π:

$$$$
\pi = \int_0^1 \frac{4}{1+x^2} \, dx
$$$$

En la práctica, la integral se aproxima como:

$$$$
\int_a^b f(x)\,dx \approx \sum_{i=1}^{n} w_i \, f(x_i)
$$$$

donde:

- \(x_i\) son los **puntos de Gauss** dentro del intervalo \([a,b]\).  
- \(w_i\) son los **pesos asociados** a cada punto, calculados para optimizar la precisión.  

Este enfoque es muy eficiente, ya que **con pocos puntos** se puede alcanzar una precisión cercana a la exacta de π.

---

## Implementación en Python

```python
import numpy as np
from calculos_pi import gaussian_quadrature

# Definimos la función a integrar
def f(x):
    return 4 / (1 + x**2)

# Número de puntos de Gauss
n_points = 50

# Cálculo de pi usando cuadratura Gaussiana
pi_gauss = gaussian_quadrature(f, 0, 1, n_points)
print("π aproximado con Gaussiana:", pi_gauss)
