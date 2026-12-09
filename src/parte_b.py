import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource

luz1 = LightSource(azdeg=45, altdeg=60)
luz2 = LightSource(azdeg=225, altdeg=60)

datos = pd.read_csv("datos/seguimiento.csv")
fechas = pd.to_datetime(datos["ultima_sesion"])

x = datos["sesiones_totales"].to_numpy()
y = (fechas - fechas.min()).dt.days.to_numpy()
z = datos["progreso"].to_numpy()

fig = plt.figure(figsize=(180 / 25.4, 6))
ax = fig.add_subplot(111, projection="3d")

superficie = ax.plot_trisurf(
    x, y, z,
    cmap="cividis",
    edgecolor="gray",
    linewidth=0.3
)

ax.set_title("Sesiones y progreso académico")
ax.set_xlabel("Cantidad de sesiones")
ax.set_ylabel("Días transcurridos")
ax.set_zlabel("Progreso (%)")

ax.view_init(elev=35, azim=30)

fig.colorbar(
    superficie,
    ax=ax,
    shrink=0.6,
    pad=0.12,
    label="Progreso (%)"
)

fig.text(
    0.5, 0.02,
    "7 registros de prueba. Interpolación triangular.",
    ha="center",
    fontsize=9
)

plt.savefig("salidas/B_superficie.png", dpi=300)

ax.view_init(elev=35, azim=210)
plt.savefig("salidas/B_vista_opuesta.png", dpi=300)

for numero, luz in [(1, luz1), (2, luz2)]:
    fig = plt.figure(figsize=(180 / 25.4, 6))
    ax = fig.add_subplot(111, projection="3d")

    ax.plot_trisurf(
        x, y, z,
        color="steelblue",
        shade=True,
        lightsource=luz,
        edgecolor="gray",
        linewidth=0.3
    )

    ax.set_title(f"Superficie con iluminación {numero}")
    ax.set_xlabel("Cantidad de sesiones")
    ax.set_ylabel("Días transcurridos")
    ax.set_zlabel("Progreso (%)")

    ax.view_init(elev=35, azim=30)

    plt.savefig(f"salidas/B_luz{numero}.png", dpi=300)

plt.show()