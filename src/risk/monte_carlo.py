# import numpy as np
# from multiprocessing import Pool
# from typing import Dict, Tuple
# from config.config import config
# from src.utils.logger import logger
# from src.utils.decorators import measure_time

# class MonteCarloSimulator:
#     @staticmethod
#     def simulate_portfolio_path(args: Tuple) -> float:
#         returns, num_days, seed = args
#         np.random.seed(seed)
        
#         mean_return = np.mean(returns)
#         std_return = np.std(returns)
        
#         portfolio_value = 1.0
#         for _ in range(num_days):
#             daily_return = np.random.normal(mean_return, std_return)
#             portfolio_value *= (1 + daily_return)
        
#         return portfolio_value
    
#     @measure_time
#     def run_simulations(self, returns: np.ndarray, num_days: int = 30, num_simulations: int = None) -> np.ndarray:
#         num_simulations = num_simulations or config.simulation_runs
#         num_workers = config.num_workers
        
#         logger.info(f"Running {num_simulations} simulations across {num_workers} workers...")
        
#         tasks = [(returns, num_days, i) for i in range(num_simulations)]
        
#         with Pool(num_workers) as pool:
#             results = pool.map(self.simulate_portfolio_path, tasks)
        
#         results = np.array(results)
#         logger.info(f"✓ Simulations completed")
        
#         return results
    
#     @staticmethod
#     def calculate_risk_metrics(results: np.ndarray) -> Dict[str, float]:
#         return {
#             'mean_return': float(np.mean(results)),
#             'std_return': float(np.std(results)),
#             'var_95': float(np.percentile(results, 5)),
#             'var_99': float(np.percentile(results, 1)),
#             'expected_shortfall': float(np.mean(results[results <= np.percentile(results, 5)])),
#             'min_return': float(np.min(results)),
#             'max_return': float(np.max(results))
#         }

# simulator = MonteCarloSimulator()



import numpy as np
from multiprocessing import Pool
from typing import Dict, Tuple
from config.config import config
from src.utils.logger import logger
from src.utils.decorators import measure_time

class MonteCarloSimulator:
    @staticmethod
    def simulate_portfolio_path(args: Tuple) -> float:
        """
        Simulate a single portfolio path using returns.
        Returns the cumulative return over the period (not portfolio value).
        """
        returns, num_days, seed = args
        np.random.seed(seed)
        
        # Sample returns with replacement
        sampled_returns = np.random.choice(returns, size=num_days, replace=True)
        
        # Return cumulative return (sum of daily returns)
        cumulative_return = np.sum(sampled_returns)
        
        return cumulative_return
    
    @measure_time
    def run_simulations(self, returns: np.ndarray, num_days: int = 30, num_simulations: int = None) -> np.ndarray:
        num_simulations = num_simulations or config.simulation_runs
        num_workers = config.num_workers
        
        logger.info(f"Running {num_simulations} simulations across {num_workers} workers...")
        
        tasks = [(returns, num_days, i) for i in range(num_simulations)]
        
        with Pool(num_workers) as pool:
            results = pool.map(self.simulate_portfolio_path, tasks)
        
        results = np.array(results)
        logger.info(f"✓ Simulations completed")
        
        return results
    
    @staticmethod
    def calculate_risk_metrics(results: np.ndarray) -> Dict[str, float]:
        """
        Calculate risk metrics from simulation results.
        Results are cumulative returns (in %).
        """
        return {
            'mean_return': float(np.mean(results)),
            'std_return': float(np.std(results)),
            'var_95': float(np.percentile(results, 5)),
            'var_99': float(np.percentile(results, 1)),
            'expected_shortfall': float(np.mean(results[results <= np.percentile(results, 5)])),
            'min_return': float(np.min(results)),
            'max_return': float(np.max(results))
        }

simulator = MonteCarloSimulator()