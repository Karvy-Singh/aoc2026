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
        heapq.heappush(heap, (lru[key], key))
        if len(heap) > 3:
            heapq.heappop(heap)

    print(heap)

    prod = 1
    for pair in heap:
        prod *= int(pair[1])
    print(prod)

# in heaps, pop removes the elem at root,
# so maintaining a min heap and popping root weeds out the smallest elems,
# until the len is 3, giving you the 3 most freq elems

# also almost everywhere default heap is min heap so yea
