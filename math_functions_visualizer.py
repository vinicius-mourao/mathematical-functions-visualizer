import sympy
import matplotlib.pyplot as plt
import numpy as np
x = sympy.symbols('x')


def get_function():
    function = input("Enter a mathematical function (e.g., 'x**2 + 3*x + 2'): ")
    f = sympy.sympify(function)
    return f

def calculate_derivative(f):
    derivative = sympy.diff(f, x)
    return derivative

def calculate_integral(f):
    integral = sympy.integrate(f, x)
    return integral

def plot_all(f, derivative, integral):
    x = np.linspace(-10, 10, 400)
    f_lambdified = sympy.lambdify(sympy.symbols('x'), f, 'numpy')
    derivative_lambdified = sympy.lambdify(sympy.symbols('x'), derivative, 'numpy')
    integral_lambdified = sympy.lambdify(sympy.symbols('x'), integral, 'numpy')

    plt.figure(figsize=(12, 8))
    plt.plot(x, f_lambdified(x), label='Function', color='blue')
    plt.plot(x, derivative_lambdified(x), label='Derivative', color='red')
    plt.plot(x, integral_lambdified(x), label='Integral', color='green')
    plt.title('Function, Derivative, and Integral Visualization')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.axhline(0, color='black', lw=0.5)
    plt.axvline(0, color='black', lw=0.5)
    plt.grid()
    plt.legend()
    plt.show()

def main():
    f = get_function()
    derivative = calculate_derivative(f)
    integral = calculate_integral(f)
    print(f"Function: {f}")
    print(f"Derivative: {derivative}")
    print(f"Integral: {integral}")
    plot_all(f, derivative, integral)

main()
