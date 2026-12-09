from collections import defaultdict


def getGrid(input):
    grid = defaultdict(list)
    for line in input:
        source, connections = line.strip().split("-")
        connectionsList = connections.split(",")
        for conn in connectionsList:
            grid[conn].append(source)
            grid[source].append(conn)
    return grid


example = [
    "7-8",
    "6-9,8",
    "1-4,6",
    "5-7,6,2",
    "9-2,4",
    "3-1",
    "8-3",
]
