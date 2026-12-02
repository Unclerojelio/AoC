# usage: python3 robots.py < input.txt

import time
from collections import defaultdict

def do_tests():
    lines = '''roygbv
    vbgyor
    vvvvvv
    '''

    programs = lines.splitlines()
    answers = []
    for program in programs:
        answer = solve(program)
        answers = answers + answer #add answer to list
    assert ans1 == answers[0]
    assert ans2 == answers[1]
    assert ans3 == abswers[2]
    return True

# def parse(lines):
#     left_nums = []
#     right_nums = []
#     for line in lines:
#         left_num, right_num = line.split()
#         left_nums.append(left_num)
#         right_nums.append(right_num)
#     left_nums.sort()
#     right_nums.sort()
#     return left_nums, right_nums

def solve(program):
 
    answer = 0
    arr = ['r','o','y','g','b','v']
    n = len(arr)
    start_index = 0
    for step in range(n):
        current_index =  (start_index + 1) % n
    return answer

def main():
    start_time = time.time()
 
    if do_tests():
        print("Tests Passed")

    program = open(0).read().splitlines()
    # left_nums, right_nums = parse(lines)
    ans1 = solve(program)

    print("Answer 1:", ans1, "Answer 2: ", ans2, "Answer 3:", ans3)

    print("Elapsed time:", (time.time() - start_time) * 10**3, "ms")

if __name__=="__main__":
    main()


'''
Implement circular array forward search

def search_forward_circular(arr, target, start_index):
    n = len(arr)
    for step in range(n):
        # Wrap around using modulo
        current_index = (start_index + step) % n
        if arr[current_index] == target:
            return current_index  # Returns the actual index in the array
    return -1  # Target not found


# Example usage
nums = [10, 20, 30, 40, 50]
print(search_forward_circular(nums, 20, start_index=3))  # Output: 1
'''
