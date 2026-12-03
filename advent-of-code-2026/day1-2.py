import time
start_time = time.time()

from collections import Counter

with open("day1-input.txt") as f:
    lines = f.readlines()

res = 1
nums = list(map(int, lines))
for num in Counter(nums).most_common()[-3:]:
    res = res*num[0]
    print(num, num[0])

print(res)
end_time = time.time()
print(f"Execution time: {end_time - start_time:.4f} seconds")
