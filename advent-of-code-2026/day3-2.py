import time
start_time = time.time()

with open("day3-input.txt") as f:
    input = [line.strip() for line in f.readlines()]

X,Y = len(input), len(input[0])
res = 0

def check_square(x,y,size_x,size_y):
    # print(x,y,size_x,size_y,input[x][y])
    if x-size_y<0 or y+size_y<0 or y+size_x+size_y<0 or x+size_x-size_y<0:
        return 0
    try:
        # return input[y][x] == '#' and input[y+size][x] == '#' and input[y][x+size] == '#' and input[y+size][x+size] == '#'
        return input[y][x] == '#' and input[y+size_x][x-size_y] == '#' and input[y+size_y][x+size_x] == '#' and input[y+size_x+size_y][x+size_x-size_y] == '#'
    except:
        return False

for y, line in enumerate(input):
    for x, char in enumerate(line):
        if input[y][x] == '#':
            size_x, size_y = 1, 0
            while (x+size_x)<X and (y+size_x)<Y:
                for size_y in range(-size_x,size_x):
                    res += check_square(x,y,size_x,size_y)
                size_x += 1

print(res)

end_time = time.time()
print(f"Execution time: {end_time - start_time:.4f} seconds")