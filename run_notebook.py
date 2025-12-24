"""
Script to execute the Flight Delay Prediction notebook programmatically

Author: Anant Shukla
Department: Civil Engineering Department
Institution: IIT Roorkee
"""

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
import sys
import os

def run_notebook(notebook_path):
    """
    Execute a Jupyter notebook and save the results
    
    Parameters:
    -----------
    notebook_path : str
        Path to the notebook file
    """
    print(f"Executing notebook: {notebook_path}")
    print("Author: Anant Shukla")
    print("Department: Civil Engineering Department, IIT Roorkee")
    print("-" * 60)
    
    # Read the notebook
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)
    
    # Execute the notebook
    ep = ExecutePreprocessor(timeout=600, kernel_name='python3')
    
    try:
        ep.preprocess(nb, {'metadata': {'path': os.path.dirname(notebook_path)}})
        print("\n[OK] Notebook executed successfully!")
        
        # Save the executed notebook
        output_path = notebook_path.replace('.ipynb', '_executed.ipynb')
        with open(output_path, 'w', encoding='utf-8') as f:
            nbformat.write(nb, f)
        print(f"[OK] Results saved to: {output_path}")
        
    except Exception as e:
        print(f"\n[ERROR] Error executing notebook: {e}")
        sys.exit(1)

if __name__ == "__main__":
    notebook_path = "Flight_Delay_Prediction_Analytics.ipynb"
    
    if not os.path.exists(notebook_path):
        print(f"Error: Notebook '{notebook_path}' not found!")
        sys.exit(1)
    
    run_notebook(notebook_path)

