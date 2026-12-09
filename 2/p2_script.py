from collections import Counter
from common import path_length


def rearrange_program(input):
    counter = Counter(input)
    most_distance_order = ["r", "v", "b", "g", "y", "o"]
    res = ""
    for el in most_distance_order:
        res += el * counter[el]
    return res


if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        line = f.readline()
        rearranged = rearrange_program(line)
        res = path_length(rearranged)
        print(res)
