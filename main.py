# import sys
# from pathlib import Path

# sys.path.insert(0, str(Path(__file__).parent))

# from config.config import config
# from src.utils.logger import logger
# from src.data.data_fetcher import fetcher
# from src.data.data_loader import loader
# from src.features.feature_calculator import calculator
# from src.risk.risk_calculator import risk_calc

# def main():
#     print("=" * 80)
#     print("🚀 PORTFOLIO RISK ANALYZER - MAIN PIPELINE")
#     print("=" * 80)
#     print()
    
#     logger.info("Starting portfolio analysis...")
    
#     try:
#         logger.info("STEP 1: Downloading historical data...")
#         historical_data = loader.download_historical_data(config.stocks, days=365)
        
#         logger.info("STEP 2: Calculating technical indicators...")
#         features = calculator.calculate_features_parallel(historical_data)
        
#         logger.info("STEP 3: Fetching real-time quotes...")
#         realtime_quotes = fetcher.get_quotes_batch(config.stocks)
        
#         logger.info("STEP 4: Calculating portfolio risk...")
#         correlation = risk_calc.calculate_correlation_matrix(features)
#         volatility = risk_calc.calculate_volatility(features)
#         portfolio_risk = risk_calc.calculate_portfolio_risk(features)
        
#         print()
#         print("=" * 80)
#         print("📊 ANALYSIS RESULTS")
#         print("=" * 80)
        
#         print("\n💰 REAL-TIME PRICES:")
#         print("-" * 80)
#         for stock in config.stocks:
#             if realtime_quotes.get(stock):
#                 q = realtime_quotes[stock]
#                 # Handle None values for stocks not available on Finnhub
#                 price = q.get('price', 0) or 0
#                 change_percent = q.get('change_percent', 0) or 0
                
#                 # Skip stocks with no price data
#                 if price == 0:
#                     change_symbol = "⚪"
#                     print(f"{change_symbol} {stock:6} | Price: N/A (not available on Finnhub)")
#                 else:
#                     change_symbol = "🟢" if change_percent > 0 else "🔴"
#                     print(f"{change_symbol} {stock:6} | Price: ${price:8.2f} | Change: {change_percent:6.2f}%")
        
#         print("\n📈 VOLATILITY:")
#         print("-" * 80)
#         for stock in config.stocks:
#             if stock in volatility:
#                 vol = volatility[stock]
#                 print(f"{stock:6} | Volatility: {vol:6.4f}%")
#             else:
#                 print(f"{stock:6} | Volatility: N/A")
        
#         print("\n🔗 CORRELATION MATRIX:")
#         print("-" * 80)
#         print("Top correlated pairs:")
#         # Show correlation matrix in a readable format
#         corr_list = []
#         stocks_list = list(correlation.keys())
#         for i, stock1 in enumerate(stocks_list):
#             for j, stock2 in enumerate(stocks_list):
#                 if i < j:  # Only upper triangle
#                     corr_value = correlation.get(stock1, {}).get(stock2, 0)
#                     if corr_value != 0:
#                         corr_list.append((stock1, stock2, corr_value))
        
#         # Sort by absolute correlation and show top 5
#         corr_list.sort(key=lambda x: abs(x[2]), reverse=True)
#         for stock1, stock2, corr in corr_list[:5]:
#             print(f"{stock1:6} - {stock2:6} | Correlation: {corr:6.4f}")
        
#         print("\n⚠️  RISK METRICS (30-Day Forecast):")
#         print("-" * 80)
#         mean_return = portfolio_risk.get('mean_return', 0) or 0
#         std_return = portfolio_risk.get('std_return', 0) or 0
#         var_95 = portfolio_risk.get('var_95', 0) or 0
#         var_99 = portfolio_risk.get('var_99', 0) or 0
#         expected_shortfall = portfolio_risk.get('expected_shortfall', 0) or 0
        
#         print(f"Expected Return:      {mean_return:>8.4f}%")
#         print(f"Portfolio Volatility: {std_return:>8.4f}%")
#         print(f"Value at Risk (95%):  {var_95:>8.4f}")
#         print(f"Value at Risk (99%):  {var_99:>8.4f}")
#         print(f"Expected Shortfall:   {expected_shortfall:>8.4f}")
        
#         print()
#         print("=" * 80)
#         print("✅ Analysis Complete!")
#         print("=" * 80)
        
#         logger.info("Portfolio analysis completed successfully")
        
#     except Exception as e:
#         logger.error(f"Analysis failed: {e}")
#         import traceback
#         logger.error(traceback.format_exc())
#         return 1
    
#     return 0

# if __name__ == "__main__":
#     sys.exit(main())





