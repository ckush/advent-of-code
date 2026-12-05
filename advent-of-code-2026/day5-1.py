import time
start_time = time.time()

with open("day5-input.txt") as f:
    input = [line.strip('[]') for line in f.readlines()[0].strip().split(' ')]

res = set()
buttons = {}

from itertools import product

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

buttons['nothing'] = lambda x: x

for sequence in product(buttons, repeat=3):
    output = 0
    for button in sequence:
        output = buttons[button](output)
    print(list(sequence), button, output)
    res.add(output)

print(sum(res))

end_time = time.time()
print(f"Execution time: {end_time - start_time:.4f} seconds")