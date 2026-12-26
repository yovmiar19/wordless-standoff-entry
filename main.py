"""Wordless Standoff: robot vacuum vs one stubborn sock.

Writes the prepared 1024x1024 picture to /output/entry.png.
"""
import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "standoff.jpg"), "/output/entry.png")

if __name__ == "__main__":
    main()
