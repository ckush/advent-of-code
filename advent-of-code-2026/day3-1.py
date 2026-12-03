import time
start_time = time.time()

with open("day3-input.txt") as f:
    input = [line.strip() for line in f.readlines()]

X,Y = len(input), len(input[0])
res = 0

def check_square(x,y,size):
    return input[y][x] == '#' and input[y+size][x] == '#' and input[y][x+size] == '#' and input[y+size][x+size] == '#'

for y, line in enumerate(input):
    for x, char in enumerate(line):
        size = 1
        while (x+size)<X and (y+size)<Y:
            res += check_square(x,y,size)
            size += 1

print(res)

end_time = time.time()
print(f"Execution time: {end_time - start_time:.4f} seconds")
