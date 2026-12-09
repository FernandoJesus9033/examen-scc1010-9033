from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import imageio.v2 as imageio
from time import perf_counter

raiz = Path(__file__).resolve().parent.parent

ancho = 1200
alto = 720
fps = 12

elevacion = 35
azimut_inicial = 30
giro = 360
duracion_maxima = 15

cuadros_titulo = 24
cuadros_interpolacion = 13
cuadros_fundido = 12
cuadros_rotacion = 96
cuadros_cierre = 24

tarjeta_titulo = Image.new("RGB", (ancho, alto), "#10233f")
dibujo = ImageDraw.Draw(tarjeta_titulo)

fuente = ImageFont.truetype("arial.ttf", 36)
fuente_titulo = ImageFont.truetype("arialbd.ttf", 42)
fuente_secundaria = ImageFont.truetype("arial.ttf", 26)
fuente_autor = ImageFont.truetype("arial.ttf", 24)

dibujo.text(
    (ancho // 2, alto // 2),
    "Sesiones de tutoría y progreso académico",
    font=fuente,
    fill="white",
    anchor="mm",
)

dibujo.text(
    (ancho // 2, 100),
    "GRAFICACIÓN · PROYECTO FINAL",
    font=fuente_secundaria,
    fill="#A6C7E8",
    anchor="mm",
)

dibujo.text(
    (ancho // 2, 230),
    "Sistema Web de Tutoría",
    font=fuente_titulo,
    fill="white",
    anchor="mm",
)

dibujo.text(
    (ancho // 2, 280),
    "y Apoyo Estudiantil",
    font=fuente_titulo,
    fill="white",
    anchor="mm",
)

dibujo.text(
    (ancho // 2, 450),
    "Análisis de 7 registros de prueba",
    font=fuente_secundaria,
    fill="#A6C7E8",
    anchor="mm",
)

dibujo.text(
    (ancho // 2, 620),
    "Fernando Jesús Colli Cach · 9033",
    font=fuente_autor,
    fill="white",
    anchor="mm",
)

cuadros = []

for i in range(cuadros_titulo):
    cuadros.append(np.array(tarjeta_titulo))

print("Cuadros de titulo:", len(cuadros))

ruta_gif = raiz / "salidas" / "D_tween.gif"

with Image.open(ruta_gif) as gif:
    for i in range(gif.n_frames):
        gif.seek(i)
        imagen = gif.convert("RGB")
        imagen = imagen.resize((ancho, alto))
        cuadros.append(np.array(imagen))

print("Total de cuadros acumulados:", len(cuadros))

imagen_origen = Image.fromarray(cuadros[-1])

with Image.open(raiz / "salidas" / "B_superficie.png") as imagen:
    imagen_destino = imagen.convert("RGB")
    imagen_destino = imagen_destino.resize((ancho, alto))

for i in range(cuadros_fundido):
    t = (i + 1) / cuadros_fundido
    imagen_fundido = Image.blend(imagen_origen, imagen_destino, t)
    cuadros.append(np.array(imagen_fundido))

print("Cuadros de fundido:", cuadros_fundido)
print("Total de cuadros acumulados:", len(cuadros))

datos = pd.read_csv(raiz / "datos" / "seguimiento.csv")
fechas = pd.to_datetime(datos["ultima_sesion"])

x = datos["sesiones_totales"].to_numpy()
y = (fechas - fechas.min()).dt.days.to_numpy()
z = datos["progreso"].to_numpy()

print("Registros para rotacion:", len(z))


def easing(t):
    return 3 * t**2 - 2 * t**3


fig = plt.figure(figsize=(ancho / 100, alto / 100), dpi=100)
ax = fig.add_subplot(111, projection="3d")

superficie = ax.plot_trisurf(
    x, y, z,
    cmap="cividis",
    edgecolor="gray",
    linewidth=0.3,
    vmin=z.min(),
    vmax=z.max(),
)

ax.set_title("Sesiones y progreso académico")
ax.set_xlabel("Cantidad de sesiones")
ax.set_ylabel("Días transcurridos")
ax.set_zlabel("Progreso (%)")

barra = fig.colorbar(superficie, ax=ax, shrink=0.65)
barra.set_label("Progreso académico (%)")

fig.text(
    0.5, 0.03,
    "7 registros de prueba. Interpolación triangular.",
    ha="center",
)

for i in range(cuadros_rotacion):
    t = i / (cuadros_rotacion - 1)
    angulo = azimut_inicial + giro * easing(t)

    ax.view_init(elev=elevacion, azim=angulo)
    fig.canvas.draw()

    imagen = np.asarray(fig.canvas.buffer_rgba())
    cuadros.append(imagen[:, :, :3].copy())

plt.close(fig)

print("Cuadros de rotacion:", cuadros_rotacion)
print("Total de cuadros acumulados:", len(cuadros))

tarjeta_cierre = Image.new("RGB", (ancho, alto), "#10233f")
dibujo_cierre = ImageDraw.Draw(tarjeta_cierre)

dibujo_cierre.text(
    (ancho // 2, 120),
    "CONCLUSIÓN",
    font=fuente_titulo,
    fill="#A6C7E8",
    anchor="mm",
)

dibujo_cierre.text(
    (ancho // 2, 300),
    "Sesiones de tutoría y progreso académico",
    font=fuente,
    fill="white",
    anchor="mm",
)

dibujo_cierre.text(
    (ancho // 2, 440),
    "7 registros de prueba. No demuestra causalidad.",
    font=fuente_secundaria,
    fill="#A6C7E8",
    anchor="mm",
)

dibujo_cierre.text(
    (ancho // 2, 620),
    "Sistema Web de Tutoría y Apoyo Estudiantil",
    font=fuente_autor,
    fill="white",
    anchor="mm",
)

for i in range(cuadros_cierre):
    cuadros.append(np.array(tarjeta_cierre))

print("Total de cuadros finales:", len(cuadros))
print("Duracion nominal:", len(cuadros) / fps)

ruta_final_gif = raiz / "salidas" / "D_final.gif"
ruta_final_mp4 = raiz / "salidas" / "D_final.mp4"

inicio = perf_counter()

imageio.mimsave(
    ruta_final_gif,
    cuadros,
    format="GIF-PIL",
    duration=1 / fps,
    loop=0,
)

tiempo_gif = perf_counter() - inicio

inicio = perf_counter()

with imageio.get_writer(
    ruta_final_mp4,
    fps=fps,
    codec="libx264",
    macro_block_size=16,
) as video:
    for cuadro in cuadros:
        video.append_data(cuadro)

tiempo_mp4 = perf_counter() - inicio

print("GIF generado:", ruta_final_gif.name)
print("Bytes GIF:", ruta_final_gif.stat().st_size)
print("Tiempo exportacion GIF:", tiempo_gif)

print("MP4 generado:", ruta_final_mp4.name)
print("Bytes MP4:", ruta_final_mp4.stat().st_size)
print("Tiempo exportacion MP4:", tiempo_mp4)