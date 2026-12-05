from aoc.utils import read_input
import heapq
from collections import Counter



def star1() -> int:
    data = read_input(test=False)
    # print(data)
    data = list(map(int, data))
    data = Counter(data)
    max_h = [(-freq, item) for item, freq in data.items()]
    heapq.heapify(max_h)
    ans = 1
    # print(max_h[:100])
    for _ in range(3):
        ans *= heapq.heappop(max_h)[1]
        
    
    return ans


def star2() -> int:
    data = read_input(test=False)
    # print(data)
    data = list(map(int, data))
    data = Counter(data)
    max_h = [(freq, item) for item, freq in data.items()] #easy 😎
    heapq.heapify(max_h)
    ans = 1
    # print(max_h[:100])
    for _ in range(3):
        ans *= heapq.heappop(max_h)[1]
    
    return ans
        

if __name__ == "__main__":
    print(f"Star 1: {star1()}")
    print(f"Star 2: {star2()}")
