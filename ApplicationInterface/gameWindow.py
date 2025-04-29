import math
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (QWidget, QLabel)

from Engine.gameHandler import FieldState
from hexButton import HexButton, ButtonHoverColor
import Engine.gameHandler as GameEngine

class MainWindow(QWidget):
    def __init__(self, rows : int =5, columns: int = 5, game_id: str = None, player1: str = "player1", player2: str = "player2", turn: int = 1):
        super().__init__()
        self.setWindowTitle("HEX")
        self.setFixedSize(1200, 800)
        self.hex_buttons = list[list[HexButton]]()

        self.game_id = game_id
        if game_id:
            self.game_engine = GameEngine.GameHandler(game_id=game_id)
            if not self.game_engine:
                print("invalid game id")
                exit(1)
        else:
            self.game_engine = GameEngine.GameHandler(rows, columns, player1, player2, turn=turn)
        self.current_turn_name = self.game_engine.game_state.current_turn_name
        self.current_turn_color = self.game_engine.game_state.current_turn_color


        game_id_label = QLabel(f"Game ID:", self)
        game_id_label.move(self.width() * 2 // 3, 10)
        game_id_label.setFont(QFont("Cascadia Code", 12))

        game_id = QLabel(f"{self.game_engine.game_state.id}", self)
        game_id.move(self.width() * 2 // 3, 30)
        game_id.setTextInteractionFlags(Qt.TextSelectableByMouse)
        game_id.setFont(QFont("Cascadia Code", 10))

        self.which_turn = QLabel(f"{self.game_engine.game_state.current_turn_name} turn", self)
        self.which_turn.move(self.width() * 2 // 3, 70)
        self.which_turn.setFont(QFont("Cascadia Code", 12))

        self.create_grid(self.game_engine.rows, self.game_engine.columns)

    def create_grid(self, rows, cols):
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
                btn.clicked.connect(lambda r=row, c=col, state=self.game_engine.game_state: self.handle_click(r, c, state))
                btn.hover_color = ButtonHoverColor[self.current_turn_color]
                if self.game_id:
                    if FieldState[self.game_engine.game_state.board[row][col]] != GameEngine.FieldState.EMPTY:
                        btn.button_color = ButtonHoverColor[FieldState[self.game_engine.game_state.board[row][col]].name]
                        btn.hover_color = ButtonHoverColor[FieldState[self.game_engine.game_state.board[row][col]].name]
                        btn.setEnabled(False)
                button_row.append(btn)
            self.hex_buttons.append(button_row)

    def handle_click(self, row, col, game_state : GameEngine.GameState):
        game_state.board[row][col] = GameEngine.FieldState[self.current_turn_color].name
        self.hex_buttons[row][col].button_color = ButtonHoverColor[self.current_turn_color]
        self.hex_buttons[row][col].setEnabled(False)

        # Update the button color
        self.current_turn_color, self.current_turn_name, is_over = self.game_engine.next_turn(row, col)
        if is_over == GameEngine.FieldState.EMPTY:
            self.which_turn.setText(f"{self.current_turn_name} turn")
            for r in range(self.game_engine.rows):
                for c in range(self.game_engine.columns):
                    if self.hex_buttons[r][c].button_color == ButtonHoverColor.GREY:
                        self.hex_buttons[r][c].hover_color = ButtonHoverColor[self.current_turn_color]
            print(game_state.board[row][col])
            print(f"Hex clicked: {row}, {col}")
        else:
            self.which_turn.setText(f"{self.current_turn_name} won!")
            self.which_turn.setStyleSheet("color: green;")
            for r in range(self.game_engine.rows):
                for c in range(self.game_engine.columns):
                    self.hex_buttons[r][c].setEnabled(False)
                    if self.hex_buttons[r][c].button_color == ButtonHoverColor.GREY:
                        self.hex_buttons[r][c].hover_color = ButtonHoverColor.GREY