def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    count = 0
    n = len(relevant)
    for i in range(k):
        if recommended[i] in relevant:
            count += 1

    return [count/k, count/n]