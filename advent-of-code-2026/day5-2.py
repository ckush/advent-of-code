import time
start_time = time.time()

with open("day5-input.txt") as f:
    input = [line.strip('[]') for line in f.readlines()[0].strip().split(' ')]

buttons = {}

from collections import deque

for i, button in enumerate(input):
    if button == 'oct':
        buttons[button] = lambda x: int(oct(x)[2:])
    if button == 'bksp':
        buttons[button] = lambda x: 0 if len(str(x))==1 else int(str(x)[:-1])
    if '->' in button:
        left, right = button.split('->')
        buttons[button] = lambda x, l=left, r=right: int(str(x).replace(l, r))
    if button[0] == '/':
        buttons[button] = lambda x, num=button[1:]: x//int(num)
    if button[0] == '*':
        buttons[button] = lambda x, num=button[1:]: x*int(num)
    if button.isdigit():
        buttons[button] = lambda x, y = button: int(str(x)+y)

q = deque([0])
res = set([0])

while q:
    num = q.popleft()
    for button in buttons:
        new = buttons[button](num)
        if new<10000 and new not in res:
            res.add(new)
            q.append(new)

print(sum(res))

end_time = time.time()
print(f"Execution time: {end_time - start_time:.4f} seconds")