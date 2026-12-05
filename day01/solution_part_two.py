import utils
import heapq


def top_x_least_freq(items):
    k = 3
    heap = []

    my_dict = utils.array_to_dict(items)
    for key, value in my_dict.items():
        heapq.heappush(heap, (-1*(value), key))

        if len(heap) > k:
            heapq.heappop(heap)
    return [val for freq, val in heap]


def main():
    my_array = utils.parse_input_to_int_array("input.txt")
    least_frequent = top_x_least_freq(my_array)

    result = utils.product_of(*least_frequent)

    print(result)
    return


if __name__ == "__main__":
    main()
