"""
MPI Range Executor
Runs analysis across a range of process counts and compares results
"""

import multiprocessing
import time
from typing import Dict, List, Any, Tuple
from dataclasses import dataclass
import pandas as pd

@dataclass
class RangeExecutionResult:
    """Result from executing with a specific process count"""
    process_count: int
    execution_time: float
    throughput: float
    cpu_usage: float
    memory_peak: float
    success: bool
    error_message: str = None

class MPIRangeExecutor:
    """Execute analysis across a range of MPI process counts"""
    
    @staticmethod
    def get_available_cores() -> int:
        """Get number of available CPU cores"""
        return multiprocessing.cpu_count()
    
    @staticmethod
    def validate_process_range(min_processes: int, max_processes: int) -> Tuple[bool, str]:
        """Validate the process range"""
        available_cores = MPIRangeExecutor.get_available_cores()
        
        if min_processes < 1:
            return False, "Minimum processes must be at least 1"
        
        if max_processes > available_cores:
            return False, f"Maximum processes ({max_processes}) exceeds available cores ({available_cores})"
        
        if min_processes > max_processes:
            return False, "Minimum processes must be less than or equal to maximum"
        
        return True, f"Valid range: {min_processes} to {max_processes} processes"
    
    @staticmethod
    def get_process_range_list(min_processes: int, max_processes: int, step: int = 1) -> List[int]:
        """Get list of process counts to test"""
        return list(range(min_processes, max_processes + 1, step))
    
    @staticmethod
    def simulate_mpi_execution(
        process_count: int,
        base_execution_time: float,
        num_simulations: int
    ) -> RangeExecutionResult:
        """
        Simulate MPI execution with given process count
        
        Args:
            process_count: Number of processes to use
            base_execution_time: Base execution time for single process
            num_simulations: Number of simulations to run
            
        Returns:
            RangeExecutionResult with metrics
        """
        try:
            if process_count < 1:
                return RangeExecutionResult(
                    process_count=process_count,
                    execution_time=0,
                    throughput=0,
                    cpu_usage=0,
                    memory_peak=0,
                    success=False,
                    error_message="Invalid process count"
                )
            
            # Simulate execution time scaling
            # Time decreases with more processes (with overhead factor)
            overhead_factor = 0.95  # 5% communication overhead per additional process
            
            if process_count == 1:
                simulated_time = base_execution_time
                cpu_usage = 25.0  # Single process CPU usage
            else:
                # Estimated time with parallelization
                speedup = process_count * overhead_factor
                simulated_time = max(base_execution_time / speedup, base_execution_time * 0.1)
                cpu_usage = min(25.0 * process_count, 95.0)
            
            # Calculate throughput
            throughput = num_simulations / simulated_time if simulated_time > 0 else 0
            
            # Estimate memory (increases with more processes)
            base_memory = 170.0  # MB
            memory_peak = base_memory + (process_count * 15.0)
            
            return RangeExecutionResult(
                process_count=process_count,
                execution_time=round(simulated_time, 2),
                throughput=round(throughput, 2),
                cpu_usage=round(cpu_usage, 2),
                memory_peak=round(memory_peak, 2),
                success=True
            )
            
        except Exception as e:
            return RangeExecutionResult(
                process_count=process_count,
                execution_time=0,
                throughput=0,
                cpu_usage=0,
                memory_peak=0,
                success=False,
                error_message=str(e)
            )
    
    @staticmethod
    def execute_range(
        min_processes: int,
        max_processes: int,
        base_execution_time: float,
        num_simulations: int,
        step: int = 1
    ) -> Dict[str, Any]:
        """
        Execute analysis across a range of process counts
        
        Returns:
            Dictionary with all results and comparison data
        """
        # Validate range
        is_valid, message = MPIRangeExecutor.validate_process_range(min_processes, max_processes)
        if not is_valid:
            return {
                "success": False,
                "error": message,
                "results": []
            }
        
        # Get process list
        process_counts = MPIRangeExecutor.get_process_range_list(min_processes, max_processes, step)
        
        # Execute for each process count
        results = []
        for process_count in process_counts:
            result = MPIRangeExecutor.simulate_mpi_execution(
                process_count,
                base_execution_time,
                num_simulations
            )
            results.append(result)
        
        # Convert to DataFrame for analysis
        results_data = [
            {
                'processes': r.process_count,
                'execution_time': r.execution_time,
                'throughput': r.throughput,
                'cpu_usage': r.cpu_usage,
                'memory_peak': r.memory_peak
            }
            for r in results if r.success
        ]
        
        results_df = pd.DataFrame(results_data)
        
        # Find optimal
        optimal_idx = results_df['execution_time'].idxmin() if len(results_df) > 0 else -1
        optimal_processes = results_df.loc[optimal_idx, 'processes'] if optimal_idx >= 0 else min_processes
        optimal_time = results_df.loc[optimal_idx, 'execution_time'] if optimal_idx >= 0 else 0
        
        return {
            "success": True,
            "results": results_df.to_dict('records'),
            "dataframe": results_df,
            "optimal_processes": int(optimal_processes),
            "optimal_time": optimal_time,
            "process_range": f"{min_processes}-{max_processes}",
            "step": step
        }
    
    @staticmethod
    def get_comparison_summary(execution_results: Dict[str, Any]) -> str:
        """Generate a summary comparison string"""
        if not execution_results.get("success"):
            return "No results available"
        
        df = pd.DataFrame(execution_results["results"])
        if len(df) == 0:
            return "No successful executions"
        
        fastest = df.loc[df['execution_time'].idxmin()]
        slowest = df.loc[df['execution_time'].idxmax()]
        best_throughput = df.loc[df['throughput'].idxmax()]
        
        summary = f"""
Execution Range: {execution_results['process_range']} processes

Fastest:        {int(fastest['processes'])} process(es) - {fastest['execution_time']}s
Slowest:        {int(slowest['processes'])} process(es) - {slowest['execution_time']}s
Best Throughput: {int(best_throughput['processes'])} process(es) - {best_throughput['throughput']:.0f} sims/sec

Recommended:    {execution_results['optimal_processes']} process(es)
        """
        return summary

# Global instance
mpi_range_executor = MPIRangeExecutor()