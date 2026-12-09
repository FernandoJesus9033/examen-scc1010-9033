
## Parte A. Figura por defecto y figura decidida

### Auditoría de las 12 verificaciones

| N.º | Figura por defecto | Figura decidida | Comprobación |
|---|---|---|---|
| 1 | Pendiente | Sí | Ancho y resolución |
| 2 | Pendiente | Sí | Tamaño mínimo de letra |
| 3 | No | Sí | Etiquetas y unidades |
| 4 | No aplica | Sí | Barra de color |
| 5 | No aplica | No aplica | Cantidad de series |
| 6 | Sí | Sí | Paleta y escala de grises |
| 7 | No aplica | No aplica | Distinción visual |
| 8 | Sí | Sí | Gráfica de dispersión |
| 9 | No aplica | No aplica | No contiene barras |
| 10 | No | Sí | Declaración de datos de prueba |
| 11 | No | Sí | Fuente de datos |
| 12 | Sí | Sí | Ejecución del script con CSV |

### Cambios realizados

Se agregaron el título, las etiquetas de los ejes,
la paleta Cividis, una barra de color y una cuadrícula
para facilitar la lectura de los datos.

La figura se configuró con un ancho de 180 mm y una
exportación PNG a 300 dpi. También se incorporó la
fuente de los datos y se generó una versión en PDF.

### Justificación y alternativas descartadas

La gráfica de dispersión permite observar la relación
entre la cantidad de sesiones de tutoría y el porcentaje
de progreso académico de los siete registros de prueba.

Se utilizó la paleta Cividis porque permite representar
los valores de progreso mediante una escala secuencial
con cambios graduales de luminosidad.

Se incorporaron etiquetas, unidades, una barra de color
y una cuadrícula para facilitar la interpretación.

El ancho de 180 mm y el tamaño de letra de 9 pt
permiten mantener la legibilidad de la figura.

La gráfica de líneas sería una alternativa menos
adecuada, porque podría sugerir una continuidad
entre registros independientes.

Una gráfica de barras dificultaría observar directamente
la relación entre las dos variables cuantitativas.

### Cálculo del tamaño de letra

- Ancho final: 180 mm.
- Tamaño de letra utilizado: 9 pt.

W = 180 / 25.4 = 7.0866 pulgadas.

f_final = (9 × 180) / (25.4 × 7.0866)

Resultado aproximado: 9 pt.

Tamaño mínimo requerido: 8 pt.

El tamaño de letra calculado supera el mínimo
requerido por un punto tipográfico.

### Interpretación de los resultados

Datos observados:

- Total de registros de prueba: 7.
- Cantidad mínima de sesiones: 2.
- Cantidad máxima de sesiones: 9.
- Progreso mínimo: 55 %.
- Progreso máximo: 91 %.

Los registros presentan una relación positiva entre
la cantidad de sesiones y el progreso académico.

El registro con dos sesiones presenta un progreso
del 55 %, mientras que el registro con nueve sesiones
alcanza un progreso del 91 %.

Sin embargo, debido a que solamente se utilizaron
siete registros de prueba, no es posible generalizar
los resultados ni establecer una relación causal.

### Comparación antes y después

La figura decidida incorpora etiquetas, colores y
referencias visuales que no estaban presentes en
la figura por defecto.

**Figura A1. Gráfica por defecto.**

![Figura por defecto](../salidas/grafica_inicial.png)

**Figura A2. Gráfica decidida con las mejoras.**

![Figura decidida](../salidas/A_decidida.png)

**Figura A3. Comparación antes y después.**

![Comparación](../salidas/A_antes_despues.png)

### Archivos generados

- src/grafica_2d.py
- src/comparacion.py
- salidas/grafica_inicial.png
- salidas/A_decidida.png
- salidas/A_decidida.pdf
- salidas/A_antes_despues.png

---

## Parte B. Superficie 3D y transformaciones geométricas

### B1. Superficie tridimensional

Variables utilizadas:

- Eje X: cantidad de sesiones.
- Eje Y: días transcurridos.
- Eje Z: progreso académico (%).
- Total de registros de prueba: 7.
- Paleta: Cividis.
- Elevación: 35°.
- Azimut: 30°.
- Interpolación triangular.
- Resolución: 300 dpi.

La superficie tridimensional permite visualizar
simultáneamente las tres variables seleccionadas.

Se utilizó una interpolación triangular debido a
que los registros no forman una cuadrícula regular.

La superficie interpolada representa visualmente
los registros disponibles y no constituye nuevas
observaciones académicas reales.

**Figura B1. Superficie tridimensional.**

![Superficie 3D](../salidas/B_superficie.png)

### B2. Vista opuesta

- Elevación: 35°.
- Azimut: 210°.
- Diferencia angular: 180°.

La segunda vista conserva la elevación y modifica
el azimut en 180°, permitiendo observar la superficie
desde la dirección opuesta.

La comparación permite identificar cómo cambia la
percepción de la superficie dependiendo de la
posición de la cámara, sin modificar los datos.

**Figura B2. Superficie desde la vista opuesta.**

![Vista opuesta](../salidas/B_vista_opuesta.png)

### B3. Transformaciones geométricas

Parámetros utilizados:

