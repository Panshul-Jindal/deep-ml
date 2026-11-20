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
    l1 = np.linalg.norm(v1,ord = 2)
    l2 = np.linalg.norm(v2,ord =2 )
    cos_sim = (v1@v2)/(l1*l2)
    return  cos_sim