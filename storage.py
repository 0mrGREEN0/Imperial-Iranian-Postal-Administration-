import json
import os
BASE_DIR=os.path.dirname(os.path.abspath(__file__))
FILE_PATH=os.path.join(BASE_DIR,"packages.json")
def save_packages(packages):
    with open(FILE_PATH,"w",encoding="utf-8")as f:
        json.dump(packages,f)
def load_packages():
    with open(FILE_PATH,"r",encoding="utf-8")as f:
        packages=json.load(f)
    return packages