- Punto original: (9, 13, 91).
- Escalamiento en X: 1.
- Escalamiento en Y: 0.5.
- Rotación: 45°.
- Pivote elegido: (9, 13).
- Matrices homogéneas de 3 × 3.

El punto original corresponde a un registro con
nueve sesiones, trece días transcurridos y un
progreso académico del 91 %.

Después del escalamiento en Y:

P' = (9, 6.5, 91)

Composición de matrices:

M = T(P) · R(45°) · T(-P) · S

Matriz obtenida mediante el cálculo manuscrito:

| 0.7071 | -0.35355 | 11.8284 |
|---:|---:|---:|
| 0.7071 | 0.35355 | -2.5562 |
| 0 | 0 | 1 |

Resultado manuscrito:

Pf = (13.5962, 8.4039, 91)

Resultado computacional:

Pf = (13.5962, 8.4038, 91)

La diferencia de 0.0001 en Y corresponde al
redondeo de los valores trigonométricos.

La coordenada Z permanece sin modificaciones.

Las coordenadas transformadas representan una
operación geométrica y no nuevos registros
académicos reales.

### Representación gráfica

Se utilizó Matplotlib para representar el punto
original y el punto transformado en el plano XY.

El punto azul representa las coordenadas originales
y el pivote seleccionado.

El punto rojo representa las coordenadas obtenidas
después de aplicar la transformación.

La flecha indica el desplazamiento entre ambos puntos.

**Figura B3. Representación gráfica de la transformación.**

![Transformación](../salidas/B_transformacion.png)

### Justificación de las decisiones

La superficie tridimensional permite representar
simultáneamente la cantidad de sesiones, los días
transcurridos y el progreso académico.

Se utilizó una interpolación triangular debido a
que los registros no forman una cuadrícula regular.

La cámara se configuró con una elevación de 35°
y un azimut de 30°. La segunda vista utiliza un
azimut de 210° para observar la superficie desde
la dirección opuesta.

Se aplicó un escalamiento de 0.5 en el eje Y,
seguido de una rotación de 45° alrededor del
pivote seleccionado (9, 13).

El escalamiento se realizó respecto al origen.
Posteriormente, la rotación se efectuó mediante
matrices de traslación y rotación.

Inicialmente se plantearon matrices de 4 × 4,
pero se corrigió el procedimiento para utilizar
matrices homogéneas de 3 × 3 en el plano XY.

La coordenada Z se conservó sin modificaciones.

Una rotación directa respecto al origen produciría
un resultado diferente, debido a que no consideraría
el pivote seleccionado.

Los resultados obtenidos mediante NumPy permiten
comprobar el procedimiento manuscrito, con una
diferencia mínima ocasionada por el redondeo.

### Evidencias del procedimiento manuscrito

**Evidencia B3.01. Selección del punto original.**

Cálculo del tamaño de letra, identificación de
las variables y determinación de los días transcurridos.

![Evidencia manuscrita 1](../evidencia/B3_evidencia_01.jpg)

**Evidencia B3.02. Escalamiento y rotación.**

Desarrollo inicial del escalamiento y construcción
de la matriz de rotación de 45°.

![Evidencia manuscrita 2](../evidencia/B3_evidencia_02.jpg)

**Evidencia B3.03. Composición de matrices.**

Construcción de las matrices de traslación,
escalamiento y composición de la transformación.

![Evidencia manuscrita 3](../evidencia/B3_evidencia_03.jpg)

**Evidencia B3.04. Resultado final manuscrito.**

Aplicación de la matriz compuesta al punto original
y obtención de las coordenadas transformadas.

![Evidencia manuscrita 4](../evidencia/B3_evidencia_04.jpg)

### Evidencias de implementación en Python

**Evidencia B3.05. Código de transformación.**

Implementación de las matrices homogéneas de 3 × 3
mediante NumPy en Visual Studio Code.

![Código completo](../evidencia/B3_05_codigo_completo.webp)

**Evidencia B3.06. Ejecución del programa.**

Ejecución del archivo transformacion.py desde
la terminal de Visual Studio Code.

![Ejecución](../evidencia/B3_06_ejecucion.webp)

**Evidencia B3.07. Comprobación numérica.**

Visualización de la matriz resultante, el punto
original y las coordenadas finales.

![Resultado numérico](../evidencia/B3_07_resultado.png)

**Evidencia B3.08. Incorporación de Matplotlib.**

Importación de la biblioteca necesaria para
representar gráficamente la transformación.

![Importación](../evidencia/B3_08_importacion_matplotlib.webp)

**Evidencia B3.09. Código de representación gráfica.**

Implementación de los puntos, flecha, cuadrícula,
leyenda y exportación de la figura.

![Código gráfico](../evidencia/B3_09_codigo_grafica.webp)

**Evidencia B3.10. Primera visualización.**

Comprobación visual del desplazamiento entre
el punto original y el punto transformado.

![Primera visualización](../evidencia/B3_10_visualizacion.webp)

**Evidencia B3.11. Generación del archivo PNG.**

Verificación de la creación de B_transformacion.png
dentro de la carpeta salidas.

![Archivo PNG](../evidencia/B3_11_archivo_png.webp)

**Evidencia B3.12. Corrección de los ejes.**

Sustitución de las etiquetas genéricas X e Y por
los nombres de las variables correspondientes.

