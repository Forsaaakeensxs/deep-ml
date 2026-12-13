def poly_term_derivative(c: float, x: float, n: float) -> float:
    # Your code here
    result = c * x ** n #2 . 3 ** 2
    derivative = n * c * x ** (n - 1) # 
    
    return derivative