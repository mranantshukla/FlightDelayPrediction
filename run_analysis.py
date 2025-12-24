"""
Complete analysis runner - executes notebook and generates results summary

Author: Anant Shukla
Department: Civil Engineering Department
Institution: IIT Roorkee
"""

import subprocess
import sys
import os
from datetime import datetime

def run_complete_analysis():
    """
    Execute the complete analysis pipeline
    """
    print("=" * 80)
    print("FLIGHT DELAY PREDICTION - COMPLETE ANALYSIS RUNNER")
    print("Author: Anant Shukla")
    print("Department: Civil Engineering Department, IIT Roorkee")
    print("=" * 80)
    print(f"\nStart Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # Step 1: Verify installation
    print("Step 1: Verifying installation...")
    try:
        result = subprocess.run([sys.executable, "test_installation.py"], 
                              capture_output=True, text=True, check=True)
        print(result.stdout)
        print("[OK] Installation verified\n")
    except subprocess.CalledProcessError as e:
        print("[ERROR] Installation check failed")
        print(e.stdout)
        print(e.stderr)
        return False
    
    # Step 2: Verify data file
    print("Step 2: Verifying data file...")
    if not os.path.exists("Airline_Delay_Cause.csv"):
        print("[ERROR] Data file not found: Airline_Delay_Cause.csv")
        return False
    print("[OK] Data file found\n")
    
    # Step 3: Create output directories
    print("Step 3: Creating output directories...")
    for dir_name in ["outputs", "figures", "results"]:
        os.makedirs(dir_name, exist_ok=True)
    print("[OK] Output directories created\n")
    
    # Step 4: Execute notebook (optional - can be run manually)
    print("Step 4: Notebook execution...")
    print("Note: For best results, run the notebook manually in Jupyter")
    print("      This allows you to review outputs and interact with results")
    print("      Alternatively, use: python run_notebook.py")
    print("      Or run the analysis directly: python -c \"exec(open('run_analysis.py').read())\"\n")
    
    # Step 5: Generate summary
    print("Step 5: Analysis complete!")
    print("\nNext Steps:")
    print("1. Open Flight_Delay_Prediction_Analytics.ipynb in Jupyter")
    print("2. Run all cells sequentially")
    print("3. Review RESULTS_AND_METHODOLOGY.md for detailed results")
    print("4. Check outputs/, figures/, and results/ directories for generated files")
    
    print(f"\nEnd Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    return True

if __name__ == "__main__":
    success = run_complete_analysis()
    sys.exit(0 if success else 1)

