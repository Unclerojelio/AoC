# usage: python3 combo.py < input.txt

import time
from collections import defaultdict

def do_tests():
    lines = '''57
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
76'''
    ids = lines.splitlines()
    ans1, ans2 = solve(ids)
    assert ans1 == 186276
    #assert ans2 == 1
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

def solve(ids):
    counts = defaultdict(int)
    for id in ids:
        counts[id] += 1

    sorted_counts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))
    top_three = list(sorted_counts.keys())[:3]
    last_three = list(sorted_counts.keys())[-3:]
    ans1 = int(top_three[0]) * int(top_three[1]) * int(top_three[2])
    ans2 = int(last_three[0]) * int(last_three[1]) * int(last_three[2])
    return ans1, ans2

def main():
    start_time = time.time()
 
    if do_tests():
        print("Tests Passed")

    moves = open(0).read().splitlines()
    # left_nums, right_nums = parse(lines)
    ans1, ans2 = solve(moves)
    assert ans1 == 26547168
    assert ans2 == 44242704
    print("Answer 1:", ans1, "Answer 2: ", ans2)

    print("Elapsed time:", (time.time() - start_time) * 10**3, "ms")

if __name__=="__main__":
    main()
