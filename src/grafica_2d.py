import pandas as pd
import matplotlib.pyplot as plt

datos = pd.read_csv("datos/seguimiento.csv")

plt.scatter(datos["sesiones_totales"], datos["progreso"])

plt.savefig("salidas/grafica_inicial.png")
plt.show()