# import sys
# from pathlib import Path

# sys.path.insert(0, str(Path(__file__).parent))

# from config.config import config
# from src.utils.logger import logger
# from src.data.data_fetcher import fetcher
# from src.data.data_loader import loader
# from src.features.feature_calculator import calculator
# from src.risk.risk_calculator import risk_calc

# def main():
#     print("=" * 80)
#     print("🚀 PORTFOLIO RISK ANALYZER - MAIN PIPELINE")
#     print("=" * 80)
#     print()
    
#     logger.info("Starting portfolio analysis...")
    
#     try:
#         logger.info("STEP 1: Downloading historical data...")
#         historical_data = loader.download_historical_data(config.stocks, days=365)
        
#         logger.info("STEP 2: Calculating technical indicators...")
#         features = calculator.calculate_features_parallel(historical_data)
        
#         logger.info("STEP 3: Fetching real-time quotes...")
#         realtime_quotes = fetcher.get_quotes_batch(config.stocks)
        
#         logger.info("STEP 4: Calculating portfolio risk...")
#         correlation = risk_calc.calculate_correlation_matrix(features)
#         volatility = risk_calc.calculate_volatility(features)
#         portfolio_risk = risk_calc.calculate_portfolio_risk(features)
        
#         print()
#         print("=" * 80)
#         print("📊 ANALYSIS RESULTS")
#         print("=" * 80)
        
#         print("\n💰 REAL-TIME PRICES:")
#         print("-" * 80)
#         for stock in config.stocks:
#             if realtime_quotes.get(stock):
#                 q = realtime_quotes[stock]
#                 # Handle None values for stocks not available
#                 price = q.get('price', 0) or 0
#                 change_percent = q.get('change_percent', 0) or 0
#                 source = q.get('source', 'Finnhub')
                
#                 # Skip stocks with no price data
#                 if price == 0:
#                     change_symbol = "⚪"
#                     print(f"{change_symbol} {stock:6} | Price: N/A (no data available)")
#                 else:
#                     change_symbol = "🟢" if change_percent > 0 else "🔴" if change_percent < 0 else "⚪"
#                     source_label = f"[CSV]" if source == 'csv' else ""
#                     print(f"{change_symbol} {stock:6} | Price: ${price:8.2f} | Change: {change_percent:6.2f}% {source_label}")
        
#         print("\n📈 VOLATILITY:")
#         print("-" * 80)
#         for stock in config.stocks:
#             if stock in volatility:
#                 vol = volatility[stock]
#                 print(f"{stock:6} | Volatility: {vol:6.4f}%")
#             else:
#                 print(f"{stock:6} | Volatility: N/A")
        
#         print("\n🔗 CORRELATION MATRIX:")
#         print("-" * 80)
#         print("Top correlated pairs:")
#         # Show correlation matrix in a readable format
#         corr_list = []
#         stocks_list = list(correlation.keys())
#         for i, stock1 in enumerate(stocks_list):
#             for j, stock2 in enumerate(stocks_list):
#                 if i < j:  # Only upper triangle
#                     corr_value = correlation.get(stock1, {}).get(stock2, 0)
#                     if corr_value != 0:
#                         corr_list.append((stock1, stock2, corr_value))
        
#         # Sort by absolute correlation and show top 5
#         corr_list.sort(key=lambda x: abs(x[2]), reverse=True)
#         for stock1, stock2, corr in corr_list[:5]:
#             print(f"{stock1:6} - {stock2:6} | Correlation: {corr:6.4f}")
        
#         print("\n⚠️  RISK METRICS (30-Day Forecast):")
#         print("-" * 80)
#         mean_return = portfolio_risk.get('mean_return', 0) or 0
#         std_return = portfolio_risk.get('std_return', 0) or 0
#         var_95 = portfolio_risk.get('var_95', 0) or 0
#         var_99 = portfolio_risk.get('var_99', 0) or 0
#         expected_shortfall = portfolio_risk.get('expected_shortfall', 0) or 0
        
#         print(f"Expected Return:      {mean_return:>8.4f}%")
#         print(f"Portfolio Volatility: {std_return:>8.4f}%")
#         print(f"Value at Risk (95%):  {var_95:>8.4f}")
#         print(f"Value at Risk (99%):  {var_99:>8.4f}")
#         print(f"Expected Shortfall:   {expected_shortfall:>8.4f}")
        
#         print()
#         print("=" * 80)
#         print("✅ Analysis Complete!")
#         print("=" * 80)
        
#         logger.info("Portfolio analysis completed successfully")
        
