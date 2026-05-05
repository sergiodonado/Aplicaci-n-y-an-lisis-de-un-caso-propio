def newton(x, y, xi):
    n = len(x)
    coef = y.copy()

    # Calculo de diferencias divididas
    for j in range(1, n):
        for i in range(n-1, j-1, -1):
            coef[i] = (coef[i] - coef[i-1]) / (x[i] - x[i-j])

    # Evaluacion del polinomio
    resultado = coef[-1]
    for i in range(n-2, -1, -1):
        resultado = resultado * (xi - x[i]) + coef[i]

    return resultado

x = [1, 2, 3]
y = [2, 5, 10]

print("Resultado en x=2.5:", newton(x, y, 2.5))