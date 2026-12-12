#!/usr/bin/python3
from pathlib import Path

PROJECT = Path("/home/nathan/CODE/JAVA/PROGRAMS/CON")

for file in PROJECT.rglob("*.class"):
    file.unlink()
    print(f"DELETED: {file}")