from typing import List


def dataset_class_balancer(counts: List[int]) -> List[float]:
    """
    counts: non-negative class counts, length C, summing to N.

    For each class c with count n_c > 0, return N / (C * n_c). A class
    with n_c == 0 gets weight 0 (and so does every class if N == 0).
    """
    # TODO: compute N and C, then the inverse-frequency weight per class.
    n=sum(counts)
    c=len(counts)
    m=n/c
    return [round(m / x, 6) if x > 0 else 0 for x in counts]
