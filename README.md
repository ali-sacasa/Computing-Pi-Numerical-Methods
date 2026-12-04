# Computing π: Convergence of Three Numerical Methods

Three ways of computing π, compared by their rate of convergence:

| Method | Idea | Error |
|---|---|---|
| Leibniz series | $\pi = 4\sum_{k\ge0} \frac{(-1)^k}{2k+1}$ | $O(1/n)$: slow, alternating |
| Trapezoidal rule | $\pi = \int_0^1 \frac{4}{1+x^2} dx$ | $O(h^2)$ |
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

---

## License and citation

© 2026 Sebastián Alí Sacasa Céspedes. **Free for research, teaching and personal use. Commercial use requires a licence.**

| What | Licence |
|---|---|
| Source code | [PolyForm Noncommercial 1.0.0](LICENSE) |
| Documentation (`docs/`), figures and README | [CC BY-NC-ND 4.0](LICENSE-DOCS) |

You may read, run, share and cite this work for any non-commercial purpose, with attribution. Any commercial use needs a separate licence from the author(s), including use inside a company product or service, paid consulting, or redistribution of the written material. See [COMMERCIAL.md](COMMERCIAL.md); enquiries to sebastian.sacasa@ucr.ac.cr.

To cite it, use GitHub's **"Cite this repository"** button, which reads [`CITATION.cff`](CITATION.cff).
