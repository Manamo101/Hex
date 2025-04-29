import uuid
import json
from pathlib import Path
from enum import Enum

class FieldState(Enum):
    EMPTY = 0
    BLACK = 1
    WHITE = 2

class GameState:
    id : str
    player1 : str
    player2 : str
    current_turn_color : str
    current_turn_name : str
    board : list[list[str]]

    def __str__(self):
        return f'''GameState(id={self.id}, 
            player1={self.player1}, 
            player2={self.player2}, 
            current_turn={self.current_turn_color},
            current_turn_name={self.current_turn_name}, 
            board={self.board})'''


class GameHandler:
    def __init__(self, rows: int = None, columns: int = None, player1: str = "player1", player2: str = "player2",
                 game_id: str = None, turn : int = 1):
        if game_id is not None:
            self.game_id = game_id
            try:
                self.game_state = self.load_state()
            except Exception:
                print(f"Cannot find game record of game id = {game_id}. It may have been finished already.")
                exit(1)
            self.rows = len(self.game_state.board[0])
            self.columns = len(self.game_state.board[1])
            self.is_won: FieldState = FieldState.EMPTY
        else:
            self.rows = rows
            self.columns = columns
            self.game_state = GameState()
            self.is_won: FieldState = FieldState.EMPTY
            self.game_state.id = str(uuid.uuid4())
            self.game_state.player1 = player1
            self.game_state.player2 = player2
            self.game_state.current_turn_color = FieldState.BLACK.name
            self.game_state.current_turn_name = player1 if turn == 1 else player2
            self.game_state.board = [[FieldState.EMPTY.name for _ in range(columns)] for _ in range(rows)]

            self.save_state()

    def next_turn(self, row, col):
        """Switch the turn to the next player."""
        self.game_state.board[row][col] = self.game_state.current_turn_color
        result = self.is_game_over()

        if result == FieldState.EMPTY:
            if self.game_state.current_turn_color == FieldState.BLACK.name:
                self.game_state.current_turn_color = FieldState.WHITE.name
            else:
                self.game_state.current_turn_color = FieldState.BLACK.name

            if self.game_state.current_turn_name == self.game_state.player1:
                self.game_state.current_turn_name = self.game_state.player2
            else:
                self.game_state.current_turn_name = self.game_state.player1

            self.save_state()
            return self.game_state.current_turn_color, self.game_state.current_turn_name, result
        else:
            current_turn_color = self.game_state.current_turn_color
            current_turn_name = self.game_state.current_turn_name
            self.delete_state()
            return current_turn_color, current_turn_name, result

    def save_state(self):
        """Save the game state to a JSON file."""
        with open(f'{Path(__file__).resolve().parent.parent}/saved/game_state_{self.game_state.id}.json', 'w') as file:
            json.dump(self.game_state.__dict__, file)

    def load_state(self) -> GameState:
        """Load the game state from a JSON file."""
        with open(f'{Path(__file__).resolve().parent.parent}/saved/game_state_{self.game_id}.json', 'r') as file:
            data = json.load(file)
            game_state = GameState()
            game_state.__dict__ = data
            return game_state

    def delete_state(self):
        """Delete the game state JSON file."""
        file_path = Path(f'{Path(__file__).resolve().parent.parent}/saved/game_state_{self.game_state.id}.json')
        if file_path.exists():
            file_path.unlink()
        else:
            print(f"File {file_path} does not exist.")

    def is_game_over(self) -> FieldState:
        """Check if the game is over."""
        for board_size in range(self.rows):
            if self.game_state.board[0][board_size] == FieldState.BLACK.name and self.is_won == FieldState.EMPTY:
                self.find_path(0, board_size, FieldState[self.game_state.board[0][board_size]] , {(0, board_size)})
        for board_size in range(self.columns):
            if self.game_state.board[board_size][0] == FieldState.WHITE.name and self.is_won == FieldState.EMPTY:
                self.find_path(board_size, 0, FieldState[self.game_state.board[board_size][0]], {(board_size, 0)})
        return self.is_won

    def find_path(self, row: int, col: int, color: FieldState, previous: set[tuple[int, int]]):
        if self.is_won != FieldState.EMPTY:
            return

        start = False
        end = False
        for x, y in previous:
            if (x == 0 and color == FieldState.BLACK) or (y == 0 and color == FieldState.WHITE):
                start = True
            if (x == self.rows - 1 and color == FieldState.BLACK) or (y == self.columns - 1 and color == FieldState.WHITE):
                end = True
            if start and end:
                self.is_won = color
                return
        # UP
        if row > 0 and (row - 1, col) not in previous:
            if self.game_state.board[row - 1][col] == color.name:
                self.find_path(row - 1, col, color, previous | {(row - 1, col)})
        # DOWN
        if row < self.rows - 1 and (row + 1, col) not in previous:
            if self.game_state.board[row + 1][col] == color.name:
                self.find_path(row + 1, col, color, previous | {(row + 1, col)})
        if col % 2 == 0 :
            # LEFT UP
            if col > 0 and row > 0 and (row - 1, col - 1) not in previous:
                if self.game_state.board[row - 1][col - 1] == color.name:
                    self.find_path(row - 1, col - 1, color, previous | {(row - 1, col - 1)})
            # LEFT DOWN
            if col > 0 and (row, col - 1) not in previous:
                if self.game_state.board[row][col - 1] == color.name:
                    self.find_path(row, col - 1, color, previous | {(row, col - 1)})
            # RIGHT UP
            if col < self.columns - 1 and row > 0 and (row - 1, col + 1) not in previous:
                if self.game_state.board[row - 1][col + 1] == color.name:
                    self.find_path(row - 1, col + 1, color, previous | {(row - 1, col + 1)})
            # RIGHT DOWN
            if col < self.columns - 1 and (row, col + 1) not in previous:
                if self.game_state.board[row][col + 1] == color.name:
                    self.find_path(row, col + 1, color, previous | {(row, col + 1)})
        elif col % 2 == 1:
            # LEFT UP
            if col > 0 and (row, col - 1) not in previous:
                if self.game_state.board[row][col - 1] == color.name:
                    self.find_path(row, col - 1, color, previous | {(row, col - 1)})
            # LEFT DOWN
            if col > 0 and row < self.rows - 1 and (row + 1, col - 1) not in previous:
                if self.game_state.board[row + 1][col - 1] == color.name:
                    self.find_path(row + 1, col - 1, color, previous | {(row + 1, col - 1)})
            # RIGHT UP
            if col < self.columns - 1 and (row, col + 1) not in previous:
                if self.game_state.board[row][col + 1] == color.name:
                    self.find_path(row, col + 1, color, previous | {(row, col + 1)})
            # RIGHT DOWN
            if col < self.columns - 1 and row < self.rows - 1 and (row + 1, col + 1) not in previous:
                if self.game_state.board[row + 1][col + 1] == color.name:
                    self.find_path(row + 1, col + 1, color, previous | {(row + 1, col + 1)})
        return

if __name__ == "__main__":
    ...
    # # Example usage
    gameHandler = GameHandler(3, 2)
    # game_id = gameHandler.generate_game_id()
    # print(f"Generated Game ID: {game_id}")
    #
    # # Create a new game state
    # game_state = GameState()
    # game_state.id = game_id
    # game_state.player1 = "Player 1"
    # game_state.player2 = "Player 2"
    # game_state.current_turn = FieldState.BLACK.name
    # game_state.board = [[FieldState(random.randint(0, 2)).name for _ in range(5)] for _ in range(5)]
    #
    # # Save the game state
    # gameHandler.save_state(game_state)

    # Load the game state
    # loaded_game_state = gameHandler.load_state()
    # print(loaded_game_state)
    # print(f"Loaded Game ID: {loaded_game_state.id}")
    # print(f"Player 1: {loaded_game_state.player1}")
    # print(f"Player 2: {loaded_game_state.player2}")
    # print(f"Current Turn: {loaded_game_state.current_turn}")
    # print(f"Board State: {loaded_game_state.board}")

