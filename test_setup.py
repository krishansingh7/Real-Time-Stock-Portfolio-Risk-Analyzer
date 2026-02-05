import sys
import subprocess

def test_python():
    print(f"✓ Python version: {sys.version}")
    return True

def test_numpy():
    try:
        import numpy as np
        print(f"✓ NumPy version: {np.__version__}")
        return True
    except ImportError:
        print("✗ NumPy not installed")
        return False

def test_pandas():
    try:
        import pandas as pd
        print(f"✓ Pandas version: {pd.__version__}")
        return True
    except ImportError:
        print("✗ Pandas not installed")
        return False

def test_pytorch():
    try:
        import torch
        print(f"✓ PyTorch version: {torch.__version__}")
        gpu_available = torch.cuda.is_available()
        print(f"✓ GPU Available: {gpu_available}")
        if gpu_available:
            print(f"  Device: {torch.cuda.get_device_name(0)}")
        return True
    except ImportError:
        print("✗ PyTorch not installed")
        return False

def test_sklearn():
    try:
        import sklearn
        print(f"✓ Scikit-learn version: {sklearn.__version__}")
        return True
    except ImportError:
        print("✗ Scikit-learn not installed")
        return False

def test_mpi():
    try:
        from mpi4py import MPI
        version = MPI.Get_version()
        print(f"✓ MPI4PY installed (MPI version {version[0]}.{version[1]})")
        return True
    except ImportError:
        print("✗ MPI4PY not installed")
        return False

def main():
    print("=" * 70)
    print("PORTFOLIO RISK ANALYZER - SYSTEM VERIFICATION")
    print("=" * 70)
    print()
    
    tests = [
        ("Python", test_python),
        ("NumPy", test_numpy),
        ("Pandas", test_pandas),
        ("PyTorch", test_pytorch),
        ("Scikit-learn", test_sklearn),
        ("MPI4PY", test_mpi),
    ]
    
    passed = 0
    failed = 0
    
    for name, test_func in tests:
        print(f"\nTesting {name}...")
        try:
            if test_func():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"✗ {name} failed with error: {e}")
            failed += 1
    
    print()
    print("=" * 70)
    print(f"RESULTS: {passed} passed, {failed} failed")
    print("=" * 70)
    
    if failed == 0:
        print()
        print("✅ ALL TESTS PASSED! Ready to build project.")
        return 0
    else:
        print()
        print("❌ Some tests failed. Check installations.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
