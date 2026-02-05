# import pandas as pd
# import yfinance as yf
# from pathlib import Path
# from datetime import datetime, timedelta
# from typing import Dict
# from config.config import config
# from src.utils.logger import logger
# from src.utils.decorators import measure_time

# class DataLoader:
#     @measure_time
#     def download_historical_data(self, symbols: list, days: int = 365) -> Dict[str, pd.DataFrame]:
#         logger.info(f"Downloading historical data for {len(symbols)} stocks...")
        
#         end_date = datetime.now()
#         start_date = end_date - timedelta(days=days)
        
#         data_dict = {}
        
#         for symbol in symbols:
#             try:
#                 logger.info(f"Downloading {symbol}...")
#                 data = yf.download(symbol, start=start_date, end=end_date, progress=False)
                
#                 if data is not None and len(data) > 0:
#                     data_dict[symbol] = data
#                     logger.info(f"✓ {symbol}: {len(data)} records")
                    
#                     save_path = Path(config.data_raw_path) / f"{symbol}_data.csv"
#                     data.to_csv(save_path)
#             except Exception as e:
#                 logger.error(f"Failed to download {symbol}: {e}")
        
#         logger.info(f"Downloaded {len(data_dict)} stocks successfully")
#         return data_dict

# loader = DataLoader()




# import os
# import pandas as pd
# import yfinance as yf

# def download_stock_data(self, symbol: str, start_date: str, end_date: str) -> pd.DataFrame:
#     """Download stock data from local file if exists, otherwise from Yahoo Finance"""
    
#     # Check if local CSV exists first
#     local_file = os.path.join(config.data_raw_path, f"{symbol}_data.csv")
    
#     if os.path.exists(local_file):
#         self.logger.info(f"Loading {symbol} from local file...")
#         try:
#             df = pd.read_csv(local_file)
#             # Parse the Date column and set as index
#             df['Date'] = pd.to_datetime(df['Date'])
#             df.set_index('Date', inplace=True)
#             # Select only Close prices (or the Price column if that's what you have)
#             if 'Close' in df.columns:
#                 result = df[['Close']].copy()
#             elif 'Price' in df.columns:
#                 result = df[['Price']].copy()
#                 result.rename(columns={'Price': 'Close'}, inplace=True)
#             else:
#                 result = df
            
#             self.logger.info(f"✓ {symbol}: {len(result)} records (from local file)")
#             return result
#         except Exception as e:
#             self.logger.error(f"Error reading local file for {symbol}: {e}")
#             # Fall through to Yahoo Finance download
    
#     # If no local file or error reading it, download from Yahoo Finance
#     try:
#         self.logger.info(f"Downloading {symbol}...")
#         data = yf.download(symbol, start=start_date, end=end_date, progress=False)
#         if data.empty:
#             raise ValueError(f"No data downloaded for {symbol}")
#         self.logger.info(f"✓ {symbol}: {len(data)} records")
#         return data
#     except Exception as e:
#         self.logger.error(f"Failed to download {symbol}: {str(e)}")
#         return pd.DataFrame()



import pandas as pd
import yfinance as yf
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict
from config.config import config
from src.utils.logger import logger
from src.utils.decorators import measure_time

class DataLoader:
    @measure_time
    def download_historical_data(self, symbols: list, days: int = 365) -> Dict[str, pd.DataFrame]:
        logger.info(f"Downloading historical data for {len(symbols)} stocks...")
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        data_dict = {}
        
        for symbol in symbols:
            try:
                save_path = Path(config.data_raw_path) / f"{symbol}_data.csv"
                
                if save_path.exists():
                    logger.info(f"Loading {symbol} from local file...")
                    
                    # Read with skiprows to skip the Ticker row
                    # Header row 0: Price,Close,High,Low,Open,Volume
                    # Row 1 (skip): Ticker,SYMBOL,SYMBOL,SYMBOL...
                    # Row 2 (skip): Date,,,,,
                    # Row 3+: Data
                    data = pd.read_csv(save_path, skiprows=[1, 2])
                    
                    # Rename first column to Date (it's labeled "Price" but contains dates)
                    data.rename(columns={data.columns[0]: 'Date'}, inplace=True)
                    
                    # Set Date as index
                    data['Date'] = pd.to_datetime(data['Date'])
                    data.set_index('Date', inplace=True)
                    
                    # Ensure 'Close' column exists
                    if 'Close' not in data.columns:
                        logger.error(f"No 'Close' column for {symbol}. Columns: {list(data.columns)}")
                        continue
                    
                    # Convert all to numeric
                    for col in data.columns:
                        data[col] = pd.to_numeric(data[col], errors='coerce')
                    
                    # Drop NaN
                    data = data.dropna(subset=['Close'])
                    
                    data_dict[symbol] = data
                    logger.info(f"✓ {symbol}: {len(data)} records (from local file)")
                else:
                    logger.info(f"Downloading {symbol}...")
                    data = yf.download(symbol, start=start_date, end=end_date, progress=False)
                    
                    if data is not None and len(data) > 0:
                        data_dict[symbol] = data
                        logger.info(f"✓ {symbol}: {len(data)} records")
                        data.to_csv(save_path)
                    else:
                        logger.warning(f"No data downloaded for {symbol}")
                        
            except Exception as e:
                logger.error(f"Failed to load/download {symbol}: {e}")
                import traceback
                logger.error(traceback.format_exc())
        
        logger.info(f"Loaded {len(data_dict)} stocks successfully")
        return data_dict

loader = DataLoader()