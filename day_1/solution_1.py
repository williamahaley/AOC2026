import math
import input_1

test = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""



def main(input):
    item_number_list = [int(item_number) for item_number in input.split("\n")]
    sorted_items = {}
    for item in set(item_number_list):
        count = item_number_list.count(item)
        if count in sorted_items:
            sorted_items[count].append(item)
        else:
            sorted_items[count] = [item]
    ordered = [item for count in sorted(sorted_items, reverse=True) for item in sorted_items[count]]
    print(math.prod(ordered[:3]))
    

if __name__ == '__main__':
    main(input_1.puzzle_input)
    
# 4120200 -> too low