from Engine.gameHandler import GameHandler, FieldState
from Engine.GameProxy import GameProxy
from pathlib import Path
import json

class InMemoryGameProxy(GameProxy):

    def __init__(self):
        self.games: list[GameHandler] = []
        # self._load_states_from_file()

    def get_game(self, game_id: str) -> GameHandler:
        for i in range(len(self.games)):
            if self.games[i].game_state.id == game_id:
                return self.games[i]
        return None

    def set_game(self, rows: int = 11, columns: int = 11,
                 player1: str = "player1", player2: str = "player2",
                 turn: int = 1, file_save=True) -> str:
        new_game = GameHandler(rows, columns, player1, player2, turn=turn, file_save=False)
        self.games.append(new_game)
        return new_game.game_state.id

    def _load_states_from_file(self):
        directory_path = f'{Path(__file__).resolve().parent.parent}/saved'
        for file_path in Path(directory_path).iterdir():
            if file_path.is_file():
                with file_path.open('r') as file:
                    game_id = json.load(file).get("id")
                    game_handler = GameHandler(game_id=game_id, file_save=False)
                    self.games.append(game_handler)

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
        if is_over != FieldState.EMPTY.name:
            self.games.remove(self.get_game(game_id))
        return current_turn_color, current_turn_name, is_over


