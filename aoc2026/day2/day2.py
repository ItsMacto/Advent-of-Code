from aoc.utils import read_input


def star1() -> int:
    data = read_input()
    instructions = [c for c in data[0]]
    distance = {
        'r':0,
        'o':1,
        'y':2,
        'g':3,
        'b':4,
        'v':5
    }

    pos = 0
    
    for inst in instructions:
        pos += 1
        color = pos % 6
        d = distance[inst]
        steps = (d - color) % 6
        pos += steps
        
    
    return pos 


def star2() -> int:
    data = read_input(test=True)
    # TODO: Implement star 2 solution
    return 0


if __name__ == "__main__":
    print(f"Star 1: {star1()}")
    print(f"Star 2: {star2()}")
