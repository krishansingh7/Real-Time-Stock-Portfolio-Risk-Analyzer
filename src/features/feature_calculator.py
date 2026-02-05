import pandas as pd
import numpy as np
from typing import Dict
from config.config import config
from src.utils.logger import logger
from src.utils.decorators import measure_time
from src.features.technical_indicators import TechnicalIndicators

class FeatureCalculator:
    @staticmethod
    def calculate_features_for_stock(symbol: str, df: pd.DataFrame) -> pd.DataFrame:
        features = pd.DataFrame(index=df.index)
        
        features['close'] = df['Close'].values
        features['return'] = df['Close'].pct_change() * 100
        features['ma_20'] = TechnicalIndicators.moving_average(df['Close'], window=20).values
        features['volatility'] = TechnicalIndicators.volatility(df['Close'], window=20).values
        features['rsi'] = TechnicalIndicators.rsi(df['Close'], period=14).values
        
        macd = TechnicalIndicators.macd(df['Close'])
        features['macd'] = macd['macd'].values
        features['macd_signal'] = macd['signal'].values
        
        # Fix: Calculate deviation correctly
        ma_20_values = TechnicalIndicators.moving_average(df['Close'], window=20).values
        deviation = ((df['Close'].values - ma_20_values) / ma_20_values) * 100
        features['deviation'] = deviation
        
        logger.debug(f"✓ Features calculated for {symbol}")
        
        return features.dropna()
    
    @measure_time
    def calculate_features_parallel(self, data_dict: Dict[str, pd.DataFrame]) -> Dict[str, pd.DataFrame]:
        logger.info(f"Calculating features for {len(data_dict)} stocks...")
        
        features_dict = {}
        
        for symbol, df in data_dict.items():
            features_dict[symbol] = self.calculate_features_for_stock(symbol, df)
        
        logger.info(f"✓ Features calculated for {len(features_dict)} stocks")
        
        return features_dict

calculator = FeatureCalculator()
