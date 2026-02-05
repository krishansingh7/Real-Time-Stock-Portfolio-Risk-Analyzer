# import pandas as pd
# import numpy as np
# from typing import Dict
# from config.config import config
# from src.utils.logger import logger
# from src.utils.decorators import measure_time
# from src.risk.monte_carlo import simulator

# class RiskCalculator:
#     @measure_time
#     def calculate_correlation_matrix(self, features_dict: Dict[str, pd.DataFrame]) -> pd.DataFrame:
#         logger.info("Calculating correlation matrix...")
        
#         returns_data = {}
#         for stock, features in features_dict.items():
#             returns_data[stock] = features['return'].dropna().values
        
#         returns_df = pd.DataFrame(returns_data)
#         correlation = returns_df.corr()
        
#         logger.info("✓ Correlation matrix calculated")
#         return correlation
    
#     @measure_time
#     def calculate_volatility(self, features_dict: Dict[str, pd.DataFrame]) -> Dict[str, float]:
#         logger.info("Calculating volatility...")
        
#         volatilities = {}
#         for stock, features in features_dict.items():
#             vol = features['return'].std()
#             volatilities[stock] = vol
#             logger.debug(f"{stock}: {vol:.4f}%")
        
#         return volatilities
    
#     @measure_time
#     def calculate_portfolio_risk(self, features_dict: Dict[str, pd.DataFrame]) -> Dict:
#         logger.info("Calculating portfolio risk...")
        
#         all_returns = []
#         for stock, features in features_dict.items():
#             all_returns.extend(features['return'].dropna().values)
        
#         all_returns = np.array(all_returns)
        
#         results = simulator.run_simulations(all_returns, num_days=30)
#         risk_metrics = simulator.calculate_risk_metrics(results)
        
#         logger.info(f"✓ Portfolio Risk Calculated")
        
#         return risk_metrics

# risk_calc = RiskCalculator()


# import pandas as pd
# import numpy as np
# from typing import Dict
# from config.config import config
# from src.utils.logger import logger
# from src.utils.decorators import measure_time
# from src.risk.monte_carlo import simulator

# class RiskCalculator:
#     @measure_time
#     def calculate_correlation_matrix(self, features_dict: Dict[str, pd.DataFrame]) -> Dict[str, Dict[str, float]]:
#         logger.info("Calculating correlation matrix...")
        
#         returns_data = {}
#         for stock, features in features_dict.items():
#             returns_data[stock] = features['return'].dropna().values
        
#         # Find minimum length to align all series
#         min_length = min(len(v) for v in returns_data.values())
        
#         # Truncate all to same length
#         for stock in returns_data:
#             returns_data[stock] = returns_data[stock][-min_length:]
        
#         returns_df = pd.DataFrame(returns_data)
#         correlation_matrix = returns_df.corr()
        
#         # Convert to nested dict for easier access
#         correlation_dict = {}
#         for stock1 in correlation_matrix.columns:
#             correlation_dict[stock1] = {}
#             for stock2 in correlation_matrix.columns:
#                 correlation_dict[stock1][stock2] = correlation_matrix.loc[stock1, stock2]
        
#         logger.info("✓ Correlation matrix calculated")
#         return correlation_dict
    
#     @measure_time
#     def calculate_volatility(self, features_dict: Dict[str, pd.DataFrame]) -> Dict[str, float]:
#         logger.info("Calculating volatility...")
        
#         volatilities = {}
#         for stock, features in features_dict.items():
#             vol = features['return'].std()
#             volatilities[stock] = vol
#             logger.debug(f"{stock}: {vol:.4f}%")
        
#         return volatilities
    
#     @measure_time
#     def calculate_portfolio_risk(self, features_dict: Dict[str, pd.DataFrame]) -> Dict:
#         logger.info("Calculating portfolio risk...")
        
#         # Create a returns matrix where each column is a stock
#         returns_data = {}
#         for stock, features in features_dict.items():
#             returns_data[stock] = features['return'].dropna().values
        
#         # Find minimum length to align all series
#         min_length = min(len(v) for v in returns_data.values())
        
#         # Truncate all to same length and create matrix
#         returns_matrix = []
#         for stock in returns_data:
#             returns_matrix.append(returns_data[stock][-min_length:])
        
