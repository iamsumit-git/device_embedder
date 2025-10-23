import os
import glob
from pipeline import process_device_file

DATA_DIR = os.getenv("DATA_DIR", "./data")

def main():
    files = glob.glob(os.path.join(DATA_DIR, "*.json"))
    if not files:
        print("No JSON files found in data folder.")
        return

    for f in files:
        device_name = os.path.splitext(os.path.basename(f))[0]
        process_device_file(f, device_name)

if __name__ == "__main__":
    main()
