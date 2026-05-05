import numpy as np

def f(x):
    return x**2 + 2*x + 1

a = 0
b = 4
n = 4  # debe ser par

h = (b - a) / n

x = np.linspace(a, b, n+1)
y = f(x)

# Simpson
resultado = (h/3) * (y[0] + 
                    4 * sum(y[1:n:2]) + 
                    2 * sum(y[2:n-1:2]) + 
                    y[n])

print("Integral:", resultado)