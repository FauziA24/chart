import json
from typing import Any, Dict, List, Union
import numpy as np
import pandas as pd

# Fungsi untuk parsing data JSONL
def process_json(content: Union[str, Dict[str, Any], List[Any]]) -> pd.DataFrame:
    if isinstance(content, str):
        try:
            return pd.read_json(content)
        except ValueError as e:
            raise ValueError(f"Invalid JSON data: {e}")
    elif isinstance(content, dict):
        return pd.DataFrame([content])
    elif isinstance(content, list):
        return pd.DataFrame(content)
    else:
        raise ValueError("Invalid data format. Expected JSON string, dict, or list.")

# Fungsi untuk memeriksa dan memastikan data yang diterima sesuai format yang diinginkan
def validate_data(df: pd.DataFrame) -> bool:
    required_columns = ['Label', 'Value']
    if not all(col in df.columns for col in required_columns):
        raise ValueError(f"Data harus memiliki kolom {required_columns}")
    return True

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.replace([np.inf, -np.inf], np.nan)  # Mengganti nilai infinitif dengan NaN
    df = df.dropna(subset=["Value"])  # Menghapus data yang tidak valid
    return df
