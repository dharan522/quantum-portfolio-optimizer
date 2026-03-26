import numpy as np
import itertools

def solve_qubo(Q):
    n = len(Q)
    best_solution = None
    best_value = float('inf')

    for x in itertools.product([0, 1], repeat=n):
        x_vec = np.array(x)
        value = x_vec.T @ Q @ x_vec

        if value < best_value:
            best_value = value
            best_solution = x_vec

    return best_solution, best_value