import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation, PillowWriter
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent

datos = pd.read_csv(raiz / "datos" / "seguimiento.csv")

print(datos)
print("Total de registros:", len(datos))

estado_inicial = datos["progreso"].to_numpy(dtype=float)

estado_final = datos.groupby("materia_id")["progreso"].transform("mean").to_numpy()

print("Estado inicial:", estado_inicial)
print("Estado final:", estado_final)
print("Dimension inicial:", estado_inicial.shape)
print("Dimension final:", estado_final.shape)

for t in [0.0, 0.5, 1.0]:
    valores = (1 - t) * estado_inicial + t * estado_final
    print("t =", t, "Valores:", valores)

numero_pasos = 12
fps = 12

tiempos = np.linspace(0, 1, numero_pasos + 1)

vmin = min(estado_inicial.min(), estado_final.min())
vmax = max(estado_inicial.max(), estado_final.max())

print("Total de cuadros:", len(tiempos))
print("FPS:", fps)
print("Escala minima:", vmin)
print("Escala maxima:", vmax)

fig, ax = plt.subplots(figsize=(10, 6))

sesiones = datos["sesiones_totales"].to_numpy()

puntos = ax.scatter(
    sesiones,
    estado_inicial,
    c=estado_inicial,
    cmap="cividis",
    vmin=vmin,
    vmax=vmax,
    s=150,
    edgecolors="black"
)

ax.set_xlabel("Cantidad de sesiones de tutoría")
ax.set_ylabel("Progreso académico (%)")
ax.set_title("Progreso académico - Estado inicial")

ax.set_xlim(1, 10)
ax.set_ylim(50, 95)

ax.grid(True, alpha=0.3)

barra = fig.colorbar(puntos, ax=ax)
barra.set_label("Progreso académico (%)")

fig.tight_layout()

def actualizar(cuadro):
    t = tiempos[cuadro]

    valores = (1 - t) * estado_inicial + t * estado_final

    puntos.set_offsets(np.column_stack((sesiones, valores)))
    puntos.set_array(valores)

    if cuadro == 0:
        estado = "Estado inicial"
    elif cuadro == len(tiempos) - 1:
        estado = "Estado final"
    else:
        estado = "Estado interpolado"

    ax.set_title(f"Progreso académico - {estado}")

    return puntos,

animacion = FuncAnimation(
    fig,
    actualizar,
    frames=len(tiempos),
    interval=1000 / fps,
    repeat=True,
    blit=False
)

animacion.save(
    str(raiz / "salidas" / "D_tween.gif"),
    writer=PillowWriter(fps=fps),
    dpi=120
)

print("GIF exportado correctamente")

def actualizar_libre(cuadro):
    actualizar(cuadro)

    t = tiempos[cuadro]
    valores = (1 - t) * estado_inicial + t * estado_final

    puntos.set_clim(valores.min(), valores.max())

    return puntos,

animacion_libre = FuncAnimation(
    fig,
    actualizar_libre,
    frames=len(tiempos),
    interval=1000 / fps,
    repeat=True,
    blit=False
)

animacion_libre.save(
    str(raiz / "salidas" / "D_tween_libre.gif"),
    writer=PillowWriter(fps=fps),
    dpi=120
)

print("GIF de escala libre exportado correctamente")
plt.show()
