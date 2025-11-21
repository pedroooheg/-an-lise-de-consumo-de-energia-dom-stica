import urllib.request
import zipfile
import os

URL = "https://archive.ics.uci.edu/static/public/235/individual+household+electric+power+consumption.zip"
DATA_DIR = "data/raw"
ZIP_PATH = os.path.join(DATA_DIR, "power.zip")

os.makedirs(DATA_DIR, exist_ok=True)

print("Baixando dataset...")
urllib.request.urlretrieve(URL, ZIP_PATH)

print("Extraindo...")
with zipfile.ZipFile(ZIP_PATH, "r") as zip_ref:
    zip_ref.extractall(DATA_DIR)

print("Concluído! Arquivos extraídos em:", DATA_DIR)
