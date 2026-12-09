from common import convert_button_to_function


def recurrent_check(val, result_set, depth, operations):
    result_set.add(val)
    if depth > 2:
        return
    for operation in operations:
        new_val = operation(val)
        recurrent_check(new_val, result_set, depth + 1, operations)


def microwave(operations):
    start = "0"
    numbers_set = set()
    recurrent_check(start, numbers_set, 0, operations)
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
