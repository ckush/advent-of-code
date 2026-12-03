import time
start_time = time.time()

with open("day2-input.txt") as f:
    input = f.readlines()[0].strip()

waypoints = "roygbv"
pos = 0

for char in input:
    step = waypoints.index(char) - pos%len(waypoints)
    pos += step if step>0 else len(waypoints)+step

print(pos)
    

end_time = time.time()
print(f"Execution time: {end_time - start_time:.4f} seconds")
