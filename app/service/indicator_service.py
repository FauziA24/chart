from typing import Dict, Optional

import pandas as pd
from app.indicator import ema, atr, adx

def apply_indicator(df: pd.DataFrame, indicator_name: str, column_mapping: Optional[Dict[str, str]] = None, **kwargs):
    """Menangani penerapan indikator pada data"""
    if indicator_name == "ema":
        column = column_mapping.get("value", "Value") if column_mapping else "Value"
        return ema(df, column=column, **kwargs)
    elif indicator_name == "atr":
        high_col = column_mapping.get("high", "High") if column_mapping else "High"
        low_col = column_mapping.get("low", "Low") if column_mapping else "Low"
        close_col = column_mapping.get("close", "Close") if column_mapping else "Close"
        return atr(df, high_col=high_col, low_col=low_col, close_col=close_col, **kwargs)
    elif indicator_name == "adx":
        return adx(df, **kwargs)
    else:
        raise ValueError(f"Indicator {indicator_name} not supported")
# def apply_indicator(df, indicator_name: str, column_mapping: Optional[Dict[str, str]] = None, **kwargs):
#     if indicator_name == "ema":
#         column = column_mapping.get("value", "Value") if column_mapping else "Value"
#         return ema(df, column=column, **kwargs)
#     elif indicator_name == "atr":
#         high_col = column_mapping.get("high", "High") if column_mapping else "High"
#         low_col = column_mapping.get("low", "Low") if column_mapping else "Low"
#         close_col = column_mapping.get("close", "Close") if column_mapping else "Close"
#         return atr(df, high_col=high_col, low_col=low_col, close_col=close_col, **kwargs)
#     elif indicator_name == "adx":
#         return adx(df, **kwargs)
#     # Add more indicators as needed
#     return df  # Return unchanged if no indicator matched

# def apply_indicator(df, indicator_name: str, column_mapping: Optional[Dict[str, str]] = None, **kwargs):
#     if indicator_name == "ema":
#         column = column_mapping.get("value", "Value") if column_mapping else "Value"
#         return ema(df, column=column, **kwargs)
#     elif indicator_name == "atr":
#         high_col = column_mapping.get("high", "High") if column_mapping else "High"
#         low_col = column_mapping.get("low", "Low") if column_mapping else "Low"
#         close_col = column_mapping.get("close", "Close") if column_mapping else "Close"
#         return atr(df, high_col=high_col, low_col=low_col, close_col=close_col, **kwargs)
#     # Tambahkan kondisi untuk indikator lainnya...
#     return df  # Return unchanged if no indicator matched