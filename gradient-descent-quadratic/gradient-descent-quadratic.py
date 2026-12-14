def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    x = x0
    # Write code here
    for i in range(steps):
        f_deriv = 2*a*x + b
        x = x - lr * f_deriv
        i+=1
    return x
    pass