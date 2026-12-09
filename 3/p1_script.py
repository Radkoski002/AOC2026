examples = [
    # one
    ["#...#", ".....", ".....", ".....", "#...#"],
    ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"],
    # two
    ["#..#", ".##.", ".##.", "#..#"],
    ["#...#", ".....", "..#.#", ".....", "#.#.#"],
    [".##..", ".##.#", ".....", "#.##.", "..##."],
    ["#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"],
    # # more
    ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"],
    ["#####", "#####", "#####", "#####", "#####"],
]


def calculate_squares(input):
    width = len(input[0])
    height = len(input)

    limit = min(width, height)

    result = 0

    for cur_row in range(limit):
        for cur_col in range(limit):
            for cur_check in range(1, limit):
                if cur_check + cur_col >= limit or cur_check + cur_row >= limit:
                    continue
                if (
                    input[cur_row][cur_col] == "#"
                    and input[cur_row + cur_check][cur_col] == "#"
                    and input[cur_row][cur_col + cur_check] == "#"
                    and input[cur_row + cur_check][cur_col + cur_check] == "#"
                ):
                    result += 1
    return result


if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        lines = f.readlines()
        print(calculate_squares(lines))
