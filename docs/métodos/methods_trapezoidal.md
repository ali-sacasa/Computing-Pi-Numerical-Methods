# Regla del Trapecio

La **regla del trapecio** es un método de integración numérica muy intuitivo y ampliamente utilizado en física y matemáticas aplicadas. La idea central es **aproximar la integral de una función dividiendo el área bajo la curva en subintervalos** y sumando áreas de trapecios, en lugar de calcular la integral analíticamente.

La aproximación se expresa  como

$$
\int_a^b f(x)\,dx \approx \frac{h}{2} \left[ f(a) + 2 \sum_{i=1}^{n-1} f(x_i) + f(b) \right], \quad h = \frac{b-a}{n}
$$

donde

- \(n\) es el número de subintervalos.  
- \(h\) es la longitud de cada subintervalo (\(h = (b-a)/n\)).  
- \(x_i\) son los puntos de evaluación intermedios dentro del intervalo \([a,b]\).

Este método refleja cómo podemos **convertir una integral continua en una suma discreta**, facilitando su cálculo mediante algoritmos computacionales.

---

## Implementación en Python

```python
from calculos_pi import trapezoidal_rule

# Definimos la función a integrar
def f(x):
    return 4 / (1 + x**2)

# Número de subintervalos
n_intervals = 5000

# Cálculo de π usando la regla del trapecio
pi_trap = trapezoidal_rule(f, 0, 1, n_intervals)
print("π aproximado con Trapecio:", pi_trap)
