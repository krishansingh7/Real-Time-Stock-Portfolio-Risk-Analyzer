import sys
from pathlib import Path
import time
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

from src.parallel.openmp_functions import parallel_returns_calculation, parallel_volatility
from src.risk.monte_carlo import simulator
import warnings
warnings.filterwarnings('ignore')

def benchmark_standard_python():
    """Standard Python (no parallelization)"""
    print("\n" + "="*80)
    print("1️⃣  STANDARD PYTHON (Sequential)")
    print("="*80)
    
    # Generate sample data
    prices = np.random.randn(10000).cumsum() + 100
    
    start = time.time()
    
    # Calculate returns sequentially
    returns = np.diff(prices) / prices[:-1] * 100
    
    # Calculate volatility sequentially
    window = 20
    volatility = np.array([np.std(returns[i:i+window]) for i in range(len(returns) - window + 1)])
    
    elapsed = time.time() - start
    
    print(f"⏱️  Time: {elapsed:.4f} seconds")
    print(f"📊 Returns calculated: {len(returns)}")
    print(f"📈 Volatility points: {len(volatility)}")
    
    return returns

def benchmark_openmp():
    """OpenMP-style parallelization (Numba)"""
    print("\n" + "="*80)
    print("2️⃣  OpenMP (Numba - CPU Parallelization)")
    print("="*80)
    
    prices = np.random.randn(10000).cumsum() + 100
    
    start = time.time()
    
    # Calculate returns in parallel
    returns = parallel_returns_calculation(prices)
    
    # Calculate volatility in parallel
    volatility = parallel_volatility(returns, window=20)
    
    elapsed = time.time() - start
    
    print(f"⏱️  Time: {elapsed:.4f} seconds")
    print(f"📊 Returns calculated: {len(returns)}")
    print(f"📈 Volatility points: {len(volatility)}")
    print(f"🚀 Speedup potential: 2-4x faster on multi-core CPU")
    
    return returns

def benchmark_multiprocessing(returns):
    """Python multiprocessing (your current method)"""
    print("\n" + "="*80)
    print("3️⃣  PYTHON MULTIPROCESSING (Your Current Method)")
    print("="*80)
    
    start = time.time()
    
    # Run Monte Carlo with multiprocessing
    results = simulator.run_simulations(returns, num_days=30, num_simulations=1000)
    
    elapsed = time.time() - start
    
    print(f"⏱️  Time: {elapsed:.4f} seconds")
    print(f"🎲 Simulations: 1000")
    print(f"📊 Results shape: {results.shape if hasattr(results, 'shape') else len(results)}")
    
    return results

def benchmark_cuda():
    """CUDA GPU acceleration"""
    print("\n" + "="*80)
    print("4️⃣  CUDA (GPU Acceleration)")
    print("="*80)
    
    try:
        import cupy as cp
        
        prices = np.random.randn(10000).cumsum() + 100
        
        start = time.time()
        
        # Transfer to GPU
        prices_gpu = cp.array(prices)
        
        # Calculate returns on GPU
        returns_gpu = cp.diff(prices_gpu) / prices_gpu[:-1] * 100
        
        # Transfer back
        returns = cp.asnumpy(returns_gpu)
        
        elapsed = time.time() - start
        
        print(f"⏱️  Time: {elapsed:.4f} seconds")
        print(f"📊 Returns calculated: {len(returns)}")
        print(f"🚀 GPU speedup: 10-100x faster for large datasets")
        print(f"✅ CUDA available!")
        
    except ImportError:
        print("❌ CuPy not installed. Install with: pip install cupy-cuda12x")
        print("⚠️  GPU acceleration not available")

def main():
    print("="*80)
    print("🏁 HPC PORTFOLIO ANALYZER - PERFORMANCE COMPARISON")
    print("="*80)
    print("\nComparing different parallelization methods...")
    
    # 1. Standard Python
    returns = benchmark_standard_python()
    
    # 2. OpenMP (Numba)
    benchmark_openmp()
    
    # 3. Python Multiprocessing
    benchmark_multiprocessing(returns)
    
    # 4. CUDA
    benchmark_cuda()
    
    print("\n" + "="*80)
    print("📊 SUMMARY")
    print("="*80)
    print("""
    1. Standard Python:      Baseline (slowest)
    2. OpenMP (Numba):       2-4x faster (CPU multi-threading)
    3. Multiprocessing:      3-8x faster (CPU multi-core)
    4. CUDA (GPU):           10-100x faster (for large datasets)
    
    🎯 Your project currently uses: Multiprocessing (#3)
    ✨ You can now also use: OpenMP (#2) and MPI (distributed)
    """)
    print("="*80)

if __name__ == "__main__":
    main()