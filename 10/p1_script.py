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


def findShortestPath(region, x, y, length, visited):
    char = region[y][x]
    if (x, y) in visited:
        return float("inf")
    if char == "#":
        return float("inf")
    visited.add((x, y))
    if char == "@":
        return length
    result = float("inf")
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        iterPath = findShortestPath(region, x + dx, y + dy, length + 1, visited)
        result = min(iterPath, result)
    return result


def findShortestPaths(region):
    result = 0
    for y, line in enumerate(region):
        for x, char in enumerate(line):
            if char == "S":
                visited = set()
                result += findShortestPath(region, x, y, 0, visited)
    return result


if __name__ == "__main__":
    with open("./10/input.txt", "r") as f:
        lines = f.readlines()
        regions = getRegionsFromLines(lines)
        result = 1
        for region in regions:
            shortestPaths = findShortestPaths(region)
            result *= shortestPaths
        print(result)
