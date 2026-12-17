import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here

    result = {}


    result["magnitude"] = np.linalg.norm(gradient, 2)
    result["direction"] = (gradient / result["magnitude"]) if result["magnitude"] != 0 else [0, 0] 
    result["descent_direction"] = -result["direction"] if result["magnitude"] != 0 else [0, 0]
    return result