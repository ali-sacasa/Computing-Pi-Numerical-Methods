# Método de Leibniz

La **serie de Leibniz** es una aproximación clásica y elegante de $\pi$, basada en una serie alternante infinita. Representa un ejemplo fundamental de cómo las series matemáticas convergen hacia constantes trascendentales.

La serie se expresa como

$$$$
\pi = 4 \sum_{k=0}^{\infty} \frac{(-1)^k}{2k+1}
$$$$

### Implementación en Python

```python
from calculos_pi import leibniz_pi

# Número de términos de la serie
n_terms = 100000

# Cálculo de pi usando la serie de Leibniz
pi_leibniz = leibniz_pi(n_terms)
print("π aproximado con Leibniz:", pi_leibniz)
