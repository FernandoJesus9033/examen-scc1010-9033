from pathlib import Path
import pandas as pd

archivo = Path("datos/seguimiento.csv")
datos = pd.read_csv(archivo)

unidades = {
    "id": "Identificador",
    "materia_id": "Identificador",
    "progreso": "Porcentaje según la interfaz",
    "sesiones_totales": "Sesiones",
    "ultima_sesion": "Fecha"
}

with open("evidencia/inventario.txt", "w", encoding="utf-8") as salida:
    salida.write(f"Archivo: {archivo.name}\n")
    salida.write(f"Tamaño: {archivo.stat().st_size} bytes\n")
    salida.write(f"Filas: {datos.shape[0]}\n")
    salida.write(f"Columnas: {datos.shape[1]}\n")

    for columna in datos.columns:
        salida.write(f"\nVariable: {columna}\n")
        salida.write(f"Unidad: {unidades[columna]}\n")
        salida.write(f"Dimensión: {len(datos[columna])}\n")
        salida.write(f"Mínimo: {datos[columna].min()}\n")
        salida.write(f"Máximo: {datos[columna].max()}\n")
        salida.write(f"Datos faltantes: {datos[columna].isna().mean() * 100:.2f}%\n")

print("Inventario generado correctamente")