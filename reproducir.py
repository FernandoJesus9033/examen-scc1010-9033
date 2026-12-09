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

print("\nReproduccion finalizada correctamente.")