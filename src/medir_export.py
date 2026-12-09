
from pathlib import Path
from PIL import Image
import matplotlib.pyplot as plt
import numpy as np
import imageio.v2 as imageio
import imageio_ffmpeg

raiz = Path(__file__).resolve().parent.parent

ruta_fija = raiz / "salidas" / "D_tween.gif"
ruta_libre = raiz / "salidas" / "D_tween_libre.gif"

gif_fija = Image.open(ruta_fija)
gif_libre = Image.open(ruta_libre)

print("Escala fija:", gif_fija.n_frames)
print("Escala libre:", gif_libre.n_frames)

for ruta in [ruta_fija, ruta_libre]:
    with Image.open(ruta) as gif:
        duracion = 0

        for i in range(gif.n_frames):
            gif.seek(i)
            duracion += gif.info.get("duration", 0)

        print()
        print("Archivo:", ruta.name)
        print("Dimensiones:", gif.size)
        print("Cuadros:", gif.n_frames)
        print("Peso en bytes:", ruta.stat().st_size)
        print("Duracion en segundos:", duracion / 1000)
        print("FPS reales:", round(gif.n_frames / (duracion / 1000), 2))

indices = [0, 6, 12]
estados = ["Inicial", "Intermedio", "Final"]

fig, ejes = plt.subplots(2, 3, figsize=(18, 9))

for columna, indice in enumerate(indices):
    gif_fija.seek(indice)
    gif_libre.seek(indice)

    fija = np.array(gif_fija.convert("RGB"))
    libre = np.array(gif_libre.convert("RGB"))

    ejes[0, columna].imshow(fija)
    ejes[0, columna].set_title("Escala fija - " + estados[columna])

    ejes[1, columna].imshow(libre)
    ejes[1, columna].set_title("Escala libre - " + estados[columna])

    ejes[0, columna].axis("off")
    ejes[1, columna].axis("off")

    diferencia = np.count_nonzero(np.any(fija != libre, axis=2))

    print("Cuadro:", indice)
    print("Pixeles diferentes:", diferencia)

fig.suptitle("Comparacion de escala fija y libre", fontsize=18)

fig.tight_layout()

fig.savefig(
    raiz / "evidencia" / "D_fija_vs_libre.png",
    dpi=150,
    bbox_inches="tight"
)

gif_fija.close()
gif_libre.close()

ruta_final_gif = raiz / "salidas" / "D_final.gif"
ruta_final_mp4 = raiz / "salidas" / "D_final.mp4"

fps = 12
cuadros_esperados = 169
duracion_esperada = cuadros_esperados / fps

tiempo_gif = 6.351199
tiempo_mp4 = 1.4991887

indice = 84
instante = indice / fps

with Image.open(ruta_final_gif) as gif:
    cuadros_gif = gif.n_frames
    dimensiones_gif = gif.size
    duracion_gif = 0
    cuadro_gif = None

    for i in range(cuadros_gif):
        gif.seek(i)
        tiempo = gif.info.get("duration", 0)

        if i == indice:
            cuadro_gif = np.array(gif.convert("RGB"))
            indice_gif = i

        duracion_gif += tiempo

    duracion_gif /= 1000

cuadros_mp4, duracion_mp4 = imageio_ffmpeg.count_frames_and_secs(
    str(ruta_final_mp4)
)

with imageio.get_reader(ruta_final_mp4) as video:
    cuadro_mp4 = video.get_data(indice)

dimensiones_mp4 = (
    cuadro_mp4.shape[1],
    cuadro_mp4.shape[0]
)

colores_gif = len(np.unique(cuadro_gif.reshape(-1, 3), axis=0))
colores_mp4 = len(np.unique(cuadro_mp4.reshape(-1, 3), axis=0))

peso_gif = ruta_final_gif.stat().st_size
peso_mp4 = ruta_final_mp4.stat().st_size

print()
print("Archivo:", ruta_final_gif.name)
print("Dimensiones:", dimensiones_gif)
print("Peso en bytes:", peso_gif)
print("Cuadros:", cuadros_gif)
print("Cuadros esperados:", cuadros_esperados)
print("Duracion esperada:", duracion_esperada)
print("Duracion real:", duracion_gif)
print("Colores distintos:", colores_gif)
print("Tiempo de exportacion registrado:", tiempo_gif)

print()
print("Archivo:", ruta_final_mp4.name)
print("Dimensiones:", dimensiones_mp4)
print("Peso en bytes:", peso_mp4)
print("Cuadros:", cuadros_mp4)
print("Cuadros esperados:", cuadros_esperados)
print("Duracion esperada:", duracion_esperada)
print("Duracion real:", duracion_mp4)
print("Colores distintos:", colores_mp4)
print("Tiempo de exportacion registrado:", tiempo_mp4)

print()
print("Instante comparado:", instante)
print("Indice GIF:", indice_gif)
print("Indice MP4:", indice)
print("Diferencia de duracion GIF:", duracion_gif - duracion_esperada)
print("Diferencia de duracion MP4:", duracion_mp4 - duracion_esperada)
print("Reduccion de peso MP4 (%):", round((1 - peso_mp4 / peso_gif) * 100, 2))

plt.show()
