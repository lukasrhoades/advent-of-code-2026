from collections import Counter
from heapq import heapify, heappop
from functools import reduce


def main():
    with open("input.txt") as file:
        ids = file.read().split("\n")[:-1]
    fmap = Counter(ids)
    maxheap = [(freq, cid) for cid, freq in fmap.items()]
    heapify(maxheap)
    print(reduce(lambda res, _: res * int(heappop(maxheap)[1]), range(3), 1))


if __name__ == "__main__":
    main()
