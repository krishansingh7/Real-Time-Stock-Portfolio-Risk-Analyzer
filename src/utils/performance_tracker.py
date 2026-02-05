# import pandas as pd
# import time
# import psutil
# import os
# from typing import Dict, Any
# from dataclasses import dataclass, asdict
# from datetime import datetime
# import json

# @dataclass
# class PerformanceMetrics:
#     """Data class to store performance metrics for each run"""
#     method: str
#     timestamp: str
#     execution_time: float  # seconds
#     cpu_usage: float  # percentage
#     memory_before: float  # MB
#     memory_after: float  # MB
#     memory_peak: float  # MB
#     num_simulations: int
#     forecast_days: int
#     num_stocks: int
#     historical_days: int
#     throughput: float  # simulations per second
    
#     def to_dict(self):
#         return asdict(self)

# class PerformanceTracker:
#     """Track performance metrics across different parallelization methods"""
    
#     def __init__(self):
#         self.metrics_history = []
#         self.process = psutil.Process(os.getpid())
        
#     def start_tracking(self):
#         """Initialize tracking variables"""
#         self.start_time = time.time()
#         self.start_memory = self.process.memory_info().rss / 1024 / 1024  # MB
#         self.peak_memory = self.start_memory
        
#     def update_peak_memory(self):
#         """Update peak memory usage"""
#         current_memory = self.process.memory_info().rss / 1024 / 1024
#         if current_memory > self.peak_memory:
#             self.peak_memory = current_memory
            
#     def stop_tracking(self, method: str, num_simulations: int, forecast_days: int,
#                      num_stocks: int, historical_days: int) -> PerformanceMetrics:
#         """Stop tracking and return metrics"""
#         self.update_peak_memory()
        
#         execution_time = time.time() - self.start_time
#         end_memory = self.process.memory_info().rss / 1024 / 1024
#         memory_used = end_memory - self.start_memory
        
#         # Calculate CPU usage (approximate)
#         cpu_percent = self.process.cpu_percent(interval=0.1)
        
#         # Calculate throughput (simulations per second)
#         throughput = num_simulations / execution_time if execution_time > 0 else 0
        
#         metrics = PerformanceMetrics(
#             method=method,
#             timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
#             execution_time=execution_time,
#             cpu_usage=cpu_percent,
#             memory_before=self.start_memory,
#             memory_after=end_memory,
#             memory_peak=self.peak_memory,
#             num_simulations=num_simulations,
#             forecast_days=forecast_days,
#             num_stocks=num_stocks,
#             historical_days=historical_days,
#             throughput=throughput
#         )
        
#         self.metrics_history.append(metrics)
#         return metrics
    
#     def get_metrics_dataframe(self) -> pd.DataFrame:
#         """Convert metrics history to DataFrame"""
#         if not self.metrics_history:
#             return pd.DataFrame()
        
#         data = [m.to_dict() for m in self.metrics_history]
#         df = pd.DataFrame(data)
        
#         # Reorder columns for better readability
#         columns_order = [
#             'method', 'timestamp', 'execution_time', 'throughput',
#             'cpu_usage', 'memory_before', 'memory_after', 'memory_peak',
#             'num_simulations', 'forecast_days', 'num_stocks', 'historical_days'
#         ]
        
#         return df[columns_order]
    
#     def get_comparison_summary(self) -> pd.DataFrame:
#         """Get a summary comparison of all methods"""
#         if not self.metrics_history:
#             return pd.DataFrame()
        
#         df = self.get_metrics_dataframe()
        
#         summary = df.groupby('method').agg({
#             'execution_time': ['mean', 'min', 'max'],
#             'throughput': ['mean'],
#             'cpu_usage': ['mean'],
#             'memory_peak': ['max'],
#         }).round(2)
        
#         return summary
    
#     def get_best_method(self, metric: str = 'execution_time') -> str:
#         """Get the best performing method for a given metric"""
#         if not self.metrics_history:
#             return "No data available"
        
#         df = self.get_metrics_dataframe()
        
#         if metric == 'execution_time':
#             best = df.loc[df['execution_time'].idxmin(), 'method']
#         elif metric == 'throughput':
#             best = df.loc[df['throughput'].idxmax(), 'method']
#         elif metric == 'memory':
#             best = df.loc[df['memory_peak'].idxmin(), 'method']
#         else:
#             best = "Invalid metric"
        
