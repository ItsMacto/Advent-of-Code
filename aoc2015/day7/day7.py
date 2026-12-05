from aoc.utils import read_input
from collections import defaultdict

def star1() -> int:
    data = read_input()
    powered = defaultdict(int)
    for line in data:
        parts = line.split()
        # print(parts)
        if parts[1] == "->":
            print(parts)
            powered[parts[2]] = int(parts[0]) if parts[0].isdigit() else powered[parts[0]]
        elif parts[0] == "NOT":
            powered[parts[3]] = ~powered[parts[1]] & 0xFFFF
        else:
            p1, op, p2, _, res = parts
            if op == "AND":
                powered[res] = powered[p1] & powered[p2]
            elif op == "OR":
                powered[res] = powered[p1] | powered[p2]
            elif op == "LSHIFT":
                powered[res] = powered[p1] << int(p2)
            elif op == "RSHIFT":
                powered[res] = powered[p1] >> int(p2)
    # print(powered)
    return powered["a"]


def star2() -> int:
    data = read_input(test=True)
    # TODO: Implement star 2 solution
    return 0


if __name__ == "__main__":
    print(f"Star 1: {star1()}")
    print(f"Star 2: {star2()}")
