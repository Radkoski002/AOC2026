from common import shortest_instruction

if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        res = 0
        lines = [l.strip() for l in f.readlines()]
        long_input = "".join(lines)
        res = shortest_instruction(long_input)
        print(res)
