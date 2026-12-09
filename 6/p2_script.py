from collections import defaultdict, deque
from common import getGrid, example

examplePositions = {"1": "11,20", "2": "10,22", "3": "12,20"}
positions = {"1": "47,30", "2": "29,59", "3": "56,35"}


def generateCoordCombinations(coord: list, level: int) -> set:
    combinations = set()
    if level == 0:
        x, y = coord
        combinations.add((x, y))
    for i in range(level):
        x, y = coord
        combinations.add((x + level - i, y + i))
        combinations.add((x - level + i, y - i))
        combinations.add((x - i, y + level - i))
        combinations.add((x + i, y - level + i))
    return combinations


def findPositionInGrid(grid: dict, positionRef: dict, position: str):
    referencePoints = [
        (point, list(map(lambda x: int(x), coords.split(","))))
        for point, coords in positionRef.items()
    ]
    distanceSets = []
    for point, coords in referencePoints:
        level = 0
        found = point == position
        nextQueue = [point]
        visited = set(point)
        while not found:
            queue = deque(nextQueue)
            nextQueue.clear()
            while queue:
                currPoint = queue.popleft()
                for neigh in grid[currPoint]:
                    if neigh in visited:
                        continue
                    if neigh == position:
                        found = 1
                    visited.add(neigh)
                    nextQueue.append(neigh)
            level += 1
        distanceSets.append(generateCoordCombinations(coords, level))
    res = distanceSets[0]
    for distSet in distanceSets[1:]:
        res = res.intersection(distSet)
    return res


if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        lines = f.readlines()
        grid = getGrid(lines)
        edges = list(filter(lambda x: len(x[1]) == 2, grid.items()))
        edges = [edge[0] for edge in edges]
        print(edges)
        for edge in edges:
            result = findPositionInGrid(grid, positions, edge)
            print(result)
        # positionToSearch = "2026"
        # result = findPositionInGrid(grid, positions, positionToSearch)
