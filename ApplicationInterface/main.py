import sys
from PyQt5.QtWidgets import QApplication
from gameWindow import MainWindow
import argparse


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Script with flag parameters")
    parser.add_argument('--id',nargs='?', default=None, type=str, help='record of a game based on game id')
    parser.add_argument('--new', "-n", action='store_true', help='Enable debug mode')
    args = parser.parse_args()

    app = QApplication(sys.argv)
    if args.new and args.id:
        print("choose only one of the two flags: --new-game (-n) or --id")
    elif args.id:
        window = MainWindow(game_id=args.id)
    elif args.new:
        print("new game setup")
        try:
            rows = cols = int(input("choose board size (from 5 do 11):"))
            if rows < 5 or rows > 11:
                print("invalid board size")
                exit(1)
        except ValueError:
            print("invalid input")
            exit(1)
        player1 = input("type name of player 1:")
        if not player1 or player1.strip() == "":
            print("invalid name")
            exit(1)
        player2 = input("type name of player 2:")
        if not player2 or player2.strip() == "":
            print("invalid name")
            exit(1)
        try:
            first_turn = int(input("who's gonna be first player? (1/2):"))
            if first_turn != 1 and first_turn != 2:
                print("value out of range")
                exit(1)
        except ValueError:
            print("invalid input")
            exit(1)
        window = MainWindow(rows=int(rows), columns=int(cols), player1=player1, player2=player2, turn=first_turn)
    else:
        print("invalid command line arguments")
        exit(1)
    window.show()
    sys.exit(app.exec_())