def product_of(*nums):
    result = 1
    for num in nums:
        result *= num
    return result

def sum_of(*nums):
    result = 0
    for num in nums:
        result += num
    return result

def array_to_dict(arr):
    my_dict = {}

    for i in arr:
        if i in my_dict:
            my_dict[i] += 1
        else:
            my_dict[i] = 1
    return my_dict

def parse_input_to_array(filename):
    with open(filename) as f:
        arr = [line.strip() for line in f]
    return arr

def parse_input_to_int_array(filename):
    with open(filename) as f:
        arr = [int(line.strip()) for line in f]
    return arr