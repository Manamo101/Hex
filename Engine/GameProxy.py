from abc import ABC, abstractmethod
from Engine.gameHandler import GameHandler, FieldState

class GameProxy(ABC):

    @abstractmethod
    def get_game(self, game_id: str) -> GameHandler:
        pass

    @abstractmethod
    def set_game(self, rows: int = 11, columns: int = 11, player1: str = "player1", player2: str = "player2", turn: int = 1, file_save = True) -> str:
        pass

    @abstractmethod
    def move(self, game_id: str, row: int, col: int, color: str) -> bool:
        pass

    @abstractmethod
    def next_turn(self, game_id: str, row: int, col: int) -> tuple[str, str, FieldState]:
        pass