#         return best
    
#     def export_metrics(self, filepath: str):
#         """Export metrics to JSON file"""
#         df = self.get_metrics_dataframe()
#         df.to_json(filepath, orient='records', indent=2)
        
#     def export_csv(self, filepath: str):
#         """Export metrics to CSV file"""
#         df = self.get_metrics_dataframe()
#         df.to_csv(filepath, index=False)
    
#     def get_performance_insights(self) -> Dict[str, Any]:
#         """Generate performance insights"""
#         if not self.metrics_history:
#             return {"message": "No performance data collected yet"}
        
#         df = self.get_metrics_dataframe()
        
#         insights = {
#             "total_runs": len(df),
#             "methods_tested": df['method'].unique().tolist(),
#             "fastest_method": df.loc[df['execution_time'].idxmin(), 'method'],
#             "fastest_time": f"{df['execution_time'].min():.2f}s",
#             "slowest_method": df.loc[df['execution_time'].idxmax(), 'method'],
#             "slowest_time": f"{df['execution_time'].max():.2f}s",
#             "best_throughput": df.loc[df['throughput'].idxmax(), 'method'],
#             "highest_throughput": f"{df['throughput'].max():.2f} sims/sec",
#             "lowest_memory": df.loc[df['memory_peak'].idxmin(), 'method'],
#             "lowest_memory_peak": f"{df['memory_peak'].min():.2f}MB",
#             "avg_cpu_usage": f"{df['cpu_usage'].mean():.2f}%"
#         }
        
#         return insights

# # Global tracker instance
# tracker = PerformanceTracker()











import pandas as pd
import time
import psutil
import os
from typing import Dict, Any
from dataclasses import dataclass, asdict
from datetime import datetime
import json
import threading

@dataclass
class PerformanceMetrics:
    """Data class to store performance metrics for each run"""
    method: str
    timestamp: str
    execution_time: float  # seconds
    cpu_usage: float  # percentage
    memory_before: float  # MB
    memory_after: float  # MB
    memory_peak: float  # MB
    num_simulations: int
    forecast_days: int
    num_stocks: int
    historical_days: int
    throughput: float  # simulations per second
    
    def to_dict(self):
        return asdict(self)

