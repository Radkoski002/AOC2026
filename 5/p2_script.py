from common import convert_button_to_function
import sys

sys.setrecursionlimit(10000)


def recurrent_check(val, result_set, operations):
    result_set.add(val)
    for operation in operations:
        new_val = operation(val)
        if new_val in result_set:
            continue
        if len(new_val) > 4:
            continue
        recurrent_check(new_val, result_set, operations)


def microwave(operations):
    start = "0"
    numbers_set = set()
    recurrent_check(start, numbers_set, operations)
    res = 0
    for set_item in numbers_set:
        res += int(set_item)
    return res


if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        line = f.readline()
        buttons = line.split(" ")
        operations = [convert_button_to_function(button) for button in buttons]
        res = microwave(operations)
        print(res)
