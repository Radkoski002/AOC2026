from collections import Counter


def get_least_common(input, number):
    counter = Counter(input)
    least_common = [x[0] for x in counter.most_common()[-number:]]
    return least_common


with open("input.txt", "r") as f:
    input_list = [x.strip() for x in f.readlines()]
    res = 1
    least_common = get_least_common(input_list, 3)
    for x in least_common:
        res *= int(x)
    print(res)
