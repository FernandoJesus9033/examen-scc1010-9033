import os
import sys
import subprocess
from pathlib import Path

raiz = Path(__file__).resolve().parent

(raiz / "salidas").mkdir(exist_ok=True)
(raiz / "evidencia").mkdir(exist_ok=True)

entorno = os.environ.copy()
entorno["MPLBACKEND"] = "Agg"

programas = [
    "inventario.py",
    "grafica_2d.py",
    "comparacion.py",
    "parte_b.py",
    "transformacion.py",
    "parte_c.py",
    "treemap.py",
    "medir_flujo.py",
    "parte_d.py",
    "montaje_final.py",
    "medir_export.py",
]

for programa in programas:
    print(f"\nEjecutando: {programa}", flush=True)

    subprocess.run(
        [sys.executable, str(raiz / "src" / programa)],
        cwd=raiz,
        env=entorno,
        check=True
    )

from shutil import copyfile

copyfile(raiz / "salidas/grafica_inicial.png",
         raiz / "salidas/A_por_defecto.png")

copyfile(raiz / "salidas/B_luz1.png",
         raiz / "salidas/B_luz_tarjeta.png")

copyfile(raiz / "salidas/B_luz2.png",
         raiz / "salidas/B_luz_opuesta.png")

print("\nReproduccion finalizada correctamente.")