import heapq

def merge_k_lists(lists: list[list[int]]) -> list[int]:
    min_heap = []
    for lst in lists:
        for num in lst:
            heapq.heappush(min_heap, num)

    merged_list = []
    while min_heap:
        merged_list.append(heapq.heappop(min_heap))

    return merged_list

if __name__ == "__main__":
    input_lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    result = merge_k_lists(input_lists)
    print("Відсортований список:", result)