#     except Exception as e:
#         logger.error(f"Analysis failed: {e}")
#         import traceback
#         logger.error(traceback.format_exc())
#         return 1
    
#     return 0

# if __name__ == "__main__":
#     sys.exit(main())





import sys
from pathlib import Path
import argparse

sys.path.insert(0, str(Path(__file__).parent))

from config.config import config
from src.utils.logger import logger
from src.data.data_fetcher import fetcher
from src.data.data_loader import loader
from src.features.feature_calculator import calculator
from src.risk.risk_calculator import risk_calc

def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Portfolio Risk Analyzer with HPC support')
    parser.add_argument('--parallel', 
                       choices=['multiprocessing', 'openmp', 'mpi'], 
                       default='multiprocessing',
                       help='Parallelization method (default: multiprocessing)')
    parser.add_argument('--use-gpu', 
                       action='store_true',
                       help='Use GPU acceleration if available')
    args = parser.parse_args()
    
    print("=" * 80)
    print(f"🚀 PORTFOLIO RISK ANALYZER - {args.parallel.upper()} MODE")
    if args.use_gpu:
        print("   🎮 GPU Acceleration: ENABLED")
    print("=" * 80)
    print()
    
    logger.info(f"Starting portfolio analysis with {args.parallel}...")
    
    try:
        # STEP 1: Download historical data
        logger.info("STEP 1: Downloading historical data...")
        historical_data = loader.download_historical_data(config.stocks, days=365)
        
        # STEP 2: Calculate technical indicators
        logger.info("STEP 2: Calculating technical indicators...")

        if args.parallel == 'openmp':
            # Use OpenMP (Numba) for feature calculation
            logger.info("Using OpenMP acceleration for features...")
            # Note: OpenMP acceleration is in the technical indicators themselves
    
            # Use standard multiprocessing for feature calculation
            features = calculator.calculate_features_parallel(historical_data)
        else:
            # Use standard multiprocessing
            features = calculator.calculate_features_parallel(historical_data)
        
        # STEP 3: Fetch real-time quotes
        logger.info("STEP 3: Fetching real-time quotes...")
        realtime_quotes = fetcher.get_quotes_batch(config.stocks)
        
        # STEP 4: Calculate portfolio risk
        logger.info("STEP 4: Calculating portfolio risk...")
        correlation = risk_calc.calculate_correlation_matrix(features)
        volatility = risk_calc.calculate_volatility(features)
        
        # Choose parallelization method for risk calculation
        if args.parallel == 'mpi':
            # Use MPI for Monte Carlo simulations
            logger.info("Using MPI for distributed Monte Carlo simulations...")
            try:
                from mpi4py import MPI
                comm = MPI.COMM_WORLD
                rank = comm.Get_rank()
                
                if rank == 0:
                    logger.info(f"Running on {comm.Get_size()} MPI processes")
                
                # Import MPI-specific risk calculator
                from src.parallel.mpi_monte_carlo import run_distributed_simulations, calculate_risk_metrics_mpi
                
                # Prepare returns data
                returns_data = {}
                for stock, feat in features.items():
                    returns_data[stock] = feat['return'].dropna().values
                
                # Align all returns to same length
                min_length = min(len(v) for v in returns_data.values())
                returns_matrix = []
                for stock in returns_data:
                    returns_matrix.append(returns_data[stock][-min_length:])
                
                import numpy as np
                returns_matrix = np.array(returns_matrix).T
                num_stocks = returns_matrix.shape[1]
                weights = np.ones(num_stocks) / num_stocks
                portfolio_returns = returns_matrix @ weights
                
                # Broadcast to all processes
                portfolio_returns = comm.bcast(portfolio_returns, root=0)
                
                # Run MPI simulations
                results = run_distributed_simulations(portfolio_returns, num_simulations=10000, num_days=30)
                
                if rank == 0:
                    portfolio_risk = calculate_risk_metrics_mpi(results)
                else:
                    portfolio_risk = None
                
                # Only rank 0 continues to display results
                if rank != 0:
                    return 0
                    
            except ImportError:
                logger.error("MPI not available! Falling back to multiprocessing...")
                portfolio_risk = risk_calc.calculate_portfolio_risk(features)
        
        elif args.parallel == 'openmp':
            # Use OpenMP (Numba) for Monte Carlo
            logger.info("Using OpenMP for Monte Carlo simulations...")
            portfolio_risk = risk_calc.calculate_portfolio_risk(features)
        
        elif args.use_gpu:
            # Use GPU acceleration
            logger.info("Using GPU acceleration for Monte Carlo simulations...")
            try:
                from src.parallel.cuda_functions import cuda_monte_carlo
                
                # Prepare portfolio returns
                returns_data = {}
                for stock, feat in features.items():
                    returns_data[stock] = feat['return'].dropna().values
                
                min_length = min(len(v) for v in returns_data.values())
                returns_matrix = []
                for stock in returns_data:
                    returns_matrix.append(returns_data[stock][-min_length:])
                
                import numpy as np
                returns_matrix = np.array(returns_matrix).T
                num_stocks = returns_matrix.shape[1]
                weights = np.ones(num_stocks) / num_stocks
                portfolio_returns = returns_matrix @ weights
                
                # Run CUDA simulations
                results = cuda_monte_carlo(portfolio_returns, num_simulations=10000, num_days=30)
                
                # Calculate metrics
                portfolio_risk = {
                    'mean_return': np.mean(results),
                    'std_return': np.std(results),
                    'var_95': np.percentile(results, 5),
                    'var_99': np.percentile(results, 1),
                    'expected_shortfall': np.mean(results[results <= np.percentile(results, 5)])
                }
                
            except ImportError:
                logger.error("CUDA not available! Falling back to multiprocessing...")
                portfolio_risk = risk_calc.calculate_portfolio_risk(features)
        
        else:
            # Standard multiprocessing
            portfolio_risk = risk_calc.calculate_portfolio_risk(features)
        
        # ====================================================================
        # DISPLAY RESULTS
        # ====================================================================
        
        print()
        print("=" * 80)
        print("📊 ANALYSIS RESULTS")
        print("=" * 80)
        
        # Real-time Prices
        print("\n💰 REAL-TIME PRICES:")
        print("-" * 80)
        for stock in config.stocks:
            if realtime_quotes.get(stock):
                q = realtime_quotes[stock]
                price = q.get('price', 0) or 0
                change_percent = q.get('change_percent', 0) or 0
                source = q.get('source', 'Finnhub')
                
                if price == 0:
                    change_symbol = "⚪"
                    print(f"{change_symbol} {stock:6} | Price: N/A (no data available)")
                else:
                    change_symbol = "🟢" if change_percent > 0 else "🔴" if change_percent < 0 else "⚪"
                    source_label = f"[CSV]" if source == 'csv' else ""
                    print(f"{change_symbol} {stock:6} | Price: ${price:8.2f} | Change: {change_percent:6.2f}% {source_label}")
        
        # Volatility
        print("\n📈 VOLATILITY:")
        print("-" * 80)
        for stock in config.stocks:
            if stock in volatility:
                vol = volatility[stock]
                print(f"{stock:6} | Volatility: {vol:6.4f}%")
            else:
                print(f"{stock:6} | Volatility: N/A")
        
        # Correlation Matrix
        print("\n🔗 CORRELATION MATRIX:")
        print("-" * 80)
        print("Top correlated pairs:")
        corr_list = []
        stocks_list = list(correlation.keys())
        for i, stock1 in enumerate(stocks_list):
            for j, stock2 in enumerate(stocks_list):
                if i < j:
                    corr_value = correlation.get(stock1, {}).get(stock2, 0)
                    if corr_value != 0:
                        corr_list.append((stock1, stock2, corr_value))
        
        corr_list.sort(key=lambda x: abs(x[2]), reverse=True)
        for stock1, stock2, corr in corr_list[:5]:
            print(f"{stock1:6} - {stock2:6} | Correlation: {corr:6.4f}")
        
        # Risk Metrics
        print("\n⚠️  RISK METRICS (30-Day Forecast):")
        print("-" * 80)
        mean_return = portfolio_risk.get('mean_return', 0) or 0
        std_return = portfolio_risk.get('std_return', 0) or 0
        var_95 = portfolio_risk.get('var_95', 0) or 0
        var_99 = portfolio_risk.get('var_99', 0) or 0
        expected_shortfall = portfolio_risk.get('expected_shortfall', 0) or 0
        
        print(f"Expected Return:      {mean_return:>8.4f}%")
        print(f"Portfolio Volatility: {std_return:>8.4f}%")
        print(f"Value at Risk (95%):  {var_95:>8.4f}")
        print(f"Value at Risk (99%):  {var_99:>8.4f}")
        print(f"Expected Shortfall:   {expected_shortfall:>8.4f}")
        
        print()
        print("=" * 80)
        print("✅ Analysis Complete!")
        print(f"   Method used: {args.parallel.upper()}")
        if args.use_gpu:
            print("   GPU acceleration: ENABLED")
        print("=" * 80)
        
        logger.info("Portfolio analysis completed successfully")
        
    except Exception as e:
        logger.error(f"Analysis failed: {e}")
        import traceback
        logger.error(traceback.format_exc())
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())