import numpy as np

def build_qubo(returns, cov_matrix, risk_factor=0.5):
    n = len(returns)
    Q = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            Q[i][j] = risk_factor * cov_matrix[i][j]

        # maximize returns → subtract
        Q[i][i] -= returns[i]

    return Q