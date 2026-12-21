
from pathlib import Path

file_path = Path("/content/NEXGATE-AI/app/main.py")

if file_path.exists():
    print(file_path.read_text())
else:
    print("main.py file not found. Check your NEXGATE-AI folder.")

