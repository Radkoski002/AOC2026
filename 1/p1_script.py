from collections import Counter


def get_most_common(input, number):
    counter = Counter(input)
    most_common = [x[0] for x in counter.most_common(number)]
    return most_common


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        input_list = [x.strip() for x in f.readlines()]
        most_common = get_most_common(input_list, 3)
        res = 1
        for x in most_common:
            res *= int(x)
        print(res)