#         returns_matrix = np.array(returns_matrix).T  # Shape: (time_steps, num_stocks)
        
#         # Calculate equal-weighted portfolio returns
#         # Each stock gets equal weight (1/n)
#         num_stocks = returns_matrix.shape[1]
#         weights = np.ones(num_stocks) / num_stocks
        
#         # Portfolio return at each time step = weighted average of stock returns
#         portfolio_returns = returns_matrix @ weights
        
#         # Use these portfolio returns for simulation
#         results = simulator.run_simulations(portfolio_returns, num_days=30)
#         risk_metrics = simulator.calculate_risk_metrics(results)
        
#         logger.info(f"✓ Portfolio Risk Calculated")
        
#         return risk_metrics

# risk_calc = RiskCalculator()



import pandas as pd
import numpy as np
from typing import Dict
from config.config import config
from src.utils.logger import logger
from src.utils.decorators import measure_time
from src.risk.monte_carlo import simulator

class RiskCalculator:
    @measure_time
    def calculate_correlation_matrix(self, features_dict: Dict[str, pd.DataFrame]) -> Dict[str, Dict[str, float]]:
        logger.info("Calculating correlation matrix...")
        
        returns_data = {}
        for stock, features in features_dict.items():
            returns_data[stock] = features['return'].dropna().values
        
        # Find minimum length to align all series
        min_length = min(len(v) for v in returns_data.values())
        
        # Truncate all to same length
        for stock in returns_data:
            returns_data[stock] = returns_data[stock][-min_length:]
        
        returns_df = pd.DataFrame(returns_data)
        correlation_matrix = returns_df.corr()
        
        # Convert to nested dict for easier access
        correlation_dict = {}
        for stock1 in correlation_matrix.columns:
            correlation_dict[stock1] = {}
            for stock2 in correlation_matrix.columns:
                correlation_dict[stock1][stock2] = correlation_matrix.loc[stock1, stock2]
        
        logger.info("✓ Correlation matrix calculated")
        return correlation_dict
    
    @measure_time
    def calculate_volatility(self, features_dict: Dict[str, pd.DataFrame]) -> Dict[str, float]:
        logger.info("Calculating volatility...")
        
        volatilities = {}
        for stock, features in features_dict.items():
            vol = features['return'].std()
            volatilities[stock] = vol
            logger.debug(f"{stock}: {vol:.4f}%")
        
        return volatilities
    
    @measure_time
    def calculate_portfolio_risk(self, features_dict: Dict[str, pd.DataFrame], forecast_days: int = 30) -> Dict:
        """
        Calculate portfolio risk metrics using Monte Carlo simulation.
        
        Args:
            features_dict: Dictionary of stock features with returns
            forecast_days: Number of days to forecast (default: 30)
        
        Returns:
            Dictionary containing risk metrics scaled to the forecast period
        """
        logger.info(f"Calculating portfolio risk for {forecast_days}-day forecast...")
        
        # Create a returns matrix where each column is a stock
        returns_data = {}
        for stock, features in features_dict.items():
            returns_data[stock] = features['return'].dropna().values
        
        # Find minimum length to align all series
        min_length = min(len(v) for v in returns_data.values())
        
        # Truncate all to same length and create matrix
        returns_matrix = []
        for stock in returns_data:
            returns_matrix.append(returns_data[stock][-min_length:])
        
        returns_matrix = np.array(returns_matrix).T  # Shape: (time_steps, num_stocks)
        
        # Calculate equal-weighted portfolio returns
        # Each stock gets equal weight (1/n)
        num_stocks = returns_matrix.shape[1]
        weights = np.ones(num_stocks) / num_stocks
        
        # Portfolio return at each time step = weighted average of stock returns
        portfolio_returns = returns_matrix @ weights
        
        # Run simulations for the specified forecast period
        results = simulator.run_simulations(portfolio_returns, num_days=forecast_days)
        risk_metrics = simulator.calculate_risk_metrics(results)
        
        logger.info(f"✓ Portfolio Risk Calculated for {forecast_days}-day forecast")
        logger.debug(f"Risk Metrics: {risk_metrics}")
        
        return risk_metrics

risk_calc = RiskCalculator()