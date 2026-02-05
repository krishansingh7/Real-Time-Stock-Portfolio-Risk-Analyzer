# from mpi4py import MPI
# import numpy as np

# def run_distributed_simulations(returns, num_simulations=10000):
#     """Run Monte Carlo simulations across multiple nodes"""
#     comm = MPI.COMM_WORLD
#     rank = comm.Get_rank()
#     size = comm.Get_size()
    
#     # Divide simulations across processes
#     sims_per_process = num_simulations // size
    
#     # Each process runs its portion
#     local_results = []
#     for _ in range(sims_per_process):
#         simulation = np.random.choice(returns, size=30, replace=True)
#         local_results.append(simulation.sum())
    
#     # Gather results from all processes
#     all_results = comm.gather(local_results, root=0)
    
#     if rank == 0:
#         # Master process combines results
#         combined_results = [item for sublist in all_results for item in sublist]
#         return np.array(combined_results)
    
#     return None


from mpi4py import MPI
import numpy as np
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.logger import logger

def run_distributed_simulations(returns, num_simulations=10000, num_days=30):
    """Run Monte Carlo simulations across multiple MPI processes"""
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()
    
    if rank == 0:
        logger.info(f"Running MPI Monte Carlo with {size} processes")
    
    # Divide simulations across processes
    sims_per_process = num_simulations // size
    
    if rank == 0:
        logger.info(f"Each process will run {sims_per_process} simulations")
    
    # Each process runs its portion
    local_results = []
    np.random.seed(rank)  # Different seed for each process
    
    for _ in range(sims_per_process):
        # Sample returns with replacement
        simulation = np.random.choice(returns, size=num_days, replace=True)
        portfolio_return = simulation.sum()
        local_results.append(portfolio_return)
    
    # Gather results from all processes
    all_results = comm.gather(local_results, root=0)
    
    if rank == 0:
        # Master process combines results
        combined_results = []
        for sublist in all_results:
            combined_results.extend(sublist)
        
        combined_results = np.array(combined_results)
        
        logger.info(f"✓ Completed {len(combined_results)} MPI simulations")
        
        return combined_results
    
    return None

def calculate_risk_metrics_mpi(results):
    """Calculate risk metrics from MPI simulation results"""
    if results is None:
        return None
    
    return {
        'mean_return': np.mean(results),
        'std_return': np.std(results),
        'var_95': np.percentile(results, 5),
        'var_99': np.percentile(results, 1),
        'expected_shortfall': np.mean(results[results <= np.percentile(results, 5)])
    }

if __name__ == "__main__":
    # Test with sample data
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    
    # Generate sample returns
    if rank == 0:
        print("=" * 80)
        print("🚀 MPI MONTE CARLO SIMULATION TEST")
        print("=" * 80)
        
        # Sample data: random returns
        np.random.seed(42)
        sample_returns = np.random.normal(0.1, 1.5, 1000)
        print(f"\nSample returns: mean={sample_returns.mean():.4f}, std={sample_returns.std():.4f}")
    else:
        sample_returns = None
    
    # Broadcast data to all processes
    sample_returns = comm.bcast(sample_returns, root=0)
    
    # Run MPI simulations
    results = run_distributed_simulations(sample_returns, num_simulations=10000, num_days=30)
    
    if rank == 0:
        # Calculate and display metrics
        metrics = calculate_risk_metrics_mpi(results)
        
        print("\n" + "=" * 80)
        print("📊 MPI SIMULATION RESULTS")
        print("=" * 80)
        print(f"Expected Return:      {metrics['mean_return']:>10.4f}%")
        print(f"Portfolio Volatility: {metrics['std_return']:>10.4f}%")
        print(f"Value at Risk (95%):  {metrics['var_95']:>10.4f}")
        print(f"Value at Risk (99%):  {metrics['var_99']:>10.4f}")
        print(f"Expected Shortfall:   {metrics['expected_shortfall']:>10.4f}")
        print("=" * 80)