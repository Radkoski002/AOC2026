from common import shortest_instruction

if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        res = 0
        lines = [l.strip() for l in f.readlines()]
        for l in lines:
            res += shortest_instruction(l)
        print(res)
