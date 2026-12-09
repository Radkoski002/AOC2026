def shortest_instruction(input):
    inputSet = set(list(input))
    if "?" in inputSet:
        inputSet.remove("?")
    if len(inputSet) <= 1:
        return 1

    for seqLen in range(2, len(input) + 1):
        result = ["?"] * seqLen
        subseq_valid = True
        for step in range(0, len(input), seqLen):
            subseq = input[step : step + seqLen]
            for i, char in enumerate(subseq):
                if char == "?":
                    continue
                if result[i] == "?":
                    result[i] = char
                    continue
                if char != result[i]:
                    subseq_valid = False
                    break
            if not subseq_valid:
                break
        if subseq_valid:
            return len(result)
