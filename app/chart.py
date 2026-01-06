import base64
from typing import Optional
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import io

def build_plotly(df, chart_type: str, args: dict) -> str:
    fig = None
    if chart_type == "line":
        fig = px.line(df, x=args['x'], y=args['y'], title=args['title'])
    elif chart_type == "bar":
        fig = px.bar(df, x=args['x'], y=args['y'], title=args['title'])
    elif chart_type == "pie":
        fig = px.pie(df, names=args['x'], values=args['y'], title=args['title'])
    elif chart_type == "scatter":
        fig = px.scatter(df, x=args['x'], y=args['y'], title=args['title'])

    img_bytes = fig.to_image(format="png", engine="kaleido")
    return base64.b64encode(img_bytes).decode("utf-8")

def build_matplotlib(df, chart_type: str, args: dict) -> str:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(df[args['x']], df[args['y']])
    ax.set_title(args['title'])
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")

def infer_chart_type(df: pd.DataFrame, prompt: str = "") -> str:
    p = prompt.lower()
    if "bar" in p:
        return "bar"
    elif "line" in p:
        return "line"
    elif "pie" in p:
        return "pie"
    elif "scatter" in p:
        return "scatter"
    return "line"  # Default ke line chart jika tidak ada yang cocok

def choose_engine(df: pd.DataFrame, user_engine: Optional[str] = None) -> str:
    if user_engine:
        return user_engine.lower()
    # Tentukan engine berdasarkan tipe data dan ukuran data
    if df.shape[0] > 1000:  # Jika data besar, gunakan Matplotlib untuk performa
        return "matplotlib"
    return "plotly"  # Default ke Plotly untuk grafik interaktif
