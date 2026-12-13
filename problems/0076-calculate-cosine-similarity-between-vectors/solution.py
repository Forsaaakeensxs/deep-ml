import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    
    V1_NORM = np.sqrt(np.sum(np.fromiter((i ** 2 for i in v1), dtype=float)))
    V2_NORM = np.sqrt(np.sum(np.fromiter((i ** 2 for i in v2), dtype=float)))
    cosine = float((np.dot(v1, v2)) / (V1_NORM * V2_NORM))
    return cosine  