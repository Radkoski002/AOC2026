from copy import deepcopy
import sys

sys.setrecursionlimit(100000)


example1 = [
    "...#..",
    "......",
    "F...F.",
    "L..7..",
    "......",
    "...#..",
]

example2 = [
    "..........",
    ".|.F..|...",
    "..|....-..",
    "...L.F-..J",
    "L...#...-.",
    ".....-...|",
    "..7#L..|..",
    "|.........",
    "..||..-.-.",
    "..........",
]

elementValues = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

directions = {
    "J": [(0, -1), (-1, 0)],
    "F": [(0, 1), (1, 0)],
    "7": [(0, 1), (-1, 0)],
    "L": [(0, -1), (1, 0)],
    "-": [(1, 0), (-1, 0)],
    "|": [(0, 1), (0, -1)],
}
horizontalsLeft = set(["F", "L", "-", "."])
horizontalsRight = set(["J", "7", "-", "."])
verticalsUp = set(["F", "7", "|", "."])
verticalsDown = set(["L", "J", "|", "."])


def fill(circuit, x, y, width, height):
    pointUp = circuit[y - 1][x] if y > 0 else "#"
    pointDown = circuit[y + 1][x] if y < height - 1 else "#"
    pointLeft = circuit[y][x - 1] if x > 0 else "#"
    pointRight = circuit[y][x + 1] if x < width - 1 else "#"

    up = pointUp in verticalsUp
    down = pointDown in verticalsDown
    left = pointLeft in horizontalsLeft
    right = pointRight in horizontalsRight

    upForced = up and pointUp != "."
    downForced = down and pointDown != "."
    leftForced = left and pointLeft != "."
    rightForced = right and pointRight != "."

    if upForced and leftForced:
        circuit[y][x] = "J"
    if up and left and not down and not right:
        circuit[y][x] = "J"
    if downForced and rightForced:
        circuit[y][x] = "F"
    if not up and not left and down and right:
        circuit[y][x] = "F"
    if upForced and rightForced:
        circuit[y][x] = "L"
    if up and not left and not down and right:
        circuit[y][x] = "L"
    if downForced and leftForced:
        circuit[y][x] = "7"
    if not up and left and down and not right:
        circuit[y][x] = "7"
    if not up and left and not down and right:
        circuit[y][x] = "-"
    if leftForced and rightForced:
        circuit[y][x] = "-"
    if up and not left and down and not right:
        circuit[y][x] = "|"
    if upForced and downForced:
        circuit[y][x] = "|"
    return circuit


def getPossibilities(circuit, x, y):
    width = len(circuit[0])
    height = len(circuit)

    possibilities = []
    pointUp = circuit[y - 1][x] if y > 0 else "#"
    pointDown = circuit[y + 1][x] if y < height - 1 else "#"
    pointLeft = circuit[y][x - 1] if x > 0 else "#"
    pointRight = circuit[y][x + 1] if x < width - 1 else "#"

    up = pointUp in verticalsUp
    down = pointDown in verticalsDown
    left = pointLeft in horizontalsLeft
    right = pointRight in horizontalsRight

    upForced = up and pointUp != "."
    downForced = down and pointDown != "."
    leftForced = left and pointLeft != "."
    rightForced = right and pointRight != "."

    if up and left and not rightForced and not downForced:
        possibilities.append("J")
    if down and right and not upForced and not leftForced:
        possibilities.append("F")
    if up and right and not downForced and not leftForced:
        possibilities.append("L")
    if left and down and not rightForced and not upForced:
        possibilities.append("7")
    if left and right and not upForced and not downForced:
        possibilities.append("-")
    if up and down and not rightForced and not leftForced:
        possibilities.append("|")
    return possibilities


def printCircuit(circuit):
    for y in range(len(circuit)):
        for x in range(len(circuit[y])):
            print(circuit[y][x], end="")
        print()
    print()


def fillMissingFields(circuit):
    width = len(circuit[0])
    height = len(circuit)
    oldCirc = None
    while oldCirc != circuit:
        oldCirc = deepcopy(circuit)
        for y in range(len(circuit)):
            for x in range(len(circuit[y])):
                if circuit[y][x] == ".":
                    circuit = fill(circuit, x, y, width, height)
    return oldCirc


def fullyConnectCircuit(circuit, x, y, visited, target, depth):
    if x == 0 and y == 0 and depth == target:
        return circuit
    if (x, y) in visited:
        return None
    visited.add((x, y))
    if circuit[y][x] == ".":
        possibilities = getPossibilities(circuit, x, y)
        for possibility in possibilities:
            circuit[y][x] = possibility
            for nextX, nextY in directions[possibility]:
                result = fullyConnectCircuit(
                    circuit, x + nextX, y + nextY, visited, target, depth + 1
                )
                if result:
                    return result
            circuit[y][x] = "."
    else:
        for nextX, nextY in directions[circuit[y][x]]:
            result = fullyConnectCircuit(
                circuit, x + nextX, y + nextY, visited, target, depth + 1
            )
            if result:
                return result
    visited.remove((x, y))


def calculateCircuit(circuit):
    result = 0
    for y in range(len(circuit)):
        for x in range(len(circuit[y])):
            if circuit[y][x] in elementValues:
                result += elementValues[circuit[y][x]] * (1 + y + x * 1000)
    return result


def countWalls(circuit):
    result = 0
    for y in range(len(circuit)):
        for x in range(len(circuit[y])):
            if circuit[y][x] == "#":
                result += 1
    return result


if __name__ == "__main__":
    parsedInput = [list(x) for x in example1]
    filledCircuit = fillMissingFields(parsedInput)
    printCircuit(filledCircuit)
    target = len(filledCircuit) * len(filledCircuit[0]) - countWalls(filledCircuit)
    visited = set()
    fullyConnectedCircuit = fullyConnectCircuit(filledCircuit, 0, 0, visited, target, 0)
    printCircuit(fullyConnectedCircuit)
    print(calculateCircuit(fullyConnectedCircuit))

    parsedInput = [list(x) for x in example2]
    filledCircuit = fillMissingFields(parsedInput)
    target = len(filledCircuit) * len(filledCircuit[0]) - countWalls(filledCircuit)
    visited = set()
    fullyConnectedCircuit = fullyConnectCircuit(filledCircuit, 0, 0, visited, target, 0)
    printCircuit(fullyConnectedCircuit)
    print(calculateCircuit(fullyConnectedCircuit))

    with open("./input.txt", "r") as f:
        lines = f.readlines()
        parsedInput = [list(x.strip()) for x in lines]
        filledCircuit = fillMissingFields(parsedInput)
        target = len(filledCircuit) * len(filledCircuit[0]) - countWalls(filledCircuit)
        visited = set()
        fullyConnectedCircuit = fullyConnectCircuit(
            filledCircuit, 0, 0, visited, target, 0
        )
        print(calculateCircuit(fullyConnectedCircuit))
