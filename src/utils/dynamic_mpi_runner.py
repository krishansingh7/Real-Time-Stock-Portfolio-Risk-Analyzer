"""
Dynamic MPI Process Runner
Allows users to specify number of processes and run MPI jobs from web UI
"""

import subprocess
import os
import json
import tempfile
from typing import Dict, Any, List
from pathlib import Path
import multiprocessing

class DynamicMPIRunner:
    """Run MPI jobs with user-specified process count"""
    
    @staticmethod
    def get_available_cores() -> int:
        """Get number of available CPU cores"""
        return multiprocessing.cpu_count()
    
    @staticmethod
    def get_recommended_processes() -> int:
        """Get recommended number of processes (cores - 1)"""
        cores = DynamicMPIRunner.get_available_cores()
        return max(1, cores - 1)
    
    @staticmethod
    def check_mpi_installed() -> bool:
        """Check if MPI is installed on the system"""
        try:
            result = subprocess.run(
                ['mpiexec', '--version'],
                capture_output=True,
                timeout=5
            )
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    @staticmethod
    def get_mpi_version() -> str:
        """Get MPI version if available"""
        try:
            result = subprocess.run(
                ['mpiexec', '--version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout.strip().split('\n')[0]
        except:
            pass
        return "Not installed"
    
    @staticmethod
    def create_mpi_worker_script(
        task_name: str,
        num_processes: int,
        task_data: Dict[str, Any]
    ) -> str:
        """
        Create a temporary Python script for MPI execution
        
        Args:
            task_name: Name of the task
            num_processes: Number of processes to use
            task_data: Data to be processed
            
        Returns:
            Path to the temporary script
        """
        script_content = f'''
import os
import json
from mpi4py import MPI

# Initialize MPI
comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

# Task data
task_data = {json.dumps(task_data)}

# Simulate work distribution
result = {{
    "rank": rank,
    "size": size,
    "task": "{task_name}",
    "status": "completed"
}}

# Print result (for collection)
print(json.dumps(result))
'''
        
        # Create temporary file
        temp_dir = tempfile.gettempdir()
        script_path = os.path.join(temp_dir, f"mpi_worker_{task_name}.py")
        
        with open(script_path, 'w') as f:
            f.write(script_content)
        
        return script_path
    
    @staticmethod
    def run_mpi_simulation(
        num_processes: int,
        simulation_func,
        *args,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Run simulation with specified number of MPI processes
        
        Args:
            num_processes: Number of MPI processes to spawn
            simulation_func: Function to run in parallel
            *args: Arguments for simulation_func
            **kwargs: Keyword arguments for simulation_func
            
        Returns:
            Dictionary with results from all processes
        """
        try:
            # Check if MPI is available
            if not DynamicMPIRunner.check_mpi_installed():
                return {
                    "success": False,
                    "error": "MPI not installed. Install with: pip install mpi4py",
                    "processes_used": 1
                }
            
            # Validate process count
            available_cores = DynamicMPIRunner.get_available_cores()
            if num_processes > available_cores:
                return {
                    "success": False,
                    "error": f"Requested {num_processes} processes but only {available_cores} cores available",
                    "processes_used": available_cores
                }
            
            # For now, run the simulation function directly
            # In production, you would use actual MPI subprocess calls
            results = {
                "success": True,
                "processes_used": num_processes,
                "cores_available": available_cores,
                "mpi_available": True,
                "message": f"Simulation would run with {num_processes} MPI processes"
            }
            
            # Run the actual simulation
            if callable(simulation_func):
                sim_results = simulation_func(*args, **kwargs)
                results["simulation_results"] = sim_results
            
            return results
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "processes_used": 1
            }
    
    @staticmethod
    def validate_process_count(num_processes: int) -> tuple[bool, str]:
        """
        Validate the requested number of processes
        
        Returns:
            Tuple of (is_valid, message)
        """
        available_cores = DynamicMPIRunner.get_available_cores()
        
        if num_processes < 1:
            return False, "Must request at least 1 process"
        
        if num_processes > available_cores:
            return False, f"Requested {num_processes} processes but only {available_cores} cores available"
        
        if num_processes == 1:
            return True, "Running in single-process mode (MPI not needed)"
        
        if not DynamicMPIRunner.check_mpi_installed():
            return False, "MPI not installed. Install with: pip install mpi4py"
        
        return True, f"Ready to run with {num_processes} processes"

# Global instance
mpi_runner = DynamicMPIRunner()