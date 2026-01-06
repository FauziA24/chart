from typing import Dict, Optional
import numpy as np
import pandas as pd

def ema(df: pd.DataFrame, column: str = "Value", span: int = 12) -> pd.Series:
    return df[column].ewm(span=span, adjust=False).mean()

def atr(
    df: pd.DataFrame,
    high_col="High",
    low_col="Low",
    close_col="Close",
    period: int = 14,
) -> pd.Series:
    tr = df[high_col] - df[low_col]
    return tr.rolling(window=period).mean()

def adx(
    df: pd.DataFrame,
    high_col="High",
    low_col="Low",
    close_col="Close",
    period: int = 14,
) -> pd.Series:
    plus_dm = df[high_col].diff()
    minus_dm = df[low_col].diff().abs()
    plus_dm = np.where((plus_dm > minus_dm) & (plus_dm > 0), plus_dm, 0)
    minus_dm = np.where((minus_dm > plus_dm) & (minus_dm > 0), minus_dm, 0)

    tr = pd.concat(
        [
            (df[high_col] - df[low_col]),
            (df[high_col] - df[close_col].shift()).abs(),
            (df[low_col] - df[close_col].shift()).abs(),
        ],
        axis=1,
    ).max(axis=1)

    tr_smooth = tr.rolling(window=period).sum()
    plus_di = 100 * (pd.Series(plus_dm).rolling(window=period).sum() / tr_smooth)
    minus_di = 100 * (pd.Series(minus_dm).rolling(window=period).sum() / tr_smooth)
    dx = (abs(plus_di - minus_di) / (plus_di + minus_di)) * 100
    adx_series = dx.rolling(window=period).mean()
    return adx_series.round(2)