![Corrección de ejes](../evidencia/B3_12_correccion_ejes.webp)

**Evidencia B3.13. Código final.**

Verificación del código actualizado con los
nombres correspondientes de ambos ejes.

![Código final](../evidencia/B3_13_codigo_final.webp)

**Evidencia B3.14. Ejecución final.**

Visualización de la gráfica corregida y ejecución
del programa sin errores observados.

![Ejecución final](../evidencia/B3_14_ejecucion_grafica.webp)

**Evidencia B3.15. Validación de resultados.**

Comprobación de la consistencia de los resultados
numéricos en las ejecuciones realizadas.

![Validación](../evidencia/B3_15_validacion_terminal.webp)

**Evidencia B3.16. Gráfica final.**

Representación definitiva de la transformación,
con etiquetas, cuadrícula, leyenda y desplazamiento.

![Gráfica final](../evidencia/B3_16_grafica_final.webp)

**Evidencia B3.17. Verificación de archivos.**

Comprobación de los scripts y archivos gráficos
generados dentro de la estructura del proyecto.

![Archivos generados](../evidencia/B3_17_archivo_generado.webp)

### B4. Iluminación y sombreado

| Parámetro | Iluminación 1 | Iluminación 2 |
|---|---|---|
| Azimut de luz | 45° | 225° |
| Altitud de luz | 60° | 60° |
| Elevación de cámara | 35° | 35° |
| Azimut de cámara | 30° | 30° |
| Color base | Steelblue | Steelblue |
| Sombreado | Activado | Activado |

**Figura B4.1. Superficie con iluminación 1.**

![Iluminación 1](../salidas/B_luz1.png)

**Figura B4.2. Superficie con iluminación 2.**

![Iluminación 2](../salidas/B_luz2.png)

### Comparación de la iluminación

La primera imagen presenta una tonalidad azul más oscura,
mientras que la segunda presenta una tonalidad azul más clara.
La geometría y los datos permanecen sin cambios. La diferencia
visual corresponde a la dirección de la fuente de iluminación.

### Archivos generados

- src/parte_b.py
- src/transformacion.py
- salidas/B_superficie.png
- salidas/B_vista_opuesta.png
- salidas/B_transformacion.png
- salidas/B_luz1.png
- salidas/B_luz2.png

---

## Parte C. Relleno y síntesis con datos propios

### C1. Clasificación por intervalos iguales y cuantiles

Datos de trabajo: siete registros de prueba, agrupados en seis materias.
Variable: promedio de progreso académico (%). Paleta: Cividis, cuatro clases.

| Materia ID | Progreso promedio (%) |
|---|---:|
| 1 | 78.5 |
| 2 | 62 |
| 6 | 55 |
| 7 | 91 |
| 9 | 78 |
| 10 | 88 |

| Método | Límites de clase (%) |
|---|---|
| Intervalos iguales | 55, 64, 73, 82, 91 |
| Cuantiles | 55, 66, 78.25, 85.625, 91 |

**Figura C1. Comparación de clasificaciones.**

![Comparación](../salidas/C_comparacion.png)

**Figura C2. Relleno y cortes de clasificación.**

![Cortes](../salidas/C_cortes.png)

### Comparación de los métodos

| Clase | Intervalos iguales: frecuencia | Cuantiles: frecuencia |
|---|---:|---:|
| 1 | 2 | 2 |
| 2 | 0 | 1 |
| 3 | 2 | 1 |
| 4 | 2 | 2 |
| Total | 6 | 6 |

### Regiones sin datos

Las seis materias observadas tienen datos de progreso. No se dispone del catálogo completo de materias para determinar el número de regiones ausentes fuera de esta muestra.

### C2. Frases falsas y comprobación numérica

Datos para contrastar las interpretaciones de los mapas: las materias 1 y 9 tienen promedios de 78.5 % y 78 %, respectivamente. La materia 9 cambia de la tercera clase en intervalos iguales a la segunda clase en cuantiles. Los colores representan intervalos, no valores exactos.

### C3. Síntesis medida mediante Treemap

Script de medición: `src/medir_flujo.py`.
La jerarquía corresponde a carpeta y extensión. El área representa bytes y el color de las hojas representa la cantidad de archivos. Se excluyeron `.git` y las dos salidas de síntesis para evitar que la medición incluya sus propios resultados. Esta exclusión adicional debe justificarse y contrastarse con el alcance solicitado.

**Figura C3. Treemap complementario de tutorías.**

![Treemap de tutorías](../salidas/C_treemap.png)

**Figura C4. Distribución del tamaño del repositorio.**

![Síntesis del repositorio](../salidas/C_sintesis.png)


### Comprobación de bytes y archivos

Resultados de la ejecución anterior a la ampliación del reporte:

| Carpeta | Extensión | Bytes | Archivos |
|---|---|---:|---:|
| Raíz | .md | 619 | 2 |
| Raíz | .py | 0 | 1 |
| Raíz | .txt | 55 | 1 |
| datos | .csv | 194 | 1 |
| evidencia | .txt | 642 | 1 |
| reporte | .md | 11838 | 1 |
| salidas | .pdf | 20200 | 1 |
| salidas | .png | 2328043 | 11 |
| src | .py | 12619 | 8 |
| Total | | 2374210 | 27 |

