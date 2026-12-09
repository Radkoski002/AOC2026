from collections import defaultdict, deque
from common import getGrid
import math


def findGridCenter(grid: dict):
    visited = defaultdict(int)
    edges = list(filter(lambda x: len(x[1]) == 2, grid.items()))
    edges = [edge[0] for edge in edges]
    sideLen = int(math.sqrt(len(grid)))
    for edge in edges:
        nextQueue = [edge]
        iteration = 1
        iterVisited = set()
        edgesFound = 0
        while iteration <= sideLen:
            queue = deque(nextQueue)
            nextQueue = []
            while queue:
                curNode = queue.popleft()
                iterVisited.add(curNode)
                if len(grid[curNode]) == 2:
                    edgesFound += 1
                visited[curNode] += 1
                for neigh in grid[curNode]:
                    if neigh in iterVisited:
                        continue
                    nextQueue.append(neigh)
                    iterVisited.add(neigh)
            iteration += 1
    for k, v in visited.items():
        if v == 4:
            return k


if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        lines = f.readlines()
        grid = getGrid(lines)
        result = findGridCenter(grid)
        print(result)
