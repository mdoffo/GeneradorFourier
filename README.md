# Generador de Series de Fourier

Este programa es una herramienta interactiva diseñada para visualizar la construcción de una señal cuadrada periódica a partir de sus armónicas, basándose en la Serie de Fourier. Permite al usuario experimentar en tiempo real con los efectos de la **distorsión por atenuación** y la **distorsión por retardo**.

## Requisitos

Para ejecutar este programa, necesitas tener Pythonn3.9 instalado junto con las siguientes librerías:

-   `tkinter` (generalmente incluido en la instalación estándar de Python)
-   `numpy`
-   `matplotlib`

Puedes instalarlas usando pip:

```bash
pip install numpy matplotlib
```

## ¿Cómo usar el programa?

1.  **Ejecuta el script:**
    ```bash
    python generador_fourier.py
    ```
    Puede que arroje un error al ejecutarlo de esa forma, por lo que se recomienda:
    ```bash
    python3.9 generador_fourier.py
    ```
3.  **Interfaz del Programa:**
    -   **Gráfico Principal:** Muestra la forma de onda resultante.
    -   **Controles (panel izquierdo):**
        -   **Nº de Armónicas:** Un slider para seleccionar cuántas armónicas (componentes sinusoidales) se usarán para construir la señal (de 1 a 9, solo impares).
        -   **Pestaña "Atenuación (Amplitud)":** Contiene sliders para cambiar la amplitud de cada armónica individualmente. Un valor de `1.0` es la amplitud completa teórica, mientras que un valor de `0.0` la elimina por completo.
        -   **Pestaña "Retardo (Fase)":** Contiene sliders para cambiar la fase de cada armónica. Esto desplaza la sinusoide de esa armónica en el tiempo.
        -   **Botón "Resetear a Señal Cuadrada":** Restaura todas las amplitudes y fases a sus valores ideales, mostrando una señal cuadrada perfecta según el número de armónicas seleccionado.
        -   **Botón "Guardar Gráfico (Evidencia)":** Abre un diálogo para guardar la vista actual del gráfico como un archivo de imagen (PNG, JPG). Esto sirve para generar la evidencia de los experimentos realizados.

---

## Documentación y Evidencia Teórica

### a. Señal Cuadrada Periódica

Una señal cuadrada es un ejemplo clásico de una señal periódica no sinusoidal. La Serie de Fourier nos dice que cualquier señal periódica puede descomponerse en una suma de ondas sinusoidales (senos y cosenos) de diferentes frecuencias, amplitudes y fases.

Para una señal cuadrada simétrica, su serie de Fourier se compone únicamente de **armónicas impares** de la frecuencia fundamental. La fórmula es:

![Fórmula de la Serie de Fourier para una Onda Cuadrada](https://latex.codecogs.com/png.latex?y(t)%3D%5Cfrac%7B4%7D%7B%5Cpi%7D%5Csum_%7Bk%3D1%7D%5E%7B%5Cinfty%7D%20%5Cfrac%7B%5Csin((2k-1)%5Comega%20t)%7D%7B2k-1%7D)

Donde:
-   `y(t)` es el valor de la señal en el tiempo `t`.
-   `k` es el índice de la armónica (1, 2, 3, ...).
-   La suma se realiza sobre las armónicas impares `(2k-1)`.
-   A medida que se añaden más armónicas, la señal se aproxima cada vez más a una señal cuadrada perfecta (fenómeno de Gibbs visible en las esquinas).

**Evidencia:** En el programa, al mover el slider "Nº de Armónicas" de 1 a 9 (con los sliders de distorsión en sus valores por defecto), se puede observar cómo la señal pasa de ser una simple sinusoide a una forma de onda que se asemeja cada vez más a una cuadrada.

### b. Tipos de Distorsión

En un sistema de transmisión ideal, todas las componentes de frecuencia de una señal pasan con la misma amplitud y con un retardo proporcional a la frecuencia. Cuando esto no ocurre, la señal se distorsiona.

#### i. Distorsión por Atenuación

Este tipo de distorsión ocurre cuando las diferentes componentes de frecuencia de la señal son **atenuadas (o amplificadas) de forma desigual** por el medio de transmisión.

Por ejemplo, un cable de mala calidad podría atenuar las altas frecuencias más que las bajas. En nuestra señal cuadrada, si las armónicas superiores (de alta frecuencia) se atenúan, las esquinas de la señal se volverán más redondeadas, perdiendo su "agudeza".

**Evidencia:**
1.  Genera una señal cuadrada con 9 armónicas.
2.  Ve a la pestaña **"Atenuación (Amplitud)"**.
3.  Reduce la amplitud de las armónicas superiores (ej., la 7ª y 9ª) a valores cercanos a cero.
4.  Observarás que la señal en el gráfico se vuelve más "suave" y menos cuadrada.
5.  Guarda el gráfico como evidencia.

#### ii. Distorsión por Retardo (o de Fase)

Este tipo de distorsión ocurre cuando las diferentes componentes de frecuencia de la señal sufren **retardos (desplazamientos de fase) distintos** al pasar por el sistema.

La forma de la onda depende de la relación de fase entre sus armónicas. Si esta relación se altera, la forma de la onda cambia, aunque las amplitudes de las armónicas sigan siendo las mismas. Esto es especialmente crítico en la transmisión de datos digitales.

**Evidencia:**
1.  Genera una señal cuadrada con 9 armónicas.
2.  Ve a la pestaña **"Retardo (Fase)"**.
3.  Modifica la fase de una o varias armónicas. Por ejemplo, aplica un desfase de `π/2` (aproximadamente 1.57) a la 3ª armónica.
4.  Observarás que la forma de la onda cambia drásticamente, volviéndose asimétrica o mostrando "picos" y "valles" inesperados. La parte superior plana de la onda se inclinará o deformará.
5.  Guarda el gráfico como evidencia.