Salida registrada en la terminal:

```text
Bytes del repositorio: 2374210
Bytes agrupados: 2374210
Diferencia de bytes: 0
Archivos del repositorio: 27
Archivos agrupados: 27
Comprobación: CORRECTA
```

La comprobación anterior es interna al script. Está pendiente contrastarla con una medición independiente del sistema operativo bajo las mismas exclusiones. El tamaño cambiará al modificar este reporte.

### Interpretación de los resultados

Dato de referencia: los PNG representan aproximadamente el 98.06 % de los bytes contabilizados en esa ejecución.

Los archivos PNG concentran 2,328,043 de los 2,374,210 bytes medidos.

### Evidencias de implementación

Capturas incorporadas a la carpeta `evidencia/`.

**C 01 codigo treemap academico.**

![C 01 codigo treemap academico](../evidencia/C_01_codigo_treemap_academico.webp)

**C 02 codigo treemap continuacion.**

![C 02 codigo treemap continuacion](../evidencia/C_02_codigo_treemap_continuacion.webp)

**C 03 ejecucion treemap academico.**

![C 03 ejecucion treemap academico](../evidencia/C_03_ejecucion_treemap_academico.webp)

**C 04 archivos treemap.**

![C 04 archivos treemap](../evidencia/C_04_archivos_treemap.webp)

**C 05 preparacion medicion.**

![C 05 preparacion medicion](../evidencia/C_05_preparacion_medicion.webp)

**C 06 codigo inicial.**

![C 06 codigo inicial](../evidencia/C_06_codigo_inicial.webp)

**C 07 primera ejecucion.**

![C 07 primera ejecucion](../evidencia/C_07_primera_ejecucion.webp)

**C 08 codigo conteo.**

![C 08 codigo conteo](../evidencia/C_08_codigo_conteo.webp)

**C 09 resultado conteo.**

![C 09 resultado conteo](../evidencia/C_09_resultado_conteo.webp)

**C 10 codigo agrupacion.**

![C 10 codigo agrupacion](../evidencia/C_10_codigo_agrupacion.webp)

**C 11 resultado agrupacion.**

![C 11 resultado agrupacion](../evidencia/C_11_resultado_agrupacion.webp)

**C 12 codigo validacion.**

![C 12 codigo validacion](../evidencia/C_12_codigo_validacion.webp)

**C 13 resultado validacion.**

![C 13 resultado validacion](../evidencia/C_13_resultado_validacion.webp)

**C 14 instalacion dependencias.**

![C 14 instalacion dependencias](../evidencia/C_14_instalacion_dependencias.webp)

**C 15 dependencias.**

![C 15 dependencias](../evidencia/C_15_dependencias.webp)

**C 16 importaciones.**

![C 16 importaciones](../evidencia/C_16_importaciones.webp)

**C 17 tabla datos.**

![C 17 tabla datos](../evidencia/C_17_tabla_datos.webp)

**C 18 ejecucion tabla.**

![C 18 ejecucion tabla](../evidencia/C_18_ejecucion_tabla.webp)

**C 19 resultado tabla.**

![C 19 resultado tabla](../evidencia/C_19_resultado_tabla.webp)

**C 20 codigo treemap repositorio.**

![C 20 codigo treemap repositorio](../evidencia/C_20_codigo_treemap_repositorio.webp)

**C 21 vista interactiva.**

![C 21 vista interactiva](../evidencia/C_21_vista_interactiva.webp)

**C 22 vista general.**

![C 22 vista general](../evidencia/C_22_vista_general.webp)

**C 23 navegacion.**

![C 23 navegacion](../evidencia/C_23_navegacion.webp)

**C 24 categoria.**

![C 24 categoria](../evidencia/C_24_categoria.webp)

**C 25 archivos html.**

![C 25 archivos html](../evidencia/C_25_archivos_html.webp)

**C 26 codigo exportacion.**

![C 26 codigo exportacion](../evidencia/C_26_codigo_exportacion.webp)

**C 27 ejecucion exportacion.**

![C 27 ejecucion exportacion](../evidencia/C_27_ejecucion_exportacion.webp)

**C 28 vista previa.**

![C 28 vista previa](../evidencia/C_28_vista_previa.webp)

**C 29 correccion exclusiones.**

![C 29 correccion exclusiones](../evidencia/C_29_correccion_exclusiones.webp)

**C 30 ejecucion corregida.**

![C 30 ejecucion corregida](../evidencia/C_30_ejecucion_corregida.webp)

**C 31 treemap corregido.**

![C 31 treemap corregido](../evidencia/C_31_treemap_corregido.webp)

**C 32 archivos exportados.**

![C 32 archivos exportados](../evidencia/C_32_archivos_exportados.webp)

**C 33 estructura repositorio.**

![C 33 estructura repositorio](../evidencia/C_33_estructura_repositorio.webp)

**C 34 requirements.**

![C 34 requirements](../evidencia/C_34_requirements.webp)

**C 35 reporte actualizado.**

![C 35 reporte actualizado](../evidencia/C_35_reporte_actualizado.webp)

**C 36 powershell ubicacion.**

![C 36 powershell ubicacion](../evidencia/C_36_powershell_ubicacion.webp)

