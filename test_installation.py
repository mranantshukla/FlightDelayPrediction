"""
Test script to verify all dependencies are installed correctly

Author: Anant Shukla
Department: Civil Engineering Department
Institution: IIT Roorkee
"""

import sys

def test_imports():
    """Test if all required libraries can be imported"""
    print("=" * 60)
    print("Testing Installation - Flight Delay Prediction Project")
    print("Author: Anant Shukla")
    print("Department: Civil Engineering Department, IIT Roorkee")
    print("=" * 60)
    print()
    
    required_packages = {
        'pandas': 'pandas',
        'numpy': 'numpy',
        'matplotlib': 'matplotlib',
        'seaborn': 'seaborn',
        'sklearn': 'scikit-learn',
        'xgboost': 'xgboost',
        'shap': 'shap',
        'jupyter': 'jupyter',
        'nbformat': 'nbformat'
    }
    
    failed = []
    passed = []
    
    for module_name, package_name in required_packages.items():
        try:
            __import__(module_name)
            print(f"[OK] {package_name:20s}")
            passed.append(package_name)
        except ImportError:
            print(f"[MISSING] {package_name:20s}")
            failed.append(package_name)
    
    print()
    print("=" * 60)
    if failed:
        print(f"FAILED: {len(failed)} package(s) missing")
        print("Please install missing packages using:")
        print("  pip install -r requirements.txt")
        return False
    else:
        print(f"SUCCESS: All {len(passed)} packages are installed!")
        return True

if __name__ == "__main__":
    success = test_imports()
    sys.exit(0 if success else 1)

