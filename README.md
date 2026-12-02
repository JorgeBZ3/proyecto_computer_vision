# Gimnasio virtual

Proyecto de **Visión por Ordenador** (ICAI, Universidad Pontificia Comillas) realizado por parejas.

El programa es un entrenador personal que funciona con la cámara del ordenador y tiene dos bloques:

1. **Sistema de seguridad.** Para entrar hay que enseñar a la cámara varios objetos de gimnasio (botella, mancuerna, banda elástica) **en un orden concreto**, que hace de contraseña. Los objetos se reconocen con técnicas clásicas de OpenCV: segmentación por color en HSV y verificación de la forma (alargamiento, solidez y circularidad).
2. **Sistema principal.** Una vez desbloqueado, se accede a un menú con tres modos de entrenamiento que cuentan repeticiones a partir de la postura del cuerpo, estimada con **MediaPipe Pose**: modo básico, modo combinado y una **competición de repeticiones** entre dos jugadores.

---

## Índice

1. [Estructura del repositorio](#1-estructura-del-repositorio)
2. [Descargar el proyecto](#2-descargar-el-proyecto)
3. [Instalar el entorno](#3-instalar-el-entorno)
4. [Ejecutar el programa](#4-ejecutar-el-programa)
5. [Cómo se usa](#5-cómo-se-usa)
6. [Qué se puede modificar](#6-qué-se-puede-modificar)
7. [Problemas frecuentes](#7-problemas-frecuentes)

---

## 1. Estructura del repositorio

```
.
├── environment_gimnasio_cv.yml          # Definición del entorno conda (incluye la versión de Python)
├── README.md
├── data/
│   └── hsv_ranges.npz       # Rangos de color calibrados (se genera con hsv_calibration.py)
└── src/
    ├── main.py              # Punto de entrada: seguridad + menú principal
    ├── security_system.py   # Bucle e interfaz del sistema de seguridad
    ├── sequence_decoder.py  # Decodificador de la secuencia (contraseña, intentos, bloqueo)
    ├── color_detector.py    # Detección de objetos por color HSV y forma
    ├── hsv_calibration.py   # Herramienta para calibrar los colores de los objetos
    ├── calibracion_camara.py# Calibración de la cámara con un damero
    ├── modos.py             # Modos básico, combinado y competición
    ├── ExerciseModule.py    # Definición de ejercicios y contador de repeticiones
    ├── PostureModule.py     # Detector de postura (MediaPipe Pose)
    └── DrawModule.py        # Funciones de dibujo de la interfaz
```

---

## 2. Descargar el proyecto

Hace falta tener [Git](https://git-scm.com/downloads) instalado. Abre una terminal en la carpeta donde quieras guardar el proyecto y ejecuta:

```bash
git clone https://github.com/JorgeBZ3/proyecto_computer_vision.git
cd proyecto_computer_vision
```

Si no quieres usar Git, en GitHub también puedes pulsar **Code → Download ZIP** y descomprimir el archivo.

---

## 3. Instalar el entorno

El proyecto usa un entorno **conda** definido en `environment_gimnasio_cv.yml`. Elegimos conda en lugar de `requirements.txt` porque conda **instala también la versión exacta de Python**. Algunas librerías, como MediaPipe, no funcionan con las versiones más recientes de Python, así que de esta forma el entorno queda igual en todos los ordenadores.

### 3.1. Instalar conda (solo la primera vez)

Si todavía no tienes conda, instala **Miniconda** (la versión ligera) desde la [página oficial](https://docs.anaconda.com/miniconda/). También sirve Anaconda si ya lo tienes.

Para comprobar que está instalado:

```bash
conda --version
```

> **En Windows:** usa la aplicación **Anaconda Prompt** (o **Miniconda Prompt**) en lugar de la terminal normal.

### 3.2. Crear el entorno

Desde la carpeta raíz del proyecto (donde está `environment_gimnasio_cv.yml`):

```bash
conda env create -f environment_gimnasio_cv.yml
```

Este paso tarda unos minutos, porque descarga Python y todas las librerías.

### 3.3. Activar el entorno

```bash
conda activate gimnasio_cv
```

Sabrás que está activado porque al principio de la línea de la terminal aparece `(gimnasio_cv)`. **Hay que activarlo cada vez que abras una terminal nueva** antes de ejecutar el programa.

### 3.4. Otros comandos útiles

| Acción | Comando |
|---|---|
| Ver los entornos instalados | `conda env list` |
| Actualizar el entorno si cambia el `.yml` | `conda env update -f environment_gimnasio_cv.yml --prune` |
| Salir del entorno | `conda deactivate` |
| Borrar el entorno | `conda env remove -n gimnasio_cv` |

> Si usas **VS Code**, selecciona el intérprete del entorno con `Ctrl+Shift+P` → *Python: Select Interpreter* → `gimnasio_cv`.

---

## 4. Ejecutar el programa

Con el entorno activado, entra en la carpeta `src` y lanza el programa principal:

```bash
cd src
python main.py
```


### Scripts auxiliares

También se pueden ejecutar por separado (desde `src/`):

| Script | Para qué sirve |
|---|---|
| `python security_system.py` | Prueba solo el sistema de seguridad, sin el menú. |
| `python hsv_calibration.py` | Ajusta los colores de los objetos a tu cámara y tu iluminación (recomendado la primera vez). |
| `python calibracion_camara.py` | Calibra la cámara con un damero impreso. Con `--solo-calibrar` usa las imágenes ya guardadas. |

---

## 5. Cómo se usa

### 5.1. Sistema de seguridad

Al arrancar aparece la imagen de la cámara con un **recuadro blanco en el centro**.

1. Coloca uno de los objetos de la contraseña dentro del recuadro y mantenlo quieto un momento. Cuando se reconoce, se dibuja su contorno y se rellena una de las casillas de la parte inferior con su color.
2. **Retira el objeto** del recuadro (aparece el mensaje *"Retira el objeto"*) antes de enseñar el siguiente. Así el mismo objeto puede repetirse en la contraseña.
3. Repite hasta completar las 4 casillas. La secuencia solo se comprueba al final, para no dar pistas de en qué posición se ha fallado.

Posibles resultados:

- **ACCESO CONCEDIDO:** tras un segundo y medio se abre el menú principal.
- **SECUENCIA INCORRECTA:** pulsa `r` para borrar la secuencia y volver a intentarlo.
- **BLOQUEADO:** después de 3 intentos fallidos, el sistema se bloquea 15 segundos (durante el bloqueo, `r` no tiene efecto).

| Tecla | Acción |
|---|---|
| `r` | Reiniciar la secuencia |
| `q` | Salir del programa |

**Consejos para que la detección funcione bien:** usa un fondo que no tenga los colores de los objetos, buena iluminación, y muestra un único objeto cada vez (si hay dos colores a la vez, no se acepta ninguno). La banda elástica debe mostrarse **estirada**.

### 5.2. Menú principal

| Tecla | Modo |
|---|---|
| `1` | Modo básico |
| `2` | Modo combinado (sentadilla + flexión) |
| `3` | Modo competición (2 jugadores) |
| `q` / `ESC` | Salir |

En todos los modos, `q` o `ESC` vuelven al menú.

**Modo básico.** Cuenta repeticiones de un ejercicio. Una repetición solo cuenta si se recorre el rango de movimiento completo (posición inicial → 100 % → posición inicial), que se ve en la barra lateral.

| Tecla | Acción |
|---|---|
| `c` / `f` / `s` | Cambiar a curl de bíceps / flexión / sentadilla |
| `r` | Poner el contador a cero |
| `d` | Mostrar u ocultar el esqueleto sobre el cuerpo |

El curl y las sentadillas deben hacerse ligeramente **de perfil** a la cámara.

**Modo combinado.** Hay que hacer una sentadilla y después una flexión; cada pareja completa suma una repetición combinada. Teclas: `r` (reiniciar) y `d` (esqueleto).

**Modo competición.** Dos jugadores compiten a la vez durante 60 segundos: el **jugador 1 se coloca en la mitad izquierda** de la imagen y el **jugador 2 en la mitad derecha**. Gana quien haga más repeticiones.

1. Elige el ejercicio con `c`, `f`, `s` o `m(combinado)`.
2. Pulsa `ESPACIO` para empezar (hay una cuenta atrás de 3 segundos).
3. Al terminar se muestra el resultado; pulsa `r` para la revancha.

---

## 6. Qué se puede modificar

### 6.1. Contraseña del sistema de seguridad

En `src/security_system.py`:

```python
DEFAULT_PASSWORD = ["botella", "mancuerna", "banda", "banda"]
```

- Cada elemento debe ser uno de los objetos definidos en `color_detector.py`: `"botella"`, `"mancuerna"` o `"banda"`.
- Un objeto se puede repetir.
- La lista debe tener **4 elementos**, que es la longitud de secuencia por defecto del decodificador.


| Parámetro | Significado | Valor por defecto |
|---|---|---|
| `sequence_length` | Número de objetos de la contraseña | 4 |
| `frames_to_confirm` | Frames seguidos viendo un objeto para registrarlo | 15 |
| `frames_to_release` | Frames seguidos con el recuadro vacío para aceptar el siguiente | 10 |
| `max_attempts` | Intentos fallidos antes del bloqueo | 3 |
| `lockout_s` | Duración del bloqueo (segundos) | 15 |

### 6.2. Cámara

Al principio de `src/main.py`:

```python
CAMERA_INDEX = 0                # 0 = cámara integrada; prueba 1, 2... para una externa
WIDTH, HEIGHT = 1280, 720       # Resolución pedida a la cámara
```

### 6.3. Colores de los objetos

Si los objetos no se detectan bien (cambia mucho con la iluminación), lo más cómodo es recalibrar los colores:

```bash
python hsv_calibration.py
```

Para cada objeto se ajustan las barras `H`, `S` y `V` mientras se ve la máscara en directo. Pulsa `s` para guardar y pasar al siguiente, `n` para saltarlo sin cambios o `q` para salir sin guardar. Los rangos se guardan en `data/hsv_ranges.npz` y el sistema de seguridad los carga automáticamente. Si ese archivo no existe, se usan los rangos por defecto de `DEFAULT_HSV_RANGES` en `color_detector.py`.


### 6.4. Modos de entrenamiento

En `src/modos.py`:

```python
SECUENCIA_COMBINADA = ["sentadilla", "flexion"]   # Orden del ejercicio combinado
TIEMPO_COMPETICION = 20                           # Duración de la competición (s)
CUENTA_ATRAS = 3                                  # Cuenta atrás antes de empezar (s)
```

En `src/ExerciseModule.py`, el diccionario `EJERCICIOS` define cada ejercicio. Lo más útil de ajustar es `"rango"`, los ángulos (en grados) que corresponden al 100 % y al 0 % del movimiento. Si cuesta que cuenten las repeticiones, se puede hacer el rango más permisivo.

---

## 7. Problemas frecuentes

| Problema | Solución |
|---|---|
| `conda: command not found` / `"conda" no se reconoce` | En Windows, usa *Anaconda Prompt*. En Mac/Linux, cierra y vuelve a abrir la terminal tras instalar Miniconda. |
| `ModuleNotFoundError: No module named 'cv2'` (o `mediapipe`) | El entorno no está activado: ejecuta `conda activate gimnasio_cv`. |
| `No se pudo abrir la cámara` | Revisa `CAMERA_INDEX` en `main.py`, y cierra otras aplicaciones que usen la cámara (Teams, Zoom...). En Mac, da permiso de cámara a la terminal en *Ajustes → Privacidad y seguridad → Cámara*. |
| Los objetos no se reconocen | Recalibra los colores con `hsv_calibration.py`, mejora la iluminación y usa un fondo neutro. |
| No cuentan las repeticiones | Colócate entero en la imagen y, en flexiones y sentadillas, de perfil. Activa el esqueleto con `d` para ver qué detecta. |