**C 37 medicion powershell.**

![C 37 medicion powershell](../evidencia/C_37_medicion_powershell.webp)

**C 38 coincidencia python.**

![C 38 coincidencia python](../evidencia/C_38_coincidencia_python.webp)

**C 39 treemap final.**

![C 39 treemap final](../evidencia/C_39_treemap_final.webp)

**C 40 comparacion inicial.**

![C 40 comparacion inicial](../evidencia/C_40_comparacion_inicial.webp)

**C 41 comparacion histogramas.**

![C 41 comparacion histogramas](../evidencia/C_41_comparacion_histogramas.webp)

**C resultado comparacion.**

![C resultado comparacion](../evidencia/C_resultado_comparacion.webp)

**C resultado treemap.**

![C resultado treemap](../evidencia/C_resultado_treemap.webp)

### Archivos generados

- src/parte_c.py
- src/treemap.py
- src/medir_flujo.py
- salidas/C_comparacion.png
- salidas/C_cortes.png
- salidas/C_treemap.png
- salidas/C_sintesis.html
- salidas/C_sintesis.png

La captura C.33 muestra los archivos nuevos todavía sin seguimiento de Git.

---

## Parte D. Animación y exportación

### D1. Dos estados e interpolación

Se utilizaron los siete registros de prueba de tutorías. La animación compara el estado inicial con el estado procesado, no dos fechas de observación. Los cuadros intermedios representan una interpolación y no nuevas mediciones académicas.

Parámetros de la tarjeta 2: N = 12, 12 fps, giro de 360°, easing suave y duración máxima de 15 segundos.

Se generaron 13 cuadros para la transición, incluyendo los extremos. La escala fija conserva el intervalo de progreso de 55 % a 91 %.

[Animación con escala fija](../salidas/D_tween.gif)

### D2. Comparación de escala fija y libre

| Parámetro | Escala fija | Escala libre |
|---|---:|---:|
| Dimensiones | 1200 × 720 | 1200 × 720 |
| Cuadros | 13 | 13 |
| Bytes | 167291 | 167291 |
| Duración real (s) | 1.04 | 1.04 |
| FPS reales | 12.5 | 12.5 |

La comparación mediante Pillow y NumPy registró cero píxeles diferentes en los cuadros 0, 6 y 12. Los extremos de progreso permanecen en 55 % y 91 % en los estados comparados. Por ello, en esta prueba no se observó una conclusión falsa provocada por la escala libre. No se puede afirmar que exista una diferencia visual que las mediciones no muestran.

**Figura D1. Comparación de los estados inicial, intermedio y final.**

![Comparación de escalas](../evidencia/D_fija_vs_libre.png)

[Animación con escala libre](../salidas/D_tween_libre.gif)

### D3. Montaje y producto final

Se integraron la tarjeta inicial, la transición, el fundido, la rotación de la superficie tridimensional y la tarjeta de cierre mediante `src/montaje_final.py`. El easing corresponde al movimiento de cámara. La superficie representa siete registros de prueba mediante interpolación triangular.

| Segmento | Cuadros |
|---|---:|
| Tarjeta inicial | 24 |
| Transición | 13 |
| Fundido | 12 |
| Rotación | 96 |
| Tarjeta de cierre | 24 |
| Total | 169 |

Duración nominal = 169 / 12 = 14.0833 s.

El máximo permitido es 15 s, equivalente a 180 cuadros a 12 fps. El montaje utiliza 169 cuadros, por lo que queda un margen de 11 cuadros.

Se comprobó la reproducción de los archivos GIF y MP4 mediante las capturas de los reproductores. La conclusión del montaje se limita a la asociación entre sesiones y progreso en los siete registros de prueba, sin establecer causalidad.

[Montaje GIF](../salidas/D_final.gif) · [Montaje MP4](../salidas/D_final.mp4)

### D4. Medición y comparación de formatos

Se utilizó `src/medir_export.py` para leer los archivos finales. La duración del GIF se obtuvo sumando las duraciones de sus cuadros con Pillow y la del MP4 mediante `imageio_ffmpeg.count_frames_and_secs`. Se corrigió la comparación de colores para utilizar el mismo índice de cuadro (84) en ambos archivos.

| Archivo | Bytes | Cuadros | Duración esperada (s) | Duración real (s) | Colores en cuadro 84 | Exportación (s) |
|---|---:|---:|---:|---:|---:|---:|
| D_final.gif | 8930519 | 169 | 14.0833 | 13.52 | 252 | 6.351199 |
| D_final.mp4 | 1308225 | 169 | 14.0833 | 14.08 | 6698 | 1.4991887 |

Ambos archivos tienen dimensiones de 1200 × 720. Los tiempos de exportación corresponden a los valores registrados durante la ejecución del montaje, no a una nueva medición.

El GIF presenta una diferencia de −0.5633 s respecto a la duración nominal. Su duración de 13.52 s equivale a 80 ms por cuadro, consistente con la resolución temporal del formato GIF en centésimas de segundo. El MP4 presenta una diferencia de aproximadamente −0.0033 s, consistente con el redondeo de la duración informada.

El MP4 reduce el peso en 85.35 % respecto al GIF. El número de colores distintos corresponde al cuadro analizado y no constituye por sí solo una medida de fidelidad visual.

