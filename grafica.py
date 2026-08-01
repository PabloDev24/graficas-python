import numpy as np
import matplotlib.pyplot as plt

# Configuración de la gráfica
plt.figure(figsize=(10, 6))

# Crear una malla de puntos para la ecuación implícita
x = np.linspace(-20, 20, 400)
y = np.linspace(-12, 12, 400)
X, Y = np.meshgrid(x, y)

# Ecuación: x^2/9 - y^2 = 4  ->  x^2/9 - y^2 - 4 = 0
Z = (X**2 / 9) - Y**2 - 4

# Dibujar la hipérbola (contour level 0)
plt.contour(X, Y, Z, levels=[0], colors='blue', linewidths=2)

# Dibujar las asíntotas y = +/- (1/3)x
plt.plot(x, (1/3)*x, 'r--', label='Asíntotas (y = ±x/3)', alpha=0.6)
plt.plot(x, -(1/3)*x, 'r--', alpha=0.6)

# Dibujar vértices
plt.plot([-6, 6], [0, 0], 'go', label='Vértices (±6, 0)')

# Formato
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)
plt.title(r'Gráfica de la Hipérbola: $\frac{x^2}{9} - y^2 = 4$')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True, linestyle=':', alpha=0.6)
plt.axis('equal') # Mantener la proporción para ver la forma real

# Guardar y mostrar
plt.savefig('hipérbola_grafica.png')