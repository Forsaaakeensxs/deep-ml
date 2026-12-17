import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    """
    Compute the specified norm of the input array.

    'l1', 'l2' and 'linf' are entrywise norms and accept a 1D or 2D array.
    'frobenius' is a matrix norm and must raise a ValueError if arr is not 2D.

    Args:
        arr: Input numpy array (1D or 2D)
        norm_type: Type of norm ('l1', 'l2', 'linf', or 'frobenius')

    Returns:
        The computed norm as a float
    """
    norms = {
        'l1': 1,
        'l2': 2,
        'linf': np.inf,
        'frobenius': 'fro'
    }
    if norm_type == 'frobenius':
        arr_flat = arr
    else:
        arr_flat = np.asarray(arr).ravel()
    if norm_type == 'frobenius' and (arr.ndim > 2 or arr.ndim < 2):
        raise ValueError(arr.ndim)
    try:
        return np.linalg.norm(arr_flat, ord= norms[norm_type])
    except ValueError as e:
        raise ValueError(e)
