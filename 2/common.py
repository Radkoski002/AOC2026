# r -> o -> y -> g -> b -> v
position = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def path_length(input):
    res = 0
    currentPos = "r"
    for i in input:
        step = position[i] - position[currentPos]
        step = step if step > 0 else 6 + step
        res += step
        currentPos = i
    return res
