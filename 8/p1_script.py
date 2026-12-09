seed = "abcde"
start = 60
length = 8


def generatePassword(seed: str, start: int, length: int):
    passwordString = seed
    step = 1
    while len(passwordString) <= start + length:
        passwordStep = passwordString[step - 1 : 2 * step - 1][::-1]
        passwordString += passwordStep
        step += 1
    return passwordString[start - 1 : start + length - 1]


if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        seedLine = f.readline().strip()
        seed = seedLine.split(": ")[1]
        startLine = f.readline().strip()
        start = int(startLine.split(": ")[1])
        lengthLine = f.readline().strip()
        length = int(lengthLine.split(": ")[1])
        print(generatePassword(seed, start, length))
