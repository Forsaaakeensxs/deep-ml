import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    #u' * v - u * v' / v**2
    u_der = np.polyder(g_coeffs)
    
    u = np.polyval(g_coeffs, x)
    v_der = np.polyder(h_coeffs)
    v = np.polyval(h_coeffs, x)
    result = (np.polyval(u_der, x) * v - u * np.polyval(v_der, x)) / (v ** 2)
    return result

    