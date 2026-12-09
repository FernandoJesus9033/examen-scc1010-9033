import numpy as np
import matplotlib.pyplot as plt

x = 9
y = 13
z = 91

punto = np.array([x, y, 1])
angulo = np.radians(45)

S = np.array([
    [1, 0, 0],
    [0, 0.5, 0],
    [0, 0, 1]
])

c = np.cos(angulo)
s = np.sin(angulo)

R = np.array([
    [c, -s, 0],
    [s, c, 0],
    [0, 0, 1]
])

T1 = np.array([
    [1, 0, -x],
    [0, 1, -y],
    [0, 0, 1]
])

T2 = np.array([
    [1, 0, x],
    [0, 1, y],
    [0, 0, 1]
])

M = T2 @ R @ T1 @ S

resultado = M @ punto

print("Matriz resultante:")
print(np.round(M, 4))

print("Punto original:", (x, y, z))
print("Punto final:", (round(float(resultado[0]), 4),
                       round(float(resultado[1]), 4), z))

plt.figure(figsize=(8, 6))

plt.scatter(x, y, color="blue", label="Punto original y pivote")
plt.scatter(resultado[0], resultado[1], color="red",
            label="Punto transformado")

plt.annotate("", xy=(resultado[0], resultado[1]),
             xytext=(x, y),
             arrowprops=dict(arrowstyle="->", color="black"))

plt.xlabel("Cantidad de sesiones")
plt.ylabel("Dias transcurridos")
plt.title("Transformacion geometrica")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.tight_layout()

plt.savefig("salidas/B_transformacion.png", dpi=300)
plt.show()