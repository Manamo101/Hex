import math
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (QWidget, QLabel)

from Engine.gameHandler import FieldState
from hexButton import HexButton, ButtonHoverColor
import Engine.gameHandler as GameEngine
import RequestBroker

class MainWindow(QWidget):
    def __init__(self, rows : int =5, columns: int = 5, game_id: str = None, player1: str = "player1", player2: str = "player2", turn: int = 1):
        super().__init__()
        self.setWindowTitle("HEX")
        self.setFixedSize(1200, 800)
        self.hex_buttons = list[list[HexButton]]()

        self.request_broker = RequestBroker.RequestBroker()
        self.game_id = game_id
        if game_id:
            self.game_id = self.request_broker.check_game_id(game_id)
            if not self.game_id:
                print("invalid game id")
                exit(1)
        else:
            self.game_id = self.request_broker.create_new_game(rows, columns, player1, player2, turn=turn)
        self.current_turn_name = self.request_broker.get_current_turn_name(self.game_id)
        self.current_turn_color = self.request_broker.get_current_turn_color(self.game_id)


        game_id_label = QLabel(f"Game ID:", self)
        game_id_label.move(self.width() * 2 // 3, 10)
        game_id_label.setFont(QFont("Cascadia Code", 12))

        game_id = QLabel(f"{self.game_id}", self)
        game_id.move(self.width() * 2 // 3, 30)
        game_id.setTextInteractionFlags(Qt.TextSelectableByMouse)
        game_id.setFont(QFont("Cascadia Code", 10))

        self.which_turn = QLabel(f"{self.current_turn_name} turn", self)
        self.which_turn.move(self.width() * 2 // 3, 70)
        self.which_turn.setFont(QFont("Cascadia Code", 12))

        rows, cols = self.request_broker.get_game_size(self.game_id)
        self.create_grid(rows, cols)

    def create_grid(self, rows: int, cols: int):
        radius = min(self.width() // (cols * 2), self.height() // (rows * 2))
        dx = radius * 1.5
        dy = radius * math.sqrt(3)

        for row in range(rows):
            button_row = list[HexButton]()
            for col in range(cols):
                x = col * dx
                y = row * dy

                if col % 2 == 1:
                    y += dy / 2  # offset odd columns

                btn = HexButton(self, radius=radius)
                btn.move(int(x), int(y))
                btn.pos_x = x
                btn.pos_y = y
                btn.clicked.connect(lambda r=row, c=col: self.handle_click(r, c))
                btn.hover_color = ButtonHoverColor[self.current_turn_color]
                if self.game_id:
                    field = self.request_broker.get_game_board(self.game_id)[row][col]
                    if FieldState[field] != GameEngine.FieldState.EMPTY:
                        btn.button_color = ButtonHoverColor[FieldState[field].name]
                        btn.hover_color = ButtonHoverColor[FieldState[field].name]
                        btn.setEnabled(False)
                button_row.append(btn)
            self.hex_buttons.append(button_row)

    def handle_click(self, row, col):
        self.request_broker.make_move(self.game_id, row, col, GameEngine.FieldState[self.current_turn_color].name)
        self.hex_buttons[row][col].button_color = ButtonHoverColor[self.current_turn_color]
        self.hex_buttons[row][col].setEnabled(False)

        rows, columns = self.request_broker.get_game_size(self.game_id)

        # Update the button color
        self.current_turn_color, self.current_turn_name, is_over = self.request_broker.next_turn(self.game_id, row, col)
        if is_over == GameEngine.FieldState.EMPTY.name:
            self.which_turn.setText(f"{self.current_turn_name} turn")
            for r in range(rows):
                for c in range(columns):
                    if self.hex_buttons[r][c].button_color == ButtonHoverColor.GREY:
                        self.hex_buttons[r][c].hover_color = ButtonHoverColor[self.current_turn_color]
            print(self.request_broker.get_game_board(self.game_id)[row][col])
            print(f"Hex clicked: {row}, {col}")
        else:
            self.which_turn.setText(f"{self.current_turn_name} won!")
            self.which_turn.setStyleSheet("color: green;")
            for r in range(rows):
                for c in range(columns):
                    self.hex_buttons[r][c].setEnabled(False)
                    if self.hex_buttons[r][c].button_color == ButtonHoverColor.GREY:
                        self.hex_buttons[r][c].hover_color = ButtonHoverColor.GREY