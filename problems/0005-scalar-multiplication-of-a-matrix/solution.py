def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    
    out = []
    for i in matrix:
        result = []
        for j in i:
            result.append(j * scalar)
        
        out.append(result)
    return out
