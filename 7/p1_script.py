example = [
    "A is at 10606,13707",
    "B is +17,-161 from A",
    "C is -91,+60 from D",
    "E is at 10379,13888",
    "G is +0,-0 from H",
    "SHOVEL is between F and C",
    "F is at 9960,13817",
    "D is between E and B",
]


def parseInput(input):
    result = {}
    for line in input:
        target, instruction = line.strip().split(" is ")
        if instruction.startswith("at"):
            coords = instruction.strip("at ")
            x, y = coords.split(",")
            result[target] = ("at", (int(x), int(y)))
        elif instruction.startswith("between"):
            points = instruction.strip("between ")
            p1, p2 = points.split(" and ")
            result[target] = ("between", (p1, p2))
        else:
            distance, point = instruction.split(" from ")
            x, y = distance.split(",")
            result[target] = ("from", ((int(x), int(y)), point))
    return result


def analyzeInstruction(point, instructionSet):
    instruction, arguments = instructionSet[point]
    if instruction == "at":
        return arguments
    if instruction == "between":
        p1, p2 = arguments
        p1Coords = analyzeInstruction(p1, instructionSet)
        p2Coords = analyzeInstruction(p2, instructionSet)
        x1, y1 = p1Coords
        x2, y2 = p2Coords
        return ((x1 + x2) / 2, (y1 + y2) / 2)
    if instruction == "from":
        shiftCoords, referencePoint = arguments
        referenceCoords = analyzeInstruction(referencePoint, instructionSet)
        sx, sy = shiftCoords
        rx, ry = referenceCoords
        return (sx + rx, sy + ry)


def findShovel(instructions):
    start = "SHOVEL"
    return analyzeInstruction(start, instructions)


if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        lines = f.readlines()
        parsedInstructions = parseInput(lines)
        print(findShovel(parsedInstructions))
