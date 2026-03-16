import re

from PyQt6.QtGui import QPixmap


def sanitize_filename(filename: str) -> str:
    return re.sub(r'[\\/*?:"<>|]', "", filename)


def pil_image_to_qpixmap(pil_image) -> QPixmap:
    from io import BytesIO

    buffer = BytesIO()
    pil_image.save(buffer, format="PNG")
    pixmap = QPixmap()
    pixmap.loadFromData(buffer.getvalue())
    return pixmap
