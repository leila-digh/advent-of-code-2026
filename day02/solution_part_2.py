import utils

BASE = ['r', 'o', 'y', 'g', 'b', 'v']
BASE_DICT = {
    'r': 1, 'o': 2, 'y': 3,
            'g': 4, 'b': 5, 'v': 6
}


def count_distance(my_program):
    curr = 'r'
    distance = 0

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


def get_frequency(my_program):
    frequency_table = utils.array_to_dict(my_program)
    return frequency_table


def rearrange_program(program_frequency):
    curr = ''
    string_out = ""
    count = 0

    while count < len(program_frequency):
        if not string_out:
            for i in BASE:
                if program_frequency.get(i):
                    string_out += i * program_frequency.get(i, 0)
                    curr = i
                    break
        else:
            check = -1
            while True:
                current_position = BASE.index(curr)
                farthest = BASE[(current_position+check)]

                if farthest in program_frequency and farthest not in string_out:
                    string_out += farthest * program_frequency[farthest]
                    break
                check -= 1
        
        count += 1
    return string_out


def main():
    my_array = utils.parse_input_to_array("input.txt")

    for i in my_array:
        distance = count_distance(i)
        print(f"originial distance = {distance}")
        frequency_dict = get_frequency(i)
        rearranged = rearrange_program(frequency_dict)
        distance = count_distance(rearranged)
        print(f"distance = {distance}")
    return


if __name__ == "__main__":
    main()
