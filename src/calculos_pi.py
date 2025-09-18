# Cálculo de Pi sin comentarios al utilizarle los métodos vistos en los laboratorios y clases anteriores del curso.
# Sebastián Alí Sacasa Céspedes.


import numpy as np
import matplotlib.pyplot as plt
def gaussian_quadrature(f, a: float, b: float, n: int) -> float:
    x, w = np.polynomial.legendre.leggauss(n)
    x_transformed = 0.5 * (b - a) * x + 0.5 * (b + a)
    w_transformed = 0.5 * (b - a) * w
    return np.sum(w_transformed * f(x_transformed))
def leibniz_pi(n_terms: int) -> float:
    k = np.arange(n_terms)
    series = (-1.0)**k/(2.0*k + 1.0)
    return 4 * np.sum(series)
def trapezoidal_rule(f, a: float, b: float, n: int) -> float:
    x = np.linspace(a, b, n+1)
    y = f(x)
    h = (b - a) / n
    return (h/2) * (y[0] + 2*np.sum(y[1:-1]) + y[-1])

def f(x):
    return 4 / (1 + x**2)

if __name__ == "__main__":

    a, b = 0, 1
    n_points_gauss = 50
    n_terms_leibniz = 100000
    n_intervals_trap = 5000
    pi_gaussian = gaussian_quadrature(f, a, b, n_points_gauss)
    pi_leibniz = leibniz_pi(n_terms_leibniz)
    pi_trapezoidal = trapezoidal_rule(f, a, b, n_intervals_trap)

    print("Cálculo de pi con distintos métodos:")
    print(f"Pi (Gaussiana)    {pi_gaussian}")
    print(f"Pi (Leibniz)     {pi_leibniz}")
    print(f"Pi (Trapezoidal) {pi_trapezoidal}")
    print(f"Pi real          {np.pi}")
    n_values_gauss = np.arange(5, 50, 5)
    n_values_leibniz = np.logspace(1, 5, 10).astype(int)
    n_values_trap = np.logspace(1, 4, 10).astype(int)
    errors_gauss = [abs(gaussian_quadrature(f, a, b, n) - np.pi) for n in n_values_gauss]
    errors_leibniz = [abs(leibniz_pi(n) - np.pi) for n in n_values_leibniz]
    errors_trap = [abs(trapezoidal_rule(f, a, b, n) - np.pi) for n in n_values_trap]
    plt.figure(figsize=(10,6))
    plt.plot(n_values_gauss, errors_gauss, 'o-', label="Gauss-Legendre")
    plt.plot(n_values_leibniz, errors_leibniz, 's-', label="Leibniz")
    plt.plot(n_values_trap, errors_trap, '^-', label="Trapezoidal")
    plt.yscale("log")
    plt.xscale("log")
    plt.xlabel("Número de puntos/términos/subintervalos (n)")
    plt.ylabel("Error absoluto")
    plt.title("Convergencia de métodos para π")
    plt.legend()
    plt.grid(True, which="both", ls="--", alpha=0.5)
    plt.savefig("convergence_plot.png", dpi=300)
    plt.show()
