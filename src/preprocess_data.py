import os
import pandas as pd

RAW_PATH = "data/raw/household_power_consumption.txt"
OUT_DIR = "data/processed"
OUT_PATH = os.path.join(OUT_DIR, "household_power_2008_2010.parquet")

os.makedirs(OUT_DIR, exist_ok=True)

print("Lendo arquivo bruto...")
df = pd.read_csv(
    RAW_PATH,
    sep=";",
    na_values="?",
    low_memory=False
)

print("Convertendo para datetime...")
df["datetime"] = pd.to_datetime(df["Date"] + " " + df["Time"], format="%d/%m/%Y %H:%M:%S")

df = df.drop(columns=["Date", "Time"])
df = df.set_index("datetime")

print("Filtrando intervalo de 2008 a 2010...")
df = df.loc["2008-01-01":"2010-12-31"]

print("Convertendo colunas numéricas...")
cols_num = [
    "Global_active_power",
    "Global_reactive_power",
    "Voltage",
    "Global_intensity",
    "Sub_metering_1",
    "Sub_metering_2",
    "Sub_metering_3",
]
for c in cols_num:
    df[c] = pd.to_numeric(df[c], errors="coerce")

print("Removendo linhas completamente vazias...")
df = df.dropna(how="all")

print("Salvando em Parquet:", OUT_PATH)
df.to_parquet(OUT_PATH)

print("Pronto! Linhas finais:", len(df))
