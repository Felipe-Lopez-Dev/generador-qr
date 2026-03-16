import os

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QFileDialog,
    QColorDialog,
    QComboBox,
    QMessageBox,
    QSpinBox,
)

from .constants import ERROR_MAP
from .qr import QRGenerator
from .utils import sanitize_filename, pil_image_to_qpixmap


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QR Generator Pro")
        self.setFixedSize(640, 460)

        self.qr_image = None
        self.logo_path = None
        self.fill_color = "black"
        self.back_color = "white"

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.input_text = QLineEdit()
        self.input_text.setPlaceholderText("Ingrese texto o URL")
        layout.addWidget(self.input_text)

        layout.addWidget(QLabel("Nombre del archivo (sin extension)"))
        self.filename_input = QLineEdit()
        layout.addWidget(self.filename_input)

        layout.addWidget(QLabel("Tamano del bloque"))
        self.box_size = QSpinBox()
        self.box_size.setRange(1, 50)
        self.box_size.setValue(10)
        layout.addWidget(self.box_size)

        layout.addWidget(QLabel("Borde"))
        self.border_size = QSpinBox()
        self.border_size.setRange(1, 20)
        self.border_size.setValue(4)
        layout.addWidget(self.border_size)

        layout.addWidget(QLabel("Correccion de errores"))
        self.error_combo = QComboBox()
        self.error_combo.addItems(ERROR_MAP.keys())
        layout.addWidget(self.error_combo)

        color_layout = QHBoxLayout()

        fill_btn = QPushButton("Color QR")
        fill_btn.clicked.connect(self.choose_fill_color)
        color_layout.addWidget(fill_btn)

        back_btn = QPushButton("Color Fondo")
        back_btn.clicked.connect(self.choose_back_color)
        color_layout.addWidget(back_btn)

        layout.addLayout(color_layout)

        logo_btn = QPushButton("Seleccionar Logo")
        logo_btn.clicked.connect(self.select_logo)
        layout.addWidget(logo_btn)

        generate_btn = QPushButton("Generar QR")
        generate_btn.clicked.connect(self.generate_qr)
        layout.addWidget(generate_btn)

        self.image_label = QLabel("Vista previa")
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.image_label)

        download_btn = QPushButton("Descargar QR")
        download_btn.clicked.connect(self.download_qr)
        layout.addWidget(download_btn)

        self.setLayout(layout)

    def choose_fill_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.fill_color = color.name()

    def choose_back_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.back_color = color.name()

    def select_logo(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Seleccionar Logo", "", "Images (*.png *.jpg *.jpeg)"
        )
        if file_path:
            self.logo_path = file_path

    def generate_qr(self):
        try:
            generator = QRGenerator(self.input_text.text())

            self.qr_image = generator.generate(
                box_size=self.box_size.value(),
                border=self.border_size.value(),
                fill_color=self.fill_color,
                back_color=self.back_color,
                error_level=self.error_combo.currentText(),
                logo_path=self.logo_path,
            )

            pixmap = pil_image_to_qpixmap(self.qr_image)

            self.image_label.setPixmap(
                pixmap.scaled(300, 300, Qt.AspectRatioMode.KeepAspectRatio)
            )

        except Exception as exc:
            QMessageBox.critical(self, "Error", str(exc))

    def download_qr(self):
        if not self.qr_image:
            QMessageBox.warning(self, "Aviso", "Primero genera un QR.")
            return

        filename = self.filename_input.text().strip()

        if not filename:
            QMessageBox.warning(self, "Aviso", "Debes ingresar un nombre de archivo.")
            return

        filename = sanitize_filename(filename)

        folder = QFileDialog.getExistingDirectory(self, "Seleccionar carpeta destino")

        if folder:
            full_path = os.path.join(folder, f"{filename}.png")
            self.qr_image.save(full_path)
            QMessageBox.information(self, "Exito", f"QR guardado en:\n{full_path}")
