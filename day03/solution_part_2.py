import utils

def text_to_2d(filename):
    with open(filename) as f:
        my2d = [list(line.strip()) for line in f if line.strip()]
    return my2d

def find_element(grid, target):
    matches = []

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == target:
                matches.append((i, j))
    print (matches)

def main():
    my_array = text_to_2d("test.txt")

    # print(my_array)
    for row in my_array:
        print("".join(row))

    find_element(my_array, "#")

if __name__ == "__main__":
    main()
