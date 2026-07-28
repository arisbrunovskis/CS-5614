import chess.pgn

def parse_pgn(file_path):
    with open(file_path, "r", encoding="utf-8") as pgn_file:
        game = chess.pgn.read_game(pgn_file)

    headers = game.headers

    return {
        "Event": headers.get("Event"),
        "Site": headers.get("Site"),
        "Date": headers.get("Date"),
        "White": headers.get("White"),
        "Black": headers.get("Black"),
        "Result": headers.get("Result"),
        "ECO": headers.get("ECO"),
    }


if __name__ == "__main__":
    game = parse_pgn("sample_games/game1.pgn")

    for key, value in game.items():
        print(f"{key}: {value}")