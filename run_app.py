import subprocess
import sys
from pathlib import Path

# Equivalent to running `streamlit run app/app.py` from the project root
root = Path(__file__).resolve().parent
subprocess.run([sys.executable, "-m", "streamlit", "run", "app/app.py"], cwd=root)
