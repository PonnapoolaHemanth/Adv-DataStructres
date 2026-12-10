import heapq

numbers = [40, 10, 30, 20, 50]

heapq.heapify(numbers)

print("Heap:", numbers)

heapq.heappush(numbers, 5)

print("After insertion:", numbers)

smallest = heapq.heappop(numbers)

print("Removed:", smallest)

print("Remaining Heap:", numbers)


