import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    m = len(A)
    n = len(A[0])
    B = np.empty((n,m))
    for row in range(m):
        for col in range(n):
            B[col][row] = A[row][col]

    return np.asarray(B)
            
            