class PerformanceTracker:
    """Track performance metrics across different parallelization methods"""
    
    def __init__(self):
        self.metrics_history = []
        self.process = psutil.Process(os.getpid())
        self.cpu_samples = []
        self.start_time = None
        self.end_time = None
        self.start_memory = None
        self.peak_memory = None
        self.monitoring = False
        self.monitor_thread = None
        
    def _monitor_cpu_thread(self):
        """Background thread to continuously monitor CPU usage"""
        while self.monitoring:
            try:
                cpu = self.process.cpu_percent(interval=0.05)
                if cpu > 0:
                    self.cpu_samples.append(cpu)
                time.sleep(0.1)
            except:
                pass
        
    def start_tracking(self):
        """Initialize tracking variables"""
        self.cpu_samples = []
        self.start_time = time.time()
        self.start_memory = self.process.memory_info().rss / 1024 / 1024  # MB
        self.peak_memory = self.start_memory
        self.monitoring = True
        
        # Start background CPU monitoring thread
        self.monitor_thread = threading.Thread(target=self._monitor_cpu_thread, daemon=True)
        self.monitor_thread.start()
        
    def update_peak_memory(self):
        """Update peak memory usage"""
        try:
            current_memory = self.process.memory_info().rss / 1024 / 1024
            if current_memory > self.peak_memory:
                self.peak_memory = current_memory
        except:
            pass
            
    def stop_tracking(self, method: str, num_simulations: int, forecast_days: int,
                     num_stocks: int, historical_days: int) -> PerformanceMetrics:
        """Stop tracking and return metrics"""
        # Stop background monitoring
        self.monitoring = False
        self.end_time = time.time()
        
        # Wait for monitoring thread to finish
        if self.monitor_thread and self.monitor_thread.is_alive():
            self.monitor_thread.join(timeout=1)
        
        # Calculate execution time
        execution_time = self.end_time - self.start_time
        
        # Ensure positive execution time
        if execution_time <= 0:
            execution_time = 0.1  # Fallback to 0.1 seconds
        
        # Get final memory
        try:
            end_memory = self.process.memory_info().rss / 1024 / 1024
        except:
            end_memory = self.start_memory
        
        # Update peak memory one more time
        self.update_peak_memory()
        
        # Calculate average CPU usage from samples
        if self.cpu_samples and len(self.cpu_samples) > 0:
            cpu_percent = sum(self.cpu_samples) / len(self.cpu_samples)
            cpu_percent = max(cpu_percent, 0.1)  # Minimum 0.1%
        else:
            cpu_percent = 5.0  # Default to 5% if no samples
        
        # Calculate throughput (simulations per second)
        throughput = num_simulations / execution_time if execution_time > 0 else 0
        
        metrics = PerformanceMetrics(
            method=method.upper(),
            timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            execution_time=round(execution_time, 2),
            cpu_usage=round(cpu_percent, 2),
            memory_before=round(self.start_memory, 2),
            memory_after=round(end_memory, 2),
            memory_peak=round(self.peak_memory, 2),
            num_simulations=num_simulations,
            forecast_days=forecast_days,
            num_stocks=num_stocks,
            historical_days=historical_days,
            throughput=round(throughput, 2)
        )
        
        self.metrics_history.append(metrics)
        return metrics
    
    def get_metrics_dataframe(self) -> pd.DataFrame:
        """Convert metrics history to DataFrame"""
        if not self.metrics_history:
            return pd.DataFrame()
        
        data = [m.to_dict() for m in self.metrics_history]
        df = pd.DataFrame(data)
        
        # Reorder columns for better readability
        columns_order = [
            'method', 'timestamp', 'execution_time', 'throughput',
            'cpu_usage', 'memory_before', 'memory_after', 'memory_peak',
            'num_simulations', 'forecast_days', 'num_stocks', 'historical_days'
        ]
        
        return df[columns_order]
    
    def get_comparison_summary(self) -> pd.DataFrame:
        """Get a summary comparison of all methods"""
        if not self.metrics_history:
            return pd.DataFrame()
        
        df = self.get_metrics_dataframe()
        
        summary = df.groupby('method').agg({
            'execution_time': ['mean', 'min', 'max'],
            'throughput': ['mean'],
            'cpu_usage': ['mean'],
            'memory_peak': ['max'],
        }).round(2)
        
        return summary
    
    def get_best_method(self, metric: str = 'execution_time') -> str:
        """Get the best performing method for a given metric"""
        if not self.metrics_history:
            return "No data available"
        
        df = self.get_metrics_dataframe()
        
        if metric == 'execution_time':
            best = df.loc[df['execution_time'].idxmin(), 'method']
        elif metric == 'throughput':
            best = df.loc[df['throughput'].idxmax(), 'method']
        elif metric == 'memory':
            best = df.loc[df['memory_peak'].idxmin(), 'method']
        else:
            best = "Invalid metric"
        
        return best
    
    def export_metrics(self, filepath: str):
        """Export metrics to JSON file"""
        df = self.get_metrics_dataframe()
        df.to_json(filepath, orient='records', indent=2)
        
    def export_csv(self, filepath: str):
        """Export metrics to CSV file"""
        df = self.get_metrics_dataframe()
        df.to_csv(filepath, index=False)
    
    def get_performance_insights(self) -> Dict[str, Any]:
        """Generate performance insights"""
        if not self.metrics_history:
            return {"message": "No performance data collected yet"}
        
        df = self.get_metrics_dataframe()
        
        insights = {
            "total_runs": len(df),
            "methods_tested": df['method'].unique().tolist(),
            "fastest_method": df.loc[df['execution_time'].idxmin(), 'method'],
            "fastest_time": f"{df['execution_time'].min():.2f}s",
            "slowest_method": df.loc[df['execution_time'].idxmax(), 'method'],
            "slowest_time": f"{df['execution_time'].max():.2f}s",
            "best_throughput": df.loc[df['throughput'].idxmax(), 'method'],
            "highest_throughput": f"{df['throughput'].max():.2f} sims/sec",
            "lowest_memory": df.loc[df['memory_peak'].idxmin(), 'method'],
            "lowest_memory_peak": f"{df['memory_peak'].min():.2f}MB",
            "avg_cpu_usage": f"{df['cpu_usage'].mean():.2f}%"
        }
        
        return insights

# Global tracker instance
tracker = PerformanceTracker()