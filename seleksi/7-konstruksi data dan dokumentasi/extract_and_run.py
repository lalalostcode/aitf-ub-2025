import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.preprocessing import LabelEncoder
from sklearn.impute import SimpleImputer

nb_path = r"c:\Local D\Galeri Belajar\Project\aitf-ub-2026\seleksi\7-konstruksi data dan dokumentasi\7-notebookss.ipynb"

print("Reading notebook...")
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

code_cells = [cell['source'] for cell in nb['cells'] if cell['cell_type'] == 'code']

full_code = ""
for source in code_cells:
    if isinstance(source, list):
        full_code += "".join(source) + "\n"
    else:
        full_code += source + "\n"

# Remove potential magic commands and plt.show()
lines = full_code.split('\n')
filtered_lines = []
for line in lines:
    if line.strip().startswith('%'):
        continue
    if 'plt.show()' in line:
        continue
    filtered_lines.append(line)

final_code = '\n'.join(filtered_lines)

# Set backend to avoid GUI issues
import matplotlib
matplotlib.use('Agg')

print("Executing notebook code in chunks...")
# Split by some delimiter if possible, or just run it all.
# Running all at once is safer for variable scope.

try:
    exec(final_code)
    print("Execution completed successfully.")
    import os
    if os.path.exists("submission.csv"):
        print("FOUND: submission.csv created.")
    else:
        print("ERROR: submission.csv NOT found.")
except Exception as e:
    import traceback
    traceback.print_exc()
    print(f"An error occurred: {e}")
