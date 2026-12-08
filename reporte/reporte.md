## Parte A. Figura por defecto y figura decidida

### Auditoría de las 12 verificaciones

| N.º | Figura por defecto | Figura decidida | Comprobación |
|---|---|---|---|
| 1 | Pendiente | | Ancho y resolución |
| 2 | Pendiente | | Tamaño mínimo de letra |
| 3 | No | | Etiquetas y unidades |
| 4 | No aplica | | Barra de color |
| 5 | No aplica | | Cantidad de series |
| 6 | Sí | | Paleta y escala de grises |
| 7 | No aplica | | Distinción visual |
| 8 | Sí | | Gráfica de dispersión |
| 9 | No aplica | | No contiene barras |
| 10 | No | | Declaración de datos de prueba |
| 11 | No | | Fuente de datos |
| 12 | Sí | | Ejecución del script con CSV |

### Cambios realizados

Se agregaron el título, las etiquetas de los ejes,
la paleta Cividis, una barra de color y una cuadrícula
para facilitar la lectura de los datos.

La figura se configuró con un ancho de 180 mm y una
exportación PNG a 300 dpi. También se incorporó la
fuente de los datos y se generó una versión en PDF.

### Justificación y alternativas descartadas

[Explicar las decisiones personales y las alternativas
descartadas, indicando la clase correspondiente.]

### Cálculo del tamaño de letra

Ancho final: 180 mm.

Tamaño de letra utilizado: 9 pt.

W = 180 / 25.4 = 7.0866 pulgadas.

f_final = (9 × 180) / (25.4 × 7.0866)

Resultado aproximado: 9 pt.

Tamaño mínimo requerido: 8 pt.

### Interpretación de los resultados

Datos observados:

- Total de registros de prueba: 7.
- Cantidad mínima de sesiones: 2.
- Cantidad máxima de sesiones: 9.
- Progreso mínimo: 55 %.
- Progreso máximo: 91 %.


### Comparación antes y después
La figura decidida incorpora etiquetas, colores y
referencias visuales que no estaban presentes en
la figura por defecto.

![Figura por defecto](../salidas/grafica_inicial.png)

![Figura decidida](../salidas/A_decidida.png)

![Comparación](../salidas/A_antes_despues.png)

### Archivos generados

- src/grafica_2d.py
- src/comparacion.py
- salidas/grafica_inicial.png
- salidas/A_decidida.png
- salidas/A_decidida.pdf
- salidas/A_antes_despues.png