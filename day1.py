from operator import isub, iadd


def evdial(dial_move: str, curr_number: int) -> int:
    rotation, number = dial_move[0], int(dial_move[1:])
    operator_ = isub if rotation == "L" else iadd
    curr_number = operator_(curr_number, number)
    return (curr_number + 100) % 100


def dialmeter(moves: list[str]) -> int:
    start_number = 50
    password = 0
    for dial_move in moves:
        start_number = evdial(dial_move, start_number)
        if start_number == 0:
            password += 1
    return password


if __name__ == "__main__":
    with open("inputs/day1.txt", "r") as file:
        moves = file.read().splitlines()
    print(dialmeter(moves))
