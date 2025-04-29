import math
from enum import Enum

from PyQt5.QtCore import QPointF, Qt, pyqtSignal
from PyQt5.QtGui import QPainter, QPolygonF, QRegion, QColor
from PyQt5.QtWidgets import QWidget

class ButtonHoverColor(Enum):
    BLACK = (0, 0, 0)
    WHITE = (200, 200, 200)
    GREY = (100, 100, 100)

class HexButton(QWidget):

    clicked = pyqtSignal()

    def __init__(self, parent=None, radius=60):
        super().__init__(parent)
        self.hover_color = ButtonHoverColor.BLACK
        self.button_color = ButtonHoverColor.GREY
        self.radius = radius * 0.95
        self.setFixedSize(150, 130)
        self.setMouseTracking(True)
        self.hovered = False
        self.update_mask()
        self.pos_x = None
        self.pos_y = None

    def update_mask(self):
        """Sets the clickable region of the widget to the hexagon."""
        hexagon = self.get_hexagon()
        region = QRegion(hexagon.toPolygon())
        self.setMask(region)

    def get_hexagon(self):
        """Returns a QPolygonF representing the hexagon shape."""
        w, h = self.width(), self.height()
        # self.radius = min(w, h) / 2 * 0.9
        cx, cy = w / 2, h / 2
        polygon = QPolygonF()
        for i in range(6):
            angle_deg = 60 * i
            angle_rad = math.radians(angle_deg)
            x = cx + self.radius * math.cos(angle_rad)
            y = cy + self.radius * math.sin(angle_rad)
            polygon.append(QPointF(x, y))
        return polygon

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        hexagon = self.get_hexagon()

        # Fill color
        color = QColor(*self.button_color.value) if not self.hovered else QColor(*self.hover_color.value)
        painter.setBrush(color)
        painter.setPen(Qt.black)
        painter.drawPolygon(hexagon)

        # Draw text
        # painter.setPen(Qt.blue)
        # painter.drawText(self.rect(), Qt.AlignCenter, self.text)

    def mousePressEvent(self, event):
        if self.get_hexagon().containsPoint(event.pos(), Qt.WindingFill):
            self.clicked.emit()

    def enterEvent(self, event):
        self.hovered = True
        self.update()

    def leaveEvent(self, event):
        self.hovered = False
        self.update()

    def set_hover_color(self, color: ButtonHoverColor):
        self.hover_color = color

    def set_button_color(self, color: tuple):
        self.button_color = color
