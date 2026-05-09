# Detector de Objetos en Imágenes B/N

Proyecto en Python para detectar y contar objetos en imágenes de blanco y negro usando recorrido de componentes conectados (flood fill con 8 vecinos).

## ¿Qué hace?

- Carga una imagen desde la carpeta `imgs/`.
- La binariza (pixeles a `0` o `255`).
- Detecta cada objeto conectado.
- Cuenta la cantidad total de objetos.
- Genera una imagen de salida con los objetos marcados en tonos distintos.

## Estructura del proyecto

- `main.py`: punto de entrada, validación de entrada y flujo principal.
- `ObjectDetector.py`: lógica de carga, binarización, detección y guardado.
- `imgs/`: carpeta de imágenes de entrada y salida.
- `requirements.txt`: dependencias del proyecto.

## Requisitos

- Python 3.10+
- Dependencias:
  - `pillow`
  - `numpy`

## Instalación

1. (Opcional) Crear y activar entorno virtual.
2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Uso

Ejecuta el programa desde la carpeta del proyecto (`ada_course/parcial3`):

```bash
python main.py
```

Luego:
1. Ingresa el nombre del archivo (por ejemplo: `figura.png`).
2. El programa buscará la imagen en `imgs/figura.png`.
3. Mostrará la cantidad de objetos detectados.
4. Guardará la salida como `imgs/figura_detected.png`.

Para salir, escribe:

```text
salir
```

## Ejemplo de flujo

- Entrada: `objetos.jpg`
- Lectura: `imgs/objetos.jpg`
- Salida: `imgs/objetos_detected.jpg`

## Notas

- La detección usa conectividad de 8 direcciones.
- Si el archivo no existe en `imgs/`, se mostrará un mensaje de error.
- La calidad del resultado depende del contraste de la imagen (blanco/negro).
