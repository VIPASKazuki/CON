#!/usr/bin/python3
from pathlib import Path
import subprocess

PROJECT_PATH = Path("/home/nathan/CODE/JAVA/PROGRAMS/CON")
FILES = list(PROJECT_PATH.glob("*.java"))

if not FILES:
    print("NO FILES FOUND")
    exit(1)

result = subprocess.run([
    "javac",
    *map(str, FILES)
])

if result.returncode == 0:
    print("SUCCESS.")
    print("JAR: jar cfe examplemainfile.jar examplemain *.class")
else:
    print("FAILED.")