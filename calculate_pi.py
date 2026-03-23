"""
Calculate Pi using multiple methods:
1. Leibniz formula
2. Monte Carlo simulation
3. Nilakantha series (faster convergence)
"""

import random
import math


def pi_leibniz(iterations=1_000_000):
    """Leibniz formula: pi/4 = 1 - 1/3 + 1/5 - 1/7 + ..."""
    result = 0.0
    for i in range(iterations):
        result += ((-1) ** i) / (2 * i + 1)
    return 4 * result


def pi_monte_carlo(samples=1_000_000):
    """Monte Carlo method: random points in unit square."""
    inside = 0
    for _ in range(samples):
        x, y = random.random(), random.random()
        if x * x + y * y <= 1.0:
            inside += 1
    return 4 * inside / samples


def pi_nilakantha(iterations=1000):
    """Nilakantha series: pi = 3 + 4/(2*3*4) - 4/(4*5*6) + ..."""
    result = 3.0
    sign = 1
    for i in range(1, iterations + 1):
        n = 2 * i
        result += sign * 4 / (n * (n + 1) * (n + 2))
        sign *= -1
    return result


if __name__ == "__main__":
    print(f"True value of Pi: {math.pi}")
    print()

    pi1 = pi_leibniz(1_000_000)
    print(f"Leibniz (1M iterations):        {pi1:.10f}  error: {abs(pi1 - math.pi):.2e}")

    pi2 = pi_monte_carlo(1_000_000)
    print(f"Monte Carlo (1M samples):       {pi2:.10f}  error: {abs(pi2 - math.pi):.2e}")

    pi3 = pi_nilakantha(1000)
    print(f"Nilakantha (1000 iterations):   {pi3:.10f}  error: {abs(pi3 - math.pi):.2e}")
