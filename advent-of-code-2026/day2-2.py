import time
start_time = time.time()

with open("day2-input.txt") as f:
    input = f.readlines()[0].strip()

order = {"r":0, "v":1, "b":2, "g":3, "y":4, "o":5}
input = sorted(input, key=lambda x: order.get(x))
waypoints = "roygbv"
pos = 0

for char in input:
    step = waypoints.index(char) - pos%len(waypoints)
    pos += step if step>0 else len(waypoints)+step

print(pos)
    

end_time = time.time()
print(f"Execution time: {end_time - start_time:.4f} seconds")
