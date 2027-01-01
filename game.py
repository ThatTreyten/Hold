import random


SIZE = 5
MAX_MOVES = 12
DIRECTIONS = {
    "n": (-1, 0),
    "s": (1, 0),
    "e": (0, 1),
    "w": (0, -1),
}


def main():
    position = (0, 0)
    survivor = random.choice(
        [(row, col) for row in range(SIZE) for col in range(SIZE)
         if (row, col) != position]
    )
    moves_left = MAX_MOVES

    print("Search and Rescue: find the missing survivor!")
    print("Move with n, s, e, or w; enter q to quit.")

    while moves_left:
        distance = abs(position[0] - survivor[0]) + abs(position[1] - survivor[1])
        print(f"Position: ({position[0] + 1}, {position[1] + 1}); "
              f"signal distance: {distance}; moves left: {moves_left}")
        try:
            command = input("Direction: ").strip().lower()
        except EOFError:
            print("\nSearch ended.")
            return

        if command == "q":
            print("Search ended.")
            return
        if command not in DIRECTIONS:
            print("Choose n, s, e, w, or q.")
            continue

        row_delta, col_delta = DIRECTIONS[command]
        next_position = (position[0] + row_delta, position[1] + col_delta)
        if not (0 <= next_position[0] < SIZE and 0 <= next_position[1] < SIZE):
            print("You cannot leave the search area.")
            continue

        position = next_position
        moves_left -= 1
        if position == survivor:
            print("You found and rescued the survivor!")
            return

    print("Out of moves. The survivor was not found.")


if __name__ == "__main__":
    main()
