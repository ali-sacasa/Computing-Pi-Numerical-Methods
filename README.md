# Computing π: Convergence of Three Numerical Methods

Three ways of computing π, compared by their rate of convergence:

| Method | Idea | Error |
|---|---|---|
| Leibniz series | $\pi = 4\sum_{k\ge0} \frac{(-1)^k}{2k+1}$ | $O(1/n)$: slow, alternating |
| Trapezoidal rule | $\pi = \int_0^1 \frac{4}{1+x^2}\,dx$ | $O(h^2)$ |
| Gauss–Legendre quadrature | same integral, $n$ optimal nodes | spectral (exponential in $n$) for analytic integrands |

![Convergence](convergence_plot.png)

- Code: [`src/calculos_pi.py`](src/calculos_pi.py)
- Docs (MkDocs, Spanish): [`docs/`](docs/results.md)

```bash
pip install -r requirements.txt
python src/calculos_pi.py
mkdocs serve
```

*Course project, Computational Physics (FS0432), Universidad de Costa Rica.*
