import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import squarify
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable

datos = pd.read_csv("datos/seguimiento.csv")

resumen = datos.groupby("materia_id").agg(
    progreso=("progreso", "mean"),
    sesiones=("sesiones_totales", "sum")
).reset_index()

resumen = resumen.sort_values(
    "sesiones",
    ascending=False
)

print(resumen)

cmap = plt.get_cmap("cividis")

norma = Normalize(
    vmin=resumen["progreso"].min(),
    vmax=resumen["progreso"].max()
)

colores = cmap(norma(resumen["progreso"]))

etiquetas = [
    f"Materia {materia}\n{sesiones} sesiones\n{progreso:g}%"
    for materia, sesiones, progreso in zip(
        resumen["materia_id"],
        resumen["sesiones"],
        resumen["progreso"]
    )
]

fig, ax = plt.subplots(
    figsize=(180 / 25.4, 5)
)

squarify.plot(
    sizes=resumen["sesiones"],
    label=etiquetas,
    color=colores,
    alpha=1,
    pad=True,
    ax=ax,
    text_kwargs={"fontsize": 9},
    bar_kwargs={"edgecolor": "white"}
)

for texto, color in zip(ax.texts, colores):
    luminosidad = np.dot(
        color[:3],
        [0.2126, 0.7152, 0.0722]
    )

    texto.set_color(
        "white" if luminosidad < 0.45 else "black"
    )

ax.set_title(
    "Distribución de sesiones y progreso por materia",
    fontsize=11
)

ax.axis("off")

fig.colorbar(
    ScalarMappable(norm=norma, cmap=cmap),
    ax=ax,
    label="Progreso promedio (%)",
    shrink=0.8
)

fig.text(
    0.5,
    0.06,
    "Área: sesiones totales | Color: progreso promedio",
    ha="center",
    fontsize=9
)

fig.text(
    0.5,
    0.025,
    "Fuente: seguimiento.csv. Datos de prueba.",
    ha="center",
    fontsize=9
)

fig.tight_layout(rect=(0, 0.09, 1, 1))

plt.savefig(
    "salidas/C_treemap.png",
    dpi=300
)

plt.show()