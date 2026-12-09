import pandas as pd
import plotly.express as px

from pathlib import Path
from collections import defaultdict

raiz = Path(__file__).resolve().parent.parent

print("Repositorio:", raiz)

archivos = [
    archivo
    for archivo in raiz.rglob("*")
    if archivo.is_file()
    and ".git" not in archivo.relative_to(raiz).parts
    and archivo.relative_to(raiz).as_posix() not in {
        "salidas/C_sintesis.html",
        "salidas/C_sintesis.png"
    }
]

total_archivos = len(archivos)

total_bytes = sum(
    archivo.stat().st_size
    for archivo in archivos
)

print("Total de archivos:", total_archivos)
print("Total de bytes:", total_bytes)

grupos = defaultdict(
    lambda: {"bytes": 0, "archivos": 0}
)

for archivo in archivos:
    relativa = archivo.relative_to(raiz)

    carpeta = (
        relativa.parts[0]
        if len(relativa.parts) > 1
        else "Raíz"
    )

    extension = archivo.suffix.lower() or "Sin extensión"

    clave = (carpeta, extension)

    grupos[clave]["bytes"] += archivo.stat().st_size
    grupos[clave]["archivos"] += 1

for (carpeta, extension), valores in sorted(grupos.items()):
    print(
        carpeta,
        extension,
        valores["bytes"],
        valores["archivos"]
    )

    suma_bytes = sum(
    valores["bytes"]
    for valores in grupos.values()
)

suma_archivos = sum(
    valores["archivos"]
    for valores in grupos.values()
)

print("Bytes del repositorio:", total_bytes)
print("Bytes agrupados:", suma_bytes)
print("Diferencia de bytes:", total_bytes - suma_bytes)

print("Archivos del repositorio:", total_archivos)
print("Archivos agrupados:", suma_archivos)

print(
    "Comprobación:",
    "CORRECTA"
    if suma_bytes == total_bytes
    and suma_archivos == total_archivos
    else "ERROR"
)

registros = []

for (carpeta, extension), valores in sorted(grupos.items()):
    registros.append({
        "Carpeta": carpeta,
        "Extension": extension,
        "Bytes": valores["bytes"],
        "Archivos": valores["archivos"]
    })

tabla = pd.DataFrame(registros)

print(tabla.to_string(index=False))

fig = px.treemap(
    tabla,
    path=[px.Constant("Repositorio"), "Carpeta", "Extension"],
    values="Bytes",
    color="Archivos",
    color_continuous_scale="Cividis",
    hover_data=["Bytes", "Archivos"],
    title="Distribución del tamaño del repositorio"
)

fig.update_layout(
    font=dict(size=12),
    coloraxis_colorbar=dict(
        title="Archivos"
    ),
    margin=dict(t=60, l=20, r=20, b=20)
)

fig.write_html(
    str(raiz / "salidas" / "C_sintesis.html")
)

fig.show()

fig.write_image(
    str(raiz / "salidas" / "C_sintesis.png"),
    width=1200,
    height=800,
    scale=2
)

