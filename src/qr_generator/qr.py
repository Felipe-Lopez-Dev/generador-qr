import os

import qrcode
from PIL import Image

from .constants import ERROR_MAP


class QRGenerator:
    def __init__(self, data: str):
        if not data.strip():
            raise ValueError("El contenido no puede estar vacio.")
        self.data = data

    def generate(self, box_size, border, fill_color, back_color, error_level, logo_path=None):
        qr = qrcode.QRCode(
            version=None,
            error_correction=ERROR_MAP[error_level],
            box_size=box_size,
            border=border,
        )

        qr.add_data(self.data)
        qr.make(fit=True)

        img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGB")

        if logo_path:
            img = self._add_logo(img, logo_path)

        return img

    def _add_logo(self, qr_img, logo_path):
        if not os.path.exists(logo_path):
            raise FileNotFoundError("Logo no encontrado.")

        logo = Image.open(logo_path)
        qr_w, qr_h = qr_img.size
        logo_size = qr_w // 4
        logo = logo.resize((logo_size, logo_size), Image.LANCZOS)

        pos = ((qr_w - logo_size) // 2, (qr_h - logo_size) // 2)
        qr_img.paste(logo, pos, mask=logo if logo.mode == "RGBA" else None)

        return qr_img
