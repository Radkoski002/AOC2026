from common import path_length

if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        line = f.readline()
        res = path_length(line)
        print(res)