Como decisión de formato se propone utilizar el MP4 como material suplementario por su menor peso y duración más cercana a la nominal, y el GIF en el README por su reproducción directa como imagen animada. La incorporación efectiva al README queda por verificar.

### Archivos generados

- src/parte_d.py
- src/montaje_final.py
- src/medir_export.py
- salidas/D_tween.gif
- salidas/D_tween_libre.gif
- salidas/D_final.gif
- salidas/D_final.mp4
- evidencia/D_fija_vs_libre.png

También se modificó `requirements.txt`.

### Control de versiones

Se ejecutaron `git add .`, `git commit -m "parte-D"` y `git push origin main`. El commit `1abcf46` registra nueve archivos modificados y 532 inserciones. La terminal confirmó que la rama `main` quedó sincronizada con `origin/main` y sin cambios pendientes en ese momento. El reporte ampliado y las capturas adicionales no formaban parte de ese commit.

### Evidencias de implementación

**D 59 codigo corregido.**

![D 59 codigo corregido](../evidencia/D_59_codigo_corregido.webp)

**D 60 tarjeta definitiva.**

![D 60 tarjeta definitiva](../evidencia/D_60_tarjeta_definitiva.webp)

**D 61 estructura repositorio.**

![D 61 estructura repositorio](../evidencia/D_61_estructura_repositorio.webp)

**D 62 codigo incorporacion.**

![D 62 codigo incorporacion](../evidencia/D_62_codigo_incorporacion.webp)

**D 63 visualizacion montaje.**

![D 63 visualizacion montaje](../evidencia/D_63_visualizacion_montaje.webp)

**D 64 terminal 37 cuadros.**

![D 64 terminal 37 cuadros](../evidencia/D_64_terminal_37_cuadros.webp)

**D 65 codigo corregido.**

![D 65 codigo corregido](../evidencia/D_65_codigo_corregido.webp)

**D 66 codigo fundido.**

![D 66 codigo fundido](../evidencia/D_66_codigo_fundido.webp)

**D 67 ejecucion fundido.**

![D 67 ejecucion fundido](../evidencia/D_67_ejecucion_fundido.webp)

**D 68 lectura datos rotacion.**

![D 68 lectura datos rotacion](../evidencia/D_68_lectura_datos_rotacion.webp)

**D 69 codigo easing.**

![D 69 codigo easing](../evidencia/D_69_codigo_easing.webp)

**D 70 terminal rotacion.**

![D 70 terminal rotacion](../evidencia/D_70_terminal_rotacion.webp)

**D 71 codigo rotacion.**

![D 71 codigo rotacion](../evidencia/D_71_codigo_rotacion.webp)

**D 72 terminal 145 cuadros.**

![D 72 terminal 145 cuadros](../evidencia/D_72_terminal_145_cuadros.webp)

**D 73 codigo cierre pendiente.**

![D 73 codigo cierre pendiente](../evidencia/D_73_codigo_cierre_pendiente.webp)

**D 74 codigo cierre.**

![D 74 codigo cierre](../evidencia/D_74_codigo_cierre.webp)

**D 75 terminal montaje.**

![D 75 terminal montaje](../evidencia/D_75_terminal_montaje.webp)

**D 76 estructura.**

![D 76 estructura](../evidencia/D_76_estructura.webp)

**D 77 codigo inicio.**

![D 77 codigo inicio](../evidencia/D_77_codigo_inicio.webp)

**D 78 codigo titulo.**

![D 78 codigo titulo](../evidencia/D_78_codigo_titulo.webp)

**D 79 codigo cierre previo.**

![D 79 codigo cierre previo](../evidencia/D_79_codigo_cierre_previo.webp)

**D 79 configuracion montaje.**

![D 79 configuracion montaje](../evidencia/D_79_configuracion_montaje.webp)

**D 80 codigo tarjeta inicial.**

![D 80 codigo tarjeta inicial](../evidencia/D_80_codigo_tarjeta_inicial.webp)

**D 81 fundido datos easing.**

![D 81 fundido datos easing](../evidencia/D_81_fundido_datos_easing.webp)

**D 82 rotacion codigo cierre.**

![D 82 rotacion codigo cierre](../evidencia/D_82_rotacion_codigo_cierre.webp)

**D 83 codigo tarjeta cierre.**

![D 83 codigo tarjeta cierre](../evidencia/D_83_codigo_tarjeta_cierre.webp)

**D 84 terminal montaje actualizado.**

![D 84 terminal montaje actualizado](../evidencia/D_84_terminal_montaje_actualizado.webp)

**D 85 codigo exportacion gif mp4.**

![D 85 codigo exportacion gif mp4](../evidencia/D_85_codigo_exportacion_gif_mp4.webp)

**D 86 terminal exportacion final.**

![D 86 terminal exportacion final](../evidencia/D_86_terminal_exportacion_final.webp)

**D 87 archivos finales generados.**

![D 87 archivos finales generados](../evidencia/D_87_archivos_finales_generados.webp)

**D 88 reproduccion mp4 vscode.**

![D 88 reproduccion mp4 vscode](../evidencia/D_88_reproduccion_mp4_vscode.webp)

**D 89 comparacion visual mp4 gif.**

