from dataclasses import dataclass
from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    finnhub_api_key: str = os.getenv('FINNHUB_API_KEY', '')
    data_raw_path: str = os.getenv('DATA_RAW_PATH', './data/raw')
    data_processed_path: str = os.getenv('DATA_PROCESSED_PATH', './data/processed')
    data_models_path: str = os.getenv('DATA_MODELS_PATH', './data/models')
    data_results_path: str = os.getenv('DATA_RESULTS_PATH', './data/results')
    stocks: list = None
    lookback_window: int = int(os.getenv('LOOKBACK_WINDOW', 20))
    simulation_runs: int = int(os.getenv('SIMULATION_RUNS', 1000))
    hidden_size: int = int(os.getenv('HIDDEN_SIZE', 64))
    num_layers: int = int(os.getenv('NUM_LAYERS', 2))
    batch_size: int = int(os.getenv('BATCH_SIZE', 32))
    learning_rate: float = float(os.getenv('LEARNING_RATE', 0.001))
    epochs: int = int(os.getenv('EPOCHS', 20))
    use_gpu: bool = os.getenv('USE_GPU', 'true').lower() == 'true'
    num_workers: int = int(os.getenv('NUM_WORKERS', 4))
    mixed_precision: bool = os.getenv('MIXED_PRECISION', 'true').lower() == 'true'
    alert_anomaly_threshold: float = float(os.getenv('ALERT_ANOMALY_THRESHOLD', 0.05))
    alert_volatility_threshold: float = float(os.getenv('ALERT_VOLATILITY_THRESHOLD', 0.03))
    alert_var_threshold: float = float(os.getenv('ALERT_VAR_THRESHOLD', 0.95))
    log_level: str = os.getenv('LOG_LEVEL', 'INFO')
    log_path: str = os.getenv('LOG_PATH', './logs')
    
    def __post_init__(self):
        if self.stocks is None:
            stocks_str = os.getenv('STOCKS', 'AAPL,GOOGL,MSFT,AMZN,TSLA')
            self.stocks = [s.strip() for s in stocks_str.split(',')]
        
        Path(self.data_raw_path).mkdir(parents=True, exist_ok=True)
        Path(self.data_processed_path).mkdir(parents=True, exist_ok=True)
        Path(self.data_models_path).mkdir(parents=True, exist_ok=True)
        Path(self.data_results_path).mkdir(parents=True, exist_ok=True)
        Path(self.log_path).mkdir(parents=True, exist_ok=True)

config = Config()
