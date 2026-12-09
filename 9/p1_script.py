example1 = [
    "...#..",
    "......",
    "F...F.",
    "L..7..",
    "......",
    "...#..",
]


corners = {"F": (1, 1), "7": (1, -1), "L": (-1, 1), "J": (-1, -1)}
horizontalsLeft = set(["F", "L", "-"])
horizontalsRight = set(["J", "7", "-"])
verticalsUp = set(["F", "7", "|"])
verticalsDown = set(["L", "J", "|"])


def checkHorizontal(circuit, position, width):
    x, y = position
    if (
        x - 1 > 0
        and x < width
        and circuit[y][x - 1] in horizontalsLeft
        and circuit[y][x + 1] in horizontalsRight
    ):
        circuit[y][x] = "-"
    return circuit


def checkVertical(circuit, position, height):
    x, y = position
    if (
        y - 1 > 0
        and y < height
        and circuit[y - 1][x] in verticalsUp
        and circuit[y + 1][x] in verticalsDown
    ):
        circuit[y][x] = "|"
    return circuit


def fillMissingFields(circuit, position):
    x, y = position
    width = len(circuit[0])
    height = len(circuit)
    element = circuit[x][y]
    match element:
        case "#":
            return circuit
        case ".":

            return circuit


if __name__ == "__main__":
    pass
