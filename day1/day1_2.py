import heapq

with open("input.txt", "r") as f:
    data = f.read()
    nums = data.strip().split("\n")
    print(nums)

    lru = {}
    for num in nums:
        lru[num] = lru.get(num, 0) + 1
    heap = []

    for key in lru:
        heapq.heappush_max(heap, (lru[key], key))
        if len(heap) > 3:
            heapq.heappop_max(heap)

    print(heap)

    prod = 1
    for pair in heap:
        prod *= int(pair[1])
    print(prod)
