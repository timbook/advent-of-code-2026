import numpy as np
from itertools import product
import time

file = 'input.txt'

mx = np.array(
    [list(line.strip()) for line in open(file, 'r').readlines()]
)

R, C = mx.shape

n_squares = 0
for i in range(1, C):
    for r, c in product(range(R - i), range(C - i)):
        corners = np.array([
            mx[r, c], mx[r, c + i], mx[r + i, c], mx[r + i, c + i]
        ])
        if np.all(corners == '#'):
            n_squares += 1

print(f"A ::: {n_squares}")

n_squares_a = n_squares
n_squares = 0

start = time.time()

for r, c in product(range(R), range(C)):
    for a, b in product(range(1, R), range(1, C)):
        all_cs = np.array([c, c + a, c + a - b, c - b])
        all_rs = np.array([r, r + b, r + a + b, r + a])
        row_cond = np.all(all_rs >= 0) and np.all(all_rs < R)
        col_cond = np.all(all_cs >= 0) and np.all(all_cs < C)
        if row_cond and col_cond:
            corners = np.array([
                mx[r, c],
                mx[r + b, c + a],
                mx[r + a + b, c + a - b],
                mx[r + a, c - b]
            ])
            if np.all(corners == '#'):
                n_squares += 1

end = time.time()

sol = n_squares + n_squares_a
print(f"B ::: {sol}")
print(f"Duration: {end - start:,.2f}s")
