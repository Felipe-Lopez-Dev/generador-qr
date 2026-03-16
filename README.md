# Generador QR GUI

Aplicacion de escritorio para generar codigos QR con vista previa, colores personalizados y logo opcional.

## Caracteristicas

- Entrada de texto o URL
- Colores personalizados para QR y fondo
- Correccion de errores configurable
- Logo opcional centrado
- Descarga manual con nombre personalizado

## Requisitos

- Python 3.10+

## Instalacion

Recomendado (editable para desarrollo):

```bash
pip install -e .
```

Alternativa:

```bash
pip install -r requirements.txt
```

## Ejecucion

```bash
python -m qr_generator
```

O usando el script:

```bash
generador-qr
```


## Estructura del proyecto

```
src/
  qr_generator/
    app.py
    gui.py
    qr.py
    utils.py
    constants.py
```

## Licencia

MIT
