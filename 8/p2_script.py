seed = "abcde"
start = 60
length = 8
offset = 100000000000000


def getStepAmount(seedLen, start, length):
    targetLength = start + length - seedLen
    step = 1
    curValue = ((1 + step) * step) // 2
    while curValue < targetLength:
        curValue = ((1 + step) * step) // 2
        step += 1
    return (
        step - 1,
        curValue + seedLen,
    )


def newGeneratePassword(seed: str, start: int, length: int):
    passwordString = seed
    necessarySteps, generatedLength = getStepAmount(len(seed), start, length)
    step = 1
    while len(passwordString) <= 2 * necessarySteps:
        passwordStep = passwordString[step - 1 : 2 * step - 1][::-1]
        passwordString += passwordStep
        step += 1
    passwordString[necessarySteps - 2 : 2 * (necessarySteps - 1) - 1][::-1]
    neededPart = passwordString[necessarySteps - 2 : 2 * (necessarySteps - 1) - 1][::-1]
    neededPart += passwordString[necessarySteps - 1 : 2 * (necessarySteps) - 1][::-1]
    shiftedStart = len(neededPart) - (generatedLength - start)
    return neededPart[shiftedStart - 1 : shiftedStart + length - 1]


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
        print(newGeneratePassword(seed, start + offset, length))