![D 89 comparacion visual mp4 gif](../evidencia/D_89_comparacion_visual_mp4_gif.webp)

**D 90 codigo original medicion.**

![D 90 codigo original medicion](../evidencia/D_90_codigo_original_medicion.webp)

**D 91 codigo medicion final.**

![D 91 codigo medicion final](../evidencia/D_91_codigo_medicion_final.webp)

**D 92 codigo comparacion formatos.**

![D 92 codigo comparacion formatos](../evidencia/D_92_codigo_comparacion_formatos.webp)

**D 93 terminal mediciones finales.**

![D 93 terminal mediciones finales](../evidencia/D_93_terminal_mediciones_finales.webp)

**D 94 comparacion escala fija libre.**

![D 94 comparacion escala fija libre](../evidencia/D_94_comparacion_escala_fija_libre.webp)

**D 95 estructura proyecto actual.**

![D 95 estructura proyecto actual](../evidencia/D_95_estructura_proyecto_actual.webp)

**D 96 codigo mismo fotograma.**

![D 96 codigo mismo fotograma](../evidencia/D_96_codigo_mismo_fotograma.webp)

**D 97 terminal mediciones definitivas.**

![D 97 terminal mediciones definitivas](../evidencia/D_97_terminal_mediciones_definitivas.webp)

**D 98 comparacion escalas verificada.**

![D 98 comparacion escalas verificada](../evidencia/D_98_comparacion_escalas_verificada.webp)

**D 99 estructura precommit.**

![D 99 estructura precommit](../evidencia/D_99_estructura_precommit.webp)

**D 100 git status historial.**

![D 100 git status historial](../evidencia/D_100_git_status_historial.webp)

**D 101 git log.**

![D 101 git log](../evidencia/D_101_git_log.webp)

**D 102 git branch.**

![D 102 git branch](../evidencia/D_102_git_branch.webp)

**D 103 git status previo.**

![D 103 git status previo](../evidencia/D_103_git_status_previo.webp)

**D 104 git add.**

![D 104 git add](../evidencia/D_104_git_add.webp)

**D 105 git commit.**

![D 105 git commit](../evidencia/D_105_git_commit.webp)

**D 106 git push.**

![D 106 git push](../evidencia/D_106_git_push.webp)

**D 107 git status final.**

![D 107 git status final](../evidencia/D_107_git_status_final.webp)

---

## Parte E. Reporte reflexivo

### E1. Mi pregunta y su respuesta

Mi pregunta inicial fue: ¿Existe una relación entre la cantidad de sesiones de tutoría y el progreso académico registrado?

La figura A_decidida.png es la que mejor responde a mi pregunta, porque permite observar directamente la relación entre ambas variables. Identifiqué que el registro con dos sesiones presenta un progreso del 55 %, mientras que el registro con nueve sesiones alcanza el 91 %.

Los siete registros muestran una asociación positiva entre las variables. Sin embargo, no puedo afirmar que las sesiones sean la causa directa del incremento del progreso académico, debido al tamaño de la muestra y a que los datos corresponden a registros de prueba.

**Evidencia:** A_decidida.png, seguimiento.csv y commit d6e9d2e.

### E2. La decisión que cambia la conclusión

Elegí la comparación entre intervalos iguales y cuantiles porque ambos métodos representan los mismos valores, pero modifican su clasificación visual.

Con intervalos iguales, la materia 9, cuyo progreso promedio es del 78 %, pertenece a la tercera clase. Con cuantiles, pertenece a la segunda clase.

Un lector podría interpretar este cambio de color como una disminución del progreso, aunque el valor permanece exactamente igual.

Considero que presentar ambos métodos junto con sus límites de clasificación es una decisión más transparente, porque permite distinguir los cambios de representación de los cambios reales en los datos.

**Evidencia:** C_comparacion.png, C_cortes.png y commit 47afab1.

### E3. Lo que mi dato no me dejó hacer

Mi principal limitación fue disponer únicamente de siete registros de prueba, correspondientes a seis materias y sin una serie histórica individual suficiente para representar una evolución académica real.

Esta limitación modificó mi decisión durante la construcción de la animación. En lugar de representar un crecimiento temporal inexistente, utilicé una transición entre los valores originales y los valores procesados mediante la agrupación por materia.

Generé 13 cuadros para representar esta interpolación, incluyendo los estados inicial y final.

Los cuadros intermedios representan operaciones matemáticas y no nuevas observaciones académicas.

**Evidencia:** inventario.txt, D_tween.gif y commit 1abcf46.

### E4. La opción por defecto que habría fallado

La configuración inicial de Matplotlib no proporcionaba todas las referencias necesarias para interpretar correctamente mi gráfica.

Decidí incorporar etiquetas con unidades, una barra de color, una cuadrícula y la paleta Cividis. También establecí un ancho de 180 mm, una resolución de 300 dpi y un tamaño de letra de 9 puntos.

Estas decisiones permiten identificar que el progreso académico se encuentra entre 55 % y 91 %, mientras que la cantidad de sesiones varía entre 2 y 9.

La comparación antes y después demuestra la importancia de adaptar la configuración gráfica a las características de los datos y a los requisitos de legibilidad.

**Evidencia:** A_antes_despues.png y commit d6e9d2e.

---

## Bitácora de decisiones

