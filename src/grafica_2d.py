import pandas as pd
import matplotlib.pyplot as plt

datos = pd.read_csv("datos/seguimiento.csv")

plt.scatter(datos["sesiones_totales"], datos["progreso"])

plt.savefig("salidas/grafica_inicial.png")
plt.show()

plt.figure(figsize=(180 / 25.4, 5))

plt.scatter(
    datos["sesiones_totales"],
    datos["progreso"],
    c=datos["progreso"],
    cmap="cividis",
    edgecolors="black",
    s=80
)

plt.title("Sesiones de tutoría y progreso académico")
plt.xlabel("Cantidad de sesiones")
plt.ylabel("Progreso académico (%)")
plt.colorbar(label="Progreso (%)")
plt.grid(alpha=0.2)

plt.figtext(0.5, 0.02,
            "Fuente: schema.sql, seguimiento (7 registros de prueba)",
            ha="center", fontsize=9)

plt.tight_layout(rect=(0, 0.06, 1, 1))
plt.savefig("salidas/A_decidida.png", dpi=300)
plt.savefig("salidas/A_decidida.pdf")
plt.show()