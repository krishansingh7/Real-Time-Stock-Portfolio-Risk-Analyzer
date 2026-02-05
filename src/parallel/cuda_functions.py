import cupy as cp
import numpy as np

def cuda_monte_carlo(returns, num_simulations=10000, num_days=30):
    """Run Monte Carlo simulations on GPU"""
    # Transfer data to GPU
    returns_gpu = cp.array(returns)
    
    # Generate random indices on GPU
    random_indices = cp.random.randint(
        0, len(returns), 
        size=(num_simulations, num_days)
    )
    
    # Sample returns using GPU
    simulated_returns = returns_gpu[random_indices]
    
    # Calculate cumulative returns on GPU
    results = cp.sum(simulated_returns, axis=1)
    
    # Transfer back to CPU
    return cp.asnumpy(results)

def cuda_volatility_calculation(prices):
    """Calculate volatility using GPU"""
    prices_gpu = cp.array(prices)
    
    # Calculate returns on GPU
    returns = cp.diff(prices_gpu) / prices_gpu[:-1] * 100
    
    # Calculate volatility
    volatility = cp.std(returns)
    
    return float(volatility)