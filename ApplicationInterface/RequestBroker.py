import requests

class RequestBroker:
    def __init__(self):
        self.base_url = "http://127.0.0.1:5000"

    def create_new_game(self, rows: int = 11, columns: int = 11, player1: str = "player1", player2: str = "player2", turn: int = 1) -> str:
        data = {
            "rows": rows,
            "columns": columns,
            "player1": player1,
            "player2": player2,
            "turn": turn
        }
        response = requests.post(f"{self.base_url}/new_game", json=data)
        if response.status_code == 201:
            return response.json().get("game_id")
        else:
            return None

    def check_game_id(self, game_id: str) -> str:
        response = requests.get(f"{self.base_url}/game/{game_id}")
        if response.status_code == 200:
            return response.json().get("game_id")
        else:
            return None

    def get_current_turn_name(self, game_id: str) -> str:
        response = requests.get(f"{self.base_url}/game/{game_id}/current_turn_name")
        if response.status_code == 200:
            game_state = response.json()
            return game_state['current_turn_name']
        else:
            return None

    def get_current_turn_color(self, game_id: str) -> str:
        response = requests.get(f"{self.base_url}/game/{game_id}/current_turn_color")
        if response.status_code == 200:
            game_state = response.json()
            return game_state['current_turn_color']
        else:
            return None

    def get_game_size(self, game_id: str):
        response = requests.get(f"{self.base_url}/game/{game_id}/size")
        if response.status_code == 200:
            game_state = response.json()
            return game_state['rows'], game_state['cols']
        else:
            return None, None

    def get_game_board(self, game_id: str):
        response = requests.get(f"{self.base_url}/game/{game_id}/board")
        if response.status_code == 200:
            game_state = response.json()
            return game_state['board']
        else:
            return None

    def make_move(self, game_id: str, row: int, column: int, color: str):
        data = {
            "row": row,
            "column": column,
            "color": color
        }
        response = requests.patch(f"{self.base_url}/game/{game_id}/move", json=data)
        if response.status_code == 200:
            return True
        else:
            return False

    def next_turn(self, game_id: str, row: int, column: int):
        data = {
            "row": row,
            "column": column
        }
        response = requests.get(f"{self.base_url}/game/{game_id}/next_turn", json=data)
        if response.status_code == 200:
            game_state = response.json()
            return game_state['current_turn_color'], game_state['current_turn_name'], game_state['is_over']
        else:
            return None, None, None
