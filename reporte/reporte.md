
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

[Versión interactiva](../salidas/C_sintesis.html)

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

Registro de capturas originales conservadas durante el desarrollo. Los nombres siguientes identifican los archivos originales, no rutas ya incorporadas al repositorio.

| Evidencia | Captura original |
|---|---|
| C.01 | `image(20261209-020246).webp` |
| C.02 | `image(20261209-020313).webp` |
| C.03 | `image(20261209-020410).webp` |
| C.04 | `image(20261209-020420).webp` |
| C.05 | `image(20261209-020716).webp` |
| C.06 | `image(20261209-020807).webp` |
| C.07 | `image(20261209-020850).webp` |
| C.08 | `image(20261209-020938).webp` |
| C.09 | `image(20261209-020958).webp` |
| C.10 | `image(20261209-021217).webp` |
| C.11 | `image(20261209-021305).webp` |
| C.12 | `image(20261209-021414).webp` |
| C.13 | `image(20261209-021429).webp` |
| C.14 | `image(20261209-021601).webp` |
| C.15 | `image(20261209-021637).webp` |
| C.16 | `image(20261209-022858).webp` |
| C.17 | `image(20261209-022916).webp` |
| C.18 | `image(20261209-022948).webp` |
| C.19 | `image(20261209-023002).webp` |
| C.20 | `image(20261209-023502).webp` |
| C.21 | `image(20261209-023537).webp` |
| C.22 | `image(20261209-023558).webp` |
| C.23 | `image(20261209-023624).webp` |
| C.24 | `image(20261209-023643).webp` |
| C.25 | `image(20261209-023656).webp` |
| C.26 | `image(20261209-023745).webp` |
| C.27 | `image(20261209-023839).webp` |
| C.28 | `image(20261209-023856).webp` |
| C.29 | `image(20261209-024033).webp` |
| C.30 | `image(20261209-024139).webp` |
| C.31 | `image(20261209-024213).webp` |
| C.32 | `image(20261209-024231).webp` |
| C.33 | `image(20261209-025300).webp` |

**Evidencia C.34. Configuración de dependencias.**

Captura original: `image(20261209-025435).webp`.

La captura muestra el archivo `requirements.txt` con las dependencias `pandas`, `numpy`, `matplotlib`, `squarify==0.4.5`, `plotly` y `kaleido`. Se verifica el contenido del archivo, no la instalación de todas las bibliotecas.

La captura se conserva con su nombre original.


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
