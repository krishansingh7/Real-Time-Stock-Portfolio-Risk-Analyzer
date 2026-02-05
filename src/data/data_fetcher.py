# import finnhub
# import time
# from typing import Dict
# from config.config import config
# from src.utils.logger import logger
# from src.utils.decorators import measure_time, retry_with_backoff

# class DataFetcher:
#     def __init__(self, api_key: str = None):
#         self.api_key = api_key or config.finnhub_api_key
#         self.client = finnhub.Client(api_key=self.api_key)
#         logger.info("DataFetcher initialized")
    
#     @measure_time
#     @retry_with_backoff(max_retries=3, base_delay=1.0)
#     def get_quote(self, symbol: str) -> Dict:
#         logger.debug(f"Fetching quote for {symbol}")
#         quote = self.client.quote(symbol)
        
#         if not quote or 'c' not in quote:
#             raise ValueError(f"Invalid quote data for {symbol}")
        
#         return {
#             'symbol': symbol,
#             'price': quote['c'],
#             'change': quote.get('d', 0),
#             'change_percent': quote.get('dp', 0),
#             'open': quote.get('o', 0),
#             'high': quote.get('h', 0),
#             'low': quote.get('l', 0),
#             'previous_close': quote.get('pc', 0)
#         }
    
#     @measure_time
#     def get_quotes_batch(self, symbols: list) -> Dict[str, Dict]:
#         quotes = {}
#         for symbol in symbols:
#             try:
#                 quotes[symbol] = self.get_quote(symbol)
#                 time.sleep(1)
#                 logger.info(f"✓ {symbol}: ${quotes[symbol]['price']:.2f}")
#             except Exception as e:
#                 logger.error(f"Failed to fetch {symbol}: {e}")
#                 quotes[symbol] = None
        
#         return quotes

# fetcher = DataFetcher(config.finnhub_api_key)



import finnhub
import time
from typing import Dict
from config.config import config
from src.utils.logger import logger
from src.utils.decorators import measure_time, retry_with_backoff
from pathlib import Path
import pandas as pd

class DataFetcher:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or config.finnhub_api_key
        self.client = finnhub.Client(api_key=self.api_key)
        logger.info("DataFetcher initialized")
    
    @measure_time
    @retry_with_backoff(max_retries=3, base_delay=1.0)
    def get_quote(self, symbol: str) -> Dict:
        logger.debug(f"Fetching quote for {symbol}")
        quote = self.client.quote(symbol)
        
        if not quote or 'c' not in quote or quote['c'] == 0:
            raise ValueError(f"Invalid quote data for {symbol}")
        
        return {
            'symbol': symbol,
            'price': quote['c'],
            'change': quote.get('d', 0),
            'change_percent': quote.get('dp', 0),
            'open': quote.get('o', 0),
            'high': quote.get('h', 0),
            'low': quote.get('l', 0),
            'previous_close': quote.get('pc', 0)
        }
    
    def get_quote_from_csv(self, symbol: str) -> Dict:
        """Get the last closing price from CSV file as fallback"""
        try:
            csv_path = Path(config.data_raw_path) / f"{symbol}_data.csv"
            if csv_path.exists():
                # Read the CSV (skip ticker rows)
                data = pd.read_csv(csv_path, skiprows=[1, 2])
                data.rename(columns={data.columns[0]: 'Date'}, inplace=True)
                
                # Get last row
                last_close = float(data['Close'].iloc[-1])
                prev_close = float(data['Close'].iloc[-2]) if len(data) > 1 else last_close
                
                change = last_close - prev_close
                change_percent = (change / prev_close * 100) if prev_close != 0 else 0
                
                return {
                    'symbol': symbol,
                    'price': last_close,
                    'change': change,
                    'change_percent': change_percent,
                    'open': float(data['Open'].iloc[-1]),
                    'high': float(data['High'].iloc[-1]),
                    'low': float(data['Low'].iloc[-1]),
                    'previous_close': prev_close,
                    'source': 'csv'
                }
        except Exception as e:
            logger.error(f"Failed to read CSV for {symbol}: {e}")
        
        return None
    
    @measure_time
    def get_quotes_batch(self, symbols: list) -> Dict[str, Dict]:
        quotes = {}
        for symbol in symbols:
            try:
                # Try Finnhub first
                quotes[symbol] = self.get_quote(symbol)
                time.sleep(1)
                logger.info(f"✓ {symbol}: ${quotes[symbol]['price']:.2f} (Finnhub)")
            except Exception as e:
                # Fallback to CSV data
                logger.warning(f"Finnhub failed for {symbol}, trying CSV fallback...")
                csv_quote = self.get_quote_from_csv(symbol)
                if csv_quote:
                    quotes[symbol] = csv_quote
                    logger.info(f"✓ {symbol}: ${csv_quote['price']:.2f} (from CSV)")
                else:
                    logger.error(f"Failed to fetch {symbol} from both Finnhub and CSV: {e}")
                    quotes[symbol] = None
        
        return quotes

fetcher = DataFetcher(config.finnhub_api_key)