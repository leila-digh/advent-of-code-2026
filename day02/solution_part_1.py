import utils

BASE = ['r', 'o', 'y', 'g', 'b', 'v']
BASE_DICT = {
    'r': 1, 'o': 2, 'y': 3,
            'g': 4, 'b': 5, 'v': 6
}


def count_distance(my_program):
    curr = 'r'
    distance = 0

    print(my_program)
    for i in my_program:
        next_pos = i
        if next_pos == curr:
            temp = 6
            distance += temp
        else:
            if (next_pos in BASE[BASE.index(curr)+1:]):
                temp = BASE_DICT[next_pos] - BASE_DICT[curr]
                distance += temp
            else:
                to_end = len(BASE) - BASE_DICT[curr]
                temp = to_end + BASE_DICT[next_pos]
                distance += temp
        curr = i

    return distance


def main():

    my_array = utils.parse_input_to_array("test_part_1.txt")
    for i in my_array:
        print(count_distance(i))
    return


if __name__ == "__main__":
    main()
