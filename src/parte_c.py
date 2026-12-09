import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm
from matplotlib.patches import Rectangle
from matplotlib.cm import ScalarMappable

datos = pd.read_csv("datos/seguimiento.csv")

promedios = datos.groupby("materia_id")["progreso"].mean()

valores = promedios.to_numpy()

numero_clases = 4

cortes_iguales = np.linspace(
    valores.min(),
    valores.max(),
    numero_clases + 1
)

cortes_cuantiles = np.quantile(
    valores,
    np.linspace(0, 1, numero_clases + 1)
)

print(promedios)
print("Intervalos iguales:", cortes_iguales)
print("Cuantiles:", cortes_cuantiles)

cmap = plt.get_cmap("cividis", numero_clases)

norm_iguales = BoundaryNorm(
    cortes_iguales,
    cmap.N,
    clip=True
)

norm_cuantiles = BoundaryNorm(
    cortes_cuantiles,
    cmap.N,
    clip=True
)

print(norm_iguales(valores))
print(norm_cuantiles(valores))

fig, ejes = plt.subplots(2, 2, figsize=(180 / 25.4, 7))

materias = promedios.index.astype(str)

for ax, norma, titulo in [
    (ejes[0, 0], norm_iguales, "Intervalos iguales"),
    (ejes[0, 1], norm_cuantiles, "Cuantiles")
]:
    for i, valor in enumerate(valores):
        color = cmap(norma(valor))

        x = i % 3
        y = 1 - i // 3

        region = Rectangle(
            (x, y),
            1,
            1,
            facecolor=color,
            edgecolor="black"
        )

        ax.add_patch(region)

        ax.text(
            x + 0.5,
            y + 0.5,
            f"Materia {materias[i]}\n{valor:g}%",
            ha="center",
            va="center",
            fontsize=9,
            color="white" if norma(valor) < 2 else "black"
        )

    ax.set_title(titulo, fontsize=10)
    ax.set_xlim(0, 3)
    ax.set_ylim(0, 2)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])

    fig.colorbar(
        ScalarMappable(norm=norma, cmap=cmap),
        ax=ax,
        label="Progreso (%)",
        shrink=0.8
    )

for ax, cortes, titulo in [
    (ejes[1, 0], cortes_iguales, "Histograma de intervalos iguales"),
    (ejes[1, 1], cortes_cuantiles, "Histograma de cuantiles")
]:
    ax.hist(
        valores,
        bins=cortes,
        color="steelblue",
        edgecolor="black"
    )

    for corte in cortes:
        ax.axvline(
            corte,
            color="black",
            linestyle="--",
            linewidth=0.8
        )

    ax.set_title(titulo, fontsize=9)
    ax.set_xlabel("Progreso (%)")
    ax.set_ylabel("Frecuencia")
    ax.grid(alpha=0.25)

fig.text(
    0.5,
    0.02,
    "Regiones esquemáticas por materia. Datos de prueba.",
    ha="center",
    fontsize=9
)

fig.tight_layout(rect=(0, 0.05, 1, 1))

plt.savefig("salidas/C_cortes.png", dpi=300)

plt.show()