Los horarios corresponden al registro de los commits de Git, con zona horaria UTC-06:00.

| Fecha y hora | Parte | Decisión | Alternativa descartada | Justificación | Commit |
|---|---|---|---|---|---|
| 08/12/2026 10:31:35 | Arranque | Seleccionar sesiones y progreso | Analizar todas las variables | Delimitar la pregunta | 81f9004 |
| 08/12/2026 11:03:48 | A | Generar una figura inicial | Personalizar directamente | Establecer una referencia | 816f624 |
| 08/12/2026 12:31:35 | A | Utilizar dispersión y Cividis | Gráfica de líneas | Evitar sugerir continuidad | d6e9d2e |
| 08/12/2026 12:31:35 | A | Utilizar 180 mm y 9 pt | Dimensiones predeterminadas | Mejorar legibilidad | d6e9d2e |
| 08/12/2026 18:50:27 | B | Utilizar interpolación triangular | Cuadrícula regular | Adaptarse a los registros disponibles | 4a7120b |
| 08/12/2026 18:50:27 | B | Utilizar matrices de 3 × 3 | Matrices de 4 × 4 | Transformar el plano XY conservando Z | 4a7120b |
| 08/12/2026 18:50:27 | B | Comparar iluminaciones opuestas | Una sola iluminación | Identificar cambios de sombreado | 4a7120b |
| 08/12/2026 21:21:47 | C | Comparar intervalos y cuantiles | Una sola clasificación | Identificar cambios de interpretación | 47afab1 |
| 09/12/2026 00:50:26 | D | Interpolar estados originales y procesados | Simular una evolución temporal | No inventar observaciones | 1abcf46 |
| 09/12/2026 00:50:26 | D | Comparar GIF y MP4 | Seleccionar sin mediciones | Evaluar peso y duración | 1abcf46 |
| 09/12/2026 01:18:45 | E | Automatizar los once programas | Ejecución manual | Facilitar la reproducción | ab69fae |

**Evidencia del historial de Git:**

![Historial de commits](../evidencia/E_26_historial_commits_final.png)

---

## Reproducibilidad

Se implementó el archivo reproducir.py para ejecutar los once programas del proyecto de manera secuencial.

Se utilizó el backend Agg de Matplotlib para evitar que las ventanas gráficas interrumpieran la ejecución automática.

La primera prueba se realizó en el repositorio original utilizando Python 3.14.7. Posteriormente, se creó un clon independiente del repositorio de GitHub, se configuró un entorno virtual y se instalaron las dependencias mediante requirements.txt.

### Comandos de reproducción

```cmd
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python reproducir.py
```

### Resultados obtenidos

| Comprobación | Resultado |
|---|---|
| Ejecución de los once programas | Correcta |
| Reproducción local | Correcta |
| Reproducción desde clon limpio | Correcta |
| Resolución de las animaciones finales | 1200 × 720 |
| Cuadros del montaje final | 169 |
| Duración real GIF | 13.52 s |
| Duración real MP4 | 14.08 s |
| Peso GIF | 8930519 bytes |
| Peso MP4 | 1308225 bytes |
| Reducción de peso MP4 | 85.35 % |

Las advertencias de FigureCanvasAgg corresponden al uso de un backend no interactivo y no impidieron finalizar la ejecución.

Los tiempos de exportación variaron entre ejecuciones. Los tiempos registrados originalmente en medir_export.py corresponden a la medición de la Parte D y no deben confundirse con los tiempos de las pruebas posteriores.

Asimismo, la medición del repositorio desde el clon incluyó los archivos del entorno virtual .venv, por lo que su tamaño no es directamente comparable con la medición original de la Parte C.

### Evidencias principales

**Evidencia E.07. Implementación del programa de reproducción.**

![Código de reproducción](../evidencia/E_07_codigo_reproducir.webp)

**Evidencia E.12. Reproducción local finalizada.**

![Reproducción local](../evidencia/E_12_reproduccion_final.webp)

**Evidencia E.13. Documentación del README.**

![README](../evidencia/E_13_readme_final.png)

**Evidencia E.17. Verificación del clon limpio.**

![Clon limpio](../evidencia/E_17_estado_clon_limpio.png)

**Evidencia E.20. Instalación de dependencias.**

![Dependencias instaladas](../evidencia/E_20_dependencias_instaladas.png)

**Evidencia E.24. Reproducción final desde el clon limpio.**

![Reproducción final](../evidencia/E_24_clon_reproduccion_final.png)

---

## Conclusión general

El proyecto permitió aplicar técnicas de graficación bidimensional, superficies tridimensionales, transformaciones geométricas, iluminación, clasificación de datos, síntesis visual, interpolación y exportación de animaciones.

Los resultados muestran una asociación positiva entre la cantidad de sesiones de tutoría y el progreso académico de los siete registros de prueba, sin establecer una relación causal.

La reproducción automática desde un clon independiente permitió comprobar el funcionamiento de los programas y la generación de los resultados gráficos.

La comparación de formatos permitió identificar que el MP4 ofrece una reducción de peso del 85.35 % respecto al GIF, conservando los 169 cuadros del montaje final.

El GIF fue incorporado al README para facilitar su visualización, mientras que el MP4 se encuentra disponible como material suplementario.