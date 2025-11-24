import pandas as pd

def load_data(path):
    return pd.read_csv(path, low_memory=False)

def clean_data(df):
    # Convertir la fecha
    df['Day'] = pd.to_datetime(df['Day'], errors='coerce')

    # Quitar filas sin fecha
    df = df.dropna(subset=['Day'])

    # Quitar duplicados
    df = df.drop_duplicates()

    return df
