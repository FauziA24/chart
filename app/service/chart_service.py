from app.chart import build_plotly, build_matplotlib
from app.utils import validate_data

def create_chart(df, chart_type: str, args: dict):
    if not validate_data(df):
        raise ValueError("Data harus memiliki kolom 'Label' dan 'Value'.")

    if args["engine"] == "plotly":
        return build_plotly(df, chart_type, args)
    return build_matplotlib(df, chart_type, args)
