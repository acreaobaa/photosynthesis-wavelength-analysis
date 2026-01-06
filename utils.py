import pandas as pd

def load_and_validate_data(filepath):
    df = pd.read_csv(filepath)
    if df.isnull().values.any():
        raise ValueError("Dataset contains missing values.")
    return df.sort_values("wavelength_nm")
