# Interpolacion de Hermite (2 puntos)

def hermite(x0, x1, y0, y1, dy0, dy1, x):
    h = x1 - x0
    t = (x - x0) / h

    h00 = (1 + 2*t)*(1 - t)**2
    h10 = t*(1 - t)**2
    h01 = t**2*(3 - 2*t)
    h11 = t**2*(t - 1)

    return h00*y0 + h10*h*dy0 + h01*y1 + h11*h*dy1

# Datos
x0, x1 = 1, 2
y0, y1 = 2, 3
dy0, dy1 = 1, 2

print("Resultado en x=1.5:", hermite(x0, x1, y0, y1, dy0, dy1, 1.5))