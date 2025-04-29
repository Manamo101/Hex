from flask import Flask, request, jsonify
from Engine.InMemoryGameProxy import InMemoryGameProxy
from Engine.FileGameProxy import FileGameProxy
import argparse
app = Flask(__name__)

@app.route('/new_game', methods=['POST'])
def new_game():
    data: dict = request.get_json()
    rows: int = data.get('rows', 11)
    columns : int = data.get('columns', 11)
    player1 : str = data.get('player1', 'player1')
    player2 : str = data.get('player2', 'player2')
    turn : int = data.get('turn', 1)

    game_id = game.set_game(rows, columns, player1, player2, turn, file_save = False if isinstance(game, InMemoryGameProxy) else True)
    return jsonify({"game_id": game_id}), 201

@app.route('/game/<game_id>', methods=['GET'])
def get_game_state(game_id):
    game_handler = game.get_game(game_id)
    if not game_handler:
        return jsonify({"error": "Game not found"}), 404
    return jsonify({"game_id": game_handler.game_state.id}), 200

@app.route('/game/<game_id>/current_turn_name', methods=['GET'])
def get_current_turn_name(game_id):
    game_handler = game.get_game(game_id)
    if not game_handler:
        return jsonify({"error": "Game not found"}), 404
    return jsonify({"current_turn_name": game_handler.game_state.current_turn_name}), 200

@app.route('/game/<game_id>/current_turn_color', methods=['GET'])
def get_current_turn_color(game_id):
    game_handler = game.get_game(game_id)
    if not game_handler:
        return jsonify({"error": "Game not found"}), 404
    return jsonify({"current_turn_color": game_handler.game_state.current_turn_color}), 200

@app.route('/game/<game_id>/size', methods=['GET'])
def get_game_size(game_id):
    game_handler = game.get_game(game_id)
    if not game_handler:
        return jsonify({"error": "Game not found"}), 404
    return jsonify({"rows": len(game_handler.game_state.board),  "cols": len(game_handler.game_state.board[0])}), 200

@app.route('/game/<game_id>/board', methods=['GET'])
def get_game_board(game_id):
    game_handler = game.get_game(game_id)
    if not game_handler:
        return jsonify({"error": "Game not found"}), 404
    return jsonify({"board": game_handler.game_state.board}), 200

@app.route('/game/<game_id>/move', methods=['PATCH'])
def make_move(game_id):
    game_handler = game.get_game(game_id)
    if not game_handler:
        return jsonify({"error": "Game not found"}), 404
    data = request.get_json()
    row = data.get('row')
    column = data.get('column')
    color = data.get('color')
    move = game.move(game_id, row, column, color)
    if move:
        return '', 200
    else:
        return jsonify({"error": "Invalid move"}), 400

@app.route('/game/<game_id>/next_turn', methods=['GET'])
def next_turn(game_id):
    game_handler = game.get_game(game_id)
    if not game_handler:
        return jsonify({"error": "Game not found"}), 404
    data = request.get_json()
    row = data.get('row')
    col = data.get('column')
    current_turn_color, current_turn_name, is_over = game.next_turn(game_id, row, col)
    return jsonify({
        "current_turn_color": current_turn_color,
        "current_turn_name": current_turn_name,
        "is_over": is_over
    }), 200

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Script with flag parameters")
    parser.add_argument('--memory', "-m", action='store_true', help='in memory based game save')
    parser.add_argument('--file', "-f", action='store_true', help='file based game save')
    args = parser.parse_args()

    if args.memory and args.file:
        print("choose only one of the two flags: --memory (-m) or --file (-f)")
    elif args.memory:
        print("in memory game")
        game = InMemoryGameProxy()
    elif args.file:
        print("file based game")
        game = FileGameProxy()
    else:
        print("no flag provided, using in memory save")
        game = InMemoryGameProxy()

    app.run(debug=True)

