import heapq

def min_cost_to_connect_ropes(ropes: list[int]) -> int:
    heapq.heapify(ropes)
    total_cost = 0
    print("Ropes: ", ropes)

    while len(ropes) > 1:
        first = heapq.heappop(ropes)
        second = heapq.heappop(ropes)
        total_cost += first + second

        heapq.heappush(ropes, first + second)
        print("\n")
        print("First rope: ", first)
        print("Second rope: ", second)
        print("Total cost: ", total_cost)
        print("Ropes: ", ropes)

    return total_cost 

if __name__ == "__main__":
    ropes = [1, 2, 3, 4, 5]
    print("Total cost to connect ropes: ", min_cost_to_connect_ropes(ropes))
