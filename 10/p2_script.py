from collections import defaultdict


def getRegionsFromLines(lines):
    regions = []
    region = []
    for line in lines:
        line = line.strip()
        if line == "":
            regions.append(region)
            region = []
            continue
        region.append(line)
    regions.append(region)
    return regions


def calculateDistance(region, x, y, length, visited):
    char = region[y][x]
    if (x, y) in visited:
        return visited
    if char == "#":
        return visited
    if char == "@":
        visited["start"] = (x, y)
    visited[(x, y)] = length
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        calculateDistance(region, x + dx, y + dy, length + 1, visited)
    return visited


def calculateDistancesForRegion(region):
    result = []
    for y, line in enumerate(region):
        for x, char in enumerate(line):
            if char == "S":
                visited = {}
                result.append(calculateDistance(region, x, y, 0, visited))
    return result


def dupa(region, positions, distances, length):
    found = True
    for x, y in positions:
        if region[y][x] != "S":
            found = False
    if found:
        return length
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        wall = True
        newPositions = []
        heurSum = 0
        for x, y in positions:
            newPositions.append((x + dx, y + dy))
            heurSum += distances[(x, y)]
            if region[y + dy][x + dx] != "#":
                wall = False
        if wall:
            return float("inf")
        return dupa(region, newPositions, length + 1)


def calculateShortestPath(region, distances):
    positions = [distance["start"] for distance in distances]
    length = dupa(region, positions, 0)
    return length


if __name__ == "__main__":
    with open("./10/example.txt", "r") as f:
        lines = f.readlines()
        regions = getRegionsFromLines(lines)
        result = 1
        for region in regions:
            distances = calculateDistancesForRegion(region)
            calculateShortestPath(region, distances)
