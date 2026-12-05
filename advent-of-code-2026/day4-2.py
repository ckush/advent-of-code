import time
start_time = time.time()

with open("day4-input.txt") as f:
    input = [''.join([line.strip() for line in f.readlines()])]

res = 0

for line in input:
    for i in range(len(line)):
        if all(len(set(char for char in line[j::i+1] if char != '?'))<=1 for j in range(i+1)):
            res += i+1
            # print(line, i+1, [line[j::i+1] for j in range(i+1)])
            break

print(res)


end_time = time.time()
print(f"Execution time: {end_time - start_time:.4f} seconds")