from numba import jit, prange
import numpy as np

@jit(nopython=True, parallel=True)
def parallel_returns_calculation(prices):
    """Calculate returns using OpenMP-style parallelization"""
    n = len(prices) - 1
    returns = np.zeros(n)
    
    # This loop runs in parallel using OpenMP under the hood
    for i in prange(n):
        returns[i] = ((prices[i+1] - prices[i]) / prices[i]) * 100
    
    return returns

@jit(nopython=True, parallel=True)
def parallel_volatility(returns, window=20):
    """Calculate rolling volatility in parallel"""
    n = len(returns)
    volatility = np.zeros(n - window + 1)
    
    for i in prange(n - window + 1):
        volatility[i] = np.std(returns[i:i+window])
    
    return volatility