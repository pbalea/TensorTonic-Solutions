import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    centered = x - np.mean(x)
    variance = np.sum(centered ** 2) / (len(x) - 1)
    std = np.sqrt(variance)
    return {"variance": variance, "standard_deviation": std}