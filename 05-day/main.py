import re
from itertools import product

# raw = '[9] [*9] [/2] [1->9] [oct] [bksp]'
raw = '[*9] [bksp] [oct] [/2] [9] [0->1] [*7] [5] [1->9]'

def op_to_fn(op):
    if op.isdigit():
        return lambda b: int(str(b) + op) if b != 0 else int(op)

    elif '*' in op:
        a = int(op[1:])
        return lambda b: a * b

    elif '/' in op:
        a = int(op[1:])
        return lambda b: b // a

    elif '->' in op:
        a, b = op[0], op[-1]
        return lambda c: int(str(c).replace(a, b))

    elif 'oct' in op:
        return lambda b: int(oct(b)[2:])

    elif 'bksp' in op:
        return lambda b: 0 if len(str(b)) == 1 else int(str(b)[:-1])

ops = [
    item.replace('[', '').replace(']', '')
    for item in raw.split()
]

fns = [op_to_fn(op) for op in ops] + [lambda b: b]

results = set()
for f, g, h in product(fns, fns, fns):
    res = f(g(h(0)))
    results.add(res)

sol = sum(results)
print(f'A ::: {sol}')

# ============================================================================

fns = fns[:-1]
L_old = 1
L_new = -1

results = {0}
while L_old != L_new:
    L_old = L_new
    new_results = set()
    for n in results:
        for f in fns:
            ans = f(n)
            if ans < 10_000:
                new_results.add(ans)
    results |= new_results
    L_new = len(results)

sol = sum(results)
print(f'B ::: {sol}')
