from Engine.gameHandler import GameHandler, FieldState
from Engine.GameProxy import GameProxy
from pathlib import Path
import json

class FileGameProxy(GameProxy):

    def __init__(self):
        pass

    def get_game(self, game_id: str) -> GameHandler:
        with open(f'{Path(__file__).resolve().parent.parent}/saved/game_state_{game_id}.json', 'r') as file:
            game_data = json.load(file)
            game_handler = GameHandler(game_id=game_data['id'], file_save=True)
            return game_handler

    def set_game(self, rows: int = 11, columns: int = 11, player1: str = "player1", player2: str = "player2", turn: int = 1, file_save=True) -> str:
        new_game = GameHandler(rows, columns, player1, player2, turn=turn, file_save=file_save)
        return new_game.game_state.id

    def move(self, game_id: str, row: int, col: int, color: str) -> bool:
        game_handler = self.get_game(game_id)
        if not game_handler:
            return False
        try:
            game_handler.game_state.board[row][col] = FieldState[color].name
        except Exception as e:
            print(f"Error making move: {e}")
            return False
        return game_handler.game_state

    def next_turn(self, game_id: str, row: int, col: int) -> tuple[str, str, FieldState]:
        current_turn_color, current_turn_name, is_over = self.get_game(game_id).next_turn(row, col)
        return current_turn_color, current_turn_